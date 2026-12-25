from pathlib import Path
import hashlib,json,re,xml.etree.ElementTree as ET,ctypes,os,sys,subprocess
R=Path('C:/git/op-2.2_ix-ray');D=next(x for x in Path('C:/project').iterdir() if x.is_dir() and x.name.endswith('. dev'))
P=R/'pending-candidates/wave29-p0-v5-original-ui-regression-pending'; OUT=R/'pending-candidates/wave29-full33-v3-f3317-source-only'
H=lambda b:hashlib.sha256(b).hexdigest()
F=lambda p:H(p.read_bytes())
def require(x,msg): 
 if not x: raise RuntimeError(msg)
def read_json(p,h):
 require(F(p)==h,'foreign manifest '+str(p));return json.loads(p.read_bytes())
def canonical(t):return H(json.dumps(dict(sorted(t.items())),ensure_ascii=False,separators=(',',':')).encode('utf-8'))
def tree(d):return {p.relative_to(d).as_posix():F(p) for p in d.rglob('*') if p.is_file()}
V5=read_json(P/'manifest.sealed.json','7ea08a6509d36f80641fcb57390932bde60fd0530a9ec8899c6c98e30fd41a48')
FM=read_json(R/'pending-candidates/wave29-original-ui-full33-bridge-source-v2/manifest.sealed.json','b90fc1fceea388446f5d4babfffd3d06b457fe0013aeb727c18ad5e3ad91411d')
V3=read_json(R/'pending-candidates/wave29-full33-original-weapon-layer-order-v3-source/manifest.sealed.json','411fd0817ff8331f38805e40a73789464ca7b218b472af79917a7dd8e84c10c6')
P1=read_json(R/'pending-candidates/wave29-original-ui-p1-combined/manifest.sealed.json',FM['base_P1_combined']['sha256'])
M=read_json(R/'pending-candidates/wave29-full-roster-qualification-plan/ORIGINAL_PROFILE_33_EXPECTED_NATIVE_MATRIX.json',FM['test_matrix']['sha256'])
C=read_json(R/'pending-candidates/wave29-full-roster-qualification-plan/FULL33_NATIVE_SEQUENTIAL_CASES_PENDING.json','584d37306661eb08cb11cad660030f86093e0f861a086fb1b163e5f83f170709')
CASE={'case_id':'F33-17','warm_baseline':['default_hud','default_medium'],'warm_target':['cop','project_x_medium']}
PROFILES={(x['kind'],x['profile']):x for x in M['profiles']}
H0,I0=CASE['warm_baseline']; H1,I1=CASE['warm_target']; RES='1920x1080'
case='f3317v3a01'; aliases={'app':'_appdata_ixray_wave29_uiprofile_'+case,'scripts':'_op22_wave29_uiprofile_scripts_'+case,'configs':'_op22_wave29_uiprofile_configs_'+case,'fsgame':'fsgame_wave29_uiprofile_'+case+'.ltx'}
old=V5['aliases']['warm_cold']
for k in aliases: require(not (D/aliases[k]).exists(),'target alias exists '+k)
srcs=D/'_op22_wave29_p0_ui_normal_scripts_a01';srcc=D/'_op22_wave29_p0_ui_normal_configs_a01'
st=tree(srcs); ct=tree(srcc)
require(len(st)==704 and canonical(st)==V5['source_wave28_scripts']['canonical_sha256'],'foreign exact source scripts')
require(len(ct)==5318 and canonical(ct)==P1['config']['source_P0_tree_sha256'],'foreign exact source config')
v=P1['config']['sole_existing_file_modified'];require(ct[v['target']]==v['pre_sha256'] and F(R/v['payload'])==v['post_sha256'],'P1 system mismatch');ct[v['target']]=v['post_sha256']
v=P1['config']['one_new_file'];require(v['target'] not in ct and F(R/v['source_payload'])==v['sha256'],'P1 new file mismatch');ct[v['target']]=v['sha256']
require(len(ct)==5319 and canonical(ct)==FM['config']['source_P1_tree_sha256'],'P1 expected canonical mismatch')
v=FM['config']['system'];require(ct['system.ltx']==v['pre_sha256'] and F(R/v['payload'])==v['post_sha256'],'full system mismatch');ct['system.ltx']=v['post_sha256']
for k,v in FM['config']['added_356'].items():
 require(k not in ct and F(R/v['payload'])==v['sha256'],'full data mismatch '+k);ct[k]=v['sha256']
require(len(ct)==5675 and canonical(ct)==FM['config']['target_tree_sha256'],'full expected canonical mismatch')
OV=read_json(R/'pending-candidates/wave29-full33-original-weapon-layer-order-v3-source/config.overlay.sealed.json','0b7ad0a9aab3f4b5bc6bff1bca43e36f71bfa62550d392930ac13c8906a6c7c4')
require(ct['system.ltx']==OV['prior_full33_pure_system_sha256'] and F(R/OV['new_system_payload'])==OV['new_v3_system_sha256'],'V3 overlay mismatch');ct['system.ltx']=OV['new_v3_system_sha256'];require(canonical(ct)==OV['pure_v3_config_canonical_sha256'],'V3 config projection mismatch')
payloads={}; overlays=[]
def put(name,b):
 require(name not in payloads,'duplicate payload '+name);payloads[name]=b if isinstance(b,bytes) else b.encode('utf-8')
def replace_once(s,a,b):
 require(s.count(a)==1,'bad source splice '+a[:60]);return s.replace(a,b,1)
def alias_only(b):
 for k in ('app','scripts','configs'):
  b=b.replace(old[k].encode(),aliases[k].encode())
 for k in ('app','scripts','configs'):require(old[k].encode() not in b,'stale alias')
 return b
def lua(v):
 if isinstance(v,str):return json.dumps(v,ensure_ascii=True)
 if isinstance(v,(int,float)):return str(v)
 if isinstance(v,(list,tuple)):return '{'+','.join(lua(x) for x in v)+'}'
 if isinstance(v,dict):return '{'+','.join('['+lua(k)+']='+lua(x) for k,x in sorted(v.items()))+'}'
 raise TypeError(v)
# Exact only two HUDs applied by F33-01; roster all full33 actually enumerated.
hud_rects={k:PROFILES['huds',k]['atlas']['all_original_rects'] for k in (H0,H1)}
hud_counts={k:PROFILES['huds',k]['atlas']['id_count'] for k in (H0,H1)}
hud_paths={k:PROFILES['huds',k]['atlas']['actual_expected_unique'].lower() for k in (H0,H1)}
bag={};back={}
for n in (I0,I1):
 x=PROFILES['inventory',n]['aspect_expected'][RES];bag[n]=x['bag_parent_rect_virtual'];b=x['back_texture_rect'];back[n]=[float(b['x']),float(b['y']),float(b['x'])+float(b['width']),float(b['y'])+float(b['height'])]
preview={}
for k,n in [('huds',H0),('huds',H1),('inventory',I0),('inventory',I1)]:
 suffix=Path(PROFILES[k,n]['original_preview']['image']).stem.lower() if k=='huds' else 'preview'
 preview[n]=f'op22_skin/{k}/{n}/{suffix}'
data='local CASE_ID='+lua(CASE['case_id'])+'\nlocal BASE_H,BASE_I,TARGET_H,TARGET_I='+','.join(lua(x) for x in [H0,I0,H1,I1])+'\nlocal ROSTER_H,ROSTER_I='+lua(FM['roster']['huds'])+','+lua(FM['roster']['inventory'])+'\nlocal HUD_ATLAS,HUD_COUNT,HUD_PATH='+lua(hud_rects)+','+lua(hud_counts)+','+lua(hud_paths)+'\nlocal INV_BAG,INV_BACK,PREVIEW_PATH='+lua(bag)+','+lua(back)+','+lua(preview)+'\n'
source0=(P/'op22_uiprofile_p0.script').read_bytes();s=alias_only(source0).decode('utf-8')
s=replace_once(s,'local S={phase="world_start"',data+'local S={phase="world_start"')
s=replace_once(s,'v=="warm" or v=="cold_restore" or v=="cold_fallback"','v=="warm" or v=="cold_restore"')
start=s.index('local function roster()');stop=s.index('local function art_on(label)',start)
old_atlas=s[start:stop]
defs="""local function exact_set(actual,expected)
 local n=0;for _ in pairs(actual)do n=n+1 end
 assert(n==#expected,"actual roster count mismatch")
 for _,name in ipairs(expected)do assert(actual[name]==true,"missing actual profile "..name)end
 return n
end
local function roster()
 local function names(m)local out={};for _,p in pairs(m:profiles())do local n=p:get_name();assert(type(n)=="string" and not out[n],"invalid/duplicate actual native profile");out[n]=true end;return out end
 local h=exact_set(names(get_multihuds()),ROSTER_H);local i=exact_set(names(get_multiinvs()),ROSTER_I)
 emit("F33_CASE "..CASE_ID.." source_only_exact_expected_roster=true")
 emit("P0_PROFILE_ROSTER verified=true huds="..h.." inventory="..i)
end
local function matchrect(r,e,tol)
 return r and e and finite(r.x1) and finite(r.y1) and finite(r.x2) and finite(r.y2) and math.abs(r.x1-e[1])<tol and math.abs(r.y1-e[2])<tol and math.abs(r.x2-e[3])<tol and math.abs(r.y2-e[4])<tol
end
local function info(id,def)
 local x=GetTextureInfo(id,def);assert(x,"native texture info missing "..id)
 local path=norm(x:get_file_name());local r=x:get_rect()
 assert(path~="" and r,"native texture registry entry absent "..id)
 return path,r
end
local function atlas(expected)
 local ids=assert(HUD_ATLAS[expected],"unexpected applied HUD");local want=assert(HUD_PATH[expected]);local m=assert(ids.ui_hud_map);local f=assert(ids.ui_hud_fragBig)
 assert(not(m[1]==f[1] and m[2]==f[2] and m[3]==f[3] and m[4]==f[4]),"native fallback ids not distinguishable")
 local mp,mr=info("ui_hud_map","ui_hud_fragBig");local fp,fr=info("ui_hud_fragBig","ui_hud_map")
 assert(mp==want and fp==want and matchrect(mr,m,.01) and matchrect(fr,f,.01),"native exact atlas fallback anchors invalid")
 local names={};for id in pairs(ids)do names[#names+1]=id end;table.sort(names)
 assert(#names==HUD_COUNT[expected],"wrong immutable expected atlas count")
 local rows={}
 for _,id in ipairs(names)do
  local p1,r1=info(id,"ui_hud_map");local p2,r2=info(id,"ui_hud_fragBig");local e=ids[id]
  assert(p1==want and p2==want and matchrect(r1,e,.01) and matchrect(r2,e,.01),"native atlas missing/redirected/rect mismatch "..expected.." "..id)
  rows[#rows+1]=string.format("%s:%.1f,%.1f,%.1f,%.1f",id,r1.x1,r1.y1,r1.x2,r1.y2)
 end
 -- Direct map getter is legal only after exact registry existence has independently passed.
 local r=GetTextureRect("ui_hud_map");local t=norm(GetTextureName("ui_hud_map"))
 assert(t==want and matchrect(r,m,.01),"actual direct applied map atlas mismatch")
 emit(string.format("P0_NATIVE_APPLIED_ATLAS profile=%s path=%s rect=%.1f,%.1f,%.1f,%.1f",expected,t,r.x1,r.y1,r.x2,r.y2))
 emit("F33_ATLAS_REGISTRY case="..CASE_ID.." phase="..S.phase.." frame="..frame().." profile="..expected.." path="..want.." count="..#rows.." rows="..table.concat(rows,";"))
end
"""
s=s[:start]+defs+s[stop:]
start=s.index('local function inventory(expected)');stop=s.index('-- Only the identical registered original closures',start)
s=s[:start]+"""local function inventory(expected)
 local t=level.main_input_receiver();local marker="op22_p0_inv_"..expected
 if not full(t) or t:WindowName()~=marker then return false end
 local b=t:FindStatic("op22_p0_bag_"..expected);if not b or not b:IsAlive() or not b:IsShown() then return false end
 local p=b:GetParent();if not p or not p:IsAlive() or p:WindowName()~=marker or not full(p) then return false end
 local r=rect(b);local e=assert(INV_BAG[expected]);assert(valid_rect(r) and matchrect(r,e,.06),"actual native bag geometry mismatch")
 local back=t:FindStatic("op22_f33_back_"..expected);if not back or not back:IsAlive() or not back:IsShown() then return false end
 local bp=back:GetParent();if not bp or not bp:IsAlive() or bp:WindowName()~=marker or not full(bp) then return false end
 local br=back:GetTextureRect();assert(matchrect(br,assert(INV_BACK[expected]),.06),"actual native inventory background texture rect mismatch")
 emit(string.format("F33_NATIVE_INVENTORY_BACK_RECT case=%s profile=%s rect=%.2f,%.2f,%.2f,%.2f actual_filename_not_exported=true",CASE_ID,expected,br.x1,br.y1,br.x2,br.y2))
 emit(string.format("P0_NATIVE_INVENTORY_GEOMETRY profile=%s rect=%.2f,%.2f,%.2f,%.2f parent=%s",expected,r.x1,r.y1,r.x2,r.y2,p:WindowName()));return true
end
"""+s[stop:]
s=replace_once(s,'local n=list:GetSize();local expected=S.kind=="hud" and 2 or 3;assert(n==expected,"actual list roster count mismatch")','local n=list:GetSize();local expected=S.kind=="hud" and ROSTER_H or ROSTER_I;assert(n==#expected,"actual list roster count mismatch")')
s=replace_once(s,'local index=nil;for i=0,n-1 do local it=list:GetItem(i);assert(it and it.profile and it:IsAlive(),"actual list row invalid");if it.profile:get_name()==target then assert(index==nil,"duplicate actual profile");index=i end end','local index=nil;local actual={};for i=0,n-1 do local it=list:GetItem(i);assert(it and it.profile and it:IsAlive(),"actual list row invalid");local name=it.profile:get_name();assert(type(name)=="string" and not actual[name],"duplicate actual list profile");actual[name]=true;if name==target then assert(index==nil,"duplicate target profile");index=i end end;exact_set(actual,expected)')
s=replace_once(s,'type(p)=="string" and norm(p):find("/"..target.."/",1,true)','type(p)=="string" and norm(p)==assert(PREVIEW_PATH[target])')
s=replace_once(s,'S.initial_h=S.mode=="cold_restore" and "cop" or "default_hud"\n S.initial_i=S.mode=="cold_restore" and "project_x_medium" or S.mode=="cold_fallback" and "default" or "default_medium"\n S.target_h=S.mode=="cold_restore" and "default_hud" or "cop";S.target_i=S.mode=="cold_restore" and "default_medium" or "project_x_medium"','S.initial_h=S.mode=="cold_restore" and TARGET_H or BASE_H\n S.initial_i=S.mode=="cold_restore" and TARGET_I or BASE_I\n S.target_h=S.mode=="cold_restore" and BASE_H or TARGET_H;S.target_i=S.mode=="cold_restore" and BASE_I or TARGET_I')
s=replace_once(s,'  if S.mode=="cold_fallback" then finish("PASS_COLD_FALLBACK");return end\n','')
require('cold_fallback' not in s and '==target' in s and 'GetTextureInfo' in s and 'op22_f33_back_' in s,'controller scope')
# Only genuine callback/custody lifecycle changes are exact roster/atlas/readback/targets.
for mark,end in [('local function snapshot(a,label)','local function game_ready(a)'),('function record_creator(owner,key,fn,control)','local function open_selector'),('local function save_scope(a)','local function init()'),('local function main_inner(w)','local function options_inner(w)')]:
 a=s[s.index(mark):s.index(end,s.index(mark))];z=source0.decode();b=z[z.index(mark):z.index(end,z.index(mark))];require(a==b,'unexpected core scope change '+mark)
put('op22_uiprofile_p0.script',s)
put('op22_a24b_autopause.script',alias_only((P/'op22_a24b_autopause.script').read_bytes()))
for x in V5['script_delta']:
 n=x['payload'];b=payloads.get(n,(P/n).read_bytes());require(st.get(x['target'])==x['pre_sha256'],'source script preimage mismatch '+x['target'])
 if n not in payloads:require(H(b)==x['post_sha256'],'old exact original callback script mismatch');put(n,b)
 st[x['target']]=H(b);overlays.append(dict(target=x['target'],pre_sha256=x['pre_sha256'],post_sha256=H(b),payload=n))
require(len(st)==706,'scripts count')
# Verified name-only root/bag/back metadata on just applied baseline and target inventory's three aspect variants.
metadata=[]
for n in (I0,I1):
 x=PROFILES['inventory',n]
 for variant,row in x['xml_hashes'].items():
  target=f'ui/op22_profiles/inventory/{n}/{variant}';p=R/row['path'];before=p.read_bytes()
  require(H(before)==row['normalized']==ct[target],'foreign exact inventory variant '+target)
  b=before
  names={'main':'op22_p0_inv_'+n,'bag_static':'op22_p0_bag_'+n,'back':'op22_f33_back_'+n}
  for tag,name in names.items():
   match=list(re.finditer(rb'<'+tag.encode()+rb'(?=[ >])[^>]*>',b));require(len(match)==1,'nonunique tag '+tag)
   z=match[0].group();t=match[0].start();end=match[0].end();child=b'<window_name>'+name.encode()+b'</window_name>'
   if z.endswith(b'/>'):new=z[:-2]+b'>'+child+b'</'+tag.encode()+b'>'
   else:new=z+child
   b=b[:t]+new+b[end:]
  # Exact source reconstruction via remove names and selfclosing main only if originally selfclosing.
  rev=b
  for tag,name in names.items():
   child=b'<window_name>'+name.encode()+b'</window_name>';require(rev.count(child)==1,'bad metadata insertion')
   if re.search(rb'<'+tag.encode()+rb'(?=[ >])[^>]*?/>',before):
    rev=re.sub(rb'(<'+tag.encode()+rb'(?=[ >])[^>]*?)>'+re.escape(child)+rb'</'+tag.encode()+rb'>',rb'\1/>',rev,count=1)
   else:rev=rev.replace(child,b'',1)
  require(rev==before,'metadata reverse mismatch '+target)
  root=ET.fromstring(b)
  for tag,name in names.items():require(root.find(tag).findtext('window_name')==name,'metadata strict XML mismatch')
  fname='ui_'+n+'_'+variant+'.postimage.xml';put(fname,b);ct[target]=H(b);metadata.append(dict(target=target,pre_sha256=H(before),post_sha256=H(b),payload=fname,name_only=True))
require(len(metadata)==6 and len(ct)==5675,'metadata count')
put(aliases['fsgame'],alias_only((P/old['fsgame']).read_bytes()))
for name in ['user.ltx.seed','op22_uiprofile_mode.warm.txt','op22_uiprofile_mode.cold_restore.txt']:
 b=(P/name).read_bytes();require(H(b)==V5['files'][name]['sha256'],'old exact seed/mode mismatch');put(name,b)
b=(P/'verify_p0_native_custody.py').read_bytes();require(H(b)==V5['auxiliary_files']['verify_p0_native_custody.py']['sha256'],'old raw verifier mismatch');put('verify_f3317_native_custody.py',alias_only(b))
q=(P/'verify_p0_user_ltx.py').read_text();require(H((P/'verify_p0_user_ltx.py').read_bytes())==V5['auxiliary_files']['verify_p0_user_ltx.py']['sha256'],'old cfg verifier')
q=replace_once(q,"MODE={'warm':('p0a03','cop','project_x_medium'),'cold_restore':('p0a03','default_hud','default_medium'),'cold_fallback':('p0a04','default_hud','default')}","MODE={'warm':('%s','%s','%s'),'cold_restore':('%s','%s','%s')}"%(case,H1,I1,case,H0,I0))
put('verify_f3317_user_ltx.py',q)
# Actual immutable Lua V5 compiler initially only; full33 exact staged DLL compile must repeat.
BIN=D/'bin_ixray_wave29_p0_ui_profiles_v5_candidate_a01';os.add_dll_directory(str(BIN))
L=ctypes.CDLL(str(BIN/'lua51.dll'));L.luaL_newstate.restype=ctypes.c_void_p;L.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];L.luaL_loadbuffer.restype=ctypes.c_int;L.lua_close.argtypes=[ctypes.c_void_p]
L.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];L.lua_tolstring.restype=ctypes.c_char_p;L.luaL_openlibs.argtypes=[ctypes.c_void_p];L.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];L.lua_pcall.restype=ctypes.c_int
def lua_check(b,name,run=False):
 state=L.luaL_newstate();require(bool(state),'Lua state failed')
 try:
  if run:L.luaL_openlibs(state)
  rc=L.luaL_loadbuffer(state,b,len(b),name.encode());require(rc==0,'actual Lua syntax error '+name+' '+str(L.lua_tolstring(state,-1,None)))
  if run:rc=L.lua_pcall(state,0,0,0);require(rc==0,'actual Lua model error '+name+' '+str(L.lua_tolstring(state,-1,None)))
 finally:L.lua_close(state)
for n,b in payloads.items():
 if n.endswith('.script'):lua_check(b,n)
# Actual extracted Lua code model: fail closed missing registry entry even if fallback geometry equals another target,
# altered source texture/rect, exact roster count/identity, missing/nil and wrong atlas anchors.
prefix="local S={phase='test'}\nlocal function frame()return 1 end\nlocal function emit(s)end\nlocal function finite(x)return type(x)=='number' and x==x and math.abs(x)<100000000 end\nlocal function norm(s)return type(s)=='string' and s or '' end\n"+data
a=defs[defs.index('local function exact_set'):defs.index('local function roster()')]
b=defs[defs.index('local function matchrect'):]; # roster excluded: actual set equality exercised directly.
model=prefix+a+b+"""
local actual={};for k,v in pairs(HUD_ATLAS[TARGET_H])do actual[k]={p=HUD_PATH[TARGET_H],r={x1=v[1],y1=v[2],x2=v[3],y2=v[4]}}end
local function fake(id,def)local x=actual[id] or actual[def];if not x then return nil end;return {get_file_name=function()return x.p end,get_rect=function()return x.r end}end
GetTextureInfo=fake
GetTextureRect=function(id)return actual[id].r end
GetTextureName=function(id)return actual[id].p end
local function reject(fn)local ok=pcall(fn);assert(not ok,"invalid model accepted")end
atlas(TARGET_H)
local sets={};for _,n in ipairs(ROSTER_H)do sets[n]=true end;assert(exact_set(sets,ROSTER_H)==18)
sets[ROSTER_H[1]]=nil;sets.invalid=true;reject(function()exact_set(sets,ROSTER_H)end)
local victim="ui_hud_icon_PDA";local old=actual[victim];assert(old)
actual[victim]=nil;reject(function()atlas(TARGET_H)end);actual[victim]=old
old.p="base_wrong";reject(function()atlas(TARGET_H)end);old.p=HUD_PATH[TARGET_H]
local x=old.r.x1;old.r.x1=x+1;reject(function()atlas(TARGET_H)end);old.r.x1=x
local saved=actual.ui_hud_map;actual.ui_hud_map=nil;reject(function()atlas(TARGET_H)end);actual.ui_hud_map=saved
atlas(TARGET_H)
"""
lua_check(model.encode(),'actual extracted atlas model',True);put('f3317_native_atlas_extracted_model.lua',model)
# Actual seed raw test of old proven parser using the exact qualified V5 lzo, no fixture launch.
seed=Path(V5['seed']['source']);require(F(seed)==V5['seed']['sha256'] and seed.stat().st_size==V5['seed']['bytes'],'foreign source seed')
for n in payloads:
 require(old['app'].encode() not in payloads[n] and old['scripts'].encode() not in payloads[n] and old['configs'].encode() not in payloads[n],'stale alias '+n)
OUT.mkdir(exist_ok=False)
for n,b in payloads.items():(OUT/n).write_bytes(b)
pyenv=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
res=subprocess.run([sys.executable,str(OUT/'verify_f3317_native_custody.py'),'--seed-only','--bin',BIN.name],capture_output=True,env=pyenv,check=True)
raw=json.loads(res.stdout);require(raw['status']=='PASS_GENUINE_SEED_CUSTODY_QUICK_REFERENCE_READONLY','raw historical parser did not pass')
manifest=dict(status='PENDING_SOURCE_ONLY_NO_ACTIVE_STAGE_OR_GAME_LAUNCH',case=CASE['case_id'],target_pair=[H1,I1],baseline_pair=[H0,I0],mode=['warm','cold_restore'],source_exact_full33_seal_sha256=F(R/'pending-candidates/wave29-full33-original-weapon-layer-order-v3-source/manifest.sealed.json'),source_exact_v3_config_overlay_sha256=F(R/'pending-candidates/wave29-full33-original-weapon-layer-order-v3-source/config.overlay.sealed.json'),supplemental_v3_retest='Original CoP P0 affected native weapon order control, not new roster profile.',source_P1_seal_sha256=FM['base_P1_combined']['sha256'],source_V5_fixture_seal_sha256=F(P/'manifest.sealed.json'),matrix_sha256=FM['test_matrix']['sha256'],case_machine_sha256=F(R/'pending-candidates/wave29-full-roster-qualification-plan/FULL33_NATIVE_SEQUENTIAL_CASES_PENDING.json'),future_actual_full33_bin=None,future_actual_full33_stage_receipt_sha256=None,future_actual_P1_qualification_receipt=None,aliases=aliases,source_actual_scripts=dict(path=str(srcs),count=704,canonical_sha256=V5['source_wave28_scripts']['canonical_sha256']),source_full33_config_expected=dict(count=5675,canonical_sha256=OV['pure_v3_config_canonical_sha256'],actual_full33_stage_required=True),timing_policy=dict(warm={'warmup':1350,'frames':300,'timeout_seconds':140},cold_restore={'warmup':1050,'frames':300,'timeout_seconds':120},fps=30),target_scripts=dict(count=706,canonical_sha256=canonical(st)),target_config=dict(count=5675,canonical_sha256=canonical(ct)),script_delta=overlays,metadata_delta=metadata,actual_lua_syntax_initial_V5_DLL=dict(path=str(BIN/'lua51.dll'),sha256=F(BIN/'lua51.dll'),chunks=sum(n.endswith('.script') for n in payloads),extracted_models=7,repeat_with_actual_full33_bin=True),native_prior_parser_real_seed=raw,seed=V5['seed'],native_visual_protocol=dict(warm=['baseline_hud','baseline_inventory','cancel_hud_preview','cancel_inventory_preview','cancel_hud','cancel_inventory','apply_hud_preview','apply_inventory_preview','apply_hud','apply_inventory'],cold=['baseline_hud','baseline_inventory','apply_hud_preview','apply_inventory_preview','apply_hud','apply_inventory'],atlas_count=hud_counts,atlas_readback='All actual native registered rows via two distinct exact registry fallback anchors; direct map getter only after proof. Native background rect via real CUIStatic; filename not exported.',physical_mouse_proven=False),payloads={n:dict(sha256=H(b),bytes=len(b)) for n,b in payloads.items()},source_limits=['Source only; actual P1 qualification, full33 exact native build/seal, stock gate-off and actual roster readback before warm GO','Exact original V5 registered menu callback/custody/can_save guard retained; no fake state','Warm same isolated profile exact original Cancel/Apply, actual native visual/cfg/raw; cold real process same exact committed cfg; no software-generated visuals','No active source, production, original or DEV writes or game launch','After first actual qualification later batch plan not yet implemented'])
(OUT/'manifest.pending.json').write_text(json.dumps(manifest,ensure_ascii=True,indent=2)+'\n',encoding='utf-8')
print(str(OUT/'manifest.pending.json'),F(OUT/'manifest.pending.json'),len(payloads),len(metadata),canonical(st),canonical(ct),raw['models'])

