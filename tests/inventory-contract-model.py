"""Synthetic contract model ONLY; not compiled C++ or game execution."""
from pathlib import Path
import unittest
from dataclasses import dataclass
R=Path(__file__).parent


def clear_counts(counters,first,last):
    out=counters[:]
    for i in range(first,min(15,last,len(out)-1)+1):
        if out[i]>0:out[i]=0
    return out


@dataclass(eq=False)
class Item:
    id:int
    parent:int
    place:str
    condition:float


def move_ruck(owner,all_items,belt,ruck,item,destination,force=False):
    if destination!=16 or item is None or item.parent!=owner or item not in all_items:return False
    if item.place=="ruck" or item in ruck:return False
    if item.place!="belt" or item not in belt:return False # synthetic example uses belt only
    belt.remove(item);ruck.append(item);item.place="ruck";return True


def snapshot_iter(live,owner,callback):
    snapshot=[(obj.id,obj) for obj in live[:]]
    for obj_id,identity in snapshot:
        obj=next((x for x in live if x.id==obj_id),None)
        if obj is not identity or obj is None or obj.parent!=owner:continue
        callback(obj)


class Contract(unittest.TestCase):
    def test_exact_counter_range(self):
        values=[4,1,2,0]+[3]*12+[5,6,7,8]
        got=clear_counts(values,1,19)
        self.assertEqual(got,[4]+[0]*15+[5,6,7,8])
        self.assertEqual(clear_counts(got,1,19),got)
        self.assertEqual(clear_counts([4,1,2],1,15),[4,0,0])

    def test_move_inside_snapshot_preserves_identity(self):
        a,b,c=Item(1,7,"belt",.42),Item(2,7,"belt",.73),Item(3,7,"belt",.94)
        all_items=[a,b,c];belt=all_items[:];ruck=[];seen=[]
        def visit(item):
            seen.append(item.id)
            if item is b:self.assertTrue(move_ruck(7,all_items,belt,ruck,b,16,False))
        snapshot_iter(belt,7,visit)
        self.assertEqual(seen,[1,2,3]);self.assertEqual(belt,[a,c]);self.assertEqual(ruck,[b]);self.assertEqual(b.condition,.73);self.assertEqual(b.id,2);self.assertEqual(b.parent,7);self.assertEqual(len(all_items),3)
        self.assertFalse(move_ruck(7,all_items,belt,ruck,b,16,True));self.assertEqual(ruck,[b])

    def test_invalid_moves_unchanged(self):
        item,foreign=Item(1,7,"belt",.8),Item(2,9,"belt",.9);all_items=[item];belt=[item];ruck=[]
        for dest in (0,15,17,0xffffffff):self.assertFalse(move_ruck(7,all_items,belt,ruck,item,dest,True))
        self.assertFalse(move_ruck(7,all_items,belt,ruck,foreign,16,False));self.assertFalse(move_ruck(7,all_items,belt,ruck,None,16,False));self.assertEqual(belt,[item]);self.assertEqual(ruck,[])

    def test_snapshot_skip_removed_and_reused_id(self):
        a,b,c=Item(1,7,"belt",.4),Item(2,7,"belt",.5),Item(3,7,"belt",.6);live=[a,b,c];replacement=Item(2,7,"belt",.88);seen=[]
        def visit(item):
            seen.append(item)
            if item is a:live.remove(b);live.append(replacement)
        snapshot_iter(live,7,visit);self.assertEqual(seen,[a,c]);self.assertNotIn(replacement,seen)

    def test_patch_static_contract(self):
        reset=(R/"06-clear-blocked-slots-exact.patch").read_text(encoding="utf-8",errors="replace")
        move=(R/"07-inventory-move-ruck-only.patch").read_text(encoding="utf-8",errors="replace")
        it=(R/"08-legacy-belt-ruck-snapshot.patch").read_text(encoding="utf-8",errors="replace")
        self.assertIn("slot <= 15 && slot <= LastSlot()",reset)
        self.assertNotIn("+\tTryActivatePrevSlot",reset)
        self.assertIn("destination != 16",move);self.assertNotIn("+\t\t\tmoved = Belt",move)
        self.assertIn("if (!Ruck(item))",move);self.assertIn("std::find(m_ruck.begin(), m_ruck.end(), item)",move)
        self.assertIn("snapshot.push_back",it);self.assertIn("live_object != entry.identity",it);self.assertIn("functor(game_item->lua_game_object())",it)
        # Original two-arg definitions retained, not replaced.
        self.assertIn('.def("iterate_belt", &CScriptGameObject::IterateBelt)',it)
        self.assertIn('.def("iterate_ruck", &CScriptGameObject::IterateRuck)',it)

if __name__=="__main__":unittest.main(verbosity=2)
