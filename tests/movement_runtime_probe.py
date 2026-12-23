#!/usr/bin/env python3
"""Temporary dev-only movement measurements. The clean test needs no instrumentation."""
from pathlib import Path
import argparse
import ctypes
import json
import re
import subprocess
from iterate_level_runtime_probe import atomic, sha, ROOT

LUA = r'''local op16_count=0
local function op16_log(str)
    local f=assert(io.open("_appdata_ixray_/TAG.probe","a"))
    f:write(str.."\n")
    f:close()
end

local function op16_enum()
    local e=EActorMovementRestrictions
    assert(e.no_restrict==0 and e.no_jump==1 and e.no_sprint==2 and e.no_walk_normal==4 and e.no_walk_any==8)
end

function op16_send(a,mask)
    op16_enum()
    if mask==-1 then
        local other
        level.iterate_level_objects(function(obj)
            if not other and obj:id()~=a:id() then other=obj end
        end)
        assert(other)
        op16_log("non-actor="..other:id())
        other:set_actor_movement_restriction(7)
    else
        a:set_actor_movement_restriction(mask)
    end
end

local function op16_hunger()
    op16_enum()
    op16_log("enum matched 0/1/2/4/8")
    local a=db.actor
    local prev=a.satiety
    local count=get_value("hunger_count",0)
    for _,v in ipairs({1,0.25,0.15,0.05,0.05,1}) do
        a:set_actor_satiety(v)
        assert(math.abs(a.satiety-v)<0.001)
        set_value("hunger_count",1)
        hunger.starvation_effector()
        hunger.apply_hunger_step()
        op16_log("satiety="..a.satiety)
    end
    a:set_actor_satiety(prev)
    set_value("hunger_count",1)
    hunger.starvation_effector()
    hunger.apply_hunger_step()
    set_value("hunger_count",count)
    op16_log("restored satiety="..a.satiety)
end'''


def instrument(old, mode, tag, save):
    def after(anchor, extra):
        nonlocal old
        src = anchor.encode()
        assert old.count(src) == 1, anchor
        old = old.replace(src, src + b" " + extra.encode())
    after("function actor_binder:update(delta)", 'op16_count=op16_count+1; op16_log("enter "..op16_count)')
    after("self:first_update(delta)", 'op16_log("first_update completed")')
    after('amk.oau_reason=""', 'op16_log("completed "..op16_count)')
    action = 'op16_log("hunger completed "..op16_count)'
    if mode in ("controls", "save"):
        action += '; if op16_count==1 then op16_hunger()'
        if mode == "save":
            action += f'; db.actor:set_actor_movement_restriction(7); get_console():execute("save {save}")'
        action += ' end'
    after("hunger.apply_hunger_step()", action)
    if mode == "load":
        after('db.add_actor(self.object)', 'op16_log("loaded actor"); self.object:set_actor_movement_restriction(0)')
    lua = LUA.replace("TAG", tag)
    if mode != "controls":
        lua = lua[:lua.index('function op16_send')] + lua[lua.index('local function op16_hunger'):]
    return (" ".join(lua.splitlines()) + "; ").encode() + old


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game-root", type=Path, required=True)
    parser.add_argument("mode", choices=["normal", "controls", "save", "load"])
    parser.add_argument("--tag", required=True)
    parser.add_argument("--save", default="op22_movement16")
    parser.add_argument("--timeout", type=int, default=90)
    a = parser.parse_args()
    dev = a.game_root.resolve(strict=True)
    bin_name = "bin_ixray_movement" if a.mode=="normal" else (
        "bin_ixray_movement_lab" if a.mode=="controls" else "bin_ixray_movement_probe")
    assert dev.name.casefold().endswith(" dev") and (dev / bin_name).is_dir()
    assert all(re.fullmatch("[a-z0-9_-]+", n) for n in (a.tag, a.save))
    path = (dev / "gamedata/scripts/binders/bind_actor.script").resolve(strict=True)
    assert path.is_relative_to(dev / "gamedata")
    app = dev / "_appdata_ixray_"
    if a.mode == "save" and list((app / "savedgames").glob(a.save + ".*")):
        raise FileExistsError(a.save)
    log = app / (a.tag + ".probe")
    dest = ROOT / ".local/reports/runtime"
    backup = ROOT / ".local/movement-diagnostic" / a.tag
    assert not log.exists() and not (dest / (a.tag + ".json")).exists()
    old = path.read_bytes()
    assert b"op16_count" not in old
    new = instrument(old, a.mode, a.tag, a.save)
    lua = ctypes.CDLL(str(dev / bin_name / "lua51.dll"))
    lua.luaL_newstate.restype = ctypes.c_void_p
    state = ctypes.c_void_p(lua.luaL_newstate())
    lua.lua_tolstring.restype = ctypes.c_char_p
    if lua.luaL_loadbuffer(state,new,len(new),b"bind_actor"):
        raise ValueError(lua.lua_tolstring(state,-1,None))
    lua.lua_close(state)
    backup.mkdir(parents=True, exist_ok=False)
    (backup / path.name).write_bytes(old)
    record = dict(mode=a.mode, before=sha(old), probe=sha(new))
    meta = backup / "hashes.json"
    meta.write_text(json.dumps(record, indent=2))
    cmd = ["pwsh", "-NoProfile", "-File", str(ROOT / "tools/run_dev_newgame_test.ps1"),
           "-GameRoot", str(dev), "-Bin", bin_name, "-Tag", a.tag,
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
            copy = dest / log.name
            copy.write_bytes(log.read_bytes())
            assert copy.read_bytes()==log.read_bytes()
            log.unlink()
            print(copy.read_text())
    evidence = (dest / log.name).read_text()
    assert "hunger completed" in evidence
    if a.mode in ("save","controls"):
        assert "restored satiety=" in evidence
    if a.mode == "save":
        assert (app / "savedgames" / (a.save + ".scop")).stat().st_size > 12


if __name__ == "__main__":
    main()
