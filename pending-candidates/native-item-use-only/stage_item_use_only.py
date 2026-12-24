#!/usr/bin/env python3
"""Stage original item_use_only native asynchronous nonconsuming actor-use path."""
from pathlib import Path
import argparse,difflib,hashlib,json,sys,subprocess,re
from stage_native_control_guards import rep,req,sha
ROOT='src/xrGame/'
H=ROOT+'inventory_item.h';C=ROOT+'inventory_item.cpp';M='src/xrServerEntities/xrMessages.h';UI=ROOT+'ui/UIActorMenuBase_events.cpp';P=ROOT+'ui/UIActorMenuBase_props.cpp';A=ROOT+'Actor_Events.cpp';S=ROOT+'xrServer.cpp'
FILES=[H,C,M,UI,P,A,S]
def edits(old):
 d={}
 d[H]=rep(old[H],b'\tbool m_can_trade = true;',b'\tbool m_can_trade = true;\n    bool m_op22_use_only = false; // original OP flag bit collides with IX FCanStack; separate bool', 'noncolliding use-only state')
 d[H]=rep(d[H],b'\tvirtual void Load(const char* section);',b'\tvirtual void Load(const char* section);\n    bool Op22UseOnly() const { return m_op22_use_only; }','real use-only getter')
 d[C]=rep(old[C],b'void CInventoryItem::Load(const char* section)\n{',b'void CInventoryItem::Load(const char* section)\n{\n    m_op22_use_only = READ_IF_EXISTS(pSettings, r_bool, section, "item_use_only", false);','original config key default false')
 d[M]=rep(old[M],b'\tGE_FORCEDWORD\t\t\t\t= u32(-1)',b'    // OP22 original item_use_only used a separate event. Append without shifting IX IDs.\n    GEG_OP22_PLAYER_ITEM_USE_ONLY,\n\tGE_FORCEDWORD\t\t\t\t= u32(-1)','append native user-only event')
 b=rep(old[UI],b'void CUIActorMenuBase::SendEvent_Item_Eat(PIItem pItem, u16 recipient)\n{',b'''void CUIActorMenuBase::SendEvent_Item_Eat(PIItem pItem, u16 recipient)
{
    // Legacy separate 0x35 event was a nonconsuming actor-owned use only.
    if(pItem && pItem->Op22UseOnly())
    {
        if(!IsGameTypeSingle() || pItem->parent_id()!=recipient)
            return;
        NET_Packet event;
        CGameObject::u_EventGen(event, GEG_OP22_PLAYER_ITEM_USE_ONLY, recipient);
        event.w_u16(pItem->object().ID());
        CGameObject::u_EventSend(event);
        clear_highlight_lists();
        return;
    }''','actual native asynchronous actor-owned item-only use packet')
 anchor=b'\tPIItem item\t= (PIItem)cell_itm->m_pData;\n\n\tCBottleItem*'
 d[UI]=rep(b,anchor,b'''\tPIItem item\t= (PIItem)cell_itm->m_pData;
    if (!item) return false;
    if (item->Op22UseOnly())
    {
        if (!IsGameTypeSingle() || !GetInventoryOwner() || item->parent_id() != GetInventoryOwner()->object_id() || !item->Useful())
            return false;
        SendEvent_Item_Eat(item, GetInventoryOwner()->object_id());
        PlaySnd(eItemUse);
        return true;
    }

\tCBottleItem*''','actual menu TryUseItem accepts legacy use-only without CEatableItem')
 d[P]=rep(old[P],b'act_str = READ_IF_EXISTS(pSettings, r_string, section_name, "default_use_text", 0);',b'act_str = item->Op22UseOnly() && IsGameTypeSingle() ? "st_use" : READ_IF_EXISTS(pSettings, r_string, section_name, "default_use_text", 0);','original inventory st_use row for use-only')
 d[A]=rep(old[A],b'\tcase GEG_PLAYER_ITEM2SLOT:\n\tcase GEG_PLAYER_ITEM2BELT:',b'''    case GEG_OP22_PLAYER_ITEM_USE_ONLY:
    {
        P.r_u16(id);
        if(!IsGameTypeSingle() || !g_Alive()) break;
        CObject* obj=Level().Objects.net_Find(id);
        if(!obj || obj->getDestroy() || obj->H_Parent()!=this) break;
        CGameObject* game_object=obj->cast_game_object();
        CInventoryItem* item=game_object?game_object->cast_inventory_item():nullptr;
        if(!item || !item->Op22UseOnly() || item->m_pInventory!=&inventory()) break;
        // Original OP CActor::OnEvent case 0x35 invoked actor callback.use_object only;
        // unlike eat, no UseBy, condition/portion decrement, removal, or inventory move.
        callback(GameObject::eUseObject)(game_object->lua_game_object());
        break;
    }
\tcase GEG_PLAYER_ITEM2SLOT:
\tcase GEG_PLAYER_ITEM2BELT:''','actual native actor use-only original callback, no item consumption')
 d[S]=rep(old[S],b'\t\tcase GEG_PLAYER_ACTIVATE_SLOT:\n\t\tcase GEG_PLAYER_ITEM_EAT:',b'''        case GEG_OP22_PLAYER_ITEM_USE_ONLY:
        {
            // Single-player only; the destination actor revalidates exact item ownership.
            if(IsGameTypeSingle() && SV_Client)
                SendTo(SV_Client->ID, P, net_flags(true, true));
        }
        break;
\t\tcase GEG_PLAYER_ACTIVATE_SLOT:
\t\tcase GEG_PLAYER_ITEM_EAT:''','singleplayer local server forwards separate use-only event')
 return d

def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args();src=a.repo/'.local/ixray-source';req(not a.output.exists(),'fresh stage only');old={x:(src/x).read_bytes() for x in FILES};new=edits(old);sys.path.insert(0,str(a.repo/'tools'));from verify_native_patch_chain import apply_delta
 delta=b'';recs=[];a.output.mkdir(parents=True)
 for rel,b in new.items():
  d=b''.join(difflib.diff_bytes(difflib.unified_diff,old[rel].splitlines(True),b.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()));req(d and apply_delta(old[rel],d)==b,'exact replay '+rel);delta+=d;recs.append({'file':rel,'before_sha256':sha(old[rel]),'after_sha256':sha(b)})
  q=a.output/'candidate'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
 patch=a.output/'op22-native-item-use-only.patch';patch.write_bytes(delta);obj={'source_commit':subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip(),'patch_sha256':sha(delta),'files':recs,'scope':'Original OP item_use_only config, separate appended asynchronous event, actual inventory st_use and TryUseItem accepts actor-owned SP use-only, actor event exact callback only no consumption, original ordinary eat unchanged. Original bit 0x2000 collides native FCanStack so separate boolean; original event 0x35 collides native event numbering so append.','validation':'Exact source replay and git apply --check; native build/runtime pending.'};(a.output/'NATIVE_ITEM_USE_ONLY.json').write_text(json.dumps(obj,indent=2),encoding='ascii');subprocess.run(['git','-C',str(src),'apply','--check','--verbose',str(patch)],check=True);print(json.dumps(obj,indent=2))
if __name__=='__main__':main()
