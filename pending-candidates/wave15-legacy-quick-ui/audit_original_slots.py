from pathlib import Path
import sys,zlib,hashlib,re,json,collections
R,O,D=map(Path,sys.argv[1:]);from original_archive_index import index
sha=lambda b:hashlib.sha256(b).hexdigest();effective={};archive_counts={};errors=[]
for fname in ('gamedata.db_bdata_0','gamedata.dbz_patch'):
 p=O/fname;mode,rows=index(p);count=0
 for n,rec in rows.items():
  if n.startswith('config/') and n.endswith('.ltx'):effective[n[7:]]=(p,rec);count+=1
 archive_counts[fname]={'index_mode':mode,'config_ltx':count}
print('archive indices',archive_counts,'effective',len(effective))
slot=re.compile(rb'(?mi)^\s*slot\s*=\s*([^;\r\n]+)');comparison={};orig_count=collections.Counter();dev_count=collections.Counter();quick=None
for name,(p,rec) in effective.items():
 n,m,crc,ptr=rec
 if n!=m:
  errors.append((name,'compressed'));continue
 with p.open('rb') as f:f.seek(ptr);b=f.read(m)
 assert len(b)==n and zlib.crc32(b)==crc,(name,p,rec)
 matches=[x.strip().decode('ascii') for x in slot.findall(b)]
 if name=='quick_slots/main.ltx':
  dev=(D/'gamedata/configs'/name).read_bytes();quick={'archive':p.name,'crc32':f'{crc:08x}','sha':sha(b),'dev_sha':sha(dev),'exact':b==dev}
 if not matches:continue
 orig_count.update(matches);q=D/'gamedata/configs'/name
 if not q.is_file():comparison[name]={'orig':matches,'dev':None,'archive':p.name};continue
 dm=[x.strip().decode('ascii') for x in slot.findall(q.read_bytes())];dev_count.update(dm)
 if dm!=matches:comparison[name]={'orig':matches,'dev':dm,'archive':p.name}
print(json.dumps({'archive_counts':archive_counts,'effective_ltx_count':len(effective),'compressed_skips':len(errors),'compressed_examples':errors[:10],'original_explicit_slot_values':dict(sorted(orig_count.items())),'matched_dev_explicit_slot_values':dict(sorted(dev_count.items())),'slot_value_differences_by_file':comparison,'quick_config':quick},indent=2))
