#!/usr/bin/env python3
"""Read exact original OP archive members in memory, replay both independent candidates and run mock inventory predicate model in actual IX Lua DLL. No game or live edits."""
from pathlib import Path
import argparse,ctypes,hashlib,importlib.util,json,re,sys
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def req(ok,msg):
 if not ok: raise ValueError(msg)

def main():
 q=argparse.ArgumentParser();q.add_argument('--repo',type=Path,required=True);q.add_argument('--game-root',type=Path,required=True);q.add_argument('--original-root',type=Path,required=True);q.add_argument('--lane',choices=('primary','npc','all'),default='all');a=q.parse_args();r=a.repo.resolve(strict=True);d=a.game_root.resolve(strict=True);o=a.original_root.resolve(strict=True);req(d.name.lower().endswith(' dev') and o!=d and o.name=='OP-2.2','authorized roots only');sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta
 old={};new={}
 for folder,slug,ident in [('legacy-physical-slot-lua','legacy-physical-slot-lua','LEGACY_PHYSICAL_SLOT_LUA'),('legacy-npc-knife-slot-lua','legacy-npc-knife-slot-lua','LEGACY_NPC_KNIFE_SLOT_LUA')]:
  if (a.lane=='primary' and folder!='legacy-physical-slot-lua') or (a.lane=='npc' and folder!='legacy-npc-knife-slot-lua'):continue
  p=r/'pending-candidates'/folder;man=json.loads((p/f'GAMEDATA_{ident}.json').read_text());df=(p/f'op22-gamedata-{slug}.patch').read_bytes();req(sha(df)==man['patch_sha256'],'patch changed');sections={s.splitlines()[0].decode():s for s in df.split(b'--- a/')[1:]}
  for f in man['files']:
   k=f['file'];old[k]=(d/k).read_bytes();req(sha(old[k])==f['before_sha256'],'preimage changed '+k);new[k]=apply_delta(old[k],sections[k]);req(sha(new[k])==f['after_sha256'],'postimage replay failed '+k)
 parser=r/'compatibility-audit/original-actor-health/read_original_archive.py';saveargv=sys.argv;sys.argv=[str(parser),str(r),str(o),str(d)];env={'__name__':'archive_reader'}
 try:exec(compile(parser.read_text(encoding='utf-8').split("\nwant=['spawns/all.spawn'")[0],str(parser),'exec'),env)
 finally:sys.argv=saveargv
 expected={
 'scripts/drrr.script':('gamedata.db_bdata_0',54957121,'3087b488','ba43d049d6381367a70e28dfbc7d3bacccc97a90a9aec26608ab3ee5dcb36b8d'),
 'scripts/fly.script':('gamedata.db_bdata_0',55048727,'f659b930','c8e5d6fb58b4a1cb254cc78c7c464bbfc7aac5b9568d049c9921040e2f2f920d'),
 'scripts/xr_conditions.script':('gamedata.dbz_patch',47917392,'13b226ad','8205c290608d545cad627e7790ed562e6426009124dd8f2fcdb166d1f651f549'),
 'scripts/akill/test_pistols.script':('gamedata.db_bdata_0',52831639,'8e2eb11f','fa7a88a50e3692179daa47e6aad0b38fd123edb70a22f6987e51db39751d2b4b'),
 'scripts/ai/rx_knife.script':('gamedata.db_bdata_0',52146712,'63685466','909800fba7a435c40654cd3814669d349a3805df3892589cda635868915466fb'),
 'scripts/xr_wounded.script':('gamedata.dbz_patch',47990652,'67fc4cfb','90e85523bc78ff42f2cc4b61a89814d3038268f791003fcb63fa6df3b09be276')}
 original={}
 for name in ('gamedata.db_bdata_0','gamedata.dbz_patch'):
  path=o/name;rows,mode,indexsha=env['index'](path)
  for k in expected:
   if k in rows:original[k]=(name,rows[k],env['extract'](path,rows[k]))
 req(set(original)==set(expected),'exact archive members missing')
 for k,(archive,record,x) in original.items():req((archive,record[3],f'{record[2]:08x}',sha(x))==expected[k],'original archive effective precedence/evidence changed '+k)
 source=r/'.local/ixray-source/src';s=(source/'xrGame/script_game_object_inventory_owner.cpp').read_bytes();n=(source/'xrServerEntities/inventory_space.h').read_bytes();item=(source/'xrGame/inventory_item.cpp').read_bytes();req(b'inventory_owner->inventory().ItemFromSlot((u16)slot_id)' in s and b'return inventory_owner->inventory().GetActiveSlot();' in s and b'(sl == -1) ? 0 : (sl + 1)'in item,'physical native index semantics changed');req(re.search(rb'NO_ACTIVE_SLOT\s*=\s*0,.*?KNIFE_SLOT\s*=\s*1,.*?INV_SLOT_2,.*?INV_SLOT_3,.*?GRENADE_SLOT,.*?BINOCULAR_SLOT,.*?BOLT_SLOT,.*?OUTFIT_SLOT,',n,re.S),'native enum order changed')
 if a.lane!='npc':req(b'RIFLE=3,BINOCULAR=5,BOLT=6' in new['gamedata/scripts/op22_compat.script'],'narrow map constant missing')
 else:req(b'KNIFE=1' in (d/'gamedata/scripts/op22_compat.script').read_bytes(),'preexisting knife constant missing')
 if a.lane!='npc':req(old['gamedata/scripts/xr_conditions.script']==original['scripts/xr_conditions.script'][2],'effective original exact predicate preimage not preserved')
 if a.lane!='primary':req(old['gamedata/scripts/ai/rx_knife.script']==original['scripts/ai/rx_knife.script'][2],'effective original exact NPC preimage not preserved')
 req(not re.search(rb'(?:item_in_slot|active_slot|activate_slot)\s*\(',original['scripts/xr_wounded.script'][2]),'wounded has a new numeric slot API call')
 dll=d/'bin_ixray_wave15/lua51.dll';req(sha(dll.read_bytes())=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c','actual DLL changed')
 def funcs(x,names):
  out=[]
  for name in names:
   z=re.search(rb'(?ms)^function '+re.escape(name.encode())+rb'\([^\n]*\n.*?^end\r?$',x);req(z is not None,'missing exact function '+name);out.append(z[0])
  return b'\n'.join(out)+b'\n'
 def tri(key,transform=lambda x:x):return [transform(original[key][2]),transform(old['gamedata/'+key]),transform(new['gamedata/'+key])]
 # Model script with independently authored old/current physical inventories. Never interacts with native gameplay.
 primary=br'''
local args={...};local function env_for(shift)
 local env={};setmetatable(env,{__index=_G});env._G=env;local map={NO_ACT_SLOT=0,KNIFE=1,PISTOL=2,RIFLE=3,BINOCULAR=5,BOLT=6,OUTFIT=7};env.op22_compat={slots=map};env.inventory_slots={PISTOL=1}
 local slot={};local items={};local weight={};local function item(id,section,sl,w)
  local x={id=function()return id end,section=function()return section end,condition=function()return 1 end};items[#items+1]=x;weight[section]=w or 2;if sl~=nil then slot[sl+shift]=x end;return x
 end
 local current={active=shift==0 and 65535 or 0};local actor={id=function()return 0 end,alive=function()return true end,is_talking=function()return false end,position=function()return {}end,active_slot=function()return current.active end,item_in_slot=function(_,sl)return slot[sl]end,active_item=function()return slot[current.active]end,iterate_inventory=function(self,fn,owner)for _,v in ipairs(items)do fn(owner,v)end end,iterate_inventory_simple=function(self,fn)for _,v in ipairs(items)do fn(v)end end,get_total_weight=function()return 100 end,total_weight=function()return 100 end};env.db={actor=actor,vbr=0,storage={}}
 env.op22_compat.each_item=function(obj,fn)for _,v in ipairs(items)do fn(v)end end;env.op22_compat.total_weight=function()return 100 end;env.op22_compat.get_max_weight=function()return 90 end
 env.config={section_exist=function(_,k)return weight[k]~=nil end,line_exist=function(_,k,field)return weight[k]~=nil and field=="inv_weight"end,r_float=function(_,k,field)return weight[k]end};env.Inventory={on_belt=function(_,s)return s=="af_belt"end};env.protected_items={actor_items_keep=function(s)return s=="protected"end};env.info={};env.has_info=function(k)return env.info[k]==true end;env.give_info=function(k)env.info[k]=true end;env.disable_info=function(k)env.info[k]=nil end;env.time_global=function()return 1000 end;env.screen={fov=50,cam_dir={}};env.level={get_time_hours=function()return 12 end,get_time_minutes=function()return 30 end};env.printf=function()end;env.iif=function(c,a,b)if c then return a else return b end end;env.get_value=function(k,x)return env.info[k] or x end;env.set_value=function(k,x)env.info[k]=x end;env.del_value=function(k)env.info[k]=nil end
 return env,slot,items,current,item
end
local function load(src,e)local f=assert(loadstring(src));setfenv(f,e);f()end
local function selected(e)e.calc_inventory_weight();local found;for i=1,40 do local n,v=debug.getupvalue(e.calc_inventory_weight,i);if not n then break end;if n=="items"then found=v;break end end;assert(found,"missing items upvalue");local ids={};for _,x in ipairs(found)do ids[#ids+1]=x[1]:id() end;table.sort(ids);return table.concat(ids,",")end
local checks=0
for version=1,3 do
 local shift=version==1 and 0 or 1;local e,slots,items,c,add=env_for(shift)
 add(101,"knife",0);add(102,"pistol",1);add(103,"rifle",2);add(104,"grenade",3);add(105,"binocular",4);add(106,"bolt",5,0);add(107,"outfit",6);add(114,"shotgun",13);add(200,"bread");add(201,"af_belt");add(202,"wpn_kuvalda");add(203,"protected");add(204,"ballast")
 load(args[version],e);local ids=selected(e);if version==2 then assert(ids=="103,104,105,114,200",ids)else assert(ids=="104,105,114,200",ids)end;checks=checks+1
 local count=0;e.do_vbr=function()count=count+1 end;e.next_vbr=function()return 2000 end;c.active=4+shift;e.db.vbr=0;e.vbr();assert(count==(version==2 and 1 or 0));checks=checks+1;c.active=3+shift;e.db.vbr=0;e.vbr();assert(count==(version==2 and 1 or 1));checks=checks+1
 e,slots,items,c,add=env_for(shift);add(106,"bolt",5);add(105,"binocular",4);load(args[3+version],e);e.info.actor_fly=true;c.active=5+shift;e.update();assert((e.info.actor_fly==true)==(version==2));checks=checks+1;e.info.actor_fly=true;c.active=4+shift;e.update();assert((e.info.actor_fly==true)==(version~=2));checks=checks+1
 e,slots,items,c,add=env_for(shift);local npc=e.db.actor;e.db.storage[0]={hit={who=0},death={killer=0}};load(args[6+version],e)
 add(301,"wpn_eagle_m2",1);assert(e.hit_by_actor_eagle(npc,npc)==(version~=2));assert(e.killed_by_actor_eagle(npc,npc)==(version~=2));assert(e.best_pistol(npc,npc)==(version~=2));checks=checks+3
 add(302,"wpn_awm_new",2);assert(not e.hit_by_actor_eagle(npc,npc));assert(not e.killed_by_actor_eagle(npc,npc));assert(e.hit_by_actor_awm(npc,npc)==(version~=2));checks=checks+3
 add(303,"wpn_svd_foto",2);assert(e.killed_by_actor_svd(npc,npc)==(version~=2));checks=checks+1;add(304,"wpn_svd_foto",1);assert(e.sak_mono_killed_right(npc,npc)==(version~=2));checks=checks+1
 add(305,"snp_pftp",1);assert((e.in_timer_pftp(npc,npc,{11,1,13,59})==true)==(version~=2));assert(not e.in_timer_pftp(npc,npc,{13,1,14,59}));checks=checks+2
 if version==3 then add(306,"wpn_eagle_m2",1);slots[3]=nil;assert(e.hit_by_actor_eagle(npc,npc));e.db.storage[0].hit.who=999;assert(not e.hit_by_actor_eagle(npc,npc));e.db.storage[0].death.killer=999;assert(not e.killed_by_actor_eagle(npc,npc));checks=checks+3 end
 e,slots,items,c,add=env_for(shift);add(401,"wpn_tt33",1);add(402,"knife",0);load(args[9+version],e);e.info.arny_test_start=true;c.active=1+shift;for i=1,30 do e.test_pistols_death()end;assert((e.info.arny_test_tt==true)==(version~=2));checks=checks+1
 if version==3 then e.info.arny_test_tt=nil;e.info.arny_test_have=true;e.test_pistols_death();assert(not e.info.test_wpn_tt33);e.info.arny_test_have=nil;c.active=3;e.test_pistols_death();assert(not e.info.test_wpn_tt33);checks=checks+2 end
end
return checks
'''
 npcmodel=br'''
local args={...};local checks=0
for version=1,3 do
 local shift=version==1 and 0 or 1;local e={};setmetatable(e,{__index=_G});e.op22_compat={slots={KNIFE=1}};e.knife_sets={spawn_chance=1,weapon_to_spawn="fixture_knife"};local slot={};local state={cash=600,checked=false,creates=0,active=shift==0 and 65535 or 0};local npc={id=function()return 101 end,item_in_slot=function(_,i)return slot[i]end,active_slot=function()return state.active end,active_item=function()return slot[state.active]end,money=function()return state.cash end,give_money=function(_,n)state.cash=state.cash+n end,position=function()return {}end,level_vertex_id=function()return 1 end,game_vertex_id=function()return 2 end};e.rx_ai={get_var=function()return state.checked end,save_var=function()state.checked=true end};e.create=function()state.creates=state.creates+1 end;e.math=setmetatable({random=function()return 0 end},{__index=math});local f=assert(loadstring(args[version]));setfenv(f,e);f();slot[shift]={fixture=true};e.spawn_knife(npc);assert(state.checked and state.creates==(version==2 and 1 or 0) and state.cash==(version==2 and 300 or 600));checks=checks+1
 state.checked=false;slot[shift]=nil;state.cash=600;state.creates=0;e.spawn_knife(npc);assert(state.creates==1 and state.cash==300 and state.checked);e.spawn_knife(npc);assert(state.creates==1 and state.cash==300);checks=checks+2
 local function sel(expr)local x=assert(loadstring("return function(npc) return "..expr.." end"));setfenv(x,e);return x()(npc)end
 slot[shift]={fixture=true};state.active=shift;assert(sel(args[3+version])==(version~=2));assert(sel(args[6+version])==(version==2));checks=checks+2
 state.active=shift==0 and 65535 or 0;assert(sel(args[3+version])==(version==2));checks=checks+1
 state.active=shift;assert((sel(args[9+version])==true)==(version~=2));checks=checks+1
end
return checks
'''
 l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_tointeger.argtypes=[ctypes.c_void_p,ctypes.c_int];l.lua_tointeger.restype=ctypes.c_longlong;l.lua_close.argtypes=[ctypes.c_void_p];l.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int];l.lua_checkstack.argtypes=[ctypes.c_void_p,ctypes.c_int];l.lua_checkstack.restype=ctypes.c_int
 s=l.luaL_newstate();l.luaL_openlibs(s)
 def run(code,args,label):
  req(l.luaL_loadbuffer(s,code,len(code),label)==0,f'Lua harness syntax {l.lua_tolstring(s,-1,None)!r}');req(l.lua_checkstack(s,len(args)+10),'Lua stack');
  for b in args:l.lua_pushlstring(s,b,len(b))
  rc=l.lua_pcall(s,len(args),1,0);req(rc==0,f'Lua model {l.lua_tolstring(s,-1,None)!r}' if rc else '');v=l.lua_tointeger(s,-1);l.lua_settop(s,0);return v
 try:
  for k,b in new.items():
   rc=l.luaL_loadbuffer(s,b,len(b),k.encode());req(rc==0,f'candidate full syntax {k}: {l.lua_tolstring(s,-1,None)!r}' if rc else '');l.lua_settop(s,0)
  pc=nc=None
  if a.lane in ('primary','all'):
   names=('best_pistol','hit_by_actor_awm','hit_by_actor_eagle','sak_mono_killed_right','killed_by_actor_svd','killed_by_actor_eagle','in_timer','in_timer_pftp');args=tri('scripts/drrr.script')+tri('scripts/fly.script')+tri('scripts/xr_conditions.script',lambda b:funcs(b,names))+tri('scripts/akill/test_pistols.script',lambda b:b[:b.index(b'function arny_pistol_have_all')]);pc=run(primary,args,b'@physical_slot_model')
  if a.lane in ('npc','all'):
   v=tri('scripts/ai/rx_knife.script');expr=lambda b,rex:re.search(rex,b)[1].strip();args=[funcs(b,('spawn_knife',))for b in v]+[expr(b,rb'local knife_active = ([^\r\n]+)')for b in v]+[expr(b,rb'and (npc:active_slot\(\) ~= [^ ]+) and npc_wpn')for b in v]+[expr(b,rb'local acti = ([^\r\n]+)')for b in v];nc=run(npcmodel,args,b'@npc_knife_slot_inventory_model')
 finally:l.lua_close(s)
 req(all((d/k).read_bytes()==v for k,v in old.items()),'live game changed');print(json.dumps({'status':'actual Lua DLL standalone exact original/current/candidate physical slot mock PASS','lua_sha':sha(dll.read_bytes()),'native_engine_or_combat_run':False,'exact_replay_files':len(old),'primary_checks':pc,'npc_inventory_checks':nc,'original_archive_members':{k:{'archive':v[0],'offset':v[1],'crc32':v[2],'sha':v[3]}for k,v in expected.items()},'live_unchanged':True},indent=2))
if __name__=='__main__':main()