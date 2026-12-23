#!/usr/bin/env python3
"""Optional passive dev-only observer for manually played OP-2.2 intro.
Records actual info/task/inventory/story/level state deltas, no gameplay mutation.
Does not start the game, confirm dialogs, grant info/items, teleport, save, or
call quest actions. Apply once with engine stopped; restore after manual tests.
"""
from pathlib import Path
import argparse, ctypes, hashlib, json, os, re, subprocess, tempfile

def require(c,m):
    if not c:raise ValueError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def atomic(path,b):
    with tempfile.NamedTemporaryFile(dir=path.parent,prefix='op22-quest-observer-',suffix='.tmp',delete=False) as t:
        q=Path(t.name);t.write(b)
    try:os.replace(q,path)
    finally:
        if q.exists():q.unlink()
def no_engine():
    output=subprocess.check_output(['tasklist','/FO','CSV','/NH'],encoding='utf-8',errors='replace')
    require(not re.search(r'"(?:xrengine|xr_3da)\.exe"',output,re.I),'An engine is running; close it first')
def syntax_check(blob,dll_path):
    dll=ctypes.CDLL(str(dll_path))
    dll.luaL_newstate.argtypes=[];dll.luaL_newstate.restype=ctypes.c_void_p
    dll.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];dll.luaL_loadbuffer.restype=ctypes.c_int
    dll.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.POINTER(ctypes.c_size_t)];dll.lua_tolstring.restype=ctypes.c_char_p
    dll.lua_close.argtypes=[ctypes.c_void_p];dll.lua_close.restype=None
    state=dll.luaL_newstate();require(state,'luaL_newstate failed')
    try:
        if dll.luaL_loadbuffer(state,blob,len(blob),b'@early_quest_observer.script'):
            raise ValueError(f'Lua syntax error: {dll.lua_tolstring(state,-1,None)!r}')
    finally:dll.lua_close(state)

HEAD=r"""-- Temporary read-only observer. No actor state or quest mutation.
local __op22_qobs = {last=-10000,previous=nil,disabled=false}
local __op22_qobs_flags={
    "x_first_run","global_dialogs","zvezdochet_talk_start","helping_fox",
    "kordon_doctor_dialog_start","peshera_go","arhara_shaxter_start","open_door_sidor",
    "esc_trader_experienced","esc_trader_tutorial_chosen","esc_trader_can_leave",
    "esc_trader_newbie","esc_trader_direct","tutorial_wounded_start",
    "esc_kill_bandits_quest_have","esc_kill_bandits_quest_kill","esc_kill_bandits_quest_done",
    "info_restriction","escape_trader_sidor","tutorial_wounded_give_info",
    "esc_serious_talk","tutorial_end","agroprom_military_case",
    "esc_find_railroad_passage_start","esc_find_railroad_passage_done","save_prohibited","teleport_started"
}
local __op22_qobs_tasks={"storyline_eliminate_gunslinger","esc_flash_task","find_railroad_passage","esc_trader_job","agroprom_get_military_documents"}
local __op22_qobs_items={
    "device_pda","snp_pda1","medkit","wpn_pm","snotvornoe_tele","shaxter_tele","esc_wounded_flash",
    "af_dik_1","af_part_monolit","af_power_3","wpn_usas20","exo_military_outfit","wpn_eagle_mark","af_vyvert_green","karta_peschera"
}
local __op22_qobs_story={1,3,4,6,9,17,91,9999}
local __op22_qobs_named={"esc_zvezdochet","doktor1","escape_trader","esc_wolf","peshera_shaxter","l01_escape_inventory_box_0003"}
local function __op22_qobs_write(lines)
    local f=assert(io.open("@@LOG@@","a"));for _,line in ipairs(lines) do f:write(line.."\n") end;f:close()
end
local function __op22_qobs_state(st)
    if task then
        if st==task.in_progress then return "in_progress" end
        if st==task.completed then return "completed" end
        if st==task.fail then return "fail" end
    end
    return tostring(st)
end
local function __op22_qobs_server(obj)
    if not obj then return "absent" end
    local live=level.object_by_id(obj.id)
    return tostring(obj.id)..":"..obj:section_name()..":"..(live and "client_present" or "server_only")
end
local function __op22_qobs_sample(binder)
    local actor=binder.object
    local obs=__op22_qobs
    local now=time_global()
    if now>=obs.last and now-obs.last<1000 and obs.binder==binder then return end
    obs.last=now
    local lvl=level.name()
    local epoch=obs.binder~=binder or obs.level~=lvl or not obs.previous
    obs.binder=binder;obs.level=lvl
    local kv={};local flags={};local present={};local counts={}
    kv["world.level"]=lvl;kv["world.actor_id"]=tostring(actor:id());kv["world.alive"]=tostring(actor:alive())
    kv["world.talking"]=tostring(actor:is_talking());kv["world.has_input_receiver"]=tostring(level.main_input_receiver()~=nil)
    for _,id in ipairs(__op22_qobs_flags) do
        flags[id]=actor:has_info(id);kv["info."..id]=tostring(flags[id])
    end
    for _,id in ipairs(__op22_qobs_tasks) do
        local q=actor:get_task(id,false);present[id]=q~=nil
        if q then
            local n=q:get_objectives_cnt();local values={}
            -- Root is counted. Never read beyond the actual objective count.
            for i=0,n-1 do local obj=q:get_objective(i);values[#values+1]=tostring(i)..":"..(obj and __op22_qobs_state(obj:get_state()) or "missing") end
            kv["task."..id]="present objectives="..n.." ["..table.concat(values,",").."]"
        else kv["task."..id]="absent" end
    end
    for _,section in ipairs(__op22_qobs_items) do counts[section]=0 end
    actor:iterate_inventory(function(dummy,item)
        local section=item:section();if counts[section]~=nil then counts[section]=counts[section]+1 end
        return false -- IX continues iteration on false; absolutely no mutation.
    end,actor)
    for _,section in ipairs(__op22_qobs_items) do kv["item."..section]=tostring(counts[section]) end
    local stories={}
    for _,id in ipairs(__op22_qobs_story) do
        local obj=story_object(id);stories[id]=obj;kv["story."..id]=__op22_qobs_server(obj)
    end
    for _,name in ipairs(__op22_qobs_named) do kv["npc_or_object."..name]=__op22_qobs_server(server_object(name)) end
    local function spot(sid,spot_type)
        local obj=stories[sid];return obj and tostring(level.map_has_object_spot(obj.id,spot_type)) or "no_story_object"
    end
    kv["map.wolf_green"]=spot(6,"green_location")
    kv["map.trader_blue"]=spot(3,"blue_location")
    kv["map.garbage_transition"]=spot(91,"level_changer1")
    -- Evidence milestones are observations, not proof of actual UI rendering.
    kv["milestone.first_quest_snapshot"]=tostring(flags.zvezdochet_talk_start and present.storyline_eliminate_gunslinger)
    kv["milestone.doctor_item_snapshot"]=tostring(flags.helping_fox and counts.snotvornoe_tele>0)
    kv["milestone.peshera_entry_snapshot"]=tostring(flags.peshera_go and lvl=="peshera")
    kv["milestone.miner_handin_snapshot"]=tostring(flags.arhara_shaxter_start)
    kv["milestone.sidor_door_unlocked_snapshot"]=tostring(flags.open_door_sidor)
    kv["milestone.wolf_quest_snapshot"]=tostring(flags.tutorial_wounded_start and present.esc_flash_task)
    kv["milestone.garbage_gate_expected_closed"]=tostring(flags.x_first_run and not flags.agroprom_military_case and not stories[91])
    kv["milestone.garbage_gate_unlocked_snapshot"]=tostring(flags.agroprom_military_case and stories[91]~=nil)
    local keys={};for k in pairs(kv) do keys[#keys+1]=k end;table.sort(keys)
    local lines={}
    local prefix="t="..now.." level="..lvl.." "
    if epoch then lines[#lines+1]=prefix.."EPOCH_START full snapshot (new binder or level)" end
    for _,k in ipairs(keys) do
        local old=obs.previous and obs.previous[k]
        if epoch or old~=kv[k] then lines[#lines+1]=prefix..(epoch and "SNAPSHOT " or "CHANGE ")..k.."="..kv[k]..(not epoch and " old="..tostring(old) or "") end
    end
    obs.previous=kv
    if #lines>0 then __op22_qobs_write(lines) end
end
local function __op22_qobs_tick(binder)
    if __op22_qobs.disabled then return end
    local ok,err=pcall(__op22_qobs_sample,binder)
    if not ok then
        -- Observer must not abort the real actor update or interfere with play.
        __op22_qobs.disabled=true
        pcall(__op22_qobs_write,{"OBSERVER_ERROR disabled: "..tostring(err)})
    end
end
"""
def edit(original,log):
    nl=b'\r\n' if b'\r\n' in original else b'\n'
    anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end'
    require(original.count(anchor)==1,'Expected one clean actor update anchor; restore other probes first')
    require(b'__op22_qobs' not in original,'Observer already installed')
    head=HEAD.replace('@@LOG@@',log).encode('ascii').replace(b'\n',nl)
    return head+nl+original.replace(anchor,anchor[:-3]+b'\t__op22_qobs_tick(self)'+nl+b'end',1)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--tag',required=True)
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');g.add_argument('--report',action='store_true');a=p.parse_args()
    dev=a.game_root.resolve(strict=True);require(dev.is_dir() and dev.name.casefold().endswith(' dev'),'DEV copy required')
    require(re.fullmatch(r'[A-Za-z0-9_-]{1,48}',a.tag),'Unique safe tag required')
    gd=(dev/'gamedata').resolve(strict=True);app=(dev/'_appdata_ixray_').resolve(strict=True)
    require(gd.is_relative_to(dev) and app.is_relative_to(dev),'Unsafe DEV paths')
    path=(gd/'scripts/binders/bind_actor.script').resolve(strict=True);require(path.is_relative_to(gd),'Unsafe binder path')
    repo=next(x for x in Path(__file__).resolve().parents if x.name=='op-2.2_ix-ray' and (x/'.local').is_dir())
    base=(repo/'.local/early-quest-observer'/a.tag).resolve();require(base.is_relative_to(repo/'.local'),'Unsafe backup path')
    old=base/path.name;meta=base/'hashes.json';log=app/f'op22_quest_{a.tag}.observe';current=path.read_bytes()
    if a.report:
        require(log.is_file(),'No observations yet');text=log.read_text(encoding='ascii',errors='replace');print(text)
        print('OBSERVATION_ONLY: no automatic gameplay PASS/FAIL or completed storyline claim.');return
    if a.restore:
        no_engine();m=json.loads(meta.read_text(encoding='utf-8'));orig=old.read_bytes()
        require(m['path']==str(path) and sha(orig)==m['before'] and sha(current) in (m['before'],m['after']),'Restore hash/path mismatch: refuse overwrite')
        if current!=orig:atomic(path,orig)
        require(sha(path.read_bytes())==m['before'],'Restore check failed');print('Restored original binder SHA256',m['before']);return
    require(not log.exists(),'Existing log; choose a fresh tag for different observation session')
    relative=log.relative_to(dev).as_posix();gen=edit(current,relative);syntax_check(gen,dev/'bin/xrLua.dll');print('Lua syntax OK; before',sha(current),'after',sha(gen))
    if a.dry_run:
        print('DRY_RUN_OK (no files changed, game not launched)');return
    no_engine();require(not old.exists() and not meta.exists(),'Existing backup; fresh tag needed')
    base.mkdir(parents=True,exist_ok=True);old.write_bytes(current);m={'path':str(path),'before':sha(current),'after':sha(gen),'tag':a.tag,'log':str(log)}
    meta.write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8')
    require(sha(path.read_bytes())==m['before'],'Binder concurrently changed before apply');atomic(path,gen);require(sha(path.read_bytes())==m['after'],'Apply check failed')
    print('Passive observer installed. Play manually; no automatic quest actions. Restore after stopping game.')
if __name__=='__main__':main()
