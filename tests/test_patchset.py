#!/usr/bin/env python3
"""Read-only game input, run Lua 5.1 syntax and mocked adapter unit checks in repo."""
from pathlib import Path
import argparse, ctypes, hashlib, json, os, re, sys, time
ROOT=Path(__file__).resolve().parents[1]
OVERLAY=ROOT/".local"/"overlay"
REPORTS=ROOT/".local"/"reports"
def digest(b):return hashlib.sha256(b).hexdigest()
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--game-root",required=True,type=Path)
 a=ap.parse_args();g=a.game_root.resolve()
 if not g.name.endswith("dev"):raise ValueError("Specify dev copy")
 man=json.loads((ROOT/"patches"/"PATCHSET.json").read_text(encoding="utf-8"))
 checks=[];originals={}
 backup=ROOT/".local"/"patch-backup"/man["patch_sha256"]
 for row in man["files"]:
  current=(g/row["file"]).read_bytes();after=(OVERLAY/row["file"]).read_bytes()
  if digest(current)==row["before_sha256"]:before=current
  elif digest(current)==row["after_sha256"]:before=(backup/row["file"]).read_bytes()
  else:raise ValueError("Unrecognized game file: "+row["file"])
  assert digest(before)==row["before_sha256"],"game source/backup has changed"
  originals[row["file"]]=before
  assert digest(after)==row["after_sha256"],"overlay has changed"
  checks.append("source+overlay hash: "+row["file"])
 dll=g/"bin_ixray"/"lua51.dll"
 if not dll.is_file():raise FileNotFoundError("IX-Ray Lua 5.1 runtime unavailable")
 # Load only the Lua language DLL, never xrEngine/game executable or game DLLs.
 with os.add_dll_directory(str(dll.parent)):
  api=ctypes.CDLL(str(dll))
  api.luaL_newstate.restype=ctypes.c_void_p
  api.luaL_openlibs.argtypes=[ctypes.c_void_p]
  api.lua_close.argtypes=[ctypes.c_void_p]
  api.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];api.luaL_loadbuffer.restype=ctypes.c_int
  api.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];api.lua_pcall.restype=ctypes.c_int
  api.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];api.lua_tolstring.restype=ctypes.c_char_p
  api.lua_settop.argtypes=[ctypes.c_void_p,ctypes.c_int]
  L=api.luaL_newstate();assert L
  def load(b,name,run=False):
   code=api.luaL_loadbuffer(L,b,len(b),name.encode("ascii"))
   if code: raise RuntimeError(f"{name}: {api.lua_tolstring(L,-1,None)}")
   if run:
    code=api.lua_pcall(L,0,0,0)
    if code:raise RuntimeError(f"{name}: {api.lua_tolstring(L,-1,None)}")
   api.lua_settop(L,0)
  try:
   api.luaL_openlibs(L)
   for row in man["files"]:
    if row["file"].endswith(".script"):
     load((OVERLAY/row["file"]).read_bytes(),row["file"])
     checks.append("Lua 5.1 syntax: "+row["file"])
   b=(OVERLAY/"gamedata/scripts/op22_compat.script").read_bytes()
   load(b,"op22_compat",True)
   stub=b"""local calls, events, writes = {}, {}, {}
function SemiLog(msg) events[#events+1]=msg end
local ini = {}
function ini:set_readonly(v) assert(v==false) end
function ini:set_override_names(v) assert(v==true) end
function ini:w_string(section,key,value,comment)
    assert(section=="params" and key=="test" and value=="42" and comment=="")
    writes[#writes+1]=value
end
function ini:save_as(name) assert(type(name)=="string" and name=="");return true end
function ini_file(name) assert(name=="op22_params.ltx"); return ini end
assert(param_set("test",42)==true and #writes==1)
local binder={object={}}
function binder.object:set_callback(id,func,owner) calls[id]=func and {func,owner} or nil end
function binder:on_keyboard_press(k,a) assert(k==17 and a==83);events[#events+1]="press" end
function binder:on_keyboard_release(k,a) assert(k==17 and a==83);events[#events+1]="release" end
function dik_to_bind(k) assert(k==17);return 83 end
callback={key_press=10,key_release=11}
bind_keyboard_events(binder)
assert(calls[10] and calls[11] and calls[10][2]==binder and calls[11][2]==binder)
calls[10][1](binder,17);calls[11][1](binder,17)
assert(events[#events-1]=="press" and events[#events]=="release")
unbind_keyboard_events(binder)
assert(calls[10]==nil and calls[11]==nil)
unbind_keyboard_events(binder)
callback={on_keyboard_press=21,on_keyboard_release=22,key_press=10,key_release=11}
bind_keyboard_events(binder)
assert(calls[21][1]==binder.on_keyboard_press and calls[22][1]==binder.on_keyboard_release)
assert(calls[10]==nil and calls[11]==nil)
calls[21][1](binder,17,83);calls[22][1](binder,17,83)
unbind_keyboard_events(binder)
assert(calls[21]==nil and calls[22]==nil)
callback={}
bind_keyboard_events(binder)
assert(binder._op22_key_press==nil and binder._op22_key_release==nil)
"""
   load(stub,"mock_param_and_keyboard",True)
   checks.append("mock INI save_as empty string keeps existing filename contract")
   checks.append("mock IX and native OP keyboard bindings, bound action, cleanup, missing callbacks")
   # Execute exact edited two lines with a mock packet; native C++ consumes four vec3 (48 bytes).
   raw=(OVERLAY/"gamedata/scripts/binders/bind_ggun.script").read_bytes()
   m=re.search(rb"local box = matrix\(\)\s+pac:r_matrix\(box\)",raw);assert m
   unit=b"""local cursor=0
local pac={}
function matrix() return {tag="Fmatrix"} end
function pac:r_matrix(m) assert(m.tag=="Fmatrix");cursor=cursor+48 end
"""+m.group(0)+b"\nassert(cursor==48 and box.tag=='Fmatrix')"
   load(unit,"mock_matrix",True);checks.append("mock r_matrix out-object integration (48-byte expectation from IX source)")
  finally:api.lua_close(L)
 # Ensure all 17 exact override headers disabled and unrelated active headers unchanged.
 p="gamedata/configs/mod_system_ixray.ltx";before=originals[p];after=(OVERLAY/p).read_bytes()
 active=lambda b:re.findall(rb"(?m)^\s*!\[([^\]]+)\]",b)
 from collections import Counter
 import importlib.util
 spec=importlib.util.spec_from_file_location("prep",ROOT/"tools"/"prepare_patchset.py");prep=importlib.util.module_from_spec(spec);spec.loader.exec_module(prep)
 removed=Counter(active(before))-Counter(active(after));assert sum(removed.values())==17 and {k.decode("ascii") for k in removed}==prep.MISSING
 assert not (Counter(active(after))-Counter(active(before)))
 checks.append("17 missing-base override blocks disabled; all unrelated override headers unchanged")
 REPORTS.mkdir(parents=True,exist_ok=True)
 report={"timestamp_utc":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime()),"checks":checks,"passed":len(checks),"runtime":"Lua 5.1 language DLL only, no game executable","scope":"mock/unit tests and byte-level checks; no game runtime or PDB build verified"}
 (REPORTS/"patch-tests.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
 print(json.dumps(report,indent=2))
if __name__=="__main__":main()

