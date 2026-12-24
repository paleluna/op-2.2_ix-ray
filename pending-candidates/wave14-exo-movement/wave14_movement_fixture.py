#!/usr/bin/env python3
"""Wave14 isolated physical Exo checkpoint and current v137 movement proof.
Prepare only clones, no game/build/launch. Root owns runtime slot. No source save mutations.
"""
from pathlib import Path
import argparse, importlib.util, json, shutil, re, math, sys, struct
ROOT=Path(__file__).resolve().parent
REPO=ROOT.parent.parent
BIN="bin_ixray_wave14"
STAGE="326945eb68b1dbe47f3ea1e0b481b283103954718cab0bf1a4f484f1032cf1d1"
VERIFIED="df7ed2107db8bfc64d6564e9e6f05bf28b99c443fa997b04df620b7599e285dd"
PATCH="wave14-frozen94-native-patch-groups-legacy-hud-condition-grid-callback"
SYSTEM="520aa45f9d1115f4077950630dc87e2d0fbb98859dfaa3a7aaaa0e2203f76ef6"
SHA="165107c923ee97aedc82ae3341b5b6c64b61a6ef1fd55fb0b79c8a11123640bb"
SIZE=2181000
SCHEMA="ed00c47735ec6d62f46c8b513766305cfd4183c0f229bab5114585c53107aab8"
USER="39f0a38038d4b142f1b2350e6c8e886e111faf958463ff61eb3f096c55a68e47"
BINDER="binders/bind_actor.script"
PHASES=["CHARGED_WALK","CHARGED_SPRINT","CHARGED_JUMP","ORDINARY_MASK_JUMP","ORDINARY_MASK_SPRINT","DEPLETED_JUMP","DEPLETED_SPRINT","DEPLETED_WALK","INVENTORY_INFO"]
BASE_OWNED={1:"device_torch",2:"device_pda",1189:"exo_military_outfit",1227:"bread",39450:"wpn_pm",39451:"medkit"}
def load(name,p):
    s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
old=load("movement13_reuse",REPO/"pending-candidates/wave13-exo-movement/exo_movement_fixture.py")
v=old.v;h=old.h;require=v.require;sha=v.sha;hf=h.hashfile
sys.path.insert(0,str(REPO/"pending-candidates/wave14-stationary-heal-checkpoint"))
import verify_wave14_gate as gate
def paths(dev,tag,phase):
    stem="exo_mv14_"+tag+("_seed" if phase=="checkpoint" else "_run")
    return {"app":h.target(dev,"_appdata_ixray_"+stem),"scripts":h.target(dev,"_op22_scripts_"+stem),"configs":h.target(dev,"_op22_configs_"+stem),"fs":h.target(dev,"fsgame_"+stem+".ltx"),"save":"op22_"+stem+"_input","tag":tag+("_seed" if phase=="checkpoint" else "_run"),"phase":phase}
def source(dev):
    p=(dev/"_appdata_ixray_exo_exop01legacy/savedgames/op22_exo_exop01.scop").resolve(strict=True)
    require(p.is_relative_to(dev) and p.stat().st_size==SIZE and hf(p)==SHA,"not exact immutable report84 physical IX save")
    return p
def proof(p,lzo,version,expected,consumed=None):
    hs,env,rows=v.records(REPO,p,lzo,version);require(hs==expected,"input/save SHA changed")
    a=rows[0];require(a["section"]=="actor" and a["parent"]==65535,"not original actor")
    health=v.base_visual(a["state"]).take("BBBf")[-1];upd=struct.unpack_from("<f",a["update"],2)[0];require(math.isfinite(health) and abs(upd-health)<1e-5,"invalid raw actor health STATE/UPDATE")
    owned={id:x["section"] for id,x in rows.items() if x["parent"]==0}
    expected_owned=dict(BASE_OWNED)
    if consumed:
        expected_owned.pop(39451);require(39451 not in rows,"original medkit remains in actual canonical registry")
    require(owned==expected_owned,"actual original test actor inventory changed unexpectedly")
    d=v.item(rows[1189]);require(d["section"]=="exo_military_outfit" and d["mass_flag"]==1 and abs(d["weight"]-18)<2e-6 and d["battery_section"]=="akkumulytor" and d["q8"]==204 and abs(d["condition"]-1)<.005,"physical charged Exo raw state differs")
    if version==136:require(hs==SHA and abs(health-.058154825)<1e-6,"source original health differs")
    else:require(d["radiation"]==0 and health>=.27 and health<=1.0,"native current v137 checkpoint unsafe or invalid")
    return {"sha":hs,"env":env,"actor_health":health,"actor_update_health":upd,"owned":{str(k):x for k,x in owned.items()},"exo":d,"medkit_absent":39451 not in owned}
def build(dev):
    expected={"stage_sha":STAGE,"verified_sha":VERIFIED,"patch":PATCH}
    result,_=gate.verify_native(dev,REPO/"docs/WAVE14_BUILD_STAGE.json",BIN,expected=expected)
    pair=json.loads((REPO/"docs/WAVE14_GAMEDATA_PAIRED_DEPLOYMENT.json").read_text(encoding="utf-8-sig"))
    require(pair["stage"]==BIN and pair["final_system_sha256"]==SYSTEM and hf(dev/"gamedata/configs/system.ltx")==SYSTEM,"exact paired OP native condition/psy config not live")
    require(hf(dev/"gamedata/scripts/m_netpk.script")==SCHEMA and "5e774e941ab49687635189aa1c530ee571e90bf5d0e410c70cb8929d03590c25"==result["files"]["xrGame.dll"],"wrong actual Wave14 game/schema")
    return result
def payload(dev,x,dll):
    src=(dev/"gamedata/scripts").resolve(strict=True);cfg=(dev/"gamedata/configs").resolve(strict=True)
    require(src.is_relative_to(dev) and cfg.is_relative_to(dev),"DEV scope")
    module="op22_exo_movement_checkpoint.script" if x["phase"]=="checkpoint" else "op22_exo_movement_probe.script"
    require(not (src/module).exists(),"fixture contaminated live scripts")
    binder=old.edit_binder((src/BINDER).read_bytes())
    if x["phase"]=="checkpoint":
        require(binder.count(b"op22_exo_movement_probe.tick(self.object)")==1,"exact hook")
        binder=binder.replace(b"op22_exo_movement_probe.tick(self.object)",b"op22_exo_movement_checkpoint.tick(self.object)")
    script=(ROOT/module).read_bytes()
    for key,val in {"TAG":x["tag"],"APP":x["app"].name,"SCRIPTS":x["scripts"].name,"CONFIG":x["configs"].name}.items():
        t=("@@"+key+"@@").encode("ascii");require(script.count(t)==1,"probe token count");script=script.replace(t,val.encode("ascii"),1)
    require(b"@@" not in script,"unresolved tokens")
    schema=(src/"m_netpk.script").read_bytes();require(sha(schema)==SCHEMA,"v137 live schema mismatch")
    files={module:script,BINDER:binder}
    for b in [schema,*files.values()]:h.compile_only(b,dll)
    fs=h.cfg_bytes((dev/"fsgame.ltx").read_bytes(),x["app"].name,x["scripts"].name);out=[];n=0
    for ln in fs.splitlines(True):
        if ln.startswith(b"$game_config$"):
            require(ln.count(b"$game_data$")==1 and ln.count(b"configs\\")==1,"config alias mismatch")
            ln=ln.replace(b"$game_data$",b"$fs_root$").replace(b"configs\\",x["configs"].name.encode()+b"\\");n+=1
        out.append(ln)
    require(n==1,"config alias count");fs=b"".join(out)
    params=(cfg/"op22_params.ltx").read_bytes();rx=rb"(?m)^([ \t]*pause_on_load[ \t]*=[ \t]*)on([ \t]*\r?$)"
    require(len(re.findall(rx,params))==1,"exact original live pause setting")
    changed=re.sub(rx,rb"\g<1>off\g<2>",params,count=1)
    require(hf(cfg/"system.ltx")==SYSTEM,"system exact paired config")
    return src,cfg,files,fs,params,changed
def runner(dev,x,m,run_tag):
    rr=REPO/".local/reports/runtime"/(run_tag+".json");lg=rr.with_suffix(".log");r=json.loads(rr.read_text(encoding="utf-8-sig"))
    require(r["test"]==run_tag and r["bin"]==BIN and r["engine_sha256"].lower()==m["build"]["files"]["xrEngine.exe"] and r["exit_code"]==0 and r["log_present"] and r["log_sha256"].lower()==hf(lg) and not r["fatal_fields"] and not r["class_registration"] and not r["callbacks"] and r["dltx_errors"]==0 and x["fs"].name in r["command"] and x["save"]+"/single/alife/load" in r["command"],"actual exact runner/close mismatch")
    text=lg.read_text(encoding="cp1251",errors="replace");require("* Creating new game" not in text and "* Game "+x["save"]+" is successfully loaded" in text,"not actual named exact save load")
    for pat in [r"^FATAL ERROR\s*$",r"\[LUA\] Error:",r"!!!DLTX ERROR",r"Cannot register class",r"OP22 missing callback:"]:require(not re.search(pat,text,re.M),"actual engine error: "+pat)
    return {"report_sha":hf(rr),"log_sha":hf(lg),"condition_spawn":gate.native_condition_log(lg.read_bytes())},text
def manifest(dev,x,bld):
    m=json.loads((x["app"]/"movement_manifest.json").read_text("ascii"))
    require(m["tag"]==x["tag"] and m["phase"]==x["phase"] and m["save_name"]==x["save"] and m["build"]==bld,"exact alias/build manifest differs")
    require(hf(x["fs"])==m["fsgame_sha"] and h.tree_hash(x["scripts"])==m["clone_scripts_sha"] and h.tree_hash(x["configs"])==m["clone_config_sha"],"cloned manifest changed")
    require(h.tree_hash(dev/"gamedata/scripts")==m["live_scripts_sha"] and h.tree_hash(dev/"gamedata/configs")==m["live_configs_sha"],"live tree changed during isolated fixture")
    require(hf(x["app"]/"savedgames"/(x["save"]+".scop"))==m["source_sha"],"sealed input copy changed")
    require(hf(dev/"gamedata/configs/system.ltx")==hf(x["configs"]/"system.ltx")==SYSTEM,"paired exact config not retained")
    for f,d in m["files"].items():require(hf(x["scripts"]/f)==d,"fixture payload changed")
    return m
def sealed(dev,tag,bld):
    x=paths(dev,tag,"checkpoint");m=manifest(dev,x,bld)
    p=x["app"]/"movement_checkpoint_seal.json";q=json.loads(p.read_text("ascii"))
    require(q["status"]=="ACTUAL_HEALTHY_CHARGED_CANONICAL_V137_CHECKPOINT_PASS" and q["source_sha"]==SHA and q["manifest_sha"]==hf(x["app"]/"movement_manifest.json"),"invalid exact checkpoint seal")
    f=(dev/q["output_relative"]).resolve(strict=True);require(f.parent==(x["app"]/"savedgames").resolve(strict=True) and f.name!=x["save"]+".scop" and hf(f)==q["output_sha"],"actual checkpoint changed")
    pr=proof(f,dev/BIN/"lzo2.dll",137,q["output_sha"],q["medkit_consumed"]);require(pr==q["raw_output"],"checkpoint raw state differs");return f,q
def checkpoint_markers(lines):
    s="\n".join(lines)
    require(not any(l.startswith("CHECKPOINT_FIXTURE_ERROR") for l in lines),"fixture error")
    terminals=[l for l in lines if l.startswith("CHECKPOINT_DONE ")];require(len(terminals)==1 and terminals[0].startswith("CHECKPOINT_DONE PASS ") and "quicksave_dispatches=1" in terminals[0],"actual checkpoint partial or no native terminal")
    ip=[l for l in lines if l.startswith("CHECKPOINT_INPUT_PASS ")];require(len(ip)==1 and "exo=1189 equipped=true raw_q8=204 mass=18 medkit=39451 original_unique=true" in ip[0],"actual charge/equipped input proof absent")
    qs=re.findall(r"^CHECKPOINT_QUICKSAVE_REQUEST health=([\d.]+) power=([\d.]+) satiety=([\d.]+) equipped_exo=1189 raw_q8=204 medkit_consumed=(true|false) epoch=(\d+) frame=(\d+)$",s,re.M);require(len(qs)==1,"actual sole F5 request missing")
    hp,power,sat=map(float,qs[0][:3]);consumed=qs[0][3]=="true";epoch=int(qs[0][4]);require(hp>=.27 and power>.3 and sat>.34,"unsafe actual checkpoint")
    meds=re.findall(r"^CHECKPOINT_MEDKIT_REAL_PASS id=39451 absent_server=true absent_inventory=true health_before=([\d.]+) health_after=([\d.]+) delta=([\d.]+)$",s,re.M)
    if consumed:
        require(len(meds)==1 and "medkit_dispatches=1" in terminals[0] and sum(l.startswith("CHECKPOINT_NATIVE_INPUT action=kUSE_MEDKIT ") for l in lines)==1,"actual one medkit consumption missing")
        a,b,d=map(float,meds[0]);require(b>=.27 and d>=.2 and abs(b-a-d)<3e-6,"actual original healing not proven")
    else:require(not meds and "CHECKPOINT_MEDKIT_PRESERVED naturally_safe_hp=true" in lines and "medkit_dispatches=0" in terminals[0],"unexpected medkit action")
    f5=[i for i,l in enumerate(lines) if l=="CHECKPOINT_NATIVE_INPUT action=kQUICK_SAVE dik=62 press_ok=true release_ok=true"];require(len(f5)==1,"exact native F5 missing")
    ii=lines.index(ip[0]); qi=next(i for i,l in enumerate(lines) if l.startswith("CHECKPOINT_QUICKSAVE_REQUEST "));ti=lines.index(terminals[0]);require(ii<f5[0]<qi<ti,"native checkpoint marker order differs")
    if consumed:
        mi=[i for i,l in enumerate(lines) if l=="CHECKPOINT_NATIVE_INPUT action=kUSE_MEDKIT dik=47 press_ok=true release_ok=true"];ei=next(i for i,l in enumerate(lines) if l.startswith("CHECKPOINT_MEDKIT_REAL_PASS "));require(len(mi)==1 and ii<mi[0]<ei<f5[0],"actual native medkit action/effect order differs")
    else:require(not any(l.startswith("CHECKPOINT_NATIVE_INPUT action=kUSE_MEDKIT ") for l in lines),"unexpected medkit action")
    require("external_native_save_verification_required=true" in terminals[0] and "no_story_writes=true" in terminals[0] and "no_actor_setters=true" in terminals[0],"checkpoint scope limit absent")
    return {"terminal":terminals[0],"consumed":consumed,"epoch":epoch,"hp":hp,"power":power,"sat":sat}

def seal_checkpoint(dev,tag,bld,run_tag):
    h.no_engine();x=paths(dev,tag,"checkpoint");m=manifest(dev,x,bld);require(hf(source(dev))==m["source_sha"]==SHA,"original physical source changed")
    p=x["app"]/("op22_exo_move_"+x["tag"]+".probe");lines=p.read_text("ascii").splitlines();s="\n".join(lines)
    checked=checkpoint_markers(lines);hp=checked["hp"];epoch=checked["epoch"];consumed=checked["consumed"]
    rr,text=runner(dev,x,m,run_tag);found=[]
    for n,rel in re.findall(r"^\* Game (.+?\.scop) is successfully saved to file '([^\r\n]+)'\s*$",text,re.M):
        q=(dev/Path(rel)).resolve(strict=True);require(q.parent==(x["app"]/"savedgames").resolve(strict=True) and q.name==n and q.name!=x["save"]+".scop" and q.stat().st_mtime>=epoch-2,"actual native save path/time mismatch");found.append(q)
    require(len(set(found))==1,"actual output checkpoint missing/ambiguous");f=found[0];require(set(q.resolve() for q in (x["app"]/"savedgames").glob("*.scop"))=={f,(x["app"]/"savedgames"/(x["save"]+".scop")).resolve()},"unexpected native saves")
    oh=hf(f);raw=proof(f,dev/BIN/"lzo2.dll",137,oh,consumed);require(abs(raw["actor_health"]-hp)<.03,"saved raw actor condition differs")
    z={"status":"ACTUAL_HEALTHY_CHARGED_CANONICAL_V137_CHECKPOINT_PASS","source_sha":SHA,"output_sha":oh,"output_relative":f.relative_to(dev).as_posix(),"output_bytes":f.stat().st_size,"medkit_consumed":consumed,"raw_output":raw,"manifest_sha":hf(x["app"]/"movement_manifest.json"),"probe_sha":hf(p),"runner":rr,"terminal":checked["terminal"]}
    h.put_new(x["app"]/"movement_checkpoint_seal.json",json.dumps(z,indent=2).encode("ascii"));print(json.dumps(z,indent=2))
def prepare(dev,tag,phase,bld,plan=False):
    x=paths(dev,tag,phase);require(not any(x[k].exists() for k in ("app","scripts","configs","fs")),"fresh aliases only")
    p=source(dev);expected=SHA;version=136;consumed=False
    if phase=="movement":
        p,z=sealed(dev,tag,bld);expected=z["output_sha"];version=137;consumed=z["medkit_consumed"]
    pr=proof(p,dev/BIN/"lzo2.dll",version,expected,consumed)
    src,cfg,files,fs,params,changed=payload(dev,x,dev/BIN/"lua51.dll")
    template=source(dev).parent.parent;require(hf(template/"user.ltx")==USER,"exact proven report84 native profile changed")
    m={"tag":x["tag"],"phase":phase,"save_name":x["save"],"source_sha":expected,"source_path":str(p),"input_proof":pr,"files":{k:sha(b) for k,b in files.items()},"fsgame_sha":sha(fs),"pause_live_sha":sha(params),"pause_isolated_sha":sha(changed),"build":bld,"system_sha":SYSTEM,"schema_sha":SCHEMA,"profile_sha":USER}
    if plan:
        if phase=="checkpoint":
            other=paths(dev,tag,"movement");require(not any(other[k].exists() for k in ("app","scripts","configs","fs")),"future movement alias must be fresh")
            _,_,mf,mfs,_,_=payload(dev,other,dev/BIN/"lua51.dll")
            m["movement_future_syntax_only"]={"payloads":{k:sha(b) for k,b in mf.items()},"fsgame_sha":sha(mfs),"scope":"current v137 checkpoint proof pending; no alias created"}
        print(json.dumps(m,indent=2));return
    h.no_engine();h.require_plain_tree(src);h.require_plain_tree(cfg);m["live_scripts_sha"]=h.tree_hash(src);m["live_configs_sha"]=h.tree_hash(cfg)
    shutil.copytree(src,x["scripts"]);shutil.copytree(cfg,x["configs"])
    for f,b in files.items():
        q=(x["scripts"]/f).resolve();require(q.is_relative_to(x["scripts"]),"payload path escape");q.write_bytes(b);require(q.read_bytes()==b,"payload write mismatch")
    (x["configs"]/"op22_params.ltx").write_bytes(changed)
    require(h.tree_hash(x["scripts"],tuple(files))==h.tree_hash(src,tuple(files)) and h.tree_hash(x["configs"],("op22_params.ltx",))==h.tree_hash(cfg,("op22_params.ltx",)),"unrelated clone bytes changed")
    m["clone_scripts_sha"]=h.tree_hash(x["scripts"]);m["clone_config_sha"]=h.tree_hash(x["configs"])
    app=x["app"];app.mkdir();[(app/k).mkdir() for k in ("savedgames","logs","screenshots","settings")]
    for name in ("user.ltx","ixr_options.ixr","ixr_options.ltx"):
        q=template/name
        if q.is_file():shutil.copy2(q,app/name)
    for q in (template/"settings").glob("*.ltx"):shutil.copy2(q,app/"settings"/q.name)
    shutil.copy2(p,app/"savedgames"/(x["save"]+".scop"));require(hf(app/"savedgames"/(x["save"]+".scop"))==hf(p)==expected,"sealed input copy changed")
    h.put_new(x["fs"],fs);require(h.tree_hash(src)==m["live_scripts_sha"] and h.tree_hash(cfg)==m["live_configs_sha"],"live tree changed independently")
    h.put_new(app/"movement_manifest.json",json.dumps(m,indent=2).encode("ascii"));print(json.dumps(m,indent=2))
def check_charged_jump(line):
    z=dict(re.findall(r"([a-zA-Z_0-9]+)=([^\s]+)",line));n=lambda k:float(z[k])
    require(int(z["pulses"])==1 and z["real_jump"]=="true" and z["real_jump_cost_match"]=="true" and abs(n("jump_matched_delta")-n("expected_jump_cost"))<=.000000202 and .00044<n("expected_jump_cost")<.00046 and abs(n("delta")-n("expected_jump_cost"))<=.000000202 and abs(n("charge_before")-n("charge_after")-n("delta"))<=.000000202 and n("charge_before")>.5 and n("charge_after")>.5 and 0<=n("distance")<=1.7 and z["section"]=="akkumulytor" and int(z["mask_set_count"])==int(z["mask_restore_count"])==0,"actual single charged native jump/cost proof differs")
def check_movement(dev,tag,bld,run_tag):
    h.no_engine();x=paths(dev,tag,"movement");m=manifest(dev,x,bld);p,seal=sealed(dev,tag,bld);require(hf(p)==m["source_sha"],"actual canonical live input differs")
    f=x["app"]/("op22_exo_move_"+x["tag"]+".probe");lines=f.read_text("ascii").splitlines()
    ts=[l for l in lines if l.startswith("MOVEMENT_TEST_DONE ")];require(len(ts)==1 and not any(l.startswith("MOVEMENT_FIXTURE_ERROR") for l in lines),"actual terminal incomplete/error")
    ip=[l for l in lines if l.startswith("MOVEMENT_INPUT_PASS ")];require(len(ip)<=1,"duplicate actual input proof")
    results={};details={}
    for phase in PHASES:
        found=[l for l in lines if l.startswith(phase+"_PASS ") or l.startswith(phase+"_INCONCLUSIVE ")];require(len(found)<=1,"duplicate movement result "+phase)
        status=("PASS" if found[0].startswith(phase+"_PASS ") else "INCONCLUSIVE") if found else "NOT_RUN";results[phase]=status;details[phase]=found[0] if found else None
        require(f"{phase}={status}" in ts[0],"terminal status differs")
        if status=="PASS":
            require(len(ip)==1,"false pass without real charged input")
            if phase!="CHARGED_JUMP":old.check_actual_pass(phase,found[0])
            else:check_charged_jump(found[0])
    actual_order=["INVENTORY_INFO"]+[p for p in PHASES if p!="INVENTORY_INFO"];last=-1;missing=False
    for phase in actual_order:
        detail=details[phase]
        if detail is None:missing=True;continue
        idx=lines.index(detail);require(not missing and idx>last,"actual movement phase order differs");last=idx
    allpass=all(x=="PASS" for x in results.values());require(ts[0].startswith("MOVEMENT_TEST_DONE "+("PASS" if allpass else "PARTIAL")+" "),"false terminal pass")
    require("ACTOR_CANT_MOVE_NATIVE_GATE_INDEPENDENT_NOT_PROVED" in ts[0] and "source_save_read_only=true" in ts[0],"scope limit missing")
    if any(results[p]=="PASS" for p in ("DEPLETED_JUMP","DEPLETED_SPRINT","DEPLETED_WALK")):require(sum(l.startswith("DEPLETED_FIXTURE_SETUP ") and "native_state_update_q8=0 installed_section_retained=true public_update_charge_only=true no_story_writes=true" in l for l in lines)==1,"depleted fixture setup not documented")
    if results["INVENTORY_INFO"]=="PASS":require(sum(l.startswith("NATIVE_INVENTORY_INFO_SET ") and "root_rect=0,0,1024,768 selected_id_export_unavailable=true" in l for l in lines)==1,"natural original legacy inventory info not observed")
    rr,_=runner(dev,x,m,run_tag);o={"status":"ACTUAL_SCOPED_NATIVE_MOVEMENT_PASS" if allpass else "ACTUAL_NATIVE_MOVEMENT_PARTIAL","results":results,"details":details,"terminal":ts[0],"actual_probe_sha":hf(f),"current_v137_seed_sha":seal["output_sha"],"actual_runner":rr,"scope":"Read-only current v137 physical checkpoint; ordinary native input. Inventory modal does not prove direct native CanMove gate. Fixture-only masks and depletion, no story/health writes. No exact frame-count/sprint attribution."}
    h.put_new(x["app"]/"movement_evidence.json",json.dumps(o,indent=2).encode("ascii"));print(json.dumps(o,indent=2))
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--game-root",type=Path,required=True);p.add_argument("--tag",required=True);p.add_argument("--phase",choices=["checkpoint","movement"],default="checkpoint");p.add_argument("--run-tag")
    g=p.add_mutually_exclusive_group(required=True);g.add_argument("--plan",action="store_true");g.add_argument("--prepare",action="store_true");g.add_argument("--seal",action="store_true");g.add_argument("--check",action="store_true");a=p.parse_args()
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(" dev") and re.fullmatch(r"[a-z0-9]{1,10}",a.tag),"DEV and safe tag")
    require(a.run_tag is None or re.fullmatch(r"[a-zA-Z0-9_-]{1,60}",a.run_tag),"safe exact runner tag")
    bld=build(dev)
    if a.seal:require(a.phase=="checkpoint" and a.run_tag,"seal needs checkpoint runner tag");seal_checkpoint(dev,a.tag,bld,a.run_tag);return
    if a.check:require(a.phase=="movement" and a.run_tag,"check needs movement runner tag");check_movement(dev,a.tag,bld,a.run_tag);return
    prepare(dev,a.tag,a.phase,bld,a.plan)
if __name__=="__main__":main()

