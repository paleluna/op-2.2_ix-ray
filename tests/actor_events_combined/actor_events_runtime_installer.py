#!/usr/bin/env python3
"""Dev-only passive actor callback observer installer. Never generates game events.
No writes with --plan. --apply/--restore use a manifest, exact anchors and hash guards.
Ensure no other agent is editing this binder during apply/restore.
"""
from pathlib import Path
import argparse, hashlib, json, os, re, tempfile

MODULE_NAME = "op22_actor_events_runtime_probe.script"
BINDER_REL = Path("gamedata/scripts/binders/bind_actor.script")
MODULE_REL = Path("gamedata/scripts") / MODULE_NAME
XML_REL = Path("gamedata/configs/gameplay/info_new.xml")
INFO_ID = b"op22_ixray_probe_info_disable_20261223"
NAMES = {
    "infoportion_disable": ("set_callback", "info_disable_callback", ", self"),
    "on_object_hit": ("set_callback", "on_object_hit", ", self"),
    "on_before_actor_change_level": ("set_callback_ex", "on_before_actor_change_level", ",self"),
    "on_after_fail_actor_change_level": ("set_callback", "on_after_fail_actor_change_level", ",self"),
}
PROBE="op22_actor_events_runtime_probe"


def require(condition, message):
    if not condition: raise ValueError(message)


def sha(data): return hashlib.sha256(data).hexdigest()


def replace_once(raw, old, new, label):
    require(raw.count(old)==1, "expected unique " + label)
    return raw.replace(old,new,1)


def edit(raw):
    foreign = (b"__op22_p_", b"op22_info_disable_probe.tick", b"op22_on_object_hit_observer", PROBE.encode())
    for marker in foreign: require(marker not in raw, "other/previous probe marker in binder: " + marker.decode())
    nl=b"\r\n" if b"\r\n" in raw else b"\n"
    # Restrict the four registrations to actor_binder:reinit, not net_destroy.
    start=b"function actor_binder:reinit()"+nl
    a=raw.find(start); require(a!=-1 and raw.count(start)==1,"actor reinit not unambiguous")
    end=raw.find(nl+b"end"+nl,a+len(start)); require(end!=-1,"actor reinit end not found")
    end+=len(nl)+len(b"end")+len(nl)
    block=raw[a:end]
    anchor=b"\tobject_binder.reinit(self)"+nl
    block=replace_once(block,anchor,anchor+b"\t"+PROBE.encode()+b".startup_begin(self.object)"+nl,"base actor reinit call")
    for name,(setter,method,spacing) in NAMES.items():
        call=f"self.object:{setter}(callback.{name}, self.{method}{spacing})"
        old=f'\tif op22_has_callback("{name}") then {call} end'.encode()+nl
        new=nl.join(x.encode() for x in [
            f'\tif op22_has_callback("{name}") then',
            f"\t\t{call}",
            f'\t\t{PROBE}.registered(self.object, "{name}", self.{method})',
            "\telse",
            f'\t\t{PROBE}.missing(self.object, "{name}")',
            "\tend", ""])
        block=replace_once(block,old,new,"registration "+name)
    suffix=b"end"+nl
    require(block.endswith(suffix),"reinit suffix changed")
    block=block[:-len(suffix)]+b"\t"+PROBE.encode()+b".startup_done(self.object)"+nl+suffix
    result=raw[:a]+block+raw[end:]
    tick_anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'+nl
    result=replace_once(result,tick_anchor,tick_anchor[:-len(suffix)]+b"\t"+PROBE.encode()+b".tick(self.object)"+nl+suffix,"clean actor update end")
    destroy=b"function actor_binder:net_destroy()"+nl
    result=replace_once(result,destroy,destroy+b"\t"+PROBE.encode()+b'.stop("actor_net_destroy")'+nl,"actor net_destroy")
    return result


def verified_paths(dev):
    require(dev.is_dir() and dev.name.casefold().endswith(" dev"),"only an explicitly named DEV game root")
    gamedata=(dev/"gamedata").resolve(strict=True)
    require(gamedata.is_relative_to(dev),"gamedata must stay inside DEV root")
    scripts=(gamedata/"scripts").resolve(strict=True)
    binder=(dev/BINDER_REL).resolve(strict=True)
    module=(dev/MODULE_REL).resolve()
    require(scripts.is_relative_to(gamedata) and binder.is_relative_to(scripts) and module.is_relative_to(scripts),"path escaped DEV scripts")
    require(binder.is_file() and module.name==MODULE_NAME,"fixture target mismatch")
    return binder,module


def atomic_cas(path, data, expected):
    """Hash compare before atomic replace. No concurrent edits allowed during operation."""
    require(path.is_file() and sha(path.read_bytes())==expected,"CAS conflict: "+str(path))
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix="actor-events-",suffix=".tmp",delete=False) as f:
        temp=Path(f.name);f.write(data);f.flush();os.fsync(f.fileno())
    try:
        require(path.is_file() and sha(path.read_bytes())==expected,"CAS conflict just before replace: "+str(path))
        os.replace(temp,path)
    finally:
        if temp.exists(): temp.unlink()
    require(sha(path.read_bytes())==sha(data),"written bytes mismatch")


def xml_path(dev):
    p=(dev/XML_REL).resolve(strict=True)
    require(p.is_relative_to((dev/"gamedata").resolve(strict=True)) and p.is_file(),"XML escaped dev root")
    return p


def edit_xml(raw):
    require(INFO_ID not in raw,"test fixture already exists")
    nl=b"\r\n" if b"\r\n" in raw else b"\n"
    anchor=b"</game_information_portions>"
    return replace_once(raw,anchor,b'\t<info_portion id="'+INFO_ID+b'"/>'+nl+anchor,"empty info fixture anchor")


def evidence_path(dev,tag):
    require(isinstance(tag,str) and re.fullmatch(r"[A-Za-z0-9_]{1,48}",tag) is not None,"--tag must be 1..48 ASCII alphanumeric/underscore")
    app=(dev/"_appdata_ixray_").resolve(strict=True)
    require(app.is_dir() and app.is_relative_to(dev),"appdata path escaped dev root")
    path=(app/("op22_actor_events_"+tag+".probe")).resolve()
    require(path.is_relative_to(app),"evidence path escaped appdata")
    return path


def plan(dev,state,tag):
    binder,module=verified_paths(dev);xml=xml_path(dev)
    require(not module.exists(),"probe module already exists")
    require(not state.exists(),"state directory already exists; choose a fresh state directory")
    evidence=evidence_path(dev,tag)
    require(not evidence.exists(),"evidence tag already exists; choose a fresh --tag")
    old,before_xml=binder.read_bytes(),xml.read_bytes(); new,after_xml=edit(old),edit_xml(before_xml)
    fixture=Path(__file__).with_name(MODULE_NAME).read_bytes()
    token=sha((str(dev)+"|"+str(state)+"|"+tag+"|"+sha(old)).encode("utf-8"))[:24]
    fixture=replace_once(fixture,b"__OP22_TAG__",tag.encode("ascii"),"tag template")
    fixture=replace_once(fixture,b"__OP22_TOKEN__",token.encode("ascii"),"token template")
    meta={"tag":tag,"evidence_rel":evidence.relative_to(dev).as_posix(),"evidence_header":"OP22_ACTOR_EVENTS_SESSION="+token,"game_root":str(dev),"binder_rel":BINDER_REL.as_posix(),"module_rel":MODULE_REL.as_posix(),"xml_rel":XML_REL.as_posix(),"binder_before":sha(old),"binder_after":sha(new),"xml_before":sha(before_xml),"xml_after":sha(after_xml),"module_sha256":sha(fixture)}
    return binder,module,xml,old,new,before_xml,after_xml,fixture,meta


def apply(dev,state,tag):
    binder,module,xml,old,new,before_xml,after_xml,fixture,meta=plan(dev,state,tag)
    state.mkdir(parents=True,exist_ok=False)
    for name,data in [("binder.before",old),("binder.after",new),("xml.before",before_xml),("xml.after",after_xml)]:
        (state/name).write_bytes(data)
    (state/"manifest.json").write_text(json.dumps(meta,indent=2)+"\n",encoding="utf-8")
    require(sha(binder.read_bytes())==meta["binder_before"] and sha(xml.read_bytes())==meta["xml_before"] and not module.exists() and not evidence_path(dev,tag).exists(),"apply CAS conflict")
    with module.open("xb") as f:
        f.write(fixture);f.flush();os.fsync(f.fileno())
    require(sha(module.read_bytes())==meta["module_sha256"],"module hash mismatch")
    # The game must be stopped throughout application. Manifest permits restore if
    # an OS failure interrupts this multi-file operation. Do not overwrite any conflict.
    atomic_cas(xml,after_xml,meta["xml_before"])
    atomic_cas(binder,new,meta["binder_before"])
    print(json.dumps({"status":"applied",**meta},indent=2))


def restore(dev,state):
    binder,module=verified_paths(dev);xml=xml_path(dev)
    meta=json.loads((state/"manifest.json").read_text(encoding="utf-8"))
    require(Path(meta["game_root"]).resolve(strict=True)==dev,"manifest belongs to another dev root")
    require(meta["binder_rel"]==BINDER_REL.as_posix() and meta["module_rel"]==MODULE_REL.as_posix() and meta["xml_rel"]==XML_REL.as_posix(),"manifest target mismatch")
    plan=[]
    for path,prefix in [(binder,"binder"),(xml,"xml")]:
        before=(state/(prefix+".before")).read_bytes();after=(state/(prefix+".after")).read_bytes()
        require(sha(before)==meta[prefix+"_before"] and sha(after)==meta[prefix+"_after"],"backup checksum mismatch: "+prefix)
        actual=sha(path.read_bytes());require(actual in (meta[prefix+"_before"],meta[prefix+"_after"]),"restore CAS conflict: "+prefix)
        if actual==meta[prefix+"_after"]: plan.append((path,before,actual))
    module_present=module.exists()
    if module_present: require(sha(module.read_bytes())==meta["module_sha256"],"restore module CAS conflict")
    # All three targets prevalidated before any write.
    for path,before,actual in plan: atomic_cas(path,before,actual)
    if module_present:
        require(module.exists() and sha(module.read_bytes())==meta["module_sha256"],"module CAS conflict just before unlink")
        module.unlink()
    require(sha(binder.read_bytes())==meta["binder_before"] and sha(xml.read_bytes())==meta["xml_before"] and not module.exists(),"restore verification failed")
    print("restored original binder/XML bytes and removed exact temporary module; evidence retained at "+meta["evidence_rel"])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--game-root",required=True,type=Path);p.add_argument("--state-dir",required=True,type=Path);p.add_argument("--tag",help="fresh tag for dedicated evidence file, required for --plan/--apply")
    g=p.add_mutually_exclusive_group(required=True);g.add_argument("--plan",action="store_true");g.add_argument("--apply",action="store_true");g.add_argument("--restore",action="store_true")
    a=p.parse_args();dev=a.game_root.resolve(strict=True);state=a.state_dir.resolve()
    require(not state.is_relative_to(dev) and not dev.is_relative_to(state),"state dir must be separate from game root")
    if a.plan: print(json.dumps(plan(dev,state,a.tag)[-1],indent=2))
    elif a.apply: apply(dev,state,a.tag)
    else: restore(dev,state)

if __name__=="__main__": main()
