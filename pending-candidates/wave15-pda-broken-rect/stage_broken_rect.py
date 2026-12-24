#!/usr/bin/env python3
"""Read exact live paired PDA source, stage single Lua API shape adaptation offline; native Lua compiler and extracted VM model, no game/build."""
from pathlib import Path
import hashlib, json, difflib, sys, importlib.util, re, ctypes, math, struct
repo,dev,out=map(Path,sys.argv[1:]);src=dev/'gamedata/scripts/pda_addons.script';native=repo/'.local/ixray-source/src';dll=dev/'bin_ixray_wave14/lua51.dll';sha=lambda b:hashlib.sha256(b).hexdigest();before=src.read_bytes();assert sha(before)=='7e7a8a1d4d44f86de342797e057c39576527615afcf1176faa5280c59740cb1d'
nl=b'\r\n' if b'\r\n' in before else b'\n';old=b'\t\tself.bsod:SetOriginalRect(0,0,w,h)';new=nl.join((b'\t\tlocal original_rect=Frect()',b'\t\toriginal_rect:set(0,0,w,h)',b'\t\tself.bsod:SetOriginalRect(original_rect)'));assert before.count(old)==1;after=before.replace(old,new,1);assert after.replace(new,old,1)==before
# Native exact source contract; no rounding. One actual Frect pointer only; Frect setters are four floats.
anchors={ 'xrUI/Widgets/UIStatic_script.cpp':['.def("SetOriginalRect",','&CUIStatic::SetTextureRect_script)'], 'xrUI/Widgets/UIStatic.h':['SetTextureRect_script\t(Frect* pr)','m_UIStaticItem.SetTextureRect(*pr);'], 'xrScripts/exports/script_fvector_script.cpp':['class_<Frect>("Frect")','(Frect & (Frect::*)(float,float,float,float))(&Frect::set)'], 'xrCore/_rect.h':['SelfRef\tset(const T _x1, const T _y1, const T _x2, const T _y2)']}
proof={}
for rel,need in anchors.items():
 b=(native/rel).read_bytes();lines=b.decode('latin1').splitlines();a={s:[i+1 for i,l in enumerate(lines) if s in l] for s in need};assert all(a.values()),(rel,a);proof[rel]={'sha256':sha(b),'anchors':a}
ui=(native/'xrUI/Widgets/UIStatic_script.cpp').read_text('latin1');assert re.search(r'\.def\("SetOriginalRect",\s*&CUIStatic::SetTextureRect_script\)',ui)
# Exact original OP formula and arity retained in prior lifecycle patch preimage; check its authored source provenance.
prior=repo/'pending-candidates/wave12-pda-addon-lifecycle/op22-gamedata-pda-addon-lifecycle.patch';raw=prior.read_bytes();assert b'-\t\tself.bsod:SetOriginalRect(0, 0, w, h)' in raw and b'-\t\tlocal h = (w*696/974) *k' in raw
# Actual fatal numeric value equals original aspect calculation for actual 1920x1200 screenshots.
actual_h=(1920*696/974)*((1024/768)/(1920/1200));assert abs(actual_h-1143.3264887064)<1e-10
h=importlib.util.spec_from_file_location('fixture',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');hm=importlib.util.module_from_spec(h);h.loader.exec_module(hm);hm.compile_only(after,dll)
# Independent Lua VM shape-model, runs extracted current broken rectangle block before and after.
def snippet(b):
 s=b.decode('latin1');return s[s.index('local k=(1024/768)'):s.index('self.bsod:SetStretchTexture(true)')+len('self.bsod:SetStretchTexture(true)')]
model='''local failures,passes=0,0
local function Frect()
 local r={is_rect=true};function r:set(a,b,c,d)self.x1=a;self.y1=b;self.x2=c;self.y2=d;return self end;return r
end
local function CUIStatic()
 local w={};function w:Init(...)end;function w:SetAutoDelete(...)end;function w:InitTexture(...)end;function w:SetStretchTexture(...)end
 function w:SetOriginalRect(...)
  assert(select('#',...)==1,"native API requires exactly one Frect argument")
  local r=...;assert(type(r)=="table" and r.is_rect);self.rect=r
 end;return w
end
local function old(screen,self)
''' + snippet(before)+'''\nend
local function new(screen,self)
'''+snippet(after)+'''\nend
for _,dims in ipairs({{1920,1200},{1920,1080},{1600,1200},{3440,1440}}) do
 local screen={width=dims[1],height=dims[2]};local a,b={},{}
 assert(not pcall(old,screen,a));failures=failures+1
 assert(pcall(new,screen,b));local r=b.bsod.rect
 local expected=(1920*696/974)*((1024/768)/(screen.width/screen.height))
 assert(r.x1==0 and r.y1==0 and r.x2==1920 and math.abs(r.y2-expected)<1e-10);passes=passes+1
end
assert(failures==4 and passes==4)
return failures,passes
'''
l=ctypes.CDLL(str(dll));l.luaL_newstate.restype=ctypes.c_void_p;l.luaL_openlibs.argtypes=[ctypes.c_void_p];l.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];l.luaL_loadbuffer.restype=ctypes.c_int;l.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];l.lua_pcall.restype=ctypes.c_int;l.lua_tointeger.argtypes=[ctypes.c_void_p,ctypes.c_int];l.lua_tointeger.restype=ctypes.c_ptrdiff_t if hasattr(ctypes,'c_ptrdiff_t')else ctypes.c_ssize_t;l.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];l.lua_tolstring.restype=ctypes.c_char_p;l.lua_close.argtypes=[ctypes.c_void_p];s=l.luaL_newstate();assert s
try:
 l.luaL_openlibs(s);b=model.encode('ascii');assert l.luaL_loadbuffer(s,b,len(b),b'@pda_rect_model')==0;rc=l.lua_pcall(s,0,2,0);assert rc==0,(rc,l.lua_tolstring(s,-1,None));assert (l.lua_tointeger(s,-2),l.lua_tointeger(s,-1))==(4,4)
finally:l.lua_close(s)
# Unified diff exact byte replay through earlier project helper.
patch=b''.join(difflib.diff_bytes(difflib.unified_diff,before.splitlines(True),after.splitlines(True),fromfile=b'a/gamedata/scripts/pda_addons.script',tofile=b'b/gamedata/scripts/pda_addons.script'))
assert hm.replay(before,patch)==after
out.mkdir(exist_ok=True,parents=True);(out/'pda_addons.script').write_bytes(after);(out/'op22-pda-broken-rect.patch').write_bytes(patch);(out/'test_extracted_rect_model.lua').write_text(model,encoding='ascii',newline='\n')
point={'width':1920,'height':1200,'computed_original_height':actual_h,'float32_native_height':struct.unpack('f',struct.pack('f',actual_h))[0]}
result={'status':'STATIC_BINDING_MISMATCH_PROVEN_NARROW_LUA_CANDIDATE_ACTUAL_RUNTIME_PENDING','file':'gamedata/scripts/pda_addons.script','before_sha256':sha(before),'after_sha256':sha(after),'patch_sha256':sha(patch),'native_sources':proof,'prior_original_formula_patch_sha256':sha(raw),'original_report':'RUNTIME_TEST_102_WAVE14_BROKEN_PDA_NATIVE_OPEN_FATAL.json','actual_fatal_value':1143.3264887064,'actual_calculation':point,'model':{'old_expected_shape_rejected':4,'new_rect_shape_accepted':4,'actual_game_lua_compiler':'PASS','actual_native_UI_execution':'not run'},'scope':'Single PDA broken branch passes native Frect pointer; retains original aspect formula, rectangle boundaries, native original normal branch and lifecycle behavior. No generic binding change, rounding, texture replacement or story flags.'}
(out/'GAMEDATA_PDA_BROKEN_RECT.json').write_text(json.dumps(result,ensure_ascii=True,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,indent=2));assert sha(src.read_bytes())==sha(before)
