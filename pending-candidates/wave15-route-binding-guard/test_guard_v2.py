from pathlib import Path
import ctypes as C,json,sys,hashlib
p=Path(__file__).parent;q=p/'intended_route15_binding_guard_v2.lua';b=q.read_bytes();s=b.decode('ascii');guard=s[s.index('local function valid_action('):s.index('local function release(reason)')]
pre=r'''
local nav_actions={"kLEFT","kRIGHT","kUP","kDOWN","kFWD","kBACK","kL_STRAFE","kR_STRAFE","kUSE","kJUMP","kACCEL","kCROUCH"}
local key_bindings0={kLEFT=1,kRIGHT=2,kUP=3,kDOWN=4,kFWD=5,kBACK=6,kL_STRAFE=7,kR_STRAFE=8,kUSE=9,kJUMP=10,kACCEL=11,kCROUCH=12,kNOTBINDED=99}
key_bindings=key_bindings0;DIK_keys={DIK_LEFT=80,DIK_RIGHT=79,DIK_UP=82,DIK_DOWN=81,DIK_W=26,DIK_S=22,DIK_A=4,DIK_D=7,DIK_SPACE=44,DIK_MOUSE_1=101,DIK_MOUSE_2=102,DIK_MOUSE_3=103}
local binds={[1]=80,[2]=79,[3]=82,[4]=81,[5]=26,[6]=22,[7]=4,[8]=7,[9]=11,[10]=44,[11]=13,[12]=14};local held={};local gamepad={};local overwritten={};local function emit(s)end
function any_binded_key_for_action_pressed_c(a)return gamepad[a]==true end
function bind_to_dik(a,i)if i==0 then return binds[a] or 0 end return 0 end
function key_state(k)if held[k]=="unknown" then return nil end return held[k]==true end
function dik_to_bind(k)if overwritten[k] then return overwritten[k] end;for a,v in pairs(binds) do if v==k then return a end end;return 99 end
level={is_block_action=function()return false end}
'''
post=r'''
local ok,why=physical_clear();assert(ok and binding("kFWD")==26,"normal keyboard route rejected")
held[26]=true;ok,why=physical_clear();assert(not ok and why:find("physical_keyboard_pressed_or_unknown_kFWD",1,true));assert(binding("kFWD")==nil);held[26]=nil
held[44]=true;ok,why=physical_clear();assert(not ok and why:find("physical_keyboard_pressed_or_unknown_kJUMP",1,true));held[44]=nil
gamepad[5]=true;ok,why=physical_clear();assert(not ok and why=="physical_gamepad_pressed_kFWD");gamepad[5]=nil
held[26]="unknown";ok,why=physical_clear();assert(not ok and why:find("physical_keyboard_pressed_or_unknown_kFWD",1,true));held[26]=nil
overwritten[26]=9;ok,why=physical_clear();assert(not ok and why:find("route_keyboard_mode_or_binding_mismatch_kFWD",1,true));overwritten[26]=nil
binds[5]=0;ok,why=physical_clear();assert(not ok and why=="route_keyboard_primary_unbound_kFWD");binds[5]=26
held[101]=true;ok,why=physical_clear();assert(not ok and why=="physical_mouse_or_unknown_DIK_MOUSE_1");held[101]=nil
return 8
'''
l=C.CDLL(sys.argv[1]);l.luaL_newstate.restype=C.c_void_p;l.luaL_openlibs.argtypes=[C.c_void_p];l.luaL_loadbuffer.argtypes=[C.c_void_p,C.c_char_p,C.c_size_t,C.c_char_p];l.luaL_loadbuffer.restype=C.c_int;l.lua_pcall.argtypes=[C.c_void_p,C.c_int,C.c_int,C.c_int];l.lua_pcall.restype=C.c_int;l.lua_tolstring.argtypes=[C.c_void_p,C.c_int,C.c_void_p];l.lua_tolstring.restype=C.c_char_p;l.lua_close.argtypes=[C.c_void_p]
for name,x,execute in [('full_syntax',b,False),('physical_key_guard',pre.encode()+guard.encode()+post.encode(),True)]:
 a=l.luaL_newstate()
 try:
  l.luaL_openlibs(a);assert l.luaL_loadbuffer(a,x,len(x),b'@route15_guard_v2')==0,l.lua_tolstring(a,-1,None)
  if execute:assert l.lua_pcall(a,0,1,0)==0,l.lua_tolstring(a,-1,None);assert int(l.lua_tolstring(a,-1,None))==8
 finally:l.lua_close(a)
assert 'unexpected_actor_motion_during_turn' in s and 'unattributed_actor_motion_before_first_control' in s and 'op22_compat.slots.PISTOL~=2' in s and 'nav.shotgun_equip_sent=true;local ok,why=tap("kWPN_2")' in s
print(json.dumps({'status':'ACTUAL STAGED NATIVE LUA VM SYNTAX + 8 MOCK GUARD SCENARIOS PASS; no game runtime','controller_sha':hashlib.sha256(b).hexdigest(),'cases':['normal bound keyboard','physical W','physical jump','gamepad','unknown key state','reverse binding mismatch','unbound W','physical mouse'],'actual_route_runtime_not_retested':True},indent=2))
