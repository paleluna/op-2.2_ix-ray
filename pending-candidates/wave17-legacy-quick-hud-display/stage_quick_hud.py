from pathlib import Path
import sys,hashlib,difflib,json,re,xml.etree.ElementTree as ET
R,D,S=map(Path,sys.argv[1:]);src=R/'.local/ixray-source';COMMIT='ebfe2458295a73b4e3e1c011576a5f621f629ce4';sha=lambda b:hashlib.sha256(b).hexdigest()
def rep(b,a,z):
 a=a.encode();z=z.encode();eol=b'\r\n' if b'\r\n' in b else b'\n';a=a.replace(b'\n',eol);z=z.replace(b'\n',eol);assert b.count(a)==1,(a,b.count(a));return b.replace(a,z,1)
def group(name,rows,native=False):
 raw=b'';files=[]
 for n,b,a in rows:
  assert b!=a;raw+=b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(keepends=True),a.splitlines(keepends=True),fromfile=('a/'+n).encode(),tofile=('b/'+n).encode()));files.append({'file':n,'before_sha256':sha(b),'after_sha256':sha(a)});p=S/'isolated-postimages'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(a)
 m={'scope':name,'patch_sha256':sha(raw),'files':files}
 if native:m['source_commit']=COMMIT;m['requires_quick_backend_api']='66aeb26ee179402d61fb35886041a5e0eb48c853a6e4bbe62fb869f584a09418'
 (S/f'op22-{name}.patch').write_bytes(raw);(S/(name.upper().replace('-','_')+'.json')).write_text(json.dumps(m,indent=2)+'\n');print(json.dumps(m,indent=2));return m
rows=[]
for n,h in {'src/xrGame/ui/UIMainIngameWnd.h':'bca108b5be7efd9c6a89f0f81f904671a3132690289450cc93ccf9af7f191a00','src/xrGame/ui/UIMainIngameWnd.cpp':'78987b45777eb61f918572a0b1054c75eb9c5c7f36cc8256047931db8d3fc917','src/xrGame/console_commands.cpp':'b19944b99d8dc3dc4c9521ef66586ae1449f2a769e9c5f1e465c655e461c154e'}.items():
 b=(src/n).read_bytes();assert sha(b)==h,(n,sha(b));a=b
 if n.endswith('.h'):
  a=rep(a,'#include "UIHudQuickSlotFx.h"','''#include "UIHudQuickSlotFx.h"
#include <array>

// Original OP flags 0x8000/0x10000 collide with IX modern HUD options. Keep
// independent state under original console command names, not shared bit masks.
inline constexpr u32 Op22QuickHudVisible = 1u << 0;
inline constexpr u32 Op22QuickHudEmptyVisible = 1u << 1;
extern Flags32 g_op22QuickHudFlags;''')
  for i in range(1,5):a=rep(a,f'CUIStatic* m_QuickSlotText{i};',f'CUIStatic* m_QuickSlotText{i} = nullptr;')
  a=rep(a,'protected:\n// Panel fade state','''private:
    static constexpr int Op22QuickHudCount = 5;
    struct Op22QuickHudSlot
    {
        CUIWindow* frame = nullptr;
        CUIStatic* icon = nullptr;
        CUIStatic* key = nullptr;
        CUIStatic* count = nullptr;
        shared_str section;
        bool iconReady = false;
    };
    std::array<Op22QuickHudSlot, Op22QuickHudCount> m_op22QuickHudSlots{};
    CUIWindow* m_op22QuickHudPanel = nullptr;
    bool m_op22QuickHudReady = false;
    float m_op22QuickHudCellWidth = 0.f;
    float m_op22QuickHudCellHeight = 0.f;
    float m_op22QuickHudIndent = 0.f;
    void InitOp22QuickHud(CUIXml& uiXml);
    void UpdateOp22QuickHud();
protected:
// Panel fade state''')
 elif n.endswith('UIMainIngameWnd.cpp'):
  a=rep(a,'#include "../../xrEngine/CustomHUD.h"','''#include "../../xrEngine/CustomHUD.h"
#include "../../xrEngine/xr_level_controller.h"
#include "../../xrUI/Widgets/UIFrameWindow.h"
#include <cmath>
#include <algorithm>''')
  a=rep(a,'void test_draw\t();','''// Exact original XR_3DA PE data defaults: psHUD_Flags 0x1fefd has both
// original quick panel and show-unassigned bits enabled (separate IX state).
Flags32 g_op22QuickHudFlags = {Op22QuickHudVisible | Op22QuickHudEmptyVisible};

void test_draw\t();''')
  a=rep(a,'const bool isQuickSlotTemplate = uiXml.NavigateToNode("quick_slots", 0) != nullptr;','''if (::Op22LegacyQuickSlotsEnabled())
    {
        InitOp22QuickHud(uiXml);
    }
    else
    {
	const bool isQuickSlotTemplate = uiXml.NavigateToNode("quick_slots", 0) != nullptr;''')
  a=rep(a,'m_QuickSlotText4 = UIHelper::CreateStatic(uiXml, "quick_slot3_text", this);','m_QuickSlotText4 = UIHelper::CreateStatic(uiXml, "quick_slot3_text", this);\n    } // preserve modern no-opt-in initialization unchanged')
  a=rep(a,'void CUIMainIngameWnd::UpdateQuickSlots()\n{','''namespace
{
// Original CUIQuickSlot FUN_1805f6660: first actual keyboard binding,
// secondary fallback, red N/B for unbound. Never use modern slot action IDs.
const _keyboard* Op22QuickHudKeyboard(int index)
{
    static constexpr EGameActions actions[] = {kOP22_USE_QUICK_SLOT0, kOP22_USE_QUICK_SLOT1,
        kOP22_USE_QUICK_SLOT2, kOP22_USE_QUICK_SLOT3, kOP22_USE_QUICK_SLOT4};
    if (index < 0 || index >= int(std::size(actions))) return nullptr;
    const auto& binding = g_key_bindings[actions[index]];
    return binding.m_keyboard[0] ? binding.m_keyboard[0] : binding.m_keyboard[1];
}

bool Op22QuickHudLoadIcon(CUIStatic& icon, const shared_str& section, float maxWidth, float maxHeight)
{
    const char* name = section.c_str();
    if (!name || !*name || !pSettings || !pSettings->section_exist(name)) return false;
    for (const char* key : {"inv_grid_x", "inv_grid_y", "inv_grid_width", "inv_grid_height"})
        if (!pSettings->line_exist(name, key)) return false;
    const float x = pSettings->r_float(name, "inv_grid_x");
    const float y = pSettings->r_float(name, "inv_grid_y");
    const float w = pSettings->r_float(name, "inv_grid_width");
    const float h = pSettings->r_float(name, "inv_grid_height");
    const float scale = READ_IF_EXISTS(pSettings, r_float, name, "inv_scale", 1.f);
    if (!std::isfinite(x) || !std::isfinite(y) || !std::isfinite(w) || !std::isfinite(h) ||
        !std::isfinite(scale) || x < 0.f || y < 0.f || w < 1.f || h < 1.f || scale <= 0.f ||
        maxWidth <= 0.f || maxHeight <= 0.f) return false;
    Frect uv;
    uv.lt.set(x * INV_GRID_WIDTH(scale), y * INV_GRID_HEIGHT(scale));
    uv.rb.set(uv.lt.x + w * INV_GRID_WIDTH(scale), uv.lt.y + h * INV_GRID_HEIGHT(scale));
    if (!std::isfinite(uv.x1) || !std::isfinite(uv.x2) || !std::isfinite(uv.y1) ||
        !std::isfinite(uv.y2) || uv.width() <= 0.f || uv.height() <= 0.f) return false;
    const float factor = std::min(maxWidth / uv.width(), maxHeight / uv.height());
    const Fvector2 size = Fvector2().set(uv.width() * factor, uv.height() * factor);
    icon.SetWndSize(size);
    icon.SetShader(GetEquipmentIconsShader(READ_IF_EXISTS(pSettings, r_string, name, "icons_texture", nullptr)));
    icon.SetTextureRect(uv);
    icon.SetStretchTexture(true);
    icon.TextureOn();
    return true;
}
}

void CUIMainIngameWnd::InitOp22QuickHud(CUIXml& uiXml)
{
    static_assert(Op22QuickHudCount == CActor::Op22QuickSlotCount);
    constexpr const char* panelPath = "op22_quickslots_panel";
    if (m_op22QuickHudPanel || !uiXml.NavigateToNode(panelPath, 0) ||
        !uiXml.NavigateToNode("op22_quickslots_panel:slot", 0) ||
        !uiXml.NavigateToNode("op22_quickslots_panel:slot:icon", 0) ||
        !uiXml.NavigateToNode("op22_quickslots_panel:slot:label_key", 0) ||
        !uiXml.NavigateToNode("op22_quickslots_panel:slot:label_count", 0)) return;
    m_op22QuickHudCellWidth = uiXml.ReadAttribFlt(panelPath, 0, "cell_width", 0.f);
    m_op22QuickHudCellHeight = uiXml.ReadAttribFlt(panelPath, 0, "cell_height", 0.f);
    m_op22QuickHudIndent = uiXml.ReadAttribFlt(panelPath, 0, "indent", 0.f);
    if (m_op22QuickHudCellWidth < 16.f || m_op22QuickHudCellHeight < 16.f || m_op22QuickHudIndent < 0.f ||
        m_op22QuickHudCellWidth * Op22QuickHudCount + m_op22QuickHudIndent * (Op22QuickHudCount - 1) >
            uiXml.ReadAttribFlt(panelPath, 0, "width", 0.f)) return;
    auto* panel = new CUIWindow();
    if (!CUIXmlInit::InitWindow(uiXml, panelPath, 0, panel, false)) { xr_delete(panel); return; }
    AttachChild(panel);
    panel->SetAutoDelete(true);
    panel->Show(false);
    m_op22QuickHudPanel = panel;
    // Original frame texture is registered in OP ui_common.xml. Missing skin
    // frame in another texture set must not prevent functional icons/labels.
    bool frameTextureAvailable = true;
    for (const char* suffix : {"back", "l", "r", "t", "b", "lt", "rt", "lb", "rb"})
    {
        string64 id;
        xr_sprintf(id, "ui_frame_qs_%s", suffix);
        frameTextureAvailable = frameTextureAvailable && CUITextureMaster::ItemExist(shared_str(id));
    }
    for (auto& entry : m_op22QuickHudSlots)
    {
        if (frameTextureAvailable)
            entry.frame = UIHelper::CreateFrameWindow(uiXml, "op22_quickslots_panel:slot", panel, false);
        if (!entry.frame)
        {
            auto* frame = new CUIWindow();
            if (!CUIXmlInit::InitWindow(uiXml, "op22_quickslots_panel:slot", 0, frame, false))
            { xr_delete(frame); return; }
            panel->AttachChild(frame);
            frame->SetAutoDelete(true);
            entry.frame = frame;
        }
        entry.icon = UIHelper::CreateStatic(uiXml, "op22_quickslots_panel:slot:icon", entry.frame, false);
        entry.key = UIHelper::CreateStatic(uiXml, "op22_quickslots_panel:slot:label_key", entry.frame, false);
        entry.count = UIHelper::CreateStatic(uiXml, "op22_quickslots_panel:slot:label_count", entry.frame, false);
        if (!entry.icon || !entry.key || !entry.count) return; // panel still hidden; no partial display
        entry.frame->SetWndSize(Fvector2().set(m_op22QuickHudCellWidth, m_op22QuickHudCellHeight));
        entry.icon->Show(false);
        entry.count->Show(false);
        entry.frame->Show(false);
    }
    m_op22QuickHudReady = true;
}

void CUIMainIngameWnd::UpdateOp22QuickHud()
{
    if (!m_op22QuickHudReady || !m_op22QuickHudPanel) return;
    CObject* current = Level().CurrentViewEntity();
    CActor* actor = current ? current->cast_actor() : nullptr;
    if (!actor || !actor->g_Alive() || !actor->Op22LegacyQuickSlotsEnabled() ||
        !g_op22QuickHudFlags.test(Op22QuickHudVisible))
    { m_op22QuickHudPanel->Show(false); return; }
    std::array<shared_str, Op22QuickHudCount> sections{};
    std::array<u32, Op22QuickHudCount> counts{};
    const bool showUnassigned = g_op22QuickHudFlags.test(Op22QuickHudEmptyVisible);
    int visible = 0;
    for (int i = 0; i < Op22QuickHudCount; ++i)
    {
        sections[i] = actor->Op22QuickSlotSection(u8(i));
        if (sections[i].size() || showUnassigned) ++visible;
    }
    if (!visible) { m_op22QuickHudPanel->Show(false); return; }
    // Original FUN_1805f67e0 counts matching ruck objects regardless of
    // usefulness (distinct from the backend selecting a useful one for use).
    // Inspect only actual native owned items; never count section proxies.
    auto& inventory = actor->inventory();
    for (PIItem item : inventory.m_ruck)
    {
        if (!item || item->m_pInventory != &inventory || item->is_helper_item()) continue;
        auto* object = item->cast_game_object();
        if (!object || object->H_Parent() != actor || object->getDestroy() || object->object_removed()) continue;
        for (int i = 0; i < Op22QuickHudCount; ++i)
            if (sections[i].size() && object->cNameSect() == sections[i]) ++counts[i];
    }
    // Original panel rebuild reflows only shown references; root XML center
    // alignment, horizontal. Existing unrelated HUD controls stay fixed.
    float x = (m_op22QuickHudPanel->GetWidth() - visible * m_op22QuickHudCellWidth -
               (visible - 1) * m_op22QuickHudIndent) * .5f;
    for (int i = 0; i < Op22QuickHudCount; ++i)
    {
        auto& entry = m_op22QuickHudSlots[i];
        const bool assigned = sections[i].size() != 0;
        const bool show = assigned || showUnassigned;
        entry.frame->Show(show);
        if (!show) continue;
        entry.frame->SetWndPos(Fvector2().set(x, 0.f));
        x += m_op22QuickHudCellWidth + m_op22QuickHudIndent;
        if (entry.section != sections[i])
        {
            entry.section = sections[i];
            entry.iconReady = assigned && Op22QuickHudLoadIcon(*entry.icon, sections[i],
                m_op22QuickHudCellWidth - 8.f, m_op22QuickHudCellHeight - 14.f);
            if (entry.iconReady)
                entry.icon->SetWndPos(Fvector2().set((m_op22QuickHudCellWidth - entry.icon->GetWidth()) * .5f,
                    (m_op22QuickHudCellHeight - entry.icon->GetHeight()) * .5f));
        }
        const _keyboard* keyboard = Op22QuickHudKeyboard(i);
        const char* caption = keyboard ? keyboard->GetDisplayName() : nullptr;
        const bool bound = caption && *caption;
        entry.key->SetText(bound ? caption : "N/B");
        entry.key->SetTextColor(bound ? color_rgba(0,255,0,255) : color_rgba(255,0,0,255));
        entry.icon->Show(assigned && entry.iconReady);
        if (assigned && entry.iconReady)
            entry.icon->SetTextureColor(counts[i] ? color_rgba(255,255,255,255) : color_rgba(255,100,100,255));
        entry.count->Show(assigned);
        if (assigned)
        {
            string32 count;
            xr_sprintf(count, "%u", counts[i]);
            entry.count->SetText(count);
        }
    }
    m_op22QuickHudPanel->Show(true);
}

void CUIMainIngameWnd::UpdateQuickSlots()
{
    if (::Op22LegacyQuickSlotsEnabled())
    {
        UpdateOp22QuickHud();
        return;
    }
    if (m_op22QuickHudPanel) m_op22QuickHudPanel->Show(false);''')
 else:
  a=rep(a,'CMD3(CCC_Mask32, "hud_hide_quick_slots", &psHUD_Flags, HUD_HIDE_QUICK_SLOTS);','''CMD3(CCC_Mask32, "hud_hide_quick_slots", &psHUD_Flags, HUD_HIDE_QUICK_SLOTS);
    // Original OP HUD options use independent state (old masks collide with IX).
    CMD3(CCC_Mask32, "hud_qs_panel_visible", &g_op22QuickHudFlags, Op22QuickHudVisible);
    CMD3(CCC_Mask32, "hud_qsp_empty_slot_visible", &g_op22QuickHudFlags, Op22QuickHudEmptyVisible);''')
 rows.append((n,b,a))
group('native-legacy-quick-hud-display',rows,True)
# Original bdata root panel at y600, center horizontally, 50x50. Original
# default skin frame asset+key/count adapted template (not original full skin).
rows=[]
for name,h in [('maingame.xml','26580ab2181bde8a69cc82530221f8600b3c5fe6abff2ca7caf0ba8b46309597'),('maingame_16.xml','b47e46200954b961ab0a3acdd77f97fb622795532ab5e0f8e4ea4c1ff7ee3fd8')]:
 n='gamedata/configs/ui/'+name;b=(D/n).read_bytes();assert sha(b)==h,(name,sha(b));a=b
 m=re.search(rb'</(?:w|window)>\s*\Z',b);assert m,(name,b[-120:]);tag=m[0].decode().strip()
 block='''	<!-- OP22 original quick panel behavior; independent five references. -->
	<op22_quickslots_panel x="0" y="600" width="1024" height="50" cell_width="50" cell_height="50" indent="0">
		<slot x="0" y="0" width="50" height="50" stretch="1">
			<texture>ui_frame_qs</texture>
			<icon x="4" y="8" width="42" height="34" stretch="1"/>
			<label_key x="1" y="1" width="48" height="14"><text font="small" r="0" g="255" b="0" x="1"/></label_key>
			<label_count x="29" y="35" width="20" height="14"><text font="small" align="r"/></label_count>
		</slot>
	</op22_quickslots_panel>

'''
 a=rep(a,tag,block+tag);root=ET.fromstring(a);panel=root.find('op22_quickslots_panel');assert panel is not None
 # Full panel occupies original row; visible frames centered x387..637 (five).
 assert all(panel.find('slot/'+tag) is not None for tag in ('icon','label_key','label_count'))
 assert int(panel.attrib['cell_width'])*5<=int(panel.attrib['width']) and int(panel.attrib['y'])+int(panel.attrib['height'])<=768
 # Check actual five frame physical region vs all persistent explicit HUD controls.
 def rect(e):return tuple(float(e.attrib[k]) for k in ('x','y','width','height'))
 def overlaps(r,s):x,y,w,h=r;X,Y,W,H=s;return max(x,X)<min(x+w,X+W) and max(y,Y)<min(y+h,Y+H)
 frames=(387,600,250,50)
 for e in root:
  if e.tag in ('op22_quickslots_panel','speech_menu') or not all(k in e.attrib for k in ('x','y','width','height')):continue
  # Nested children with local coordinates are not direct persistent HUD controls.
  assert not overlaps(frames,rect(e)),(name,e.tag,rect(e))
 rows.append((n,b,a))
group('gamedata-legacy-quick-hud-display',rows)
