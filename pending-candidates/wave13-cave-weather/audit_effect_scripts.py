from pathlib import Path
import sys,zlib,hashlib,difflib,re,json
repo,orig,dev=map(Path,sys.argv[1:]);sys.path.insert(0,str(repo/'.local/agent-staging/detail-resource'));from archive_index_probe import index
kind,records=index(orig/'gamedata.db_bdata_0');sha=lambda x:hashlib.sha256(x).hexdigest();files={'scripts/amk/amk_mod.script':['blowout_hours','check_spawn','blowout_pp'],'scripts/horrortime.script':['start_HT_timer','run_HT','run_state_HT'],'scripts/inventory.script':['CInventory:on_item_to_belt','CInventory:on_belt'],'scripts/xr_effects.script':['start_small_reject','start_full_reject']};out={}
for rel,fns in files.items():
 n,m,crc,ptr=records[rel];assert n==m
 with (orig/'gamedata.db_bdata_0').open('rb') as f:f.seek(ptr);b=f.read(m)
 assert len(b)==n and zlib.crc32(b)==crc
 d=(dev/'gamedata'/rel).read_bytes();x=b.decode('cp1251').splitlines();y=d.decode('cp1251',errors='replace').splitlines()
 print('\nFILE',rel)
 for a in difflib.unified_diff(x,y,lineterm='',n=1): print(a.encode('ascii','backslashreplace').decode('ascii'))
 for name in fns:
  def fn(s):
   p=[i for i,l in enumerate(s)if re.match(r'^function\s+'+re.escape(name)+r'\s*\(',l,re.I)];
   if len(p)!=1:return None
   i=p[0];j=next((k for k in range(i+1,len(s)) if s[k]=='end'),None);return '\n'.join(s[i:j+1]) if j else None
  v,w=fn(x),fn(y);out[rel+'/'+name]={'found':v is not None and w is not None,'exact_normalized':v is not None and v==w}
print(json.dumps(out,indent=2))
