from pathlib import Path
import csv,struct,sys,collections,json,os
root=Path(sys.argv[1]).resolve();game=Path(sys.argv[2]).resolve();out=Path(__file__).resolve().parent;gd=game/'gamedata';assert gd.is_dir()
counts=collections.Counter();bytes_by=collections.Counter();versions=[];sample=collections.defaultdict(list);missing=[]
def write(name,rows,cols):
 with (out/name).open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
def chunk(p,want,n):
 size=p.stat().st_size
 with p.open('rb') as f:
  for _ in range(5000):
   if f.tell()+8>size:return None,'chunk absent'
   cid,sz=struct.unpack('<II',f.read(8))
   if sz>size-f.tell():return None,'invalid chunk size'
   if cid&0x7fffffff==want:
    if cid&0x80000000:return None,'compressed header, not parsed'
    if sz<n:return None,'short header chunk'
    return f.read(n),'chunk '+str(want)
   f.seek(sz,1)
 return None,'chunk scan cap'
def first(p,n):
 with p.open('rb') as f:b=f.read(n)
 return (b,'direct header') if len(b)==n else (None,'short header')
def check(p,fmt,wanted,ref,read,interpret):
 b,where=read
 if b is None:val='';status='not_checked';detail=where
 else:
  val=interpret(b);status='header_accepted' if val in wanted else 'header_mismatch';detail=where
 versions.append({'path':p.relative_to(game).as_posix(),'format':fmt,'header_value':val,'accepted_values':','.join(map(str,wanted)),'status':status,'evidence':detail,'ixray_loader':ref})
allowed=(8,9,10,11,13);u32=lambda b:struct.unpack('<I',b)[0];u16=lambda b:struct.unpack('<H',b)[0]
for dp,ds,fs in os.walk(gd,followlinks=False):
 for name in fs:
  p=Path(dp)/name;key=(p.suffix.lower() or '(no extension)');counts[key]+=1
  try:size=p.stat().st_size
  except OSError:continue
  bytes_by[key]+=size
  if len(sample[key])<3:sample[key].append(p.relative_to(game).as_posix())
  try:
   if name.lower()=='level.ai':
    check(p,'AI map',allowed,'xrGame/level_graph.cpp:113-125; xrEngine/xrLevel.h:77-85,376-385',first(p,4),u32)
   elif name.lower()=='level' and 'levels' in p.parts:
    check(p,'level geometry',(14,),'xrEngine/IGame_Level.cpp:211-213; xrEngine/xrLevel.h:63-67,371',chunk(p,1,2),u16)
   elif name.lower()=='level.spawn':
    check(p,'level.spawn first packet tag',(1,),'xrGame/xrServer.cpp:2445-2460; xrServerEntities/xrMessages.h:7-8',chunk(p,0,2),u16)
   elif key=='.spawn':
    check(p,'ALife spawn',allowed,'xrGame/alife_spawn_registry.cpp:163-164; xrGame/alife_spawn_registry_header.cpp:20-21',chunk(p,0,4),u32)
   elif name.lower()=='game.graph':
    check(p,'game graph',allowed,'xrGame/game_graph.cpp:7-10; xrEngine/AI/game_graph_space.h:113; game_graph_inline.h:257',first(p,1),lambda b:b[0])
   elif key=='.cform':
    check(p,'collision mesh',(4,5),'xrCore/FormatParsers/LevelCForm/CFormIO.cpp:250-280; xrEngine/xrLevel.h:55-60',first(p,4),u32)
   elif key=='.ogf':
    check(p,'OGF mesh',(4,),'Layers/xrRender/FBasicVisual.cpp:48-52; xrEngine/Fmesh.h:33,99-101',chunk(p,1,1),lambda b:b[0])
   elif key=='.dds':
    check(p,'DDS magic',(b'DDS '.hex(),),'Layers/xrRenderDX9/DDSTextureLoader9.h:60',first(p,4),lambda b:b.hex())
  except (OSError,ValueError,struct.error) as e:
   versions.append({'path':p.relative_to(game).as_posix(),'format':key,'header_value':'','accepted_values':'','status':'read_error','evidence':type(e).__name__,'ixray_loader':''})
inventory=[{'extension':k,'files':counts[k],'bytes':bytes_by[k],'examples':'; '.join(sample[k]),'version_checked':sum(Path(x['path']).suffix.lower()==k for x in versions) if k!='(no extension)' else sum(Path(x['path']).suffix=='' for x in versions)} for k in sorted(counts,key=lambda k:-counts[k])]
write('RESOURCE_INVENTORY.csv',inventory,['extension','files','bytes','examples','version_checked'])
write('RESOURCE_FORMAT_CHECK.csv',versions,['path','format','header_value','accepted_values','status','evidence','ixray_loader'])
matrix=collections.Counter((x['format'],str(x['header_value']),x['status']) for x in versions)
write('RESOURCE_FORMAT_MATRIX.csv',[{'format':k[0],'header_value':k[1],'status':k[2],'files':v} for k,v in sorted(matrix.items())],['format','header_value','status','files'])
res={'files':sum(counts.values()),'extensions':len(counts),'checked_headers':len(versions),'statuses':dict(collections.Counter(x['status'] for x in versions)),'format_matrix':[{'format':k[0],'value':k[1],'status':k[2],'files':v} for k,v in sorted(matrix.items())],'note':'Accepted header does not prove complete resource compatibility; OMF, level.geom, GCT, particle, shader, audio, XML and DLTX/config schema require further parser-specific or runtime validation. Files in packed archives and outside active gamedata not tested.'}
(out/'RESOURCE_SUMMARY.json').write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(res,ensure_ascii=False),flush=True)

