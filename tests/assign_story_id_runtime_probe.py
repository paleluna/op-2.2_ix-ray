#!/usr/bin/env python3
"""Dev-only story probe. Use distinct tags, same fresh save name for save and load.

normal only observes; save yields after Arena for up to four actor ticks.
online consumes one unattached non-story item in a fresh unsaved game.
load verifies both keys at actor spawn before Arena can assign anything.
"""
from pathlib import Path
import argparse
import json
import re
import subprocess
from iterate_level_runtime_probe import atomic, sha, ROOT

LUA = r'''local seq = 0
local old, key = 1900000570, 1900000571
local function mark(msg)
    local f = assert(io.open("_appdata_ixray_/op22_assign_TAG.log","a"))
    f:write(msg.."\n")
    f:close()
end

local function check(sim, sid, section, expected)
    local obj = assert(sim:story_object(sid), "missing numeric story id "..sid)
    assert(obj:story_id() == sid and obj.m_story_id == sid and obj:section_name() == section)
    assert(sim:object(obj.id):story_id() == sid and (not expected or obj.id == expected))
    return obj
end

local function test_registry()
    local sim = alife()
    local arny = check(sim,571,"aem_arny",get_value("aem_id",0))
    mark("aem_arny id="..arny.id.." story=571 online="..tostring(arny.online))
    assert(not sim:object(65535) and not sim:story_object(old) and not sim:story_object(key))
    sim:assign_story_id(65535,old)
    assert(not sim:story_object(old))
    local function bread()
        local obj = assert(sim:create("bread",arny.position,42568,1179))
        obj = assert(sim:object(obj.id))
        assert(not obj.online and obj:story_id()==-1)
        return obj
    end
    local obj = bread()
    local id = obj.id
    sim:assign_story_id(id,old)
    check(sim,old,"bread",id)
    sim:assign_story_id(id,-1)
    check(sim,old,"bread",id)
    assert(not sim:story_object(-1))
    sim:assign_story_id(id,571)
    check(sim,571,"aem_arny",arny.id)
    check(sim,old,"bread",id)
    sim:assign_story_id(id,old)
    check(sim,old,"bread",id)
    mark("missing object, -1, occupied 571 and same key rejected; original owners retained")
    sim:assign_story_id(id,key)
    check(sim,key,"bread",id)
    assert(not sim:story_object(old))
    sim:release(obj)
    assert(not sim:story_object(old) and not sim:story_object(key) and not sim:object(id))
    mark("offline reassignment and release passed id="..id)
    obj = bread()
    sim:assign_story_id(obj.id,old)
    check(sim,old,"bread",obj.id)
    sim:assign_story_id(obj.id,key)
    check(sim,key,"bread",obj.id)
    assert(not sim:story_object(old))
    mark("reused both keys; save target bread id="..obj.id.." story="..key)
end

local function test_loaded()
    local sim = alife()
    local arny = check(sim,571,"aem_arny")
    local obj = check(sim,key,"bread")
    assert(not sim:story_object(old) and not obj.online)
    local id = obj.id
    mark("loaded aem_arny id="..arny.id.." story=571 bread id="..id.." story="..key.." old absent")
    sim:release(obj)
    assert(not sim:story_object(key) and not sim:object(id))
    check(sim,571,"aem_arny",arny.id)
    mark("post-load release passed")
end

local function online_test()
    local sim = alife()
    local eligible = {bread=1,kolbasa=2,conserva=3,energy_drink=4,vodka=5,bandage=6,
                      medkit=7,antirad=8,ammo_9x18_fmj=9,ammo_12x70_buck=10}
    local near_id, rank = nil, 100
    level.iterate_level_objects(function(client)
        local obj = sim:object(client:id())
        if obj and obj.online and obj.parent_id==65535 and obj:story_id()==-1 then
            local r = eligible[obj:section_name()]
            if r and r < rank then near_id,rank = obj.id,r end
        end
    end)
    assert(near_id, "no eligible loose online item")
    local obj = assert(sim:object(near_id))
    local section = obj:section_name()
    mark("online loose "..section.." id="..near_id.." story=-1")
    assert(obj.online and obj:story_id()==-1 and not sim:story_object(old))
    sim:assign_story_id(near_id,571)
    assert(obj.online and obj:story_id()==-1)
    check(sim,571,"aem_arny")
    sim:assign_story_id(near_id,old)
    assert(not obj.online)
    check(sim,old,section,obj.id)
    local id = obj.id
    sim:release(obj)
    assert(not sim:story_object(old) and not sim:object(id))
    mark("online duplicate retained online; free key forced offline; release passed id="..id)
    return true
end

local function checkpoint()
    if seq == 1 then
        test_registry()
        mark("request save SAVE")
        get_console():execute("save SAVE")
    end
    return seq < 5
end'''


def instrument(old, mode, tag, save):
    def after(anchor, extra):
        nonlocal old
        src = anchor.encode()
        assert old.count(src) == 1, anchor
        old = old.replace(src, src + b" " + extra.encode())

    # Inline markers preserve all original line numbers.
    after("function actor_binder:update(delta)", 'seq=seq+1; mark("enter "..seq)')
    after("self:first_update(delta)", 'mark("first_update completed")')
    after('amk.oau_reason=""', 'mark("completed "..seq)')
    if mode == "load":
        after("db.add_actor(self.object)", "test_loaded()")
    if mode == "save":
        after("Arena:update()", "if checkpoint() then return end")
    elif mode == "online":
        after("Arena:update()", "if seq==1 then online_test() end")
    elif mode == "normal":
        after("Arena:update()", 'mark("Arena completed "..check(alife(),571,"aem_arny",get_value("aem_id",0)).id)')
    lua = LUA.replace("TAG", tag).replace("SAVE", save)
    return (" ".join(lua.splitlines()) + "; ").encode() + old


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game-root", type=Path, required=True)
    parser.add_argument("mode", choices=["normal", "save", "load", "online"])
    parser.add_argument("--tag", required=True)
    parser.add_argument("--save", default="op22_sid12")
    parser.add_argument("--timeout", type=int, default=110)
    a = parser.parse_args()
    dev = a.game_root.resolve(strict=True)
    assert dev.name.casefold().endswith(" dev") and (dev / "bin_ixray_storyassign").is_dir()
    assert all(re.fullmatch("[a-z0-9_-]+", n) for n in (a.tag, a.save))
    path = (dev / "gamedata/scripts/binders/bind_actor.script").resolve(strict=True)
    assert path.is_relative_to(dev / "gamedata")
    app = dev / "_appdata_ixray_"
    if a.mode == "save" and list((app / "savedgames").glob(a.save + ".*")):
        raise FileExistsError(a.save)
    log = app / ("op22_assign_" + a.tag + ".log")
    dest = ROOT / ".local/reports/runtime"
    backup = ROOT / ".local/assign-story-probe" / a.tag
    assert not log.exists() and not (dest / (a.tag + ".json")).exists()
    backup.mkdir(parents=True, exist_ok=False)
    old = path.read_bytes()
    assert b"op22_assign_" not in old
    new = instrument(old, a.mode, a.tag, a.save)
    (backup / path.name).write_bytes(old)
    record = dict(mode=a.mode, before=sha(old), probe=sha(new))
    meta = backup / "hashes.json"
    meta.write_text(json.dumps(record, indent=2))
    cmd = ["pwsh", "-NoProfile", "-File", str(ROOT / "tools/run_dev_newgame_test.ps1"),
           "-GameRoot", str(dev), "-Bin", "bin_ixray_storyassign", "-Tag", a.tag,
           "-TimeoutSeconds", str(a.timeout), "-Execute"]
    if a.mode == "load":
        cmd.extend(["-LoadSave", a.save])
    try:
        atomic(path, new)
        subprocess.run(cmd, check=True)
    finally:
        if path.read_bytes() == new:
            atomic(path, old)
        assert path.read_bytes() == old
        record["restored"] = sha(path.read_bytes())
        meta.write_text(json.dumps(record, indent=2))
        if log.exists():
            (dest / (a.tag + ".probe")).write_bytes(log.read_bytes())
            print(log.read_text())
    assert log.exists()
    evidence = log.read_text()
    engine = (dest / (a.tag + ".log")).read_bytes()
    markers = {"normal": "Arena completed ", "save": "request save " + a.save,
               "online": "free key forced offline; release passed", "load": "post-load release passed"}
    assert markers[a.mode] in evidence, evidence
    if a.mode == "save":
        assert (app / "savedgames" / (a.save + ".scop")).stat().st_size > 12
        assert ("Game " + a.save + ".scop is successfully saved").encode() in engine
        for reason in ("entity with id [65535]", "story id [-1]", "story id [571] is already",
                       "story id [1900000570] is already"):
            assert reason.encode() in engine, reason
    if a.mode == "load":
        assert ("Game " + a.save + " is successfully loaded").encode() in engine
    print("Story probe markers verified. Inspect the engine log separately for gameplay failures.")


if __name__ == "__main__":
    main()
