#!/usr/bin/env python3
"""Dev-only passive actor callback observer installer. Never generates game events.
No writes with --plan. --apply/--restore use a manifest, exact anchors and hash guards.
Ensure no other agent is editing this binder during apply/restore.
"""
from pathlib import Path
import argparse, hashlib, json, os, re, tempfile

MODULE_NAME = "op22_inventory_runtime_probe.script"
BINDER_REL = Path("gamedata/scripts/binders/bind_actor.script")
MODULE_REL = Path("gamedata/scripts") / MODULE_NAME
NAMES = {
    "infoportion_disable": ("set_callback", "info_disable_callback", ", self"),
    "on_object_hit": ("set_callback", "on_object_hit", ", self"),
    "on_before_actor_change_level": ("set_callback_ex", "on_before_actor_change_level", ",self"),
    "on_after_fail_actor_change_level": ("set_callback", "on_after_fail_actor_change_level", ",self"),
}
PROBE="op22_inventory_runtime_probe"


def require(condition, message):
    if not condition: raise ValueError(message)


def sha(data): return hashlib.sha256(data).hexdigest()


def replace_once(raw, old, new, label):
    require(raw.count(old)==1, "expected unique " + label)
    return raw.replace(old,new,1)


def edit(raw):
    for marker in (b"__op22_p_",b"op22_info_disable_probe.tick",b"op22_actor_events_runtime_probe",b"op22_on_object_hit_observer",PROBE.encode()):
        require(marker not in raw,"other/previous probe marker in binder: "+marker.decode())
    nl=b"\r\n" if b"\r\n" in raw else b"\n"
    suffix=b"end"+nl
    anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+suffix
    result=replace_once(raw,anchor,anchor[:-len(suffix)]+b"\t"+PROBE.encode()+b".tick(self.object)"+nl+suffix,"clean actor update end")
    destroy=b"function actor_binder:net_destroy()"+nl
    return replace_once(result,destroy,destroy+b"\t"+PROBE.encode()+b'.stop("actor_net_destroy")'+nl,"actor net_destroy")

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


def evidence_path(dev,tag):
    require(isinstance(tag,str) and re.fullmatch(r"[A-Za-z0-9_]{1,48}",tag) is not None,"unsafe --tag")
    app=(dev/"_appdata_ixray_").resolve(strict=True)
    require(app.is_dir() and app.is_relative_to(dev),"appdata path escaped DEV")
    path=(app/("op22_inventory_06_08_"+tag+".probe")).resolve()
    require(path.is_relative_to(app),"evidence path escaped appdata")
    return path


DLTX = b"![af_medusa]\r\ndefault_to_ruck = false\r\n"


def override_path(dev,tag):
    evidence_path(dev,tag)  # validate tag/path
    configs=(dev/"gamedata/configs").resolve(strict=True)
    require(configs.is_relative_to(dev),"config path escaped DEV")
    path=(configs/("mod_system_op22_runtime_inventory_"+tag+".ltx")).resolve()
    require(path.is_relative_to(configs),"DLTX path escaped configs")
    return path


def plan(dev,state,tag):
    binder,module=verified_paths(dev);output=evidence_path(dev,tag);override=override_path(dev,tag)
    require(not module.exists(),"probe module already exists")
    require(not output.exists(),"evidence tag already exists; choose fresh --tag")
    require(not override.exists(),"temporary DLTX already exists")
    require(not state.exists(),"state directory already exists; choose fresh state directory")
    before=binder.read_bytes();after=edit(before);fixture=Path(__file__).with_name(MODULE_NAME).read_bytes()
    token=sha((str(dev)+"|"+str(state)+"|"+tag+"|"+sha(before)).encode("utf-8"))[:24]
    for old,new in [(b"__OP22_TAG__",tag.encode("ascii")),(b"__OP22_TOKEN__",token.encode("ascii"))]:fixture=replace_once(fixture,old,new,"unique fixture template")
    meta={"game_root":str(dev),"binder_rel":BINDER_REL.as_posix(),"module_rel":MODULE_REL.as_posix(),"override_rel":override.relative_to(dev).as_posix(),"binder_before":sha(before),"binder_after":sha(after),"module_sha256":sha(fixture),"override_sha256":sha(DLTX),"tag":tag,"evidence_rel":output.relative_to(dev).as_posix(),"disposable_no_save":True,"explicit_spawn_disposable_medusa":True}
    return binder,module,override,before,after,fixture,meta


def apply(dev,state,tag):
    binder,module,override,before,after,fixture,meta=plan(dev,state,tag)
    state.mkdir(parents=True,exist_ok=False)
    (state/"binder.before").write_bytes(before);(state/"binder.after").write_bytes(after);(state/"manifest.json").write_text(json.dumps(meta,indent=2)+"\n",encoding="utf-8")
    require(sha(binder.read_bytes())==meta["binder_before"] and not module.exists() and not override.exists() and not evidence_path(dev,tag).exists(),"apply CAS conflict")
    for path,data,expected in [(override,DLTX,meta["override_sha256"]),(module,fixture,meta["module_sha256"])]:
        with path.open("xb") as f:f.write(data);f.flush();os.fsync(f.fileno())
        require(sha(path.read_bytes())==expected,"created file hash mismatch")
    # Manifest and backup written first; if interrupted restore from exact hashes.
    atomic_cas(binder,after,meta["binder_before"])
    print(json.dumps({"status":"applied",**meta},indent=2))


def restore(dev,state):
    binder,module=verified_paths(dev);meta=json.loads((state/"manifest.json").read_text(encoding="utf-8"));override=override_path(dev,meta["tag"])
    require(Path(meta["game_root"]).resolve(strict=True)==dev,"manifest belongs to another DEV")
    require(meta["binder_rel"]==BINDER_REL.as_posix() and meta["module_rel"]==MODULE_REL.as_posix() and meta["override_rel"]==override.relative_to(dev).as_posix(),"manifest target mismatch")
    before=(state/"binder.before").read_bytes();after=(state/"binder.after").read_bytes();require(sha(before)==meta["binder_before"] and sha(after)==meta["binder_after"],"backup checksum mismatch")
    actual=sha(binder.read_bytes());require(actual in (meta["binder_before"],meta["binder_after"]),"restore binder CAS conflict")
    present=[]
    for path,key in [(module,"module_sha256"),(override,"override_sha256")]:
        if path.exists():
            require(sha(path.read_bytes())==meta[key],"restore CAS conflict: "+path.name)
            present.append((path,meta[key]))
    # All three targets prevalidated before any write.
    if actual==meta["binder_after"]:atomic_cas(binder,before,actual)
    for path,expected in present:
        require(path.exists() and sha(path.read_bytes())==expected,"CAS conflict before unlink")
        path.unlink()
    require(sha(binder.read_bytes())==meta["binder_before"] and not module.exists() and not override.exists(),"restore verification failed")
    print("restored original binder; removed temporary module/DLTX, retained evidence "+meta["evidence_rel"])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--game-root",required=True,type=Path);p.add_argument("--state-dir",required=True,type=Path);p.add_argument("--tag");p.add_argument("--disposable-no-save",action="store_true");p.add_argument("--spawn-disposable-medusa",action="store_true")
    g=p.add_mutually_exclusive_group(required=True);g.add_argument("--plan",action="store_true");g.add_argument("--apply",action="store_true");g.add_argument("--restore",action="store_true")
    a=p.parse_args();dev=a.game_root.resolve(strict=True);state=a.state_dir.resolve()
    require(not state.is_relative_to(dev) and not dev.is_relative_to(state),"state dir must be separate from game root")
    if a.plan or a.apply: require(a.disposable_no_save and a.spawn_disposable_medusa,"explicit --disposable-no-save --spawn-disposable-medusa required")
    if a.plan: print(json.dumps(plan(dev,state,a.tag)[-1],indent=2))
    elif a.apply: apply(dev,state,a.tag)
    else: restore(dev,state)

if __name__=="__main__": main()
