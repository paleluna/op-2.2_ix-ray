"""Synthetic fixed-view weather reset visual controls: mock native camera/screenshot calls, never create image.
Uses actual Lua 5.1 DLL, isolated external evidence folder. Not a game test.
"""
from pathlib import Path
import argparse,ctypes,os,tempfile
p=argparse.ArgumentParser();p.add_argument('--probe',required=True,type=Path);p.add_argument('--lua-dll',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args();out=a.output.resolve();out.mkdir(parents=True,exist_ok=True);require=lambda x,msg: x or (_ for _ in ()).throw(AssertionError(msg));dll=ctypes.CDLL(str(a.lua_dll.resolve(strict=True)));dll.luaL_newstate.restype=ctypes.c_void_p;dll.luaL_openlibs.argtypes=[ctypes.c_void_p];dll.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];dll.luaL_loadbuffer.restype=ctypes.c_int;dll.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];dll.lua_pcall.restype=ctypes.c_int;dll.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];dll.lua_tolstring.restype=ctypes.c_char_p;dll.lua_close.argtypes=[ctypes.c_void_p]
probe=a.probe.read_bytes();vals={'PAIR':'mock','TOKEN':'syntheticonly','TARGET':'27900','APP_A':'mock_app_a','APP_B':'mock_app_b','SCRIPTS':'mock_scripts','CONFIG_A':'mock_configs_a','CONFIG_B':'mock_configs_b','SHADER_A':'mock_shaders_a','SHADER_B':'mock_shaders_b'}
for k,v in vals.items():probe=probe.replace(('@@'+k+'@@').encode(),v.encode())
pre=b'''
local now=100; local tm=27890; local ticks=0; local shots=0; local views=0; local torch_on=false; local weather="cloudy_dark_rain";local renderer="renderer_r2";local alias="mock_app_a"
local paths={['$fs_root$']='c:/mock',['$app_data_root$']=alias,['$game_saves$']='mock_app_a/savedgames',['$game_scripts$']='mock_scripts',['$game_config$']='mock_configs_a',['$game_shaders$']='mock_shaders_a'}
function getFS()return {path_exist=function(_,k)return paths[k]~=nil end,update_path=function(_,k)return paths[k]end}end
function save_extension()return '.scop'end
local vec={x=1,y=2,z=3};local d={frame=1,width=1920,height=1200,precache_frame=0,cam_pos=vec,cam_dir=vec,cam_top=vec,fov=75,is_paused=function()return false end}
function device()return d end;function time_global()return ticks end;os.time=function()return now end;function app_ready()return true end
local actor={alive=function()return true end,has_info=function()return true end,is_talking=function()return false end,position=function()return vec end,set_actor_direction=function(_,yaw)assert(yaw==0);views=views+1;d.cam_dir={x=0,y=0,z=1};d.cam_top={x=0,y=1,z=0}end,object=function(_,name)assert(name=="device_torch");return {torch_enabled=function()return torch_on end}end}
level={present=function()return true end,name=function()return 'l01_escape'end,main_input_receiver=function()return nil end,is_ui_shown=function()return true end,get_weather_game_time=function()return tm end,get_weather=function()return weather end,get_weather_keyframe_cycle=function()return weather end,get_past_weather=function()return '07:00:00'end,get_next_weather=function()return '08:00:00'end,get_past_wdesc_execution_time=function()return 25200 end,get_next_wdesc_execution_time=function()return 28800 end}
game={has_active_tutorial=function()return false end}
op22_compat={param_get=function()return 'off'end}
function get_console()return {get_string=function(_,n)if n=='renderer' then return renderer else return 'same' end end,execute=function(_,cmd)assert(string.find(cmd,'screenshot op22_r2_visual_mock_a',1,true)==1);shots=shots+1 end}end
'''
cases=[('pass',b'',1,'PASS VISUAL_AB'),('wrong_weather',b'weather="clear";',0,'PARTIAL VISUAL_AB different_natural_weather'),('flashlight_on',b'torch_on=true;',0,'PARTIAL VISUAL_AB flashlight_is_enabled'),('camera_bad',b'd.cam_dir={x=1,y=0,z=0};',0,'PARTIAL VISUAL_AB native_camera_not_stabilized'),('missed_target',b'tm=27904;',0,'PARTIAL VISUAL_AB missed_natural_target'),('wrong_renderer',b'renderer="renderer_r4";',0,'PARTIAL VISUAL_AB different_native_renderer'),('wrong_pause_setting',b'op22_compat.param_get=function()return "on" end;',0,'PARTIAL VISUAL_AB isolated_pause_option_mismatch'),('wrong_alias',b'paths["$game_shaders$"]="real_shaders";',0,None)]
old=Path.cwd()
for name,mod,count,expected in cases:
 case=out/name;case.mkdir(exist_ok=False);app=case/'mock_app_a';app.mkdir();(app/'r2_visual_ab.gate').write_text('OP22_R2_VISUAL_AB=syntheticonly:a:SYNC_OK\n',encoding='ascii');os.chdir(case)
 # Keep harness lexical locals accessible in one chunk by concatenating source and commands.
 script=pre+probe+b'\n'+(mod if name in ('wrong_alias','wrong_pause_setting') else b'')+b'tick(actor); ticks=5000; d.frame=30; tm=27900; now=105;'+(mod if name not in ('wrong_alias','wrong_pause_setting') else b'')+b'tick(actor); d.frame=31; tm=27900.2; now=106; tick(actor); assert(shots=='+str(count).encode()+b');assert(views=='+str(0 if name in ('wrong_alias','wrong_pause_setting') else 1).encode()+b');\n'
 L=dll.luaL_newstate();dll.luaL_openlibs(L)
 try:
  rc=dll.luaL_loadbuffer(L,script,len(script),b'@synthetic_visual_observer');require(rc==0,dll.lua_tolstring(L,-1,None));rc=dll.lua_pcall(L,0,0,0);require(rc==0,dll.lua_tolstring(L,-1,None))
 finally:dll.lua_close(L);os.chdir(old)
 evidence=app/'r2_visual_ab.probe';require((not evidence.exists()) if expected is None else expected in evidence.read_text(encoding='ascii'),name);require(not list(case.rglob('*.png')),'mock must never generate image');print(name,'PASS synthetic control, screenshots requested',count)
