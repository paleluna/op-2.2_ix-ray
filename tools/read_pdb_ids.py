#!/usr/bin/env python3
"""Read CodeView GUID/age from the current IX-Ray PE files; never execute them."""
from pathlib import Path
import argparse,struct,uuid,json
ROOT=Path(__file__).resolve().parents[1]
def inspect(p):
 b=p.read_bytes()
 if b[:2]!=b'MZ':raise ValueError("not PE")
 off=struct.unpack_from('<I',b,0x3c)[0]
 if b[off:off+4]!=b'PE\0\0':raise ValueError("not PE")
 _,count,_,_,_,opt_size,_=struct.unpack_from('<HHIIIHH',b,off+4);o=off+24;magic=struct.unpack_from('<H',b,o)[0]
 dd=o+(112 if magic==0x20b else 96 if magic==0x10b else 0)
 rva,size=struct.unpack_from('<II',b,dd+6*8);sections=[]
 for i in range(count):
  s=o+opt_size+i*40;vsz,vr,rs,ro=struct.unpack_from('<IIII',b,s+8);sections.append((vr,max(vsz,rs),ro,rs))
 def pos(addr):
  for va,vs,raw,rs in sections:
   if va<=addr<va+vs:
    q=addr-va
    if q<rs:return raw+q
  return None
 entries=[];loc=pos(rva) if rva else None
 if loc is not None:
  for i in range(size//28):
   _,_,_,_,typ,n,addr,data=struct.unpack_from('<IIHHIIII',b,loc+i*28)
   if typ==2 and b[data:data+4]==b'RSDS' and n>=24:
    guid=uuid.UUID(bytes_le=b[data+4:data+20]);age=struct.unpack_from('<I',b,data+20)[0]
    name=b[data+24:data+n].split(b'\0',1)[0].decode('utf-8','replace').replace('\\','/').rsplit('/',1)[-1]
    entries.append({'pdb_name':name,'guid':str(guid),'age':age,'symbol_server_key':guid.hex.upper()+str(age)})
 return {'module':p.name,'codeview':entries}
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--game-root',required=True,type=Path);args=a.parse_args();dev=args.game_root.resolve()
 if not dev.name.endswith('dev'):raise ValueError("dev only")
 modules=[inspect(dev/'bin_ixray'/n) for n in ('xrCore.dll','xrGame.dll','xrScripts.dll','xrEngineCore.dll','xrEngine.exe')]
 out=ROOT/'docs'/'PDB_IDENTIFIERS.json'
 out.write_text(json.dumps({'modules':modules,'requirement':'PDB GUID and age must match the CodeView record exactly; a same-named PDB or same commit alone is insufficient.'},indent=2)+'\n',encoding='utf-8')
 print(out.name);print(json.dumps(modules,indent=2))

