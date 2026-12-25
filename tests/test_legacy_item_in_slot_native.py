#!/usr/bin/env python3
"""Wave21 replay + extracted C++ contract for original object item_in_slot overload.
This is not a full native engine build, luabind dispatch or gameplay proof.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from verify_native_patch_chain import SRC, BASE, apply_delta

def sha(b):
    return hashlib.sha256(b).hexdigest()

def extract(raw, pattern):
    text = raw.decode("latin-1").replace("\r\n", "\n")
    found = re.findall(r"(?ms)^" + pattern + r"\n\{.*?^\}", text)
    assert len(found) == 1, pattern
    return found[0]

PREFIX = r'''
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
using u16 = std::uint16_t;
enum { eItemPlaceUndefined, eItemPlaceSlot, eItemPlaceBelt, eItemPlaceRuck };
struct CInventoryItem;
struct CInventory {
    std::array<CInventoryItem*, 28> slots{};
    u16 FirstSlot() const { return 1; }
    u16 LastSlot() const { return 27; }
    CInventoryItem* ItemFromSlot(u16 s) const {
        assert(s >= FirstSlot() && s <= LastSlot());
        return slots[s];
    }
};
struct CInventoryOwner {
    CInventory inv;
    CInventory& inventory() { return inv; }
};
struct CInventoryItem {
    CInventory* m_pInventory{};
    u16 place=eItemPlaceUndefined;
    u16 slot=0;
    u16 base=3;
    u16 CurrPlace() const { return place; }
    u16 CurrSlot() const { return slot; }
    u16 BaseSlot() const { return base; }
};
struct CObject {
    bool destroyed=false;
    CObject* parent=nullptr;
    bool getDestroy() const { return destroyed; }
    CObject* H_Parent() const { return parent; }
    CObject* dcast_CObject() { return this; }
};
struct CGameObject : CObject {
    CInventoryOwner* owner=nullptr;
    CInventoryItem* item=nullptr;
    CInventoryOwner* cast_inventory_owner() { return owner; }
    CInventoryItem* cast_inventory_item() { return item; }
};
struct CScriptGameObject {
    CGameObject* ptr;
    explicit CScriptGameObject(CGameObject* p):ptr(p) {}
    CGameObject& object() const { return *ptr; }
    bool op22_item_in_slot(CScriptGameObject* candidate) const;
};
'''
SUFFIX = r'''
struct Fixture {
    CInventoryOwner owner, other;
    CInventoryItem item, duplicate;
    CGameObject owner_go, item_go, other_go, noitem_go;
    CScriptGameObject owner_lua{&owner_go}, item_lua{&item_go}, other_lua{&other_go}, noitem_lua{&noitem_go};
    Fixture() {
        owner_go.owner=&owner;
        other_go.owner=&other;
        item_go.item=&item;
        item_go.parent=&owner_go;
        item.m_pInventory=&owner.inv;
        item.place=eItemPlaceSlot;
        item.slot=3;
        owner.inv.slots[3]=&item;
    }
    bool check() { return owner_lua.op22_item_in_slot(&item_lua); }
};
int main() {
    { Fixture f; assert(f.check()); }
    { Fixture f; f.owner.inv.slots[3]=nullptr; f.item.slot=2; f.item.base=3; f.owner.inv.slots[2]=&f.item; assert(f.check()); }
    { Fixture f; f.owner.inv.slots[3]=nullptr; f.item.slot=1; f.owner.inv.slots[1]=&f.item; assert(f.check()); }
    { Fixture f; f.owner.inv.slots[3]=nullptr; f.item.slot=27; f.owner.inv.slots[27]=&f.item; assert(f.check()); }
    { Fixture f; assert(!f.owner_lua.op22_item_in_slot(nullptr)); }
    { Fixture f; assert(!f.owner_lua.op22_item_in_slot(&f.noitem_lua)); }
    { Fixture f; assert(!f.noitem_lua.op22_item_in_slot(&f.item_lua)); }
    { Fixture f; f.owner_go.destroyed=true; assert(!f.check()); }
    { Fixture f; f.item_go.destroyed=true; assert(!f.check()); }
    { Fixture f; f.item_go.parent=&f.other_go; assert(!f.check()); }
    { Fixture f; f.item_go.parent=nullptr; assert(!f.check()); }
    { Fixture f; f.item.m_pInventory=&f.other.inv; assert(!f.check()); }
    { Fixture f; f.item.place=eItemPlaceRuck; assert(!f.check()); }
    { Fixture f; f.item.place=eItemPlaceBelt; assert(!f.check()); }
    { Fixture f; f.item.place=eItemPlaceUndefined; assert(!f.check()); }
    { Fixture f; f.item.slot=0; assert(!f.check()); }
    { Fixture f; f.item.slot=28; assert(!f.check()); }
    { Fixture f; f.item.slot=0xffff; assert(!f.check()); }
    { Fixture f; f.owner.inv.slots[3]=&f.duplicate; assert(!f.check()); }
    { Fixture f; f.owner.inv.slots[3]=nullptr; assert(!f.check()); }
    { Fixture f; assert(!f.other_lua.op22_item_in_slot(&f.item_lua)); }
    std::cout << "PASS 21 exact extracted native membership contract cases; not engine runtime\n";
}
'''

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compile", action="store_true")
    parser.add_argument("--compiler", default="cl")
    args = parser.parse_args()
    assert __debug__, "Run without -O"
    patch = (ROOT / "patches/op22-native-legacy-item-in-slot-object.patch").read_bytes()
    manifest = json.loads((ROOT / "patches/NATIVE_LEGACY_ITEM_IN_SLOT_OBJECT.json").read_text(encoding="utf-8"))
    assert sha(patch) == manifest["patch_sha256"] and manifest["source_commit"] == BASE
    sections = {s.splitlines()[0].decode(): s for s in re.split(rb"(?m)^--- a/", patch)[1:]}
    assert len(sections) == len(manifest["files"]) == 3
    before, after = {}, {}
    for rec in manifest["files"]:
        rel = rec["file"]
        deployed = (SRC / rel).read_bytes()
        assert sha(deployed) == rec["after_sha256"]
        # Each hunk is additive. Remove the single insertion and replay exact bytes.
        additions = b"".join(l[1:] for l in sections[rel].splitlines(keepends=True) if l.startswith(b"+") and not l.startswith(b"+++"))
        assert additions and deployed.count(additions) == 1
        preimage = deployed.replace(additions, b"", 1)
        assert sha(preimage) == rec["before_sha256"]
        assert apply_delta(preimage, sections[rel]) == deployed
        before[rel], after[rel] = preimage, deployed
    cpp = "src/xrGame/script_game_object_inventory_owner.cpp"
    reg = "src/xrGame/script_game_object_script2.cpp"
    numeric = r"CScriptGameObject\* CScriptGameObject::item_in_slot\(u32 slot_id\) const"
    assert extract(before[cpp], numeric) == extract(after[cpp], numeric)
    old_binding = b'.def("item_in_slot",\t\t\t\t&CScriptGameObject::item_in_slot)'
    new_binding = b'.def("item_in_slot", &CScriptGameObject::op22_item_in_slot)'
    assert before[reg].count(old_binding) == after[reg].count(old_binding) == 1
    assert before[reg].count(new_binding) == 0 and after[reg].count(new_binding) == 1
    method = extract(after[cpp], r"bool CScriptGameObject::op22_item_in_slot\(CScriptGameObject\* candidate\) const")
    assert "CurrSlot()" in method and "BaseSlot()" not in method
    print("PASS exact three-file patch replay and unchanged numeric overload", flush=True)
    if args.compile:
        out = Path(tempfile.mkdtemp(prefix="wave21-item-in-slot-harness-", dir=ROOT / ".local"))
        source = out / "item_in_slot_contract.cpp"
        source.write_text(PREFIX + "\n" + method + "\n" + SUFFIX, encoding="utf-8", newline="\n")
        exe = out / "item_in_slot_contract.exe"
        name = Path(args.compiler).stem.lower()
        if name == "cl":
            cmd = [args.compiler, "/nologo", "/std:c++17", "/EHsc", "/W4", "/WX", str(source), "/Fe:" + str(exe), "/Fo:" + str(out / "item_in_slot_contract.obj")]
        else:
            cmd = [args.compiler, "-std=c++17", "-Wall", "-Wextra", "-Werror", str(source), "-o", str(exe)]
        subprocess.run(cmd, check=True, cwd=out)
        subprocess.run([str(exe)], check=True, cwd=out)
        print("Harness retained at", out)
    else:
        print("C++ harness not compiled")

if __name__ == "__main__":
    main()
