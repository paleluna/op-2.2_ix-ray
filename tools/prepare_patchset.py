#!/usr/bin/env python3
"""Generate a small, reversible OP-2.2 compatibility patchset; NEVER write to the game."""
from pathlib import Path
import argparse, csv, difflib, hashlib, json, re, sys

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "patches"
LOCAL = REPO / ".local" / "overlay"
FILES = (
    "gamedata/scripts/op22_compat.script",
    "gamedata/scripts/binders/bind_actor.script",
    "gamedata/scripts/binders/bind_ggun.script",
    "gamedata/configs/mod_system_ixray.ltx",
)
# These are the exact missing-section messages in the last observed IX-Ray log,
# not newly fabricated base sections. The engine already fails to apply them.
MISSING = {"outfit_base","mutant_krovosos_jaw","af_base","mutant_flesh_eye",
 "military_commander_outfit","mutant_boar_leg","mutant_zombie_hand","mutant_dog_tail",
 "mutant_psevdodog_tail","ammo_base","mutant_burer_hand","mutant_snork_leg",
 "outfit_exo_m1","wpn_addon_scope_susat","military_stalker_outfit"}

KEYBOARD_HELPER = """-- OP callback names differ from IX-Ray. IX sends only DIK; dik_to_bind(dik)
-- resolves the same agAny action used by Level_input.cpp. Keep native OP path.
local function op22_keyboard_callback(native_name, ix_name)
    local ok, id = pcall(function() return callback[native_name] end)
    if ok and id ~= nil then return id, false end
    ok, id = pcall(function() return callback[ix_name] end)
    if ok and id ~= nil then
        assert(type(dik_to_bind) == "function", "OP22 keyboard bridge: dik_to_bind absent")
        return id, true
    end
    SemiLog("OP22 missing keyboard callback: "..native_name.." / "..ix_name)
    return nil, false
end

local function op22_ix_key_press(binder, key)
    return binder:on_keyboard_press(key, dik_to_bind(key))
end

local function op22_ix_key_release(binder, key)
    return binder:on_keyboard_release(key, dik_to_bind(key))
end

function bind_keyboard_events(binder)
    local press, ix_press = op22_keyboard_callback("on_keyboard_press", "key_press")
    local release, ix_release = op22_keyboard_callback("on_keyboard_release", "key_release")
    binder._op22_key_press = press
    binder._op22_key_release = release
    if press ~= nil then
        binder.object:set_callback(press, ix_press and op22_ix_key_press or binder.on_keyboard_press, binder)
    end
    if release ~= nil then
        binder.object:set_callback(release, ix_release and op22_ix_key_release or binder.on_keyboard_release, binder)
    end
end

function unbind_keyboard_events(binder)
    if binder._op22_key_press ~= nil then
        binder.object:set_callback(binder._op22_key_press, nil)
        binder._op22_key_press = nil
    end
    if binder._op22_key_release ~= nil then
        binder.object:set_callback(binder._op22_key_release, nil)
        binder._op22_key_release = nil
    end
end
"""

def digest(b): return hashlib.sha256(b).hexdigest()

def once(b, old, new, label):
    if b.count(old) != 1:
        raise ValueError(f"{label}: expected exactly one matching preimage, found {b.count(old)}")
    return b.replace(old, new, 1)

def nl(b): return b"\r\n" if b.count(b"\r\n") > b.count(b"\n") // 2 else b"\n"

def transform(path, b):
    eol=nl(b)
    if path.endswith("/op22_compat.script"):
        b=once(b,b"return params:save_as(nil)",b'-- Empty string retains the already resolved file name; it is non-null for IX-Ray.'+eol+b'    return params:save_as("")',"INI_SAVE_AS")
        needle=b"function op22_has_callback(key)"
        b=once(b,needle,KEYBOARD_HELPER.encode("ascii").replace(b"\n",eol)+eol+needle,"KEYBOARD_HELPER")
        return b,["INI_SAVE_AS","KEYBOARD_HELPER"]
    if path.endswith("/bind_actor.script"):
        press=b'if op22_has_callback("on_keyboard_press") then self.object:set_callback(callback.on_keyboard_press, self.on_keyboard_press, self) end'
        release=b'if op22_has_callback("on_keyboard_release") then self.object:set_callback(callback.on_keyboard_release, self.on_keyboard_release, self) end'
        paired=press+eol+b"\t"+release
        b=once(b,paired,b"op22_compat.bind_keyboard_events(self)","KEYBOARD_BIND")
        clear=b'if op22_has_callback("on_keyboard_press") then self.object:set_callback(callback.on_keyboard_press, nil) end'
        b=once(b,clear,b"op22_compat.unbind_keyboard_events(self)","KEYBOARD_UNBIND_BOTH")
        return b,["KEYBOARD_BIND","KEYBOARD_UNBIND_BOTH"]
    if path.endswith("/bind_ggun.script"):
        b=once(b,b"local box = pac:r_matrix()",b"local box = matrix()"+eol+b"\t\t\tpac:r_matrix(box)","PACKET_MATRIX")
        return b,["PACKET_MATRIX"]
    if path.endswith("/mod_system_ixray.ltx"):
        result=[]; active=False; found=[]; changed=0
        for line in b.splitlines(keepends=True):
            m=re.match(rb"^\s*([!@]?)\[([^\]]+)\]",line)
            if m:
                name=m[2].decode("ascii",errors="replace")
                active=m[1]==b"!" and name in MISSING
                if active:
                    found.append(name);changed+=1
                    result.append(b"; OP22 inactive: base absent in effective system.ltx (last IX-Ray log)."+eol)
                    result.append(b"; "+line)
                else: result.append(line)
            elif active and line.strip() and not line.lstrip().startswith(b";"):
                # Disable values only. Never absorb an include or create a dummy section.
                if line.lstrip().startswith(b"#") or b"=" not in line:
                    raise ValueError("Unexpected content in disabled DLTX block")
                result.append(b"; "+line);changed+=1
            else:result.append(line)
        if set(found)!=MISSING or len(found)!=17:
            raise ValueError(f"DLTX preimage changed: {len(found)} blocks, {len(set(found))} sections")
        return b"".join(result),["DLTX_MISSING_BASE_17_BLOCKS"]
    raise ValueError("Unknown allowed path")

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--game-root",required=True,type=Path,help="Existing DEV copy, only read")
    ap.add_argument("--verify-only",action="store_true",help="Verify against stored manifest, no writes")
    args=ap.parse_args()
    root=args.game_root.resolve()
    if not root.name.endswith("dev") or not (root/"gamedata").is_dir():
        raise ValueError("Specify the existing OP-2.2 dev copy, never main game")
    entries=[]; diffs=[]; artifacts=[]
    for path in FILES:
        src=(root/path).resolve()
        if not src.is_relative_to(root): raise ValueError("Source path escaped dev root")
        b=src.read_bytes(); new, changes=transform(path,b)
        assert b!=new
        entries.append({"file":path,"before_sha256":digest(b),"after_sha256":digest(new),"changes":changes,"before_size":len(b),"after_size":len(new)})
        diffs.extend(difflib.diff_bytes(difflib.unified_diff,b.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=("a/"+path).encode(),tofile=("b/"+path).encode(),n=3))
        artifacts.append((path,b,new))
    delta=b"".join(diffs)
    manifest={"format":1,"scope":"hash-guarded reversible patch; deployment tracked separately","files":entries,"patch_sha256":digest(delta)}
    if args.verify_only:
        expected=json.loads((OUT/"PATCHSET.json").read_text(encoding="utf-8"))
        assert expected==manifest,"source hash, transform or patch differs"
        assert digest((OUT/"op22-lua-dltx.patch").read_bytes())==manifest["patch_sha256"],"patch hash differs"
    else:
        OUT.mkdir(exist_ok=True)
        for path,b,new in artifacts:
            dest=(LOCAL/path).resolve()
            if not dest.is_relative_to(REPO) or not dest.is_relative_to(LOCAL.resolve()):
                raise ValueError("Overlay path escaped repo")
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(new)
        (OUT/"op22-lua-dltx.patch").write_bytes(delta)
        (OUT/"PATCHSET.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(manifest,indent=2,ensure_ascii=False))
if __name__=="__main__":main()

