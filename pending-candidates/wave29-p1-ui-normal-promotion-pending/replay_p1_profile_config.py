#!/usr/bin/env python3
"""Replay qualified P1 addition and gate delta on exact NEW isolated config clone only, never shared gamedata."""
import argparse,pathlib,json,hashlib,re,runpy,os,tempfile
R=pathlib.Path(__file__).resolve().parents[2]
O=pathlib.Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def tree(root):
 d={f.relative_to(root).as_posix():sha(f.read_bytes()) for f in root.rglob("*") if f.is_file()}
 return len(d),sha(json.dumps(dict(sorted(d.items())),ensure_ascii=False,separators=(",",":")).encode("utf-8"))
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument("--game-root",required=True,type=pathlib.Path)
 g=a.add_mutually_exclusive_group(required=True);g.add_argument("--verify",action="store_true");g.add_argument("--apply-to-new-clone",action="store_true")
 args=a.parse_args();dev=args.game_root.resolve(strict=True)
 assert dev.name.casefold().endswith(" dev") and (dev/"gamedata").is_dir()
 plan=json.loads((O/"WAVE29_P1_NORMAL_CANDIDATE_PLAN.sealed.json").read_text("utf-8"));c=plan["config"]
 src=(dev/c["source"]).resolve(strict=True);assert src.parent==dev and tree(src)==(c["source_count"],c["canonical_before"])
 patch=(R/plan["gamedata"]["canonical_patch_path"]).read_bytes();assert sha(patch)==plan["gamedata"]["patch_sha256"]
 manifest=(R/plan["gamedata"]["canonical_manifest_path"]).read_bytes();assert sha(manifest)==plan["gamedata"]["canonical_manifest_sha256"];m=json.loads(manifest)
 parsed=re.sub(rb"(?m)^--- /dev/null\r?\n\+\+\+ b/([^\r\n]+)\r?\n",lambda x:b"--- a/"+x[1]+b"\n+++ b/"+x[1]+b"\n",patch)
 sections={x.splitlines()[0].decode():re.split(rb"(?m)^diff --git ",x,1)[0] for x in re.split(rb"(?m)^--- a/",parsed)[1:]}
 delta=runpy.run_path(str(R/"tools/verify_native_patch_chain.py"))["apply_delta"]
 records=[]
 for rec in m["files"]:
  prefix="gamedata/configs/";f=rec["file"];assert f.startswith(prefix);rp=pathlib.Path(f[len(prefix):]);assert not rp.is_absolute() and ".." not in rp.parts
  target=(src/rp);assert target.resolve().is_relative_to(src)
  if rec["before_sha256"] is None:assert not target.exists();old=None
  else:old=target.read_bytes();assert sha(old)==rec["before_sha256"]
  new=delta(old or b"",sections[f]);assert sha(new)==rec["after_sha256"] and len(new)==rec["bytes"]
  records.append((rp,old,new))
 assert len(records)==2 and sum(old is None for _,old,_ in records)==1
 if args.apply_to_new_clone:
  dst=(dev/plan["aliases"]["config"]).resolve(strict=True);assert dst.parent==dev and dst!=src and dst.name.startswith("_op22_wave29_p1_ui_normal_configs_")
  assert tree(dst)==(c["source_count"],c["canonical_before"])
  written=[]
  try:
   for rp,old,new in records:
    f=dst/rp;assert f.resolve().is_relative_to(dst) and not f.is_symlink();f.parent.mkdir(parents=True,exist_ok=True)
    if old is None:
     with f.open("xb") as out:out.write(new)
    else:
     assert f.read_bytes()==old
     with tempfile.NamedTemporaryFile(dir=f.parent,delete=False) as out:out.write(new);tmp=pathlib.Path(out.name)
     os.replace(tmp,f)
    written.append((f,old,new));assert f.read_bytes()==new
   assert tree(dst)==(c["target_count"],c["canonical_after"])
  except BaseException:
   for f,old,new in reversed(written):
    if f.read_bytes()!=new:continue
    if old is None:f.unlink()
    else:f.write_bytes(old)
   raise
 print(json.dumps({"status":"exact isolated replay verified","files":len(records),"applied":args.apply_to_new_clone,"target_tree_sha256":c["canonical_after"]},indent=2))
if __name__=="__main__":main()
