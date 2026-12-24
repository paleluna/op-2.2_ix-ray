#!/usr/bin/env python3
"""Read exact active UI creator/binder/inventory and native level binding; stage one standalone-menu guard only, no game/build/live writes."""
from pathlib import Path
import sys,json,hashlib,ctypes,difflib,importlib.util,re
repo,dev,out=map(Path,sys.argv[1:]);src=dev/'gamedata/scripts/ui/ui_mm_opt_creator.script';native=repo/'.local/ixray-source/src/xrGame/level_script.cpp';dll=dev/'bin_ixray_wave14/lua51.dll';sha=lambda b:hashlib.sha256(b).hexdigest();before=src.read_bytes();assert sha(before)=='0d502018b36062641f49e4be4c546c45b6cb4396c6cc3fec1a34f0f1e027fae1'
nl=b'\r\n' if b'\r\n' in before else b'\n';old=b'\t\t\t\t_G.Inventory.need_update = true';new=nl.join((b'\t\t\t\t-- Standalone main menu has no actor inventory yet; its constructor starts dirty.',b'\t\t\t\tif _G.Inventory ~= nil or level.present() then',b'\t\t\t\t\t_G.Inventory.need_update = true',b'\t\t\t\tend'));assert before.count(old)==1 and before.count(b'setter_console_param("g_game_difficulty",param_value)'+nl+old)==1;after=before.replace(old,new,1);assert after.replace(new,old,1)==before
anchors={ 'gamedata/scripts/_g.script':('82f703aaec32582441c11fa4d034e048ab9a13b6ed2891dd804f04a98777729d',['Inventory = nil']), 'gamedata/scripts/binders/bind_actor.script':('35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49',['function actor_binder:required_pre_init()','_G.Inventory = inventory.CInventory()']), 'gamedata/scripts/inventory.script':('3279c67d5b4c4aa21f28e71a09f1dcb3a0b2a6c045b8a3546b2c629a32e0301d',['function CInventory:__init()','self.need_update = true']), 'gamedata/scripts/ui/ui_mm_opt_creator.script':(sha(before),['setter_console_param("g_game_difficulty",param_value)','_G.Inventory.need_update = true'])}
proof={}
for rel,(expected,terms) in anchors.items():
 b=(dev/rel).read_bytes();assert sha(b)==expected;lines=b.decode('cp1251').splitlines();a={s:[i+1 for i,l in enumerate(lines) if s in l] for s in terms};assert all(a.values());proof[rel]={'sha256':expected,'anchors':a}
raw=native.read_bytes();assert sha(raw)=='4f3f309dbde76a458f73bebc89b73f5eb21b955d269b1a746341be656ef18d1f';t=raw.decode('latin1');assert re.search(r'bool is_level_present\(\)\s*\{\s*return \(!!g_pGameLevel\);\s*\}',t) and re.search(r'def\("present",\s*is_level_present\)',t);proof['ixray/src/xrGame/level_script.cpp']={'sha256':sha(raw),'anchors':{'bool is_level_present()':[i+1 for i,l in enumerate(t.splitlines()) if 'bool is_level_present()' in l],'return (!!g_pGameLevel);':[i+1 for i,l in enumerate(t.splitlines()) if 'return (!!g_pGameLevel);' in l],'is_level_present),':[i+1 for i,l in enumerate(t.splitlines()) if 'is_level_present),' in l]}}
orig=Path(__file__).with_name('original_inventory_menu_archive_proof.json');orig=orig if orig.is_file() else out.parent/'original_inventory_menu_archive_proof.json';rows=json.loads(orig.read_text('utf-8'));assert len(rows)==6 and any(x['archive']=='gamedata.dbz_patch' and x['entry']=='scripts/ui/ui_mm_opt_creator.script' and x['sha256']=='f42960466de6c97cd5eec29ce198b39f99ce92d4c1cbe61e8912911fa0f9b37e' and x['anchors']['166']=='_G.Inventory.need_update = true' for x in rows)
# Actual original method wasn't menu-safe under IX-Ray standalone; no global fake, no swallowing errors while a level exists.
s=importlib.util.spec_from_file_location('fixture',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');hm=importlib.util.module_from_spec(s);s.loader.exec_module(hm);hm.compile_only(after,dll)
patch=b''.join(difflib.diff_bytes(difflib.unified_diff,before.splitlines(True),after.splitlines(True),fromfile=b'a/gamedata/scripts/ui/ui_mm_opt_creator.script',tofile=b'b/gamedata/scripts/ui/ui_mm_opt_creator.script'));assert hm.replay(before,patch)==after
# Actual Lua runtime VM for independently extracted two source statements and exact new guard; native world presence modeled explicitly.
def extract(raw):
 txt=raw.decode('cp1251');a=txt.index('setter_console_param("g_game_difficulty",param_value)');end=txt.index('\n\t\t\tend',a);return txt[a:end].replace('\r','')
model='''local level={}
local world=false;local set_calls=0;local set_value;local fail_set=false
function level.present()return world end
local function setter_console_param(k,v)assert(k=="g_game_difficulty");set_calls=set_calls+1;if fail_set then error("native console error")end;set_value=v end
local function old(param_value)
'''+extract(before)+'''\nend
local function new(param_value)
'''+extract(after)+'''\nend
local checked=0
world=false;_G.Inventory=nil;set_calls=0;assert(not pcall(old,"gd_master") and set_calls==1);set_calls=0
assert(pcall(new,"gd_master") and set_calls==1 and set_value=="gd_master" and _G.Inventory==nil);checked=checked+1
world=true;_G.Inventory={need_update=false};set_calls=0;assert(pcall(new,"gd_stalker") and _G.Inventory.need_update==true and set_calls==1);checked=checked+1
world=false;_G.Inventory={need_update=false};set_calls=0;assert(pcall(new,"gd_stalker") and _G.Inventory.need_update==true and set_calls==1);checked=checked+1
world=true;_G.Inventory=nil;set_calls=0;assert(not pcall(new,"gd_stalker") and set_calls==1 and _G.Inventory==nil);checked=checked+1
world=false;_G.Inventory=false;set_calls=0;assert(not pcall(new,"gd_stalker") and set_calls==1 and _G.Inventory==false);checked=checked+1
world=false;_G.Inventory={need_update=false};set_calls=0;fail_set=true;assert(not pcall(new,"gd_stalker") and set_calls==1 and _G.Inventory.need_update==false);checked=checked+1
assert(checked==6);return checked
'''
l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tointeger.argtypes=[ctypes.c_void_p,ctypes.c_int];l.lua_tointeger.restype=ctypes.c_ssize_t;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];state=l.luaL_newstate();assert state
try:
 l.luaL_openlibs(state);b=model.encode('ascii');r=l.luaL_loadbuffer(state,b,len(b),b'@difficulty_guard_model');assert r==0,(r,l.lua_tolstring(state,-1,None));rc=l.lua_pcall(state,0,1,0);assert rc==0,(rc,l.lua_tolstring(state,-1,None));assert l.lua_tointeger(state,-1)==6
finally:l.lua_close(state)
out.mkdir(exist_ok=True,parents=True);(out/'ui_mm_opt_creator.script').write_bytes(after);(out/'op22-menu-difficulty-inventory-guard.patch').write_bytes(patch);(out/'test_extracted_difficulty_guard_model.lua').write_text(model,encoding='ascii',newline='\n');(out/'original_inventory_menu_archive_proof.json').write_bytes(orig.read_bytes())
report={'status':'NARROW_STATIC_STANDALONE_CONTEXT_GUARD_MODEL_PASS_ACTUAL_RETRY_PENDING','file':'gamedata/scripts/ui/ui_mm_opt_creator.script','before_sha256':sha(before),'after_sha256':sha(after),'patch_sha256':sha(patch),'source_contract':proof,'original_archive_manifest_sha':sha(orig.read_bytes()),'original_report':'RUNTIME_TEST_108_WAVE14_DEFAULT_CONTROLS_NATIVE_COMMIT_APPLY_PARTIAL.json','actual_failure':'[string "ui_mm_opt_creator"]:173: attempt to index field Inventory (a nil value), standalone menu with no loaded level; native default commit already persisted exact stock','model':{'old_expected_nil_fail_reproduced':True,'new_controls_pass':6,'native_game_lua_compiler':'PASS','actual_native_UI_execution':'not rerun'},'scope':'Skip dirty flag only when Inventory nil AND native level.present()==false. Original console difficulty setter always first, current real inventory always marked even when no level; anomalous nil with level still original error; invalid false inventory and setter errors still propagate. New native actor CInventory constructor begins dirty. No broad pcall, fake global, native modification or settings rewrite.'}
(out/'GAMEDATA_OPTIONS_DIFFICULTY_INVENTORY_GUARD.json').write_text(json.dumps(report,ensure_ascii=True,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(report,indent=2));assert sha(src.read_bytes())==sha(before)
