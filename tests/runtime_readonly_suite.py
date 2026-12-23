#!/usr/bin/env python3
"""Temporary DEV-only read-only in-world API suite (packet/UUID/visibility/metadata)."""
import argparse,json,re,pathlib,time
from gbox_persistence_probe import atomic,sha,syntax_check,require,repo_root

def atomic_cas_retry(path,before,after):
 for attempt in range(4):
  require(path.read_bytes()==before,'concurrent binder change')
  try:
   atomic(path,after);return
  except PermissionError:
   if attempt==3:raise
   time.sleep(1)

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=pathlib.Path);p.add_argument('--tag',required=True);p.add_argument('--skip-uuid',action='store_true');p.add_argument('--skip-packet',action='store_true');p.add_argument('--armor',action='store_true');p.add_argument('--world-helpers',action='store_true');p.add_argument('--wave9-ui',action='store_true');p.add_argument('--wave10-options',action='store_true');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only');require(re.fullmatch(r'[A-Za-z0-9_-]{1,60}',a.tag),'unsafe tag');r=repo_root();path=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True);require(path.is_relative_to(dev/'gamedata'),'unsafe binder path');base=r/'.local/readonly-suite'/a.tag;meta=base/'meta.json';old=base/'bind_actor.script';current=path.read_bytes()
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8')); original=old.read_bytes();require(m['path']==str(path) and sha(original)==m['before'] and sha(current) in (m['before'],m['after']),'restore hash conflict');atomic_cas_retry(path,current,original);require(path.read_bytes()==original,'restore failed');print('Readonly suite restored exact SHA',m['before']);return
 logfile=f'_appdata_ixray_/op22_suite_{a.tag}.probe';require(not (dev/logfile).exists() and not base.exists(),'tag already used');require(all(x not in current for x in (b'__op22_p_',b'__op22_key_probe_tick',b'op22_actor_events_runtime_probe',b'__op22_chrdiag',b'__op22_suite_tick',b'op22_nvp_runtime')),'foreign probe active');nl=b'\r\n' if b'\r\n' in current else b'\n';f=r/'tests/fixtures';packet=(f/'op22_netpacket_vec3_probe_steps.script').read_text(encoding='ascii').replace('function run(mark)','local function run(mark)',1).replace('function run_independence(mark)','local function run_independence(mark)',1)+'\nreturn run';uuid=(f/'op22_generate_uuid_probe.lua').read_text(encoding='ascii');metadata=(f/'op22_metadata_passive_runtime_probe.lua').read_text(encoding='ascii');spin=(f/'op22_custom_spin_probe.lua').read_text(encoding='ascii');owned=(f/'op22_custom_spin_owned_probe.lua').read_text(encoding='ascii');armor=(f/'op22_armor_ini_runtime_probe.lua').read_text(encoding='ascii') if a.armor else 'return {}';level_name=(f/'op22_alife_level_name_probe.script').read_text(encoding='ascii').replace('function run(mark)','local function run(mark)',1)+'\nreturn run' if a.world_helpers else 'return nil';death_time=(f/'op22_level_death_time_probe.script').read_text(encoding='ascii').replace('function run(mark)','local function run(mark)',1)+'\nreturn run' if a.world_helpers else 'return nil';spawn_id=(f/'op22_spawn_id_runtime_probe.lua').read_text(encoding='ascii') if a.world_helpers else 'return nil';hint=(f/'23-ui-compat-runtime-probe.lua').read_text(encoding='ascii') if a.wave9_ui else 'return nil';plain=(f/'24-pda-plain-button-hidden-probe.lua').read_text(encoding='ascii') if a.wave9_ui else 'return nil';ruck=(f/'op22_ruck_condition_count_probe.script').read_text(encoding='ascii').replace('function run(mark)','local function run(mark)',1)+'\nreturn run' if a.wave9_ui else 'return nil';sort=(r/'patches/native-sort-localization/verify_sort_localization_v2.lua').read_text(encoding='ascii') if a.wave9_ui else 'return nil';options=(f/'32-options-widget-hidden-probe.lua').read_text(encoding='ascii') if a.wave10_options else 'return nil';head=r"""local function __op22_suite_mark(s)
 local f=assert(io.open("@@LOG@@","ab"));f:write(tostring(s).."\n");f:close()
end
local function __op22_suite_packet()
@@PACKET@@
end
local function __op22_suite_uuid()
 local function log(s) __op22_suite_mark(s) end
@@UUID@@
end
local function __op22_suite_meta()
 local function log(s) __op22_suite_mark(s) end
@@META@@
end
local function __op22_suite_spin()
 local function log(s) __op22_suite_mark(s) end
@@SPIN@@
end
local function __op22_suite_spin_owned()
 local function log(s) __op22_suite_mark(s) end
@@OWNED@@
end
local function __op22_suite_armor()
 local function log(s) __op22_suite_mark(s) end
@@ARMOR@@
end
local function __op22_suite_level_name()
@@LEVEL_NAME@@
end
local function __op22_suite_death_time()
@@DEATH_TIME@@
end
local function __op22_suite_spawn_id()
 local function engine_log(s) __op22_suite_mark(s) end
@@SPAWN_ID@@
end
local function __op22_suite_hint()
 local function engine_log(s) __op22_suite_mark(s) end
@@HINT@@
end
local function __op22_suite_plain()
 local function engine_log(s) __op22_suite_mark(s) end
@@PLAIN@@
end
local function __op22_suite_ruck()
@@RUCK@@
end
local function __op22_suite_sort()
@@SORT@@
end
local function __op22_suite_options()
 local function engine_log(s) __op22_suite_mark(s) end
@@OPTIONS@@
end
local __op22_suite_count=0
local function __op22_suite_run(label,fn)
 __op22_suite_mark(label.." BEGIN update="..__op22_suite_count)
 local ok,res=pcall(fn)
 local str_ok,str=pcall(tostring,res)
 __op22_suite_mark(label.." "..(ok and "PASS " or "FAIL ")..(str_ok and str or type(res)))
 return ok
end
local function __op22_suite_tick(actor)
 __op22_suite_count=__op22_suite_count+1
 if __op22_suite_count==1 then __op22_suite_mark("FIRST_ACTOR_UPDATE") end
 if __op22_suite_count==100 then
  if @@SKIP_PACKET@@ then __op22_suite_mark("NET_PACKET SKIP fixture option") else __op22_suite_run("NET_PACKET",function() return __op22_suite_packet()(__op22_suite_mark) end) end
 elseif __op22_suite_count==125 then
  if @@SKIP_UUID@@ then __op22_suite_mark("UUID SKIP fixture option") else
  __op22_suite_run("UUID_FIRST",function() local id=generate_uuid();__op22_suite_mark("UUID return type="..type(id));assert(type(id)=="string" and #id==32);return "length="..#id end)
  end
 elseif __op22_suite_count==150 then
  if not @@SKIP_UUID@@ then __op22_suite_run("UUID",function() return __op22_suite_uuid().check(1024) end) end
 elseif __op22_suite_count==175 then
 __op22_suite_run("VISIBILITY_API",function()
   assert(type(actor.enemy_see_actor)=="function" and type(actor.enemys_see_actor)=="function","visibility API missing")
   for _=1,3 do
    local list=actor:enemys_see_actor();assert(type(list)=="table");local n=0;for _,id in pairs(list) do assert(type(id)=="number");n=n+1 end
    local b=actor:enemy_see_actor();assert(type(b)=="boolean");if b==(n>0) then return "snapshot count="..n end
   end
   error("snapshot changed between separate calls; retry during stable world")
 end)
 elseif __op22_suite_count==200 then
 __op22_suite_run("INVENTORY_ENUM",function()
   assert(inventory_slots.RUCK==16,"legacy ruck enum")
   local belt,ruck,all=0,0,0
   actor:iterate_belt(function(item) assert(item and item:id());belt=belt+1 end)
   actor:iterate_ruck(function(item) assert(item and item:id());ruck=ruck+1 end)
   actor:iterate_inventory(function(_,item) assert(item and item:id());all=all+1;return false end,actor)
   assert(belt+ruck<=all,"count inconsistency")
   return "belt="..belt.." ruck="..ruck.." all="..all
 end)
 elseif __op22_suite_count==225 then
 __op22_suite_run("METADATA",function()
   local result=__op22_suite_meta().run({actor=actor,expect_all=true,invalid_cases=false})
   assert(result.failed==0,"metadata failed="..tostring(result.failed).." pending="..tostring(result.pending))
   return "pass="..tostring(result.passed).." pending="..tostring(result.pending)
 end)
 elseif __op22_suite_count==250 then
 __op22_suite_run("CUSTOM_SPIN",function()
   local s=__op22_suite_spin();local o=__op22_suite_spin_owned();assert(o.run(s));assert(o.run(s));return "2 hidden disposable UI tree passes; actual arrow input pending"
 end)
 elseif __op22_suite_count==275 and @@ARMOR_ENABLED@@ then
 __op22_suite_run("ARMOR_INI",function() return __op22_suite_armor().run_actual(true,false) end)
 elseif __op22_suite_count==300 and @@WORLD_HELPERS@@ then
 __op22_suite_run("SPAWN_LOOKUP",function() local m=__op22_suite_spawn_id();assert(m.run_positive(alife()));assert(m.run_missing(alife()));return "positive and absent sentinel PASS" end)
 elseif __op22_suite_count==325 and @@WORLD_HELPERS@@ then
 __op22_suite_run("ALIFE_LEVEL_NAME",function() return __op22_suite_level_name()(__op22_suite_mark) end)
 elseif __op22_suite_count==350 and @@WORLD_HELPERS@@ then
 __op22_suite_run("LEVEL_DEATH_TIME",function() return __op22_suite_death_time()(__op22_suite_mark) end)
 elseif __op22_suite_count==400 and @@WAVE9_UI@@ then
 __op22_suite_run("HIDDEN_HINT_HUD",function() local m=__op22_suite_hint();assert(m.run_hint_hidden());assert(m.run_hud_hidden("DISPOSABLE_IX_WORLD"));return "actual hidden setters" end)
 elseif __op22_suite_count==425 and @@WAVE9_UI@@ then
 __op22_suite_run("PLAIN_PDA_BUTTON",function() local m=__op22_suite_plain();assert(m.run_hidden());assert(m.run_hidden());return "actual hidden owned UI twice" end)
 elseif __op22_suite_count==450 and @@WAVE9_UI@@ then
 __op22_suite_run("RUCK_CONDITION",function() return __op22_suite_ruck()(__op22_suite_mark) end)
 elseif __op22_suite_count==475 and @@WAVE9_UI@@ then
 __op22_suite_run("SORT_LOCALIZATION",function() return __op22_suite_sort()(__op22_suite_mark) end)
 elseif __op22_suite_count==500 and @@WAVE10_OPTIONS@@ then
 __op22_suite_run("LABEL_CREATOR",function() return __op22_suite_options().label_creator() end)
 elseif __op22_suite_count==525 and @@WAVE10_OPTIONS@@ then
 __op22_suite_run("LABEL_CONTROLS",function() return __op22_suite_options().label_controls() end)
 elseif __op22_suite_count==550 and @@WAVE10_OPTIONS@@ then
 __op22_suite_run("TRACK_CREATOR",function() return __op22_suite_options().track_creator() end)
 elseif __op22_suite_count==575 and @@WAVE10_OPTIONS@@ then
 __op22_suite_run("LIST_SELECTION",function() return __op22_suite_options().list_selection() end)
 elseif __op22_suite_count==600 and @@WAVE10_OPTIONS@@ then
 __op22_suite_run("RENDERER_READONLY",function() return __op22_suite_options().renderer_readonly() end)
 elseif (__op22_suite_count==625 and @@WAVE10_OPTIONS@@) or (__op22_suite_count==500 and @@WAVE9_UI@@ and not @@WAVE10_OPTIONS@@) or ((not @@WAVE9_UI@@) and ((__op22_suite_count==375 and @@WORLD_HELPERS@@) or (__op22_suite_count==300 and not @@WORLD_HELPERS@@))) then
 __op22_suite_mark("SUITE_COMPLETE")
 end
end
""".replace('@@LOG@@',logfile).replace('@@SKIP_UUID@@','true' if a.skip_uuid else 'false').replace('@@SKIP_PACKET@@','true' if a.skip_packet else 'false').replace('@@ARMOR_ENABLED@@','true' if a.armor else 'false').replace('@@PACKET@@',packet).replace('@@UUID@@',uuid).replace('@@META@@',metadata).replace('@@SPIN@@',spin).replace('@@OWNED@@',owned).replace('@@ARMOR@@',armor).replace('@@WORLD_HELPERS@@','true' if a.world_helpers else 'false').replace('@@LEVEL_NAME@@',level_name).replace('@@DEATH_TIME@@',death_time).replace('@@SPAWN_ID@@',spawn_id).replace('@@WAVE9_UI@@','true' if a.wave9_ui else 'false').replace('@@HINT@@',hint).replace('@@PLAIN@@',plain).replace('@@RUCK@@',ruck).replace('@@SORT@@',sort).replace('@@WAVE10_OPTIONS@@','true' if a.wave10_options else 'false').replace('@@OPTIONS@@',options).encode('ascii').replace(b'\n',nl);anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end';require(current.count(anchor)==1,'binder anchor changed');edited=head+current.replace(anchor,anchor[:-3]+b'\t__op22_suite_tick(self.object)'+nl+b'end',1);syntax_check(edited,dev/'bin/xrLua.dll');base.mkdir(parents=True,exist_ok=False);old.write_bytes(current);m={'path':str(path),'before':sha(current),'after':sha(edited)};meta.write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8');require(path.read_bytes()==current,'concurrent binder change');atomic_cas_retry(path,current,edited);require(sha(path.read_bytes())==m['after'],'apply failed');print('Readonly suite installed; Lua syntax verified')
if __name__=='__main__':main()
