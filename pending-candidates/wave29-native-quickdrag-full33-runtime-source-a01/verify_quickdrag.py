#!/usr/bin/env python3
"""Read-only actual native quickdrag trace and raw v137 references/custody. No stage, write or game launch."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,math,os,re,struct
R=Path(__file__).resolve().parents[2];D=Path("C:/project/\u041e\u041f-2.2. dev")
WARM=D/"_appdata_ixray_wave29_quickdrag_full33_a01";COLD=D/"_appdata_ixray_wave29_quickdrag_full33_cold_a01"
SEED=D/"_appdata_ixray_wave20_globalwnd_a04/savedgames/12334.scop"
KNOWN="88b691d1b99f849283d31b03549ccd0803f154fef389a941bb109a08128081b9"
EXPECTED=["medkit","bandage","energy_drink","beer_a",None];ELIGIBLE={46344,46848,46346,46345,39195,39196,39198}
SOURCES=[{46344,46848},{46346,46345,39195},{39196},{39198}]
P0=R/"pending-candidates/wave29-p0-v5-original-ui-regression-pending/verify_p0_native_custody.py"
LZO_SHA="98d9c51e17402c8b0c04b91d0879915f92fc4f15bb6f9dade1c666f8153eec8b"
def require(ok,msg):
 if not ok: raise ValueError(msg)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):
 s=importlib.util.spec_from_file_location("p0raw",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
p0=load(P0)
LAYOUT_SOURCE=Path(__file__).with_name("SOURCE_LAYOUT_REFERENCE.json")
require(sha(LAYOUT_SOURCE)=="112343f62807109966df2cc6d92fddb2c0f3d2472eacf7e0b045ad8724edd96c","strict authored layout reference hash changed")
LAYOUTS=json.loads(LAYOUT_SOURCE.read_text(encoding="utf-8"))["variants"]
RECT=r"(-?\d+\.\d+,-?\d+\.\d+,-?\d+\.\d+,-?\d+\.\d+)"
def rtuple(s):
 r=[float(x) for x in s.split(",")];require(len(r)==4 and all(math.isfinite(x) for x in r) and r[2]>r[0] and r[3]>r[1],"nonfinite/empty actual native rect");return r
def rectsame(a,b):return len(a)==len(b)==4 and all(abs(x-y)<=.06 for x,y in zip(a,b))
def inside(p,r):return r[0]<=p[0]<=r[2] and r[1]<=p[1]<=r[3]
def actual_layout(root,bag,targets):
 matched=[name for name,z in LAYOUTS.items() if rectsame(root,z["root"]) and rectsame(bag,z["bag"]) and all(rectsame(a,b) for a,b in zip(targets,z["targets"]))]
 require(len(matched)==1,"actual native full33 layout does not match exactly one original strict XML variant")
 return matched[0]
def actual_ui_probe(txt,mode,expected=None):
 pattern=r"QUICKDRAG_ACTUAL_INVENTORY_ROOT mode="+mode+r" live_root=1 bag_geometry=1 frame=(\d+) root="+RECT+r" bag_static="+RECT
 matches=re.findall(pattern,txt);require(len(matches)==1,"missing/duplicate actual Lua inventory root/bag geometry")
 require(txt.count("QUICKDRAG_ACTUAL_FULL33_PROFILE mode="+mode+" hud=default_hud inventory=default_medium roster=18,15 map_path=op22_skin/huds/default_hud/textures/ui/ui_hud map_rect=1024.00,0.00,1373.00,241.00 frag_rect=745.00,0.00,981.00,40.00")==1,"actual native full33/profile proof missing")
 f,rs,bs=matches[0];rr,br=rtuple(rs),rtuple(bs)
 variants=[name for name,z in LAYOUTS.items()if rectsame(rr,z["root"]) and rectsame(br,z["bag_static"])]
 require(variants and (expected is None or expected in variants),"actual Lua inventory root/bag mismatches native strict original mode")
 return {"frame":int(f),"root":rr,"bag_static":br,"source_variants":variants}
def edible_client(b):
 # CPhysicItem prefix byte, CInventoryItem placement u16, float condition, draw byte,
 # four stringZ metadata, parented physics count0, CEatableItem final remaining u8.
 require(len(b)>=14,"short edible client")
 place,condition,draw=struct.unpack_from("<HfB",b,1);require(math.isfinite(condition) and draw in (0,1),"malformed edible condition/draw")
 i=8
 for _ in range(4):
  z=b.find(b"\0",i);require(z>=i,"unterminated edible metadata");i=z+1
 require(i+2==len(b) and b[i]==0,"unexpected parented edible tail")
 return {"placement":place,"condition":condition,"remaining_uses":b[i+1]}
def inspect(p,lzo,expect):
 x=p0.inspect(p,lzo,expect);p0.q.LZO=lzo;h,e,r,c=p0.q.decode(p);require(h==expect,"raw save changed")
 x["eligible"]={str(i):{"section":r[i]["section"],"raw":p0.q.m.item(r[i]),"client":edible_client(c[i])}for i in sorted(ELIGIBLE)}
 return x
def same_custody(x,y):
 require(x["owned"]==y["owned"],"actor original owned IDs changed")
 require({i:v["raw_hex"] for i,v in x["placement"].items()}=={i:v["raw_hex"] for i,v in y["placement"].items()},"physical place changed")
 for i in x["eligible"]:
  a,b=x["eligible"][i],y["eligible"][i]
  require(a["section"]==b["section"] and a["client"]["remaining_uses"]==b["client"]["remaining_uses"] and abs(a["client"]["condition"]-b["client"]["condition"])<.00001,"actual ordinary consumable changed")
  for k in ("condition","weight","radiation"):
   require(abs(a["raw"][k]-b["raw"][k])<.00001,"actual eligible CSE value changed")
  require(a["raw"]["upgrades"]==b["raw"]["upgrades"] and a["raw"]["mass_flag"]==b["raw"]["mass_flag"],"actual eligible CSE metadata changed")
def native_trace(log):
 raw=log.read_bytes();lines=raw.decode("cp1251",errors="replace").splitlines()
 require(not any("OP22_QUICKDRAG_INCONCLUSIVE" in l or "OP22_QUICKDRAG_TRANSPORT halt" in l or "QUICKDRAG RUNTIME INCONCLUSIVE" in l for l in lines),"native fixture error")
 require(sum("OP22_QUICKDRAG_TRANSPORT installed_autotest_only=1 physical_input_proof=0" in l for l in lines)==1,"driver install marker count")
 order=["AIM","PRESS","HELD_MOVE","REAL_DRAG","RELEASE","STEP_PASS"]
 events=[];trans=[];ready=[];final=[];marker_lines=[];sequence=[];layouts=[]
 for l in lines:
  if "OP22_QUICKDRAG_" not in l:continue
  q=l.split("OP22_QUICKDRAG_",1)[1].strip()
  if q=="TRANSPORT installed_autotest_only=1 physical_input_proof=0":sequence.append(("INSTALL",));marker_lines.append(q);continue
  m=re.fullmatch(r"(AIM|PRESS|HELD_MOVE|REAL_DRAG|RELEASE|STEP_PASS) step=(\d+) frame=(\d+) (.+)",q)
  if m:events.append((m.group(1),int(m.group(2)),int(m.group(3)),m.group(4)));sequence.append(("E",*events[-1][:3]));marker_lines.append(q);continue
  m=re.fullmatch(r"TRANSPORT frame=(\d+) op=(\d+) dx=(-?\d+) dy=(-?\d+) held=(\d+)",q)
  if m:trans.append(tuple(map(int,m.groups())));sequence.append(("T",trans[-1][0],trans[-1][1],trans[-1][4]));marker_lines.append(q);continue
  m=re.fullmatch(r"FULL33_LAYOUT frame=(\d+) hud=default_hud inventory=default_medium roster=18,15 root="+RECT+r" bag="+RECT+"".join(r" q"+str(i)+"="+RECT for i in range(5)),q)
  if m:
   root,bag,*targets=[rtuple(z) for z in m.groups()[1:]];variant=actual_layout(root,bag,targets);layouts.append((int(m.group(1)),root,bag,targets,variant));sequence.append(("LAYOUT",layouts[-1][0]));marker_lines.append(q);continue
  m=re.fullmatch(r"READY frame=(\d+) actor=0 native_owned=(\d+) exact_four_sections=1",q)
  if m:ready.append(tuple(map(int,m.groups())));sequence.append(("READY",ready[-1][0]));marker_lines.append(q);continue
  m=re.fullmatch(r"ASSIGN4_PASS frame=(\d+) refs=medkit,bandage,energy_drink,beer_a,empty native_custody_unchanged=1 physical_sdl=0",q)
  if m:final.append(int(m.group(1)));sequence.append(("FINAL",final[-1]));marker_lines.append(q);continue
  raise ValueError("unexpected native driver marker: "+q)
 require(len(ready)==len(layouts)==1 and ready[0][0]==layouts[0][0] and ready[0][1] in (17,18) and len(final)==1 and len(events)==24 and len(trans)==21,"incomplete/duplicate native trace")
 last=ready[0][0]-1;expected_trans=[];expected_sequence=[("INSTALL",),("LAYOUT",layouts[0][0]),("READY",ready[0][0])]
 for step in range(4):
  group=events[step*6:(step+1)*6];require([x[0] for x in group]==order and all(x[1]==step for x in group),"native step order")
  for x in group:require(x[2]>last,"native frame not strictly distinct");last=x[2]
  am,pr,mv,dr,rel,done=group
  si=re.fullmatch(r"source_id=(\d+) source=(-?\d+\.\d+),(-?\d+\.\d+) target=(-?\d+\.\d+),(-?\d+\.\d+)",am[3]);require(si and int(si.group(1)) in SOURCES[step] and all(math.isfinite(float(z)) for z in si.groups()[1:]),"wrong real source ID/coordinates")
  source,target=[float(z) for z in si.groups()[1:3]],[float(z) for z in si.groups()[3:5]];lr,lb,lt=layouts[0][1:4]
  require(inside(source,lr) and inside(source,lb) and inside(target,lr) and inside(target,lt[step]),"native coordinates not within exact live discovered root/list rects")
  require(pr[3]=="actual_hover=1" and mv[3]=="selected=1 left_held=1" and dr[3]=="source_capture=1" and rel[3]=="exact_target_backlist=1" and done[3]==f"section={EXPECTED[step]} native_ref=1 physical_custody_unchanged=1","missing native selected/capture/target/ref proof")
  current_trans=[(am[2],1,0),(pr[2],2,1),(mv[2],1,1),(dr[2],1,1),(rel[2],3,0)]
  expected_trans+=current_trans
  for ev,tr in zip(group[:5],current_trans):expected_sequence.extend([("E",*ev[:3]),("T",*tr)])
  expected_sequence.append(("E",*done[:3]))
 require(final[0]>last,"native final completion not after all steps")
 expected_trans.append((final[0],4,0));expected_sequence.extend([("FINAL",final[0]),("T",final[0],4,0)]);require(sequence==expected_sequence,"native driver/transport interleave mismatch");require([(f,o,h) for f,o,dx,dy,h in trans]==expected_trans,"native transport sequence mismatch")
 require(all((dx or dy) if o==1 else (dx==dy==0) for f,o,dx,dy,h in trans),"unexpected native edge/motion values")
 digest=hashlib.sha256(("\n".join(marker_lines)+"\n").encode("ascii")).hexdigest()
 return {"frame":final[0],"trace_sha256":digest,"marker_count":len(marker_lines),"log_prefix_sha256":hashlib.sha256(raw).hexdigest(),"expected_refs":EXPECTED,"actual_native_layout":{"root":layouts[0][1],"bag":layouts[0][2],"targets":layouts[0][3],"variant":layouts[0][4]},"save_token":f"OP22_FULL33_QUICKDRAG_SAVE_A01 {final[0]} {digest}"}
def exact_log(path,base):
 p=Path(path).resolve();require(p.parent== (base/"logs").resolve() and p.is_file() and p.name.lower().startswith("ixray-") and p.suffix.lower()==".log","foreign runtime log");return p
def official(base,log,receipt_path,receipt_sha,shot_path,shot_sha,save_name,save_sha):
 require(receipt_path and receipt_sha and shot_path and shot_sha,"exact official receipt and screenshot hashes mandatory")
 receipt=Path(receipt_path).resolve();shot=Path(shot_path).resolve()
 require(re.fullmatch("[0-9a-f]{64}",receipt_sha) and re.fullmatch("[0-9a-f]{64}",shot_sha) and receipt.is_file() and sha(receipt)==receipt_sha,"official receipt SHA mismatch")
 # Native runner's established JSON schema; independently check its log, CSV and actual save, not merely the PASS label.
 j=json.loads(receipt.read_text(encoding="utf-8-sig"));require(j.get("exit_code")==0 and j.get("natural_exit") is True and j.get("official_pass") is True and j.get("official_errors")==0 and type(j.get("official_frames")) is int and j["official_frames"]>=300 and j.get("remaining_engine_pids")==[] and j.get("script_fatal_errors")==[],"official native run did not succeed cleanly")
 lr=j.get("log",{});require(Path(lr.get("path","")).resolve()==log.resolve() and lr.get("sha256")==sha(log) and lr.get("bytes")==log.stat().st_size,"official actual log identity mismatch")
 csv=base/"logs/autotest.csv";require(csv.is_file() and csv.stat().st_size>0 and j.get("csv_sha256")==sha(csv),"official CSV missing/mismatch")
 marker=f"~ [autotest] frames={j['official_frames']} errors=0 out="
 require(any(isinstance(z,str) and z.startswith(marker) for z in j.get("official_marker_lines",[])) and "~ [autotest] RESULT: PASS" in j.get("official_marker_lines",[]),"official marker evidence missing")
 raw=log.read_bytes();require(marker.encode() in raw and b"[autotest] RESULT: PASS" in raw,"actual native log missing official markers")
 actual=base/"savedgames"/save_name
 matches=[z for z in j.get("save_files",[]) if z.get("name")==save_name]
 require(len(matches)==1 and matches[0].get("bytes")==actual.stat().st_size and matches[0].get("sha256")==save_sha==sha(actual),"official receipt actual named save mismatch")
 require(shot.parent==(base/"screenshots").resolve() and shot.is_file() and shot.suffix.lower() in (".png",".tga",".jpg",".jpeg") and shot.stat().st_size>1024 and sha(shot)==shot_sha and j.get("shot_count",0)>=1,"actual alias screenshot absent/mismatch")
 return {"receipt_sha256":receipt_sha,"native_log_sha256":sha(log),"csv_sha256":j["csv_sha256"],"official_frames":j["official_frames"],"shot_sha256":shot_sha,"shot_bytes":shot.stat().st_size,"natural_exit":True,"scope":"actual file/official receipt identity; independent visual inspection remains runner evidence"}
def main():
 p=argparse.ArgumentParser();p.add_argument("--phase",choices=("seed","driver","assigned","cold"),required=True);p.add_argument("--bin");p.add_argument("--warm-log");p.add_argument("--cold-log");p.add_argument("--assigned-sha");p.add_argument("--cold-sha");
 for m in ("warm","cold"):
  p.add_argument("--"+m+"-status");p.add_argument("--"+m+"-status-sha");p.add_argument("--"+m+"-shot");p.add_argument("--"+m+"-shot-sha")
 x=p.parse_args()
 if x.phase=="driver":
  require(x.warm_log,"warm exact live log required");t=native_trace(exact_log(x.warm_log,WARM));print(json.dumps({"status":"NATIVE_DRIVER_EXACT_TRACE_PASS_TOKEN_TEXT_ONLY","driver":t,"scope":"Runner may write exact token only after this native prefix; no runtime official completion/assignment save yet."},indent=2));return
 require(x.bin and re.fullmatch(r"bin_ixray_[A-Za-z0-9_]+",x.bin),"native exact bin required")
 lzo=D/x.bin/"lzo2.dll";require(lzo.is_file() and sha(lzo)==LZO_SHA,"foreign LZO");os.add_dll_directory(str(lzo.parent))
 seed=inspect(SEED,lzo,KNOWN);require(seed["quick"]["refs"]==[None]*5 and not seed["quick"]["chunk_present"],"seed not empty refs")
 if x.phase=="seed":print(json.dumps({"status":"PASS_GENUINE_SEED_CUSTODY_EMPTY_REFS_NO_USE","models":p0.models(),"seed":seed},indent=2));return
 require(x.assigned_sha and re.fullmatch("[0-9a-f]{64}",x.assigned_sha) and x.warm_log,"actual verified assigned SHA and exact log required")
 wlog=exact_log(x.warm_log,WARM);t=native_trace(wlog);require(sha(WARM/"savedgames/quickdrag_seed.scop")==KNOWN,"warm original input changed")
 require((WARM/"op22_quickdrag_save.expect").read_text(encoding="ascii")==t["save_token"],"actual accepted driver token mismatch")
 wprobe=(WARM/"op22_quickdrag_runtime.probe").read_text(encoding="cp1251")
 require("INCONCLUSIVE" not in wprobe and f"QUICKDRAG_NATIVE_PROOF_TOKEN_ACCEPT frame={t['frame']} sha={t['trace_sha256']}" in wprobe and "QUICKDRAG_ACTUAL_INVENTORY_CAPTURE mode=warm" in wprobe and "QUICKDRAG_NATIVE_NAMED_SAVE_REQUEST mode=warm" in wprobe and "QUICKDRAG_NATIVE_SAVE_STABLE mode=warm" in wprobe,"warm native save/visual token proof missing")
 wui=actual_ui_probe(wprobe,"warm",t["actual_native_layout"]["variant"])
 assigned=inspect(WARM/"savedgames/quickdrag_assigned.scop",lzo,x.assigned_sha);same_custody(seed,assigned);require(assigned["quick"]["chunk_present"] and assigned["quick"]["refs"]==EXPECTED,"four actual native serialized references mismatch")
 cold_token=f"OP22_FULL33_QUICKDRAG_COLD_A01 {x.assigned_sha} {assigned['bytes']}"
 wofficial=official(WARM,wlog,x.warm_status,x.warm_status_sha,x.warm_shot,x.warm_shot_sha,"quickdrag_assigned.scop",x.assigned_sha)
 result={"seed":seed,"driver":t,"assigned":assigned,"warm_official":wofficial,"warm_actual_ui":wui,"cold_token":cold_token}
 if x.phase=="assigned":print(json.dumps({"status":"PASS_ACTUAL_FOUR_ASSIGNED_NATIVE_RAW_NO_USE","result":result,"scope":"Actual official warm receipt and screenshot identity verified; independent visual inspection still required before cold staging."},indent=2));return
 require(x.cold_sha and re.fullmatch("[0-9a-f]{64}",x.cold_sha) and x.cold_log,"actual verified cold SHA/log required")
 clog=exact_log(x.cold_log,COLD);raw=clog.read_bytes();require(b"OP22_QUICKDRAG_TRANSPORT installed" not in raw and b"OP22_QUICKDRAG_ASSIGN4_PASS" not in raw and b"OP22_QUICKDRAG_INCONCLUSIVE" not in raw,"cold incorrectly ran native assignment driver")
 require((COLD/"op22_quickdrag_cold.expect").read_text(encoding="ascii")==cold_token and sha(COLD/"savedgames/quickdrag_assigned.scop")==x.assigned_sha and not (COLD/"op22_quickdrag.expect").exists(),"cold actual input/guard mismatch")
 cprobe=(COLD/"op22_quickdrag_runtime.probe").read_text(encoding="cp1251");require("INCONCLUSIVE" not in cprobe and "QUICKDRAG_ACTUAL_INVENTORY_CAPTURE mode=cold" in cprobe and "QUICKDRAG_NATIVE_NAMED_SAVE_REQUEST mode=cold" in cprobe and "QUICKDRAG_NATIVE_SAVE_STABLE mode=cold" in cprobe,"cold actual inventory and save proof missing")
 cui=actual_ui_probe(cprobe,"cold",t["actual_native_layout"]["variant"]);cold=inspect(COLD/"savedgames/quickdrag_cold_roundtrip.scop",lzo,x.cold_sha);same_custody(assigned,cold);require(cold["quick"]==assigned["quick"],"cold native references not exact preserved")
 result["cold"]=cold;result["cold_actual_ui"]=cui;result["cold_official"]=official(COLD,clog,x.cold_status,x.cold_status_sha,x.cold_shot,x.cold_shot_sha,"quickdrag_cold_roundtrip.scop",x.cold_sha);print(json.dumps({"status":"PASS_ACTUAL_NATIVE_FOUR_REFS_COLD_ROUNDTRIP_NO_USE","result":result,"scope":"Native cold load/re-save and existing physical custody; official runtime receipt and screenshot file identities checked; independent visual review required; no physical SDL or use claim."},indent=2))
if __name__=="__main__":main()
