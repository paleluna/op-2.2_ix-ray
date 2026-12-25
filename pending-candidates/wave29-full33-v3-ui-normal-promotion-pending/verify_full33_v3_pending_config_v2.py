#!/usr/bin/env python3
"""Read-only Full33 pending promotion exact replay; never stages/registers/applies anything."""
import argparse,pathlib,json,hashlib,runpy,re
R=pathlib.Path(__file__).resolve().parents[2]
O=pathlib.Path(__file__).resolve().parent
sha=lambda x:hashlib.sha256(x).hexdigest()
def tree(root):
 return {p.relative_to(root).as_posix():sha(p.read_bytes()) for p in root.rglob("*") if p.is_file()}
def canon(d):return sha(json.dumps(dict(sorted(d.items())),ensure_ascii=False,separators=(",",":")).encode())
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--game-root",required=True,type=pathlib.Path);a=p.parse_args();d=a.game_root.resolve(strict=True);assert d.name.casefold().endswith(" dev") and (d/"gamedata").is_dir()
 m=json.loads((O/"manifest.v2.pending.json").read_text());assert m["status"].startswith("HOLD_");c=m["config"];g=m["gamedata"];source=(d/c["source"]).resolve(strict=True);assert source.parent==d
 original=tree(source);assert (len(original),canon(original))==(c["source_count"],c["canonical_before"])
 payload=(R/g["pending_manifest_path"]).read_bytes();assert sha(payload)==g["pending_manifest_sha256"];records=json.loads(payload)["files"]
 patch=(R/g["pending_patch_path"]).read_bytes();assert sha(patch)==g["patch_sha256"]
 parsed=re.sub(rb"(?m)^--- /dev/null\r?\n\+\+\+ b/([^\r\n]+)\r?\n",lambda x:b"--- a/"+x[1]+b"\n+++ b/"+x[1]+b"\n",patch)
 sections={x.splitlines()[0].decode():re.split(rb"(?m)^diff --git ",x,maxsplit=1)[0] for x in re.split(rb"(?m)^--- a/",parsed)[1:]}
 delta=runpy.run_path(str(R/"tools/verify_native_patch_chain.py"))["apply_delta"];target=dict(original);adds=0
 for rec in records:
  prefix="gamedata/configs/";f=rec["file"];assert f.startswith(prefix);rel=f[len(prefix):];rp=pathlib.Path(rel);assert not rp.is_absolute() and ".." not in rp.parts;actual=(source/rp).resolve();assert actual.is_relative_to(source)
  if rec["before_sha256"] is None:assert rel not in original and not actual.exists();old=b"";adds+=1
  else:old=actual.read_bytes();assert sha(old)==rec["before_sha256"]
  new=delta(old,sections[f]);assert new==(R/rec["payload"]).read_bytes() and sha(new)==rec["after_sha256"] and len(new)==rec["bytes"];target[rel]=sha(new)
 assert len(records)==len(sections)==357 and adds==356 and (len(target),canon(target))==(c["target_count"],c["canonical_after"])
 assert tree(source)==original
 print(json.dumps({"status":"HOLD read-only exact replay verified, no writes","files":len(records),"new":adds,"target_count":len(target),"target_sha256":canon(target)},indent=2))
if __name__=="__main__":main()
