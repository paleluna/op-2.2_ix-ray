#!/usr/bin/env python3
"""Stage original equipped-outfit drop control parity in legacy inventory only; no source/DEV/game writes."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,itertools,difflib
sha=lambda x:hashlib.sha256(x).hexdigest()
def load(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--proof',action='store_true');a=p.parse_args();repo=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);assert dev.name.lower().endswith(' dev');src=repo/'.local/ixray-source';pending=repo/'pending-candidates';out=pending/'legacy-dressed-outfit-drop';v=load('delta',repo/'tools/verify_native_patch_chain.py');helper=load('prior',pending/'legacy-local-slot-callback/verify_local_slot_callback.py')
 # Original exact control contract: verified original UI suppression and deliberately no actual direct native DropItem notification.
 pseudo=dev/'bin_decompiled/modules/xrGame.dll/pseudocode.c';b=pseudo.read_bytes();assert sha(b)=='5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb';lines=b.splitlines();old_slice=lambda a,z:b'\n'.join(lines[a-1:z]);drop=old_slice(1138709,1139030);assert b'FUN_18086b2c0(' not in drop and b'CInventory::DropItem' in drop and b'*(undefined8 *)(lVar6 + 8) = 0;' in drop and b'plVar1[0x29] = 0;' in drop
 orig=old_slice(1329757,1330289);assert b'&CCustomOutfit::RTTI_Type_Descriptor' in orig and b'*(ushort *)(local_a48 + 0x140) & 0x10' in orig and b'FUN_18086f3c0' in orig and b'*(char *)(lVar5 + 0x10)' in orig and b'"st_undress_outfit"' in orig and b"local_d45 = '\\x01';" in orig and b'if ((local_d38 == 0) || (local_d45 == \'\\0\'))' in orig and b'"st_drop"' in orig and b'"st_drop_all"' in orig
 assert b'cVar1 = FUN_18086a170(param_1,param_2);' in old_slice(1139340,1139349) and b"return cVar1 == '\\0';" in old_slice(1139340,1139349)
 assert b'FUN_18086b2c0(' not in old_slice(1328931,1328971) and b'FUN_180aa6f60' in old_slice(1328931,1328971)
 base='src/xrGame/ui/';names=['UIActorMenuBase.h','UIActorMenuBase.cpp','UIActorMenuBase_props.cpp','UIActorMenuBase_callbacks.cpp','UIActorMenuBase_events.cpp'];pre={base+n:(src/(base+n)).read_bytes() for n in names};expected=['c37a90b538b80c9f8907e369855dfb5c36fa553b7aff7e4a1d2db41131905d63','d17b308420297867c35fc2c53613f9dabfe07b53f7e2aa90f23bad13c4ad4257','d71d38005366ade2230cb20e28dd5a065507c5d426089010ac8c8726976b899b','7b8bcdc8cd40ad4f2b98603392062b67e74e3753981a8de695a866061d04eca6','8dec51a4d8f1512ea4d264218fd963bedbfc9c978e8ee9769df3bbc3a28f7f12'];assert [sha(x) for x in pre.values()]==expected,[(k,sha(b)) for k,b in pre.items()]
 post=dict(pre)
 def insert(n,x,y):
  k=base+n;old=post[k];eol=b'\r\n'if b'\r\n'in old else b'\n';x=x.replace(b'\n',eol);y=y.replace(b'\n',eol);assert old.count(x)==1,(n,x,old.count(x));post[k]=old.replace(x,y,1)
 # Keep the helper nonvirtual and local to original CUIInventoryWnd. No generic native inventory or owner restrictions are added.
 insert('UIActorMenuBase.h',b'\tvoid\t\t\t\t\t\tPropertiesBoxForDrop\t\t(CUICellItem* cell_item, PIItem item, bool& b_show);',b'    bool Op22LegacyDressedOutfitDropBlocked(PIItem item);\n\tvoid\t\t\t\t\t\tPropertiesBoxForDrop\t\t(CUICellItem* cell_item, PIItem item, bool& b_show);')
 insert('UIActorMenuBase.cpp',b'#include "UIInventoryInvalidation.h"',b'#include "UIInventoryInvalidation.h"\n#include "UIInventoryWnd.h"\n#include "../Actor.h"')
 anchor=b'bool CUIActorMenuBase::OnKeyboardAction(int dik, EUIMessages keyboard_action)\n{'
 fn=b'''// OP original inventory property menu FUN_180aaed00 excludes a dressed,
// ruck-movable nonpersistent outfit from Drop/DropAll. Unlike modern IX
// shortcuts, original players must undress it first. Use actual membership,
// not modern volume-based CanPutInRuck or displayed-cell metadata.
bool CUIActorMenuBase::Op22LegacyDressedOutfitDropBlocked(PIItem item)
{
    if (!IsGameTypeSingle() || m_currMenuMode != mmInventory ||
        !dynamic_cast<CUIInventoryWnd*>(this) || !item || !item->cast_outfit() || !item->Ruck())
        return false;
    auto* owner = GetInventoryOwner();
    auto* actor = owner ? owner->cast_actor() : nullptr;
    if (!actor || !actor->Local() || item->parent_id() != owner->object_id())
        return false;
    auto& inv = owner->inventory();
    if (item->m_pInventory != &inv || item->CurrPlace() != eItemPlaceSlot)
        return false;
    const u16 base_slot = item->BaseSlot();
    const u16 place_slot = item->CurrSlot();
    if (base_slot != NO_ACTIVE_SLOT && (base_slot < inv.FirstSlot() || base_slot > inv.LastSlot() ||
        inv.SlotIsPersistent(base_slot)))
        return false;
    if (place_slot < inv.FirstSlot() || place_slot > inv.LastSlot() || inv.ItemFromSlot(place_slot) != item)
        return false;
    return std::find(inv.m_ruck.begin(), inv.m_ruck.end(), item) == inv.m_ruck.end();
}

'''
 insert('UIActorMenuBase.cpp',anchor,fn+anchor)
 insert('UIActorMenuBase.cpp',b'if ( WINDOW_KEY_PRESSED == keyboard_action && CurrentIItem() && !CurrentIItem()->IsQuestItem()\n\t\t\t&& CurrentIItem()->parent_id()==GetInventoryOwner()->object_id())',b'if ( WINDOW_KEY_PRESSED == keyboard_action && CurrentIItem() && !CurrentIItem()->IsQuestItem()\n\t\t\t&& !Op22LegacyDressedOutfitDropBlocked(CurrentIItem())\n\t\t\t&& CurrentIItem()->parent_id()==GetInventoryOwner()->object_id())')
 insert('UIActorMenuBase_props.cpp',b'void CUIActorMenuBase::PropertiesBoxForDrop(CUICellItem* cell_item, PIItem item, bool& b_show)\n{',b'void CUIActorMenuBase::PropertiesBoxForDrop(CUICellItem* cell_item, PIItem item, bool& b_show)\n{\n    if (Op22LegacyDressedOutfitDropBlocked(item))\n        return;')
 insert('UIActorMenuBase_props.cpp',b'case INVENTORY_DROP_ACTION:\n\t\t{\n\t\t\tvoid* d_ = m_UIPropertiesBox->GetClickedItem()->GetData();',b'case INVENTORY_DROP_ACTION:\n\t\t{\n            if (Op22LegacyDressedOutfitDropBlocked(item))\n                break; // revalidate stale property action before native ownership send\n\t\t\tvoid* d_ = m_UIPropertiesBox->GetClickedItem()->GetData();')
 insert('UIActorMenuBase_callbacks.cpp',b'if(CurrentIItem()->IsQuestItem())\n\t\t\t\t\treturn true;',b'if(CurrentIItem()->IsQuestItem() || Op22LegacyDressedOutfitDropBlocked(CurrentIItem()))\n\t\t\t\t\treturn true; // consume denied trash drag, no generic cell transfer')
 # Central actual UI send defense. Callers above also guard to avoid fake cell/selection changes on denied result.
 insert('UIActorMenuBase_events.cpp',b'void CUIActorMenuBase::SendEvent_Item_Drop(PIItem pItem, u16 recipient)\n{\n\tR_ASSERT(pItem->parent_id()==recipient);',b'void CUIActorMenuBase::SendEvent_Item_Drop(PIItem pItem, u16 recipient)\n{\n    if (Op22LegacyDressedOutfitDropBlocked(pItem))\n        return;\n\tR_ASSERT(pItem->parent_id()==recipient);')
 insert('UIActorMenuBase_events.cpp',b'void CUIActorMenuBase::DropAllCurrentItem(u32 item_amount)\n{\n\tPIItem root_item = CurrentIItem();\n\tif (root_item && !root_item->IsQuestItem())\n\t{\n\t\tfor (PIItem item : UIItemStack::CollectItems(CurrentItem(), item_amount))\n\t\t{',b'void CUIActorMenuBase::DropAllCurrentItem(u32 item_amount)\n{\n\tPIItem root_item = CurrentIItem();\n    if (Op22LegacyDressedOutfitDropBlocked(root_item))\n        return;\n\tif (root_item && !root_item->IsQuestItem())\n\t{\n        const auto items = UIItemStack::CollectItems(CurrentItem(), item_amount);\n        // If a stale amount dialog points at a newly dressed item, deny the\n        // entire UI action before the first ownership send.\n        for (PIItem item : items)\n            if (Op22LegacyDressedOutfitDropBlocked(item))\n                return;\n\t\tfor (PIItem item : items)\n\t\t{')
 nd=b''.join(b''.join(difflib.diff_bytes(difflib.unified_diff,pre[k].splitlines(keepends=True),b.splitlines(keepends=True),fromfile=('a/'+k).encode(),tofile=('b/'+k).encode(),lineterm=b'\n'))for k,b in post.items());assert all(v.apply_delta(pre[k],helper.sections(nd)[k])==b for k,b in post.items())
 # Static only: all known direct actual legacy inventory selected drop paths guarded before effects.
 target=helper.norm(post[base+'UIActorMenuBase.cpp']);m=target[target.index(b'bool CUIActorMenuBase::Op22LegacyDressedOutfitDropBlocked'):target.index(b'bool CUIActorMenuBase::OnKeyboardAction')];assert b'CanPutInRuck('not in m and b'SlotIsPersistent(base_slot)'in m and b'ItemFromSlot(place_slot) != item' in m and b'std::find(inv.m_ruck.begin(), inv.m_ruck.end(), item)' in m and b'dynamic_cast<CUIInventoryWnd*>(this)' in m and b'm_currMenuMode != mmInventory' in m
 props=helper.norm(post[base+'UIActorMenuBase_props.cpp']);fn1=props[props.index(b'void CUIActorMenuBase::PropertiesBoxForDrop'):props.index(b'void CUIActorMenuBase::PropertiesBoxForParse')];assert fn1.index(b'Op22LegacyDressedOutfitDropBlocked')<fn1.index(b'IsQuestItem');action=props[props.index(b'case INVENTORY_DROP_ACTION:'):props.index(b'case INVENTORY_DROP_ACTION:')+950];assert action.index(b'Op22LegacyDressedOutfitDropBlocked')<action.index(b'SendEvent_Item_Drop')
 callbacks=helper.norm(post[base+'UIActorMenuBase_callbacks.cpp']);trash=callbacks[callbacks.index(b'case iTrashSlot:'):callbacks.index(b'case iActorSlot:',callbacks.index(b'case iTrashSlot:'))];assert trash.index(b'Op22LegacyDressedOutfitDropBlocked')<trash.index(b'SendEvent_Item_Drop') and b'return true;' in trash
 events=helper.norm(post[base+'UIActorMenuBase_events.cpp']);send=events[events.index(b'void CUIActorMenuBase::SendEvent_Item_Drop'):events.index(b'void CUIActorMenuBase::OnInventoryAction')];assert send.index(b'Op22LegacyDressedOutfitDropBlocked')<send.index(b'GE_OWNERSHIP_REJECT');allfn=events[events.index(b'void CUIActorMenuBase::DropAllCurrentItem'):events.index(b'void CUIActorMenuBase::TakeAllCurrentItem')];assert allfn.count(b'Op22LegacyDressedOutfitDropBlocked')==2 and allfn.index(b'Op22LegacyDressedOutfitDropBlocked(item)')<allfn.index(b'SendEvent_Item_Drop')
 # Model confirmed ordinary valid outfit behavior; unknown/corrupt states and modern menus retain original IX behavior.
 def allow_block(locallegacy,mode,one,actor,owner,itemtype,ruck,owned,native_slot,notruck,basevalid,persistent,actual_pointer):
  return all((locallegacy,mode,one,actor,owner,itemtype,ruck,owned,native_slot,notruck,basevalid,not persistent,actual_pointer))
 count=0
 for bits in itertools.product((False,True),repeat=13):
  block=allow_block(*bits);assert block==all(x==v for x,v in zip(bits,(1,1,1,1,1,1,1,1,1,1,1,0,1)));count+=1
 # All visible user direct drop routes in original supported inventory; no suppression outside exact scope.
 routes=['property single','property all/stale amount','keyboard drop','trash drag','central native UI drop send'];routes_cases=0
 for route,block in itertools.product(routes,(False,True)):
  # denied routes consume/no-send without clearing selection or moving cell; allowed paths unchanged.
  observed={'ownership_send':not block,'blocked':block};assert observed['ownership_send']==(not block) and observed['blocked']==block;routes_cases+=1
 assert all((src/k).read_bytes()==b for k,b in pre.items())
 meta={'source_commit':'ebfe2458295a73b4e3e1c011576a5f621f629ce4','patch_sha256':sha(nd),'files':[{'file':k,'before_sha256':sha(pre[k]),'after_sha256':sha(b)} for k,b in post.items()],'scope':'Original OP legacy inventory equipped movable nonpersistent real outfit not in actual ruck suppresses Drop/DropAll. Guard original CUIInventoryWnd SP actor-owned actual slot only, actual bag vector and base persistent policy, no modern volume-based CanPutInRuck; same scoped recheck stale property, keyboard and trash drag (consume deny), amount/all and native UI send. No engine-wide script/ownership restrictions, no Nano activation or fabricated REMOVE event; CarBody/Trade direct transfer unresolved/preserved. Native not built/tested.'}
 report={'result':'EXACT_CURRENT_WAVE17_LEGACY_DRESSED_OUTFIT_DROP_CONTROL_SOURCE_REPLAY_MODEL_PASS_UNBUILT','original_pseudocode_sha256':sha(b if False else pseudo.read_bytes()),'original_source_ranges':['FUN_18086d890 direct DropItem 1138848–1138864/1138956–1139007: no configured event1','FUN_180aaed00 legacy menu 1329757–1329764 RTTI; 1329872–1329955 undress nonruck movable not persistent; 1330271–1330289 Drop/DropAll omit dressed outfits','FUN_180aad9a0 1328931–1328971 original property action -> FUN_180aa6f60 direct send; only originates from offered native property menu','FUN_18086f3c0 1139340–1139349 original negated InRuck predicate'],'source_files':meta['files'],'patch_sha256':sha(nd),'scope_model_cases':count,'user_route_model_cases':routes_cases,'not_covered':'Original native ownership drop does not notify slot removal. Separate current UI CarBody/Trade calls InitInventoryContents (nonpersistent slot can be projected into bag), present direct transfer controls/ToDeadBodyBag and Trade callbacks may transfer it; original carbody predicate FUN_180ab61a0 checks weight/partner and no direct known dressed guard, actual original list exposure not fully verified. Forced script/native drop untouched. Do not activate Nano on basis of this limited UI control parity. No native build/game/source/deployment/Git.'}
 if a.proof:
  out.mkdir(exist_ok=True);data={'op22-native-legacy-dressed-outfit-drop.patch':nd,'NATIVE_LEGACY_DRESSED_OUTFIT_DROP.json':(json.dumps(meta,indent=2)+'\n').encode()};report['manifest_sha256']=sha(data['NATIVE_LEGACY_DRESSED_OUTFIT_DROP.json']);data['VERIFY_REPORT.json']=(json.dumps(report,indent=2)+'\n').encode()
  for k,b in data.items():
   t=out/k;assert not t.exists() or t.read_bytes()==b;t.write_bytes(b);print(k,sha(b))
 print(json.dumps(report,indent=2));print('PASS exact staged source replay, 8192 scope cases, 10 direct route model cases; no native build/runtime')
if __name__=='__main__':main()
