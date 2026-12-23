#!/usr/bin/env python3
"""Guarded OP22 D_NVP runtime probe for a fresh/disposable DEV game.

--mode spawn: four genuine existing sections, no config override, no slot moves,
no changes to any pre-existing device. --mode equip: optional separate temporary
DLTX override for nv_bad pickup onto EMPTY physical slot 13 only. Exercises
real Lua PNV view availability/activation and native logical NV status. Never
launches the game, never saves, and does not claim old OP save ABI or rendered
pixels. Stop the game before apply/restore; start a fresh disposable world.
"""
from pathlib import Path
import argparse
import ctypes
import hashlib
import json
import os
import re
import tempfile


REL = Path("gamedata/scripts/binders/bind_actor.script")
SECTIONS = ("nv_bad", "nv_good", "nv_bast", "device_nvp_kat_eye")
FIXTURE = b"; OP22 disposable PNV runtime fixture -- remove via --restore\r\n![nv_bad]\r\ndefault_to_ruck = false\r\n"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def atomic(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix="op22-nvp-", suffix=".tmp", delete=False) as f:
        temp = Path(f.name)
        f.write(data)
    try:
        os.replace(temp, path)
    finally:
        if temp.exists():
            temp.unlink()


def write_new(path, data):
    with path.open("xb") as f:
        f.write(data)


def repo_root():
    for parent in Path(__file__).resolve().parents:
        if parent.name == "op-2.2_ix-ray" and (parent / "tests").is_dir() and (parent / ".local").is_dir():
            return parent
    raise ValueError("Run from project tests or staged directory")


def syntax_check(source, dll_path):
    """Compile only in a fresh Lua state: no libs opened, no lua_pcall."""
    dll = ctypes.CDLL(str(dll_path))
    dll.luaL_newstate.argtypes = []
    dll.luaL_newstate.restype = ctypes.c_void_p
    dll.luaL_loadbuffer.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p]
    dll.luaL_loadbuffer.restype = ctypes.c_int
    dll.lua_tolstring.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.POINTER(ctypes.c_size_t)]
    dll.lua_tolstring.restype = ctypes.c_char_p
    dll.lua_close.argtypes = [ctypes.c_void_p]
    state = dll.luaL_newstate()
    require(state, "luaL_newstate failed")
    try:
        result = dll.luaL_loadbuffer(state, source, len(source), b"@op22_nvp_runtime_probe.script")
        if result:
            raise ValueError(f"Lua syntax error: {dll.lua_tolstring(state, -1, None)!r}")
    finally:
        dll.lua_close(state)


HEAD = r"""local __op22_nvp_probe = {
    mode="@@MODE@@", count=0, step="wait", deadline=0, index=0, done=false,
    sections={"nv_bad","nv_good","nv_bast","device_nvp_kat_eye"},
    profiles={
        nv_bad="effector_nightvision_exo", nv_good="effector_nightvision_good",
        nv_bast="effector_nightvision_bast", device_nvp_kat_eye="effector_nightvision_kat_eye"
    },
    baseline=nil, baseline_active=nil, baseline_view=nil, pending=nil, fixture_id=nil
}
local function __op22_nvp_mark(s)
    local f=assert(io.open("@@LOG@@","a")); f:write(s.."\n"); f:close()
end
local function __op22_nvp_check(ok, message)
    if not ok then
        __op22_nvp_mark("FAIL "..message)
        error("OP22 NVP PROBE: "..message)
    end
end
local function __op22_nvp_kind(x)
    local ok,info=pcall(class_info,x)
    if ok and info then return tostring(info.name) end
    return "unavailable"
end
local function __op22_nvp_slot(actor,slot)
    local item=actor:item_in_slot(slot)
    return item and item:id() or -1
end
local function __op22_nvp_view(actor)
    local view=actor:get_current_pnv()
    if not view then return nil end
    __op22_nvp_check(__op22_nvp_kind(view)=="CNightVisionDevice","unexpected PNV Lua view type")
    __op22_nvp_check(type(view.enabled)=="boolean" and type(view.active)=="boolean","PNV properties not boolean")
    __op22_nvp_check(type(view:section())=="string" and view:section()~="","PNV section() missing")
    return view
end
local function __op22_nvp_snapshot_view(actor)
    local view=__op22_nvp_view(actor)
    if not view then return false end
    return {section=view:section(),enabled=view.enabled,active=view.active}
end
local function __op22_nvp_same_view(actor)
    local expected=__op22_nvp_probe.baseline_view
    local actual=__op22_nvp_snapshot_view(actor)
    if not expected or not actual then
        __op22_nvp_check(expected==actual,"baseline selected PNV changed")
    else
        __op22_nvp_check(expected.section==actual.section and expected.enabled==actual.enabled
            and expected.active==actual.active,"pre-existing PNV state changed")
    end
end
local function __op22_nvp_check_slots(actor,fixture_id)
    local p=__op22_nvp_probe
    -- All physical slots 1..26 are observed. Only opt-in empty slot13 may change.
    for slot=1,26 do
        local expected=p.baseline[slot]
        if fixture_id and slot==13 then
            __op22_nvp_check(expected==-1,"fixture may only occupy originally empty slot13")
            expected=fixture_id
        end
        local actual=__op22_nvp_slot(actor,slot)
        __op22_nvp_check(actual==expected,
            "slot "..slot.." changed expected="..expected.." actual="..actual)
    end
    __op22_nvp_check(actor:active_slot()==p.baseline_active,"active slot changed")
end
local function __op22_nvp_validate_config(section, equip)
    local ini=system_ini()
    __op22_nvp_check(ini:section_exist(section),"missing existing PNV config "..section)
    local class=ini:r_string(section,"class"):gsub("%s+",""):upper()
    __op22_nvp_check(class=="D_NVP","wrong config class "..section.." "..class)
    __op22_nvp_check(ini:r_u32(section,"slot")==12,"wrong configured slot "..section)
    local effect=ini:r_string(section,"night_vision_effector")
    __op22_nvp_check(effect==__op22_nvp_probe.profiles[section] and ini:section_exist(effect),
        "wrong/missing original effector "..section)
    if equip then
        __op22_nvp_check(ini:line_exist(section,"default_to_ruck") and not ini:r_bool(section,"default_to_ruck"),
            "explicit equip fixture override is not active")
        __op22_nvp_check(ini:line_exist("inventory","slot_active_13") and not ini:r_bool("inventory","slot_active_13"),
            "slot13 should be passive in equip fixture")
    else
        __op22_nvp_check(not ini:line_exist(section,"default_to_ruck") or ini:r_bool(section,"default_to_ruck"),
            "refuse baseline with unexpected auto-equip override "..section)
    end
end
local function __op22_nvp_spawn(actor,section)
    local p=__op22_nvp_probe
    __op22_nvp_validate_config(section,p.mode=="equip")
    if p.mode=="equip" then
        __op22_nvp_check(__op22_nvp_slot(actor,13)==-1,"fixture refuses occupied slot13 before spawn")
    end
    local obj=alife():create(section,actor:position(),actor:level_vertex_id(),actor:game_vertex_id(),actor:id())
    __op22_nvp_check(obj and type(obj.id)=="number" and obj.id>=0 and obj.id<65535,"server spawn failed "..section)
    __op22_nvp_check(obj:section_name()==section and obj:clsid()==clsid.device_nvp,"server D_NVP registry class mismatch")
    p.pending={id=obj.id,section=section}
    p.deadline=p.count+2500
    p.step="await_client"
    __op22_nvp_mark("spawn requested section="..section.." id="..obj.id.." server_clsid="..tostring(obj:clsid()).." lua_class_view="..__op22_nvp_kind(obj))
end
local function __op22_nvp_validate_client(actor,client,expected,equipped)
    local obj=alife():object(expected.id)
    __op22_nvp_check(obj and obj.id==expected.id and obj:section_name()==expected.section and obj:clsid()==clsid.device_nvp,
        "real server registry D_NVP mismatch after client spawn")
    __op22_nvp_check(client:id()==expected.id and client:section()==expected.section and client:clsid()==clsid.device_nvp,
        "real client D_NVP identity/class mismatch")
    __op22_nvp_check(client:is_pnv()==true,"actual D_NVP client is_pnv returned false")
    local parent=client:parent()
    __op22_nvp_check(parent and parent:id()==actor:id(),"client not owned by actor")
    local owner=actor:cast_InventoryOwner()
    local item=client:cast_InventoryItem()
    __op22_nvp_check(owner and item,"client inventory cast missing")
    local inventory=owner:inventory()
    if equipped then
        __op22_nvp_check(inventory:InSlot(item) and __op22_nvp_slot(actor,13)==expected.id,
            "fixture did not occupy actual slot13")
    else
        __op22_nvp_check(inventory:InRuck(item) and not inventory:InSlot(item),
            "baseline spawned PNV was not in ruck")
    end
    __op22_nvp_mark("LIVE section="..expected.section.." id="..expected.id.." server_clsid=device_nvp client_clsid=device_nvp is_pnv=true placement="..(equipped and "slot13" or "ruck").." server_lua_class_view="..__op22_nvp_kind(obj))
end
local function __op22_nvp_fixture_view(actor)
    local p=__op22_nvp_probe
    __op22_nvp_check_slots(actor,p.fixture_id)
    local view=__op22_nvp_view(actor)
    __op22_nvp_check(view and view:section()=="nv_bad","current PNV is not exact fixture")
    return view
end
local function __op22_nvp_wait(step,delay)
    local p=__op22_nvp_probe
    p.step=step; p.deadline=p.count+delay
end
local function __op22_nvp_tick(actor)
    local p=__op22_nvp_probe
    if p.done then return end
    p.count=p.count+1
    __op22_nvp_check(p.count<=16000,"probe timeout step="..p.step)
    if p.step=="wait" then
        if p.count<500 then return end
        if not actor or not actor:alive() or not db.actor or db.actor:id()~=actor:id() then return end
        __op22_nvp_check(clsid and clsid.device_nvp~=nil,"device_nvp class enum missing")
        __op22_nvp_check(type(class_info)=="function","class_info export missing")
        __op22_nvp_check(CInventory and CInventory.LAST_SLOT==26 and CInventory.BACKPACK_SLOT==13
            and CInventory.POWER_BANK_SLOT==14 and CInventory.NVG_SLOT==15,"unexpected IX inventory enum")
        __op22_nvp_check(actor:is_pnv()==false,"actor misidentified as PNV")
        local outfit=actor:item_in_slot(7)
        if outfit then __op22_nvp_check(outfit:is_pnv()==false,"outfit misidentified as portable PNV") end
        p.baseline={}
        for slot=1,26 do p.baseline[slot]=__op22_nvp_slot(actor,slot) end
        p.baseline_active=actor:active_slot()
        p.baseline_view=__op22_nvp_snapshot_view(actor)
        p.baseline_native=actor:night_vision_enabled()
        __op22_nvp_mark("baseline actor="..actor:id().." slot13="..p.baseline[13].." slot14="..p.baseline[14].." slot15="..p.baseline[15]..
            " active_slot="..p.baseline_active.." current="..tostring(p.baseline_view and p.baseline_view.section or "none")..
            " native_active="..tostring(p.baseline_native))
        if p.mode=="equip" then
            -- Do not activate if an existing item/effect/info gate would be altered.
            if p.baseline[13]~=-1 or p.baseline_view or p.baseline_native or actor:has_info("no_pnv") then
                __op22_nvp_mark("SKIP equip unsafe occupied slot13/current device/active effect/no_pnv; no probe item spawned")
                p.done=true; return
            end
        end
        p.index=1
        __op22_nvp_spawn(actor,p.sections[p.index])
        return
    end
    __op22_nvp_check(actor and actor:alive(),"actor died during test")
    if p.step=="await_client" then
        __op22_nvp_check(p.count<=p.deadline,"client spawn or ownership timeout "..p.pending.section)
        local client=level.object_by_id(p.pending.id)
        if not client or not client:parent() then return end
        -- Ownership can be assigned before inventory reconciliation. Wait several
        -- completed actor updates, and then check actual placement.
        if not p.pending.first_owned then p.pending.first_owned=p.count; return end
        if p.count-p.pending.first_owned<5 then return end
        local equip=p.mode=="equip"
        __op22_nvp_validate_client(actor,client,p.pending,equip)
        if not equip then
            __op22_nvp_check_slots(actor,nil); __op22_nvp_same_view(actor)
            __op22_nvp_check(actor:night_vision_enabled()==p.baseline_native,"baseline visual logical state changed")
            p.index=p.index+1
            if p.index>#p.sections then
                __op22_nvp_mark("PASS spawn four actual D_NVP sections; all slot IDs and original PNV/native state unchanged")
                p.done=true
            else
                __op22_nvp_spawn(actor,p.sections[p.index])
            end
            return
        end
        p.fixture_id=p.pending.id
        local view=__op22_nvp_fixture_view(actor)
        __op22_nvp_check(view.enabled and not view.active and not actor:night_vision_enabled(),"unexpected initial enabled/active state")
        view.enabled=false
        view:turn_on()
        __op22_nvp_wait("check_disabled_start",30)
        return
    end
    if p.count<p.deadline then return end
    __op22_nvp_check(not actor:has_info("no_pnv"),"no_pnv info changed; stop test rather than override story")
    local view=__op22_nvp_fixture_view(actor)
    if p.step=="check_disabled_start" then
        __op22_nvp_check(not view.enabled and not view.active and not actor:night_vision_enabled(),
            "disabled portable activated")
        __op22_nvp_mark("CHECK disabled gate blocks turn_on; native_status=false")
        view.enabled=true; view:turn_on()
        __op22_nvp_wait("check_active",40)
    elseif p.step=="check_active" then
        __op22_nvp_check(view.enabled and view.active and actor:night_vision_enabled(),"enabled portable not active")
        __op22_nvp_mark("CHECK portable active; native_status=true after 40 actor updates")
        view.enabled=false
        __op22_nvp_wait("check_disable_active",40)
    elseif p.step=="check_disable_active" then
        __op22_nvp_check(not view.enabled and not view.active and not actor:night_vision_enabled(),"disabling active device did not stop")
        __op22_nvp_mark("CHECK enabled=false stops active effect; native_status=false")
        view.enabled=true
        -- Allow prior PPE fade to finish. Retry through the real API, never force a new effect.
        p.tries=0
        __op22_nvp_wait("restart",50)
    elseif p.step=="restart" then
        if view.active and actor:night_vision_enabled() then
            __op22_nvp_mark("CHECK re-enabled portable active; native_status=true")
            view:turn_off()
            __op22_nvp_wait("check_off",40)
        else
            p.tries=p.tries+1
            __op22_nvp_check(p.tries<=12,"re-enabled PNV could not activate after PPE fade")
            view:turn_on()
            __op22_nvp_wait("restart",50)
        end
    elseif p.step=="check_off" then
        __op22_nvp_check(view.enabled and not view.active and not actor:night_vision_enabled(),"turn_off did not clear effect")
        __op22_nvp_mark("PASS equip actual nv_bad slot13; enabled gates, activate/disable/restart/off; all unrelated slots unchanged; native logical state verified (not pixels)")
        p.done=true
    else
        __op22_nvp_check(false,"unexpected state "..p.step)
    end
end
"""


def edit(original, mode, relative_log):
    eol = b"\r\n" if b"\r\n" in original else b"\n"
    anchor = b"\tamk.oau_watchdog = 0" + eol + b'\tamk.oau_reason=""' + eol + b"end"
    require(original.count(anchor) == 1, "Expected exactly one completed actor-update anchor; restore earlier probe")
    require(b"__op22_nvp_probe" not in original and b"__op22_p_count" not in original,
            "NVP or GBOX probe installed already")
    head = (HEAD.replace("@@MODE@@", mode).replace("@@LOG@@", relative_log)
            .encode("ascii").replace(b"\n", eol))
    require(b"@@" not in head, "Unexpanded template token")
    return head + original.replace(anchor, anchor[:-3] + b"\t__op22_nvp_tick(self.object)" + eol + b"end", 1)


def paths(dev, tag, mode):
    game_data = (dev / "gamedata").resolve(strict=True)
    require(game_data.is_relative_to(dev) and game_data.is_dir(), "DEV gamedata must remain inside root")
    path = (dev / REL).resolve(strict=True)
    require(path.is_relative_to(game_data) and path.is_file(), "actor binder must stay inside DEV gamedata")
    app = (dev / "_appdata_ixray_").resolve(strict=True)
    require(app.is_relative_to(dev) and app.is_dir(), "appdata must remain inside DEV copy")
    configs = (game_data / "configs").resolve(strict=True)
    require(configs.is_relative_to(game_data) and configs.is_dir(), "unsafe configs directory")
    fixture = configs / f"mod_system_zzzz_op22_nvp_probe_{tag}.ltx"
    require(fixture.resolve().is_relative_to(configs) and not fixture.is_symlink(),
            "unexpected fixture symlink or path")
    logfile = app / f"op22_nvp_{tag}_{mode}.probe"
    require(logfile.resolve().is_relative_to(app) and not logfile.is_symlink(), "unsafe probe log path")
    repo = repo_root()
    backup = (repo / ".local/nvp-runtime-probe" / tag / mode).resolve()
    require(backup.is_relative_to((repo / ".local").resolve()), "backup must stay inside project .local")
    return path, fixture, logfile, backup


def check_log(logfile, mode):
    require(logfile.is_file(), "Probe log not found")
    lines = logfile.read_text(encoding="utf-8").splitlines()
    require(not any(line.startswith("FAIL ") for line in lines), "Probe log contains FAIL")
    if mode == "spawn":
        matches = [re.fullmatch(r"LIVE section=([A-Za-z0-9_]+) id=(\d+) server_clsid=device_nvp client_clsid=device_nvp is_pnv=true placement=ruck server_lua_class_view=(.+)", line) for line in lines]
        evidence = [(m[1], int(m[2])) for m in matches if m]
        require(tuple(sec for sec, _ in evidence) == SECTIONS and len({i for _, i in evidence}) == 4,
                "Incomplete/duplicate actual spawn evidence")
        require(sum(line.startswith("PASS spawn ") for line in lines) == 1, "Missing unique baseline pass")
    else:
        require(not any(line.startswith("SKIP equip ") for line in lines), "Fixture skipped; no equip proof")
        matches = [line for line in lines if line.startswith("LIVE section=nv_bad ") and "placement=slot13" in line]
        require(len(matches) == 1, "Missing unique equipped client proof")
        for marker in ("CHECK disabled gate blocks turn_on", "CHECK portable active;",
                       "CHECK enabled=false stops active effect", "CHECK re-enabled portable active;"):
            require(sum(line.startswith(marker) for line in lines) == 1, f"Missing/duplicate {marker}")
        require(sum(line.startswith("PASS equip ") for line in lines) == 1, "Missing unique equip pass")
    print("Verified log evidence:", logfile)
    for line in lines:
        if line.startswith(("LIVE ", "CHECK ", "PASS ")):
            print(line)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game-root", required=True, type=Path)
    parser.add_argument("--tag", required=True)
    parser.add_argument("--mode", choices=("spawn", "equip"), required=True)
    parser.add_argument("--disposable", action="store_true", help="explicit confirmation: use fresh throwaway DEV world, no save")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--apply", action="store_true")
    group.add_argument("--restore", action="store_true")
    group.add_argument("--dry-run", action="store_true")
    group.add_argument("--check-log", action="store_true")
    args = parser.parse_args()
    dev = args.game_root.resolve(strict=True)
    require(dev.is_dir() and dev.name.casefold().endswith(" dev"), "Only DEV installation is allowed")
    require(re.fullmatch(r"[A-Za-z0-9_-]{1,40}", args.tag), "Unsafe or overlong tag")
    binder, fixture, logfile, backup = paths(dev, args.tag, args.mode)
    old = backup / binder.name
    meta = backup / "hashes.json"
    if args.check_log:
        return check_log(logfile, args.mode)
    current = binder.read_bytes()
    if args.restore:
        m = json.loads(meta.read_text(encoding="utf-8"))
        original = old.read_bytes()
        require(m["game_root"] == str(dev) and m["binder"] == str(binder) and
                m["mode"] == args.mode and m["tag"] == args.tag, "Backup belongs to another installation/probe")
        require(sha(original) == m["before"] and sha(current) in (m["before"], m["after"]),
                "Binder hash changed: refusing overwrite")
        if args.mode == "equip":
            require(m["fixture"] == str(fixture), "Fixture path mismatch")
            require(not fixture.exists() or (fixture.is_file() and sha(fixture.read_bytes()) == m["fixture_sha256"]),
                    "Fixture hash changed: refusing removal")
        # Validate all hashes BEFORE either restoration step.
        if current != original:
            require(sha(binder.read_bytes()) == m["after"], "Binder changed during restore")
            atomic(binder, original)
        require(sha(binder.read_bytes()) == m["before"], "Binder restoration failed")
        if args.mode == "equip" and fixture.exists():
            require(sha(fixture.read_bytes()) == m["fixture_sha256"], "Fixture changed during restore")
            fixture.unlink()
        require(args.mode != "equip" or not fixture.exists(), "Fixture removal failed")
        print("Restored original binder SHA256:", m["before"])
        return
    require(not logfile.exists(), "Existing probe log; choose unique tag")
    require(not old.exists() and not meta.exists(), "Existing probe backup; choose unique tag")
    require(args.mode != "equip" or not fixture.exists(), "Existing fixture; choose unique tag")
    generated = edit(current, args.mode, f"_appdata_ixray_/{logfile.name}")
    dll = (dev / "bin/xrLua.dll").resolve(strict=True)
    require(dll.is_relative_to(dev) and dll.is_file(), "Lua compiler must stay in DEV")
    syntax_check(generated, dll)
    if args.dry_run:
        print("Syntax-only OK:", args.mode, "before", sha(current), "generated", sha(generated), "no files altered")
        return
    require(args.disposable, "--apply requires --disposable; do NOT load or save normal game")
    backup.mkdir(parents=True, exist_ok=True)
    write_new(old, current)
    record = {
        "game_root": str(dev), "binder": str(binder), "mode": args.mode, "tag": args.tag,
        "before": sha(current), "after": sha(generated), "log": str(logfile),
        "fixture": str(fixture) if args.mode == "equip" else None,
        "fixture_sha256": sha(FIXTURE) if args.mode == "equip" else None,
    }
    write_new(meta, (json.dumps(record, indent=2) + "\n").encode())
    require(sha(binder.read_bytes()) == record["before"], "Binder changed before apply; refuse")
    installed_fixture = False
    try:
        if args.mode == "equip":
            write_new(fixture, FIXTURE)
            installed_fixture = True
            require(sha(fixture.read_bytes()) == record["fixture_sha256"], "Fixture write failed")
        require(sha(binder.read_bytes()) == record["before"], "Binder changed during apply; refuse")
        atomic(binder, generated)
        require(sha(binder.read_bytes()) == record["after"], "Binder apply verification failed")
    except Exception:
        # Never overwrite concurrent changes and never delete a foreign fixture.
        if binder.exists() and sha(binder.read_bytes()) == record["after"]:
            atomic(binder, current)
        if installed_fixture and fixture.exists() and sha(fixture.read_bytes()) == record["fixture_sha256"]:
            fixture.unlink()
        raise
    print("Installed temporary probe; stop game before restoring:", backup)
    print("Log path:", logfile)


if __name__ == "__main__":
    main()
