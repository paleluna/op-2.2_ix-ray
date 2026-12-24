from pathlib import Path
import sys,ctypes,hashlib,os,re,json,xml.etree.ElementTree as ET
R,D,S=map(Path,sys.argv[1:]); sha=lambda b:hashlib.sha256(b).hexdigest(); pos=(S/'ui_mm_opt_creator.after.script').read_bytes(); assert sha(pos)=='fa06497f1937760b77a31ac33dd7be787513764b9074033ba11ccc57bfede2f7'
lib=D/'bin_ixray_wave17/lua51.dll'; assert sha(lib.read_bytes())=='09fd13282c381f5b9afae3debb986474656d466006c80591e9da251f0ddcc47c';dll_dir=os.add_dll_directory(str(lib.parent));lua=ctypes.CDLL(str(lib));
lua.luaL_newstate.restype=ctypes.c_void_p;lua.luaL_openlibs.argtypes=[ctypes.c_void_p];lua.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];lua.luaL_loadbuffer.restype=ctypes.c_int;lua.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];lua.lua_pcall.restype=ctypes.c_int;lua.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];lua.lua_tolstring.restype=ctypes.c_char_p;lua.lua_close.argtypes=[ctypes.c_void_p]
def run(code,name,execute):
 L=lua.luaL_newstate();assert L
 try:
  lua.luaL_openlibs(L); rc=lua.luaL_loadbuffer(L,code,len(code),name.encode());assert rc==0,(name,lua.lua_tolstring(L,-1,None))
  if execute:
   rc=lua.lua_pcall(L,0,0,0);assert rc==0,(name,lua.lua_tolstring(L,-1,None))
 finally: lua.lua_close(L)
run(pos,'@actual_ui_mm_opt_creator_fallback',False)
def between(a,b):
 i=pos.index(a);j=pos.index(b,i+len(a));return pos[i:j]
getters=between(b'function getter_console_param(',b'local amk_radio_hud_emul=')
rows=between(b'        -- OP22 quick HUD fallback rows:',b'        -- OP22 end quick HUD fallback rows.')
check=between(b'\t\t\tlocal available=true',b'\t\t\tif node_data["etype"]=="check"')
methods=pos[pos.index(b'function COptCreator:save_values()'):]
# Pure Lua extracted descriptor/availability/real generic load/save/cancel methods.
# Only native console values and native widgets are represented as model doubles;
# no game runtime or UI claims.
model=b'''COptCreator={}
local function log(...) end
local values={hud_qs_panel_visible="on",hud_qsp_empty_slot_visible="on",hud_qspanel_anim_time="2000"}
local writes={}
console={get_string=function(self,k) return values[k] end,execute=function(self,cmd)
    local k,v=string.match(cmd,"^(%S+) (.+)$"); assert(k and values[k]~=nil); values[k]=v; writes[#writes+1]=cmd
end}
'''+getters+b'\nlocal rows={\n'+rows+b'\n}\nlocal function is_available(node_data)\n'+check+b'\nreturn available end\n'+methods+b'''
assert(#rows==3)
local before={etype="text"};local after={etype="button"};local all={before,rows[1],rows[2],rows[3],after}
get_multihuds=nil
local v=op22_visible_option_nodes(all);assert(#v==5 and v[1]==before and v[2]==rows[1] and v[5]==after)
get_multihuds=function() return {enabled=function() return true end} end
v=op22_visible_option_nodes(all);assert(#v==2 and v[1]==before and v[2]==after)
get_multihuds=function() return {enabled=function() return false end} end
assert(#op22_visible_option_nodes(all)==5)
get_multihuds=function() return nil end
assert(#op22_visible_option_nodes(all)==5)
get_multihuds=nil
local function track_widget()
    return {SetType=function(self,v) self.floating=v end,SetMaxValue=function(self,v) self.maximum=v end,SetMinValue=function(self,v) self.minimum=v end,SetStep=function(self,v) self.step=v end,SetValue=function(self,v) self.value=v end,GetValue=function(self) return self.value end}
end
local function widget(row)
    if row.etype=="track" then return track_widget() end
    return {SetCheck=function(self,v) self.value=v end,GetCheck=function(self) return self.value end}
end
local function create_node(row)
    local node={op22_unavailable=not is_available(row),ui=widget(row),load=row.load,save=row.save,etype=row.etype,name=row.name}
    if row.fill then row.fill(nil,node.ui) end
    return node
end
local function create_creator()
    local c={nodes={}};for i,r in ipairs(rows) do c.nodes[i]=create_node(r) end;return c
end
local c=create_creator();COptCreator.load_values(c)
assert(c.nodes[1].ui.value==true and c.nodes[2].ui.value==true and c.nodes[3].ui.value==2000)
local t=c.nodes[3].ui;assert(t.floating==false and t.minimum==0 and t.maximum==8000 and t.step==1)
-- Change only UI-local values, cancel must never call console execution.
c.nodes[1].ui.value=false;c.nodes[2].ui.value=false;t.value=8000;COptCreator.cancel_values(c)
assert(#writes==0 and values.hud_qs_panel_visible=="on" and values.hud_qspanel_anim_time=="2000")
COptCreator.load_values(c);assert(c.nodes[1].ui.value and t.value==2000)
-- Apply exact three commands through actual generic save method, order does not matter.
c.nodes[1].ui.value=false;c.nodes[2].ui.value=false;t.value=8000;COptCreator.save_values(c)
assert(#writes==3 and values.hud_qs_panel_visible=="off" and values.hud_qsp_empty_slot_visible=="off" and values.hud_qspanel_anim_time=="8000")
COptCreator.load_values(c);assert(not c.nodes[1].ui.value and not c.nodes[2].ui.value and t.value==8000)
t.value=0;COptCreator.save_values(c);assert(values.hud_qspanel_anim_time=="0")
-- A missing command does not create a false/zero setting or issue any command.
for _,row in ipairs(rows) do assert(is_available(row)) end
values.hud_qspanel_anim_time=nil;c=create_creator();assert(c.nodes[3].op22_unavailable);COptCreator.load_values(c);assert(c.nodes[3].ui.value==nil)
writes={};COptCreator.save_values(c);assert(#writes==2 and values.hud_qspanel_anim_time==nil)
values.hud_qs_panel_visible=nil;values.hud_qsp_empty_slot_visible=nil;c=create_creator();COptCreator.load_values(c);writes={};COptCreator.save_values(c);assert(#writes==0)
'''
run(model,'@exact_extracted_hud_settings_model',True)
A=D/'_op22_wave17_candidate_configs_a01'; labels=['ui_mm_qs_panel_visible','ui_mm_qsp_empty_visible','ui_mm_qsp_anim_time'];locales={}
for lang in ['rus','eng']:
 matches={k:[] for k in labels}
 for p in (A/'text'/lang).glob('*.xml'):
  try: root=ET.parse(p).getroot()
  except ET.ParseError: continue
  for e in root.findall('string'):
   if e.get('id') in matches:matches[e.get('id')].append((p.name,e.findtext('text')))
 assert all(len(v)==1 and v[0][1] for v in matches.values()),matches
 locales[lang]={k:v[0][0] for k,v in matches.items()}
print(json.dumps({'status':'actual_wave17_luajit_syntax_and_extracted_model_pass_not_runtime','lua_dll_sha256':sha(lib.read_bytes()),'source_sha256':sha(pos),'exact_original_labels':locales,'checks':['full-script syntax','profile missing/nil/disabled -> three rows','real enabled profile -> no fallback rows and other controls unchanged','native command status read','integer slider 0..8000 step1','cancel no writes','apply 3 exact commands','reload current values','0 and 8000 accepted model','missing individual/all console commands skip loads/saves']},indent=2))
