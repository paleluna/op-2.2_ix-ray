#!/usr/bin/env python3
"""Original archive exact source plus actual Lua DLL caller simulation of native same-field STATE then UPDATE; no game/save changes."""
from pathlib import Path
import argparse,ctypes,hashlib,json,re,sys
H=lambda b:hashlib.sha256(b).hexdigest()
PRE='1be6f769babde036b2c47133407c3c4404ddd790c9cf79ea8672bcf2d7de40a1';POST='03209157ef00406c1b1b44123e5c493a120fbc0c9b607f58212be7b5f647eeb8';PATCH='c0638aa24a4a4bc66c3ac42bc8e8829ddae4fa29e9a788fac6ccb05f1aecd0ef';LUA='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';CODEC='81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a'
EXPECT={'scripts/ai/rx_addons.script':(52024331,'b9cbe8c9',PRE),'scripts/ai/rx_utils.script':(52185509,'fb55d4ae','90e4acb218fe260177fd49a4e6f40921407259a43e528c4220c2458880368d9c'),'scripts/m_netpk.script':(56433040,'7ccfaaf1','a19982ba8ced462f25cafd3767ac91e974af08723555881c4d14b7f21be80ec8'),'config/misc/rx_addons.ltx':(8915732,'55e38294','09952e7c9568e7a694c01418691caffaa9aeb979ac908b299b05e5e05fcf5b61')}

def req(ok,msg):
 if not ok: raise ValueError(msg)

def funcs(b,*names):
 a=[]
 for n in names:
  m=re.search(rb'(?ms)^function '+re.escape(n.encode())+rb'\([^\n]*\n.*?^end\r?$',b);req(bool(m),'missing exact function '+n);a.append(m.group(0))
 return b'\n'.join(a)+b'\n'

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--output',type=Path);a=p.parse_args();d=a.game_root.resolve(strict=True);r=a.repo.resolve(strict=True);req(d.name.lower().endswith(' dev'),'DEV only');o=d/'op_archives';out=Path(__file__).resolve().parent;p=d/'gamedata/scripts/ai/rx_addons.script';raw=p.read_bytes();c=(out/'op22-gamedata-legacy-cse-addon-mirror.patch').read_bytes();req(H(raw)==PRE and H(c)==PATCH,'candidate exact input');sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta;new=apply_delta(raw,c.split(b'--- a/',1)[1]);req(H(new)==POST,'patch replay')
 codec=(d/'gamedata/scripts/m_netpk.script').read_bytes();req(H(codec)==CODEC,'exact paired preimage');native=(r/'.local/ixray-source/src/xrServerEntities/xrServer_Objects_ALife_Items.cpp').read_bytes();req(H(native)=='738b7e6a86ac3f0cf836ef85d968f342d12b5e9e21ee107c840ce713025f3bb3' and native.count(b'tNetPacket.r_u8(m_addon_flags.flags)')>=1 and b'tNetPacket.r_u8\t\t\t\t(m_addon_flags.flags)' in native,'native state/update same field changed')
 original_decomp=d/'bin_decompiled/modules/xrGame.dll/pseudocode.c';req(H(original_decomp.read_bytes())=='5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb','original CSE exact decomp changed')
 f=r/'compatibility-audit/original-actor-health/read_original_archive.py';save=sys.argv;sys.argv=[str(f),str(r),str(o),str(d)];env={'__name__':'archive_reader'}
 try:exec(compile(f.read_text(encoding='utf-8').split("\nwant=['spawns/all.spawn'")[0],str(f),'exec'),env)
 finally:sys.argv=save
 original={}
 for archive in ('gamedata.db_bdata_0','gamedata.dbz_patch'):
  loc=o/archive;rows,mode,indexsha=env['index'](loc)
  for k in EXPECT:
   if k in rows:original[k]=(archive,rows[k],env['extract'](loc,rows[k]))
 req(set(original)==set(EXPECT),'original members missing')
 for k,(arc,q,b) in original.items():req(arc=='gamedata.db_bdata_0' and (q[3],f'{q[2]:08x}',H(b))==EXPECT[k],'original identity changed '+k)
 req(original['scripts/ai/rx_addons.script'][2]==raw,'caller not original exact bytes');req((d/'gamedata/configs/misc/rx_addons.ltx').read_bytes()==original['config/misc/rx_addons.ltx'][2] and re.search(rb'(?m)^enabled\s*=\s*true',original['config/misc/rx_addons.ltx'][2]),'original/current active config changed');utils=funcs(original['scripts/ai/rx_utils.script'][2],'get_weapon_data','set_weapon_data');req(utils==funcs((d/'gamedata/scripts/ai/rx_utils.script').read_bytes(),'get_weapon_data','set_weapon_data'),'original wrapper changed');setters=funcs(original['scripts/m_netpk.script'][2],'c_net_packet:set','net_base:set');req(setters==funcs(codec,'c_net_packet:set','net_base:set'),'packet setter original changed')
 dll=d/'bin_ixray_wave15/lua51.dll';req(H(dll.read_bytes())==LUA,'sealed Lua DLL');l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pushlstring.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t];l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];l.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int]
 model=br'''
 local original,candidate,utils,setters=...
 function bit_and(a,b)local r,p=0,1;while a>0 and b>0 do if a%2==1 and b%2==1 then r=r+p end;a=math.floor(a/2);b=math.floor(b/2);p=p*2 end;return r end
 function load_env(s,e)local f=assert(loadstring(s));setfenv(f,e);f()end
 local checks,changed,skipped=0,0,0
 for ver,code in ipairs({original,candidate})do for old=0,7 do for want=0,7 do
  local e={};setmetatable(e,{__index=_G});e._G=e;e.cont={};e.remt={};e.ctmp={};e.addons_sets={enabled=true,inited=true};e.printf=function()end;e.printw=function()end;e.log=function()end
  local order={};local item0={id=11,section_name=function()return 'fixture_game_item' end};local npc={id=function()return 22 end,level_vertex_id=function()return 33 end,game_vertex_id=function()return 44 end};local input={addon_flags=old,condition=0.69,ammo_elapsed=19,other={kind='preserve'},upd={addon_flags=old,ammo_elapsed=19,misfire=0,opaque='\190\239'}}
  e.server_object=function(i)assert(i==11);return item0 end;e.level={vertex_position=function(i)assert(i==33);return {x=5,y=6,z=7}end};e.create=function(sec,pos,lvid,gvid,parent)assert(sec=='fixture_game_item' and pos.x==6 and pos.y==6 and pos.z==7 and lvid==33 and gvid==44 and parent==22);order[#order+1]='create';local x={id=55,native=old,name=function()return 'fixture' end};function x:STATE_Read(p,n)order[#order+1]='STATE';self.native=p.addon_flags end;function x:UPDATE_Read(p)order[#order+1]='UPDATE';self.native=p.addon_flags end;e.clone=x;return x end
  e.net_packet=function()return {w_begin=function()end,r_seek=function()end,w_tell=function()return 3 end,r_elapsed=function()return 3 end}end;e.amk={convert=function(x)assert(x==e.clone);order[#order+1]='convert'end};e.net_base={};e.c_net_packet={};e.this={get=function(o)assert(o==e.clone);local c={obj=o,_mode=3,dbg=false,set=e.net_base.set};function c:_write(t,s,u)assert(t.condition==.69 and t.ammo_elapsed==19 and t.other.kind=='preserve' and t.upd.ammo_elapsed==19 and t.upd.misfire==0 and t.upd.opaque=='\190\239');s.addon_flags=t.addon_flags;u.addon_flags=t.upd.addon_flags end;return c end};load_env(setters,e);e.netpacket={get=function(_,o)assert(o==item0);return input end,set=e.c_net_packet.set};e.rx_utils={};do local ue=setmetatable({},{__index=e,__newindex=e.rx_utils});load_env(utils,ue)end;load_env(code,e)
  e.convert_weapon(npc,11,want,{legacy='metadata'});e.update(123)
  if old==want then assert(#order==0 and not e.clone and #e.cont==0 and input.addon_flags==old and input.upd.addon_flags==old);skipped=skipped+1 else
   assert(table.concat(order,',')=='create,STATE,UPDATE,convert' and e.clone and e.clone.native==(ver==1 and old or want) and input.addon_flags==want and input.upd.addon_flags==(ver==1 and old or want));assert(e.ctmp[55][1]==22 and e.ctmp[55][2]==8123 and e.ctmp[55][4]==11 and e.ctmp[55][5].legacy=='metadata' and #e.cont==0);changed=changed+1
  end;checks=checks+1
 end end end
 assert(checks==128 and changed==112 and skipped==16);print('PASS '..checks..' original/candidate clone conversion cases, '..changed..' changed flags and '..skipped..' equal no-op; actual Lua original setters execute STATE then UPDATE; old stale update overwrites requested flag, candidate preserves request; unrelated table fields and queue metadata unchanged')
 '''
 s=l.luaL_newstate();l.luaL_openlibs(s)
 try:
  for b in (raw,new):rc=l.luaL_loadbuffer(s,b,len(b),b'@full-script');req(not rc,str(l.lua_tolstring(s,-1,None)));l.lua_settop(s,0)
  rc=l.luaL_loadbuffer(s,model,len(model),b'@clone-addon-model');req(not rc,str(l.lua_tolstring(s,-1,None)))
  for b in (funcs(raw,'convert_weapon','update'),funcs(new,'convert_weapon','update'),utils,setters):l.lua_pushlstring(s,b,len(b))
  rc=l.lua_pcall(s,4,0,0);req(not rc,str(l.lua_tolstring(s,-1,None)))
 finally:l.lua_close(s)
 req(p.read_bytes()==raw and (d/'gamedata/scripts/m_netpk.script').read_bytes()==codec,'live mutation')
 result={'status':'ACTUAL_ORIGINAL_LUA_CALLER_ORDER_STANDALONE_MODEL_PASS','scope':'Original archive exact source plus actual Lua DLL executed original/candidate conversion and original packet setter control flow; simulated same native field assignment, no runtime, no game item manipulation, no save mutation. Separate codec exact packet offsets already verified.','patch':PATCH,'pre':PRE,'post':POST,'requires_codec_post':'870e34947daaf1b3a1b87b29362285c2a11e85405814789a937139192f42959d','actual_original_archive_members':EXPECT,'model_cases':128,'changed_flag_cases_old_and_new':112,'equal_noop_cases_old_and_new':16,'native_state_update_same_field_original_decomp_sha':'5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb','lua_sha':LUA,'no_game_or_live_or_save_mutation':True}
 if a.output:
  q=a.output.resolve();req(q.parent==out and not q.exists(),'new portable evidence only');q.write_text(json.dumps(result,indent=2)+'\n');print('evidence_sha',H(q.read_bytes()))
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
