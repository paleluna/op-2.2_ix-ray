from pathlib import Path
import sys,hashlib,difflib,json,re,xml.etree.ElementTree as ET
R,D,S,O=map(Path,sys.argv[1:]);src=R/'.local/ixray-source';COMMIT='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
sha=lambda b:hashlib.sha256(b).hexdigest()
def rep(b,a,z):
 a=a.encode();z=z.encode();eol=b'\r\n' if b'\r\n' in b else b'\n';a=a.replace(b'\n',eol);z=z.replace(b'\n',eol)
 assert b.count(a)==1,(a,b.count(a));return b.replace(a,z,1)
def group(name,rows,native=False):
 out=b'';files=[]
 for n,b,a in rows:
  assert b!=a
  out+=b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(keepends=True),a.splitlines(keepends=True),fromfile=('a/'+n).encode(),tofile=('b/'+n).encode()))
  files.append({'file':n,'before_sha256':sha(b),'after_sha256':sha(a)})
  p=S/'isolated-postimages'/name/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(a)
 m={'scope':name,'patch_sha256':sha(out),'files':files}
 if native:m['source_commit']=COMMIT
 p=S/f'op22-{name}.patch';p.write_bytes(out);(S/(name.upper().replace('-','_')+'.json')).write_text(json.dumps(m,indent=2)+'\n');print(name,m['patch_sha256'],files)
 return m
native=[]
for fn,h in {'UIInventoryWnd.h':'abd191a83bf19bca8b00bdacfd60ffa67fcac84e2a0f6f5204ae4bf4727bf4ab','UIInventoryWnd.cpp':'c6419c0b30c0babec1812c71b42a82e65e177aee7f7f595e0e60410d6a689dc4','UIActorMenuBase_callbacks.cpp':'15805f9397ffe3137914a1d3ed6a2e64461d7f9c4e845a1b8c166449b9fdcf69'}.items():
 n='src/xrGame/ui/'+fn;b=(src/n).read_bytes();assert sha(b)==h;a=b
 if fn=='UIInventoryWnd.h':
  a=rep(a,'class CInventory;','class CInventory;\nclass CActor;\n#include <array>')
  a=rep(a,'virtual ~CUIInventoryWnd() = default;','virtual ~CUIInventoryWnd();\n\t// OP legacy quick entries are section references, never physical inventory slots.\n\tbool Op22DropIntoQuickSlot(CUICellItem* item, CUIDragDropListEx* source, CUIDragDropListEx* target);\n\tvoid Op22RefreshQuickSlots() { m_op22QuickDirty = true; }')
  a=rep(a,'protected:\n\tCUIStatic','''private:
	static constexpr int Op22QuickUiCount = 5;
	std::array<CUIDragDropListEx*, Op22QuickUiCount> m_op22QuickLists{};
	std::array<shared_str, Op22QuickUiCount> m_op22QuickShownSections{};
	bool m_op22QuickDirty = true;
	u32 m_op22QuickLastFrame = 0;
	CActor* Op22QuickSlotActor();
	int Op22QuickSlotIndex(const CUIDragDropListEx* list) const;
	void Op22InitQuickSlots(CUIXml& uiXml);
	void Op22ClearQuickVisuals();
	void Op22UpdateQuickVisuals();
	bool Op22OnQuickSourceDrop(CUICellItem* reference);
	bool Op22OnQuickSourceDblClick(CUICellItem* reference);
protected:
	CUIStatic''')
 elif fn=='UIInventoryWnd.cpp':
  a=rep(a,'#include "UIDragDropListEx.h"','#include "UIDragDropListEx.h"\n#include "UICellItem.h"\n#include <algorithm>\n#include <cmath>')
  a=rep(a,'#define\t\t\t\tINVENTORY_ITEM_XML','''namespace
{
// Original FUN_180aaae10/180aaae60 builds a section-only icon. It enlarges
// 1x1 to the quick grid and otherwise clamps each axis, without taking an item.
// This native proxy deliberately has no PIItem and does not enter generic
// inventory selection, editor/debug hover, item use or ownership callbacks.
class CUIOp22QuickReferenceCell final : public CUICellItem
{
public:
    CUIOp22QuickReferenceCell(const char* section, const Frect& uv, const Ivector2& grid)
        : CUICellItem(nullptr)
    {
        m_grid_size = grid;
        SetShader(InventoryUtilities::GetEquipmentIconsShader(
            READ_IF_EXISTS(pSettings, r_string, section, "icons_texture", nullptr)));
        SetTextureRect(uv);
        SetStretchTexture(true);
        TextureOn();
        SetVisual(nullptr);
        if (m_pConditionState) m_pConditionState->Show(false);
    }
    void Update() override
    {
        if (IsOwnerListValid()) CUI3dStatic::Update();
    }
    bool OnKeyboardAction(int dik, EUIMessages action) override
    {
        return CUI3dStatic::OnKeyboardAction(dik, action);
    }
};

CUICellItem* Op22MakeQuickReference(const shared_str& section, const Ivector2& capacity)
{
    const char* name = section.c_str();
    if (!name || !*name || !pSettings || !pSettings->section_exist(name)) return nullptr;
    for (const char* key : {"inv_grid_x", "inv_grid_y", "inv_grid_width", "inv_grid_height"})
        if (!pSettings->line_exist(name, key)) return nullptr;
    const float x = pSettings->r_float(name, "inv_grid_x");
    const float y = pSettings->r_float(name, "inv_grid_y");
    const float width = pSettings->r_float(name, "inv_grid_width");
    const float height = pSettings->r_float(name, "inv_grid_height");
    const float scale = READ_IF_EXISTS(pSettings, r_float, name, "inv_scale", 1.f);
    if (!std::isfinite(x) || !std::isfinite(y) || !std::isfinite(width) ||
        !std::isfinite(height) || !std::isfinite(scale) || x < 0.f || y < 0.f ||
        width < 1.f || height < 1.f || scale <= 0.f || capacity.x < 1 || capacity.y < 1)
        return nullptr;
    Frect uv;
    uv.lt.set(x * INV_GRID_WIDTH(scale), y * INV_GRID_HEIGHT(scale));
    uv.rb.set(uv.lt.x + width * INV_GRID_WIDTH(scale), uv.lt.y + height * INV_GRID_HEIGHT(scale));
    if (!std::isfinite(uv.x1) || !std::isfinite(uv.x2) || !std::isfinite(uv.y1) || !std::isfinite(uv.y2))
        return nullptr;
    Ivector2 size;
    if (width == 1.f && height == 1.f) size = capacity;
    else size.set(iFloor(std::min(width, float(capacity.x))), iFloor(std::min(height, float(capacity.y))));
    return new CUIOp22QuickReferenceCell(name, uv, size);
}
}

#define\t\t\t\tINVENTORY_ITEM_XML''')
  # UIItemStateDisplay is forward declared by UICellItem; full type needed for Show call.
  a=rep(a,'#include "UICellItem.h"','#include "UICellItem.h"\n#include "../../xrUI/Widgets/UIItemStateDisplay.h"\n#include "../../xrUI/UICursor.h"')
  a=rep(a,'void CUIInventoryWnd::HideDialog()','''CUIInventoryWnd::~CUIInventoryWnd()
{
    Op22ClearQuickVisuals();
}

CActor* CUIInventoryWnd::Op22QuickSlotActor()
{
    CObject* current = Level().CurrentEntity();
    CActor* actor = current ? current->cast_actor() : nullptr;
    if (!actor || actor->cast_inventory_owner() != m_pInvOwner || !actor->Local() || !actor->g_Alive() ||
        !actor->Op22LegacyQuickSlotsEnabled()) return nullptr;
    return actor;
}

int CUIInventoryWnd::Op22QuickSlotIndex(const CUIDragDropListEx* list) const
{
    if (!list) return -1;
    for (int i = 0; i < Op22QuickUiCount; ++i)
        if (m_op22QuickLists[i] == list) return i;
    return -1;
}

void CUIInventoryWnd::Op22InitQuickSlots(CUIXml& uiXml)
{
    if (!::Op22LegacyQuickSlotsEnabled()) return;
    // All five actual UI lists (original dragdrop_quick0..4) or none. Unknown
    // legacy skins are not silently partially wired and never trigger XML fatal.
    for (int i = 0; i < Op22QuickUiCount; ++i)
    {
        string64 path;
        xr_sprintf(path, "dragdrop_quick%d", i);
        if (!uiXml.NavigateToNode(path, 0) || uiXml.ReadAttribInt(path, 0, "rows_num", 0) != 2 ||
            uiXml.ReadAttribInt(path, 0, "cols_num", 0) != 2 ||
            uiXml.ReadAttribInt(path, 0, "cell_width", 0) <= 0 ||
            uiXml.ReadAttribInt(path, 0, "cell_height", 0) <= 0)
        {
            Msg("! OP22 quick slots: this inventory layout lacks all five valid grids");
            return;
        }
    }
    for (int i = 0; i < Op22QuickUiCount; ++i)
    {
        string64 path;
        xr_sprintf(path, "dragdrop_quick%d", i);
        auto* list = new CUIDragDropListEx();
        m_op22QuickLists[i] = list;
        AttachChild(list);
        list->SetAutoDelete(true);
        CUIXmlInitGame::InitDragDropListEx(uiXml, path, 0, list);
        list->SetGrouping(false);
        list->SetAutoGrow(false);
        list->SetCustomPlacement(false);
        list->SetConditionProgBarVisibility(false);
        // Unlike physical bag/slot lists, do NOT BindDragDropListEvents: section
        // references have no PIItem and never go through normal item operations.
        list->m_f_item_drop = CUIDragDropListEx::DRAG_CELL_EVENT(this, &CUIInventoryWnd::Op22OnQuickSourceDrop);
        list->m_f_item_db_click = CUIDragDropListEx::DRAG_CELL_EVENT(this, &CUIInventoryWnd::Op22OnQuickSourceDblClick);
    }
}

void CUIInventoryWnd::Op22ClearQuickVisuals()
{
    for (int i = 0; i < Op22QuickUiCount; ++i)
    {
        if (m_op22QuickLists[i]) m_op22QuickLists[i]->ClearAll(true);
        m_op22QuickShownSections[i] = shared_str();
    }
    m_op22QuickDirty = true;
}

void CUIInventoryWnd::Op22UpdateQuickVisuals()
{
    // Never delete a selected/dragged proxy synchronously from its callback.
    if (!m_op22QuickLists[0] || CUIDragDropListEx::m_drag_item || !IsShown()) return;
    if (!m_op22QuickDirty && Device.dwFrame - m_op22QuickLastFrame < 15u) return;
    CActor* actor = Op22QuickSlotActor();
    if (!actor) return;
    m_op22QuickLastFrame = Device.dwFrame;
    m_op22QuickDirty = false;
    for (int i = 0; i < Op22QuickUiCount; ++i)
    {
        auto* list = m_op22QuickLists[i];
        const shared_str section = actor->Op22QuickSlotSection(u8(i));
        if (section != m_op22QuickShownSections[i])
        {
            list->ClearAll(true);
            m_op22QuickShownSections[i] = section;
            if (section.size())
            {
                if (auto* cell = Op22MakeQuickReference(section, list->CellsCapacity()))
                    list->SetItem(cell, Ivector2().set(0, 0));
                else
                    Msg("! OP22 quick slots: missing section icon [%s]", section.c_str());
            }
        }
        if (list->ItemsCount() == 1)
        {
            // Persistent section reference remains visible when no actual
            // eligible owned item exists. Dimmed: stock adapted UI convention.
            const bool available = actor->Op22QuickSlotItem(u8(i)) != nullptr;
            list->GetItemIdx(0)->SetTextureColor(color_rgba(255, 255, 255, available ? 255 : 100));
        }
    }
}

bool CUIInventoryWnd::Op22DropIntoQuickSlot(CUICellItem* cell, CUIDragDropListEx* source, CUIDragDropListEx* target)
{
    const int index = Op22QuickSlotIndex(target);
    if (index < 0) return false; // ordinary inventory drop: unchanged original path
    // Recognized target must consume the drop even if assignment fails. Never
    // let the generic drag fallback move/remove a real owned inventory widget.
    CActor* actor = Op22QuickSlotActor();
    Frect targetRect;
    target->GetAbsoluteRect(targetRect);
    if (!actor || !IsShown() || !source || !cell || !cell->IsOwnerListValid() ||
        cell->OwnerList() != source || !targetRect.in(GetUICursor().GetCursorPosition())) return true;
    bool physicalSource = source == GetActorList() || source == GetBeltList();
    for (u8 i = 1; i <= LAST_SLOT; ++i)
        physicalSource = physicalSource || source == m_pInvList[i];
    if (!physicalSource || !cell->HasValidInventoryBinding()) return true;
    PIItem item = static_cast<PIItem>(cell->m_pData);
    auto& inventory = actor->inventory();
    // Pointer identity in authoritative native ownership before dereferencing.
    if (std::find(inventory.m_all.begin(), inventory.m_all.end(), item) == inventory.m_all.end()) return true;
    auto* object = item->cast_game_object();
    if (!object || item->m_pInventory != &inventory || object->H_Parent() != actor ||
        !object->Local() || object->getDestroy() || object->object_removed() || item->is_helper_item()) return true;
    if (actor->Op22SetQuickSlot(u8(index), object->cNameSect())) Op22RefreshQuickSlots();
    return true;
}

bool CUIInventoryWnd::Op22OnQuickSourceDrop(CUICellItem* reference)
{
    const int sourceIndex = reference ? Op22QuickSlotIndex(reference->OwnerList()) : -1;
    CActor* actor = Op22QuickSlotActor();
    if (!actor || sourceIndex < 0 || !reference->IsOwnerListValid() || !CUIDragDropListEx::m_drag_item ||
        m_op22QuickLists[sourceIndex]->ItemsCount() != 1 ||
        m_op22QuickLists[sourceIndex]->GetItemIdx(0) != reference || reference->m_pData) return true;
    const int targetIndex = Op22QuickSlotIndex(CUIDragDropListEx::m_drag_item->BackList());
    if (targetIndex >= 0)
    {
        Frect targetRect;
        m_op22QuickLists[targetIndex]->GetAbsoluteRect(targetRect);
        if (targetRect.in(GetUICursor().GetCursorPosition()))
            actor->Op22MoveQuickSlot(u8(sourceIndex), u8(targetIndex));
    }
    else actor->Op22ClearQuickSlot(u8(sourceIndex)); // original drag outside quick area removes reference only
    Op22RefreshQuickSlots();
    return true;
}

bool CUIInventoryWnd::Op22OnQuickSourceDblClick(CUICellItem* reference)
{
    const int index = reference ? Op22QuickSlotIndex(reference->OwnerList()) : -1;
    CActor* actor = Op22QuickSlotActor();
    if (actor && index >= 0 && reference->IsOwnerListValid() && !reference->m_pData &&
        m_op22QuickLists[index]->ItemsCount() == 1 && m_op22QuickLists[index]->GetItemIdx(0) == reference)
    {
        actor->Op22ClearQuickSlot(u8(index));
        Op22RefreshQuickSlots();
    }
    return true;
}

void CUIInventoryWnd::HideDialog()''')
  a=rep(a,'inherited::InitSlots\t\t\t\t(uiXml);','inherited::InitSlots\t\t\t\t(uiXml);\n\tOp22InitQuickSlots(uiXml);')
  a=rep(a,'inherited::Update\t\t\t\t\t();\n}', 'inherited::Update\t\t\t\t\t();\n\tOp22UpdateQuickVisuals();\n}')
  a=rep(a,'InitInventory();\n\n\t\tif (!IsGameTypeSingle())','InitInventory();\n        Op22RefreshQuickSlots();\n\n\t\tif (!IsGameTypeSingle())')
  a=rep(a,'ClearAllLists();\n\n\t\t//','ClearAllLists();\n        Op22ClearQuickVisuals();\n\n\t\t//')
 else:
  a=rep(a,'EDDListType t_new = GetListType(new_owner);','''// OP quick lists are reference-only. Recognize actual legacy target before
    // GetListType and generic ownership-moving drop logic. Rejected assignment
    // still consumes this drag (including disallowed groups/caps).
    if (auto* legacy = dynamic_cast<CUIInventoryWnd*>(this))
        if (legacy->Op22DropIntoQuickSlot(itm, old_owner, new_owner)) return true;

	EDDListType t_new = GetListType(new_owner);''')
 native.append((n,b,a))
group('native-legacy-quick-ui',native,True)
# Base 4:3 physical slot recovery independently deployable: use archived original
# exact geometry except retained current shotgun/pistol/rifle/outfit layout and belt anchor.
base='gamedata/configs/ui/inventory_new.xml';wide='gamedata/configs/ui/inventory_new_16.xml';b=(D/base).read_bytes();w=(D/wide).read_bytes();assert sha(b)=='e8f61fd7c12f51de088cf14f6f5e58e7f83214e9b24349591fd3013978dc4f4b';assert sha(w)=='d1ebaa9a2dbe9c2b9784cba768f78d1507fce76ba70c0b5c455a4d29aec09250';a=b
orig=(O/'gamedata.dbz_patch_config_ui_inventory_new.xml').read_bytes();origw=(O/'gamedata.dbz_patch_config_ui_inventory_new_16.xml').read_bytes();assert sha(orig)=='0048bab51ca85b139e5eafeeff6a07c0a09004116e5740eb29bbbcbc6e451196' and sha(origw)=='a0c25cfd7707a090c42e2b45dbdcc35ee16e1eb3a8e02c24f2a66baf29f2a3c8'
def original_attrs(data,tag):
 m=re.search(rb'<'+tag.encode()+rb'\b([^>]*)>',data);assert m,tag
 attrs={k.decode():v.decode() for k,v in re.findall(rb'(\w+)\s*=\s*"([^"]*)"',m[1])};return attrs
orig_names={1:('Knife','dragdrop_knife'),5:('Binoc','dragdrop_apparatus'),9:('Detector','dragdrop_detector_arts'),12:('Helmet','dragdrop_detector_anoms'),13:('Backpack','dragdrop_pnv')}
for slot,(comment,tag) in orig_names.items():
 attr=original_attrs(orig,tag);geom=' '.join(k+'="'+attr[k]+'"' for k in ('x','y','width','height','cell_width','cell_height','rows_num','cols_num'));cond=' condition_progress_bar="1"' if slot==1 else ''
 a=rep(a,f'<slot> <!-- {comment} -->\n\t\t</slot>',f'<slot> <!-- OP22 original {tag}, physical {slot} -->\n\t\t\t<slot_dragdrop {geom}{cond}/>\n\t\t</slot>')
attr=original_attrs(orig,'dragdrop_biodev');geom=' '.join(k+'="'+attr[k]+'"' for k in ('x','y','width','height','cell_width','cell_height','rows_num','cols_num'));a=rep(a,'\t</inventory_slot_wnd>',f'\t\t<slot> <!-- OP22 BIODEV, physical 15 -->\n\t\t\t<slot_dragdrop {geom}/>\n\t\t</slot>\n\t</inventory_slot_wnd>')
assert original_attrs(orig,'dragdrop_belt')['rows_num']=='2' and original_attrs(orig,'dragdrop_belt')['cols_num']=='7'
a=rep(a,'<dragdrop_belt x="645" y="136" width="410" height="60"\n            cell_width = "60" cell_height="60" rows_num="1" cols_num="5"/>','<dragdrop_belt x="645" y="136" width="306" height="100"\n            cell_width = "43" cell_height="35" rows_num="2" cols_num="7"/>')
group('gamedata-legacy-inventory-base-functional',[(base,b,a)])
quick=[]
for name,pre,original,xs in [(base,a,orig,[560,621,682,743,804]),(wide,w,origw,[550,591,632,673,714])]:
 tags=[]
 for i,x in enumerate(xs):
  tag=f'dragdrop_quick{i}';attrs=original_attrs(original,tag)
  assert attrs['cols_num']==attrs['rows_num']=='2'
  attrs['x']=str(x);attrs['y']='84'
  fields=' '.join(k+'="'+attrs[k]+'"' for k in ('x','y','width','height','cell_width','cell_height','rows_num','cols_num'))
  tags.append(f'\t<{tag} {fields} custom_placement="0" group_similar="0"/>')
 q=rep(pre,'\t</inventory_slot_wnd>','\t</inventory_slot_wnd>\n\n\t<!-- OP22 original five reference slots: safe adapted positions above belt. -->\n'+'\n'.join(tags))
 quick.append((name,pre,q))
 # XML strict parse, exact 15 physical slots and six special visible; all original
 # visible slots retained; quick/reference/belt actionable areas strictly disjoint.
 doc=ET.fromstring(q);slots=doc.findall('./inventory_slot_wnd/slot');assert len(slots)==15
 rects=[]
 for i,slot in enumerate(slots,1):
  l=slot.find('slot_dragdrop');
  if l is not None:rects.append((f'physical{i}',l))
 assert {n for n,e in rects}=={f'physical{i}' for i in [1,2,3,5,7,9,12,13,14,15]}
 for i in range(5):rects.append((f'quick{i}',doc.find(f'./dragdrop_quick{i}')))
 rects.append(('belt',doc.find('./dragdrop_belt')))
 def rectangle(e):return tuple(float(e.attrib[k]) for k in ('x','y','width','height'))
 def overlap(r,s):x,y,w,h=r;X,Y,W,H=s;return max(x,X)<min(x+w,X+W) and max(y,Y)<min(y+h,Y+H)
 for i,(tag,e) in enumerate(rects):
  x,y,ww,hh=rectangle(e);assert x>=0 and y>=0 and x+ww<=1024 and y+hh<=768,(tag,rectangle(e))
  if tag.startswith('quick'):
   assert int(e.attrib['cell_width'])*2==ww and int(e.attrib['cell_height'])*2==hh
  for other,f in rects[i+1:]:assert not overlap(rectangle(e),rectangle(f)),(name,tag,other)
  # Top quick controls disjoint from all nondecorative root widgets; bag is
  # relative under bag_static in native and checked at that physical offset.
  if tag.startswith('quick'):
   for e2 in list(doc):
    if e2.tag in ('main','belt_slots','back','bottom_static','gamepad_legend','dragdrop_bag','dragdrop_belt') or e2.tag.startswith('dragdrop_quick') or not all(k in e2.attrib for k in ('x','y','width','height')):continue
    assert not overlap(rectangle(e),rectangle(e2)),(name,tag,e2.tag)
   parent=doc.find('bag_static');bag=doc.find('dragdrop_bag');px,py,_,_=rectangle(parent);bx,by,bw,bh=rectangle(bag);assert not overlap(rectangle(e),(px+bx,py+by,bw,bh))
 assert int(doc.find('dragdrop_belt').attrib['rows_num'])*int(doc.find('dragdrop_belt').attrib['cols_num'])==14
 print('geometry pass',name,[(tag,rectangle(e)) for tag,e in rects])
group('gamedata-legacy-quick-ui',quick)
