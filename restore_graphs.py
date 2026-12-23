from pathlib import Path
import gzip,hashlib,json,sys,os
root=Path(__file__).resolve().parent
manifest=json.loads((root/"MANIFEST.json").read_text(encoding="utf-8"))
def path(rel):
 p=(root/rel).resolve();assert p.is_relative_to(root);return p
def sha(data):return hashlib.sha256(data).hexdigest()
for e in manifest["files"]:
 dst=path(e["path"])
 if "parts" in e:
  if dst.exists():
   if sha(dst.read_bytes())==e["sha256"]:print("OK",e["path"]);continue
   raise RuntimeError("Existing file differs; not overwritten: "+str(dst))
  packed=bytearray()
  for part in e["parts"]:
   b=path(part["file"]).read_bytes()
   assert len(b)==part["size"] and sha(b)==part["sha256"],part["file"]
   packed.extend(b)
  raw=gzip.decompress(packed); assert len(raw)==e["size"] and sha(raw)==e["sha256"],e["path"]
  dst.parent.mkdir(parents=True,exist_ok=True)
  tmp=dst.with_suffix(dst.suffix+".restore.tmp"); tmp.write_bytes(raw);os.replace(tmp,dst)
 else:
  assert sha(dst.read_bytes())==e["sha256"],e["path"]
 print("OK",e["path"])
print("Restored and verified all graph files.")

