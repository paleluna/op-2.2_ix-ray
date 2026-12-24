from pathlib import Path
import sys, hashlib, difflib, json, re
R,H,S=map(Path,sys.argv[1:]); native=R/'.local/ixray-source'; display=H/'isolated-postimages'; SHA=lambda x: hashlib.sha256(x).hexdigest(); COMMIT='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
D='0ac4abfd576a41b79d086d123f181f006abae4282e861fffa60090428a5386c6'; B='66aeb26ee179402d61fb35886041a5e0eb48c853a6e4bbe62fb869f584a09418'; expected={'src/xrGame/ui/UIMainIngameWnd.h':'94110c5ccb1ba988289bc55a0d31cf9d275a4799cccd8ef76856de33da27b07a','src/xrGame/ui/UIMainIngameWnd.cpp':'4e0686ccee57647780d2d8aee06675e855bb779ad9c722570ad4cd32464726a8','src/xrGame/console_commands.cpp':'350b06e4d2630a0dda12076bf1ddff8b5ea85993ef3f0333ac31dd9979de7f4d','src/xrGame/ActorInput.cpp':'6931ec479c45635aa1b7d67dd93afc5baaaf378cf3a6d6c11446c7fb90d67f22'}
assert SHA((H/'op22-native-legacy-quick-hud-display.patch').read_bytes())==D

def rep(b,a,z):
 eol=b'\r\n' if b'\r\n' in b else b'\n';a=a.encode().replace(b'\n',eol);z=z.encode().replace(b'\n',eol);assert b.count(a)==1,(a,b.count(a));return b.replace(a,z,1)

rows=[]
for n,h in expected.items():
 b=((native if n.endswith('ActorInput.cpp') else display)/n).read_bytes(); assert SHA(b)==h,(n,SHA(b)); a=b
 if n.endswith('.h'):
  a=rep(a,'extern Flags32 g_op22QuickHudFlags;', 'extern Flags32 g_op22QuickHudFlags;\nextern int g_op22QuickHudAnimTime;')
  a=rep(a,'\tvirtual void Init();','\tvirtual void Init();\n    void Op22NotifyQuickSlotUse(u8 index, const shared_str& section);')
  a=rep(a,'        bool iconReady = false;', '''        bool iconReady = false;
        shared_str blinkSection;
        u32 blinkStart = 0;
        u32 blinkDuration = 0;
        bool blinkActive = false;
        u32 baseTint = 0xffffffffu;''')
  a=rep(a,'    void UpdateOp22QuickHud();','    void UpdateOp22QuickHud();\n    void TickOp22QuickHudAnimations();')
 elif n.endswith('UIMainIngameWnd.cpp'):
  a=rep(a,'Flags32 g_op22QuickHudFlags = {Op22QuickHudVisible | Op22QuickHudEmptyVisible};','''Flags32 g_op22QuickHudFlags = {Op22QuickHudVisible | Op22QuickHudEmptyVisible};
// Original XR_3DA.exe data default, public console range 0..8000 milliseconds.
int g_op22QuickHudAnimTime = 2000;''')
  a=rep(a,'void CUIMainIngameWnd::UpdateOp22QuickHud()','''void CUIMainIngameWnd::Op22NotifyQuickSlotUse(u8 index, const shared_str& section)
{
    if (!m_op22QuickHudReady || !m_op22QuickHudPanel || index >= Op22QuickHudCount ||
        !section.size() || !g_pGameLevel) return;
    CObject* current = Level().CurrentViewEntity();
    CActor* actor = current ? current->cast_actor() : nullptr;
    if (!actor || !actor->g_Alive() || !actor->Op22LegacyQuickSlotsEnabled() ||
        actor->Op22QuickSlotSection(index) != section) return;
    // Original CUIQuickSlot FUN_1805f6c80: accept the exact successfully used
    // reference, snapshot current configured duration, restart on every use.
    auto& entry = m_op22QuickHudSlots[index];
    entry.blinkSection = section;
    entry.blinkStart = Device.dwTimeContinual;
    entry.blinkDuration = static_cast<u32>(std::clamp(g_op22QuickHudAnimTime, 0, 8000));
    entry.blinkActive = true;
}

void CUIMainIngameWnd::UpdateOp22QuickHud()''')
  a=rep(a,'''        if (assigned && entry.iconReady)
            entry.icon->SetTextureColor(counts[i] ? color_rgba(255,255,255,255) : color_rgba(255,100,100,255));''','''        entry.baseTint = counts[i] ? color_rgba(255,255,255,255) : color_rgba(255,100,100,255);''')
  a=rep(a,'''    m_op22QuickHudPanel->Show(true);
}

void CUIMainIngameWnd::UpdateQuickSlots()''','''    m_op22QuickHudPanel->Show(true);
    // Count/section refresh is currently every ten frames. Apply the new
    // base tint now; the normal HUD tick handles smooth animation each frame.
    TickOp22QuickHudAnimations();
}

void CUIMainIngameWnd::TickOp22QuickHudAnimations()
{
    if (!m_op22QuickHudReady || !m_op22QuickHudPanel || !g_pGameLevel) return;
    CObject* current = Level().CurrentViewEntity();
    CActor* actor = current ? current->cast_actor() : nullptr;
    if (!actor || !actor->g_Alive() || !actor->Op22LegacyQuickSlotsEnabled()) return;
    const u32 now = Device.dwTimeContinual;
    CLAItem* curve = nullptr;
    bool lookedUpCurve = false;
    for (u8 i = 0; i < Op22QuickHudCount; ++i)
    {
        auto& entry = m_op22QuickHudSlots[i];
        // Unsigned elapsed comparison retains the original strict > deadline
        // rule across the 32-bit continual-clock wrap. A changed reference is
        // not an acknowledgement of the old one.
        if (entry.blinkActive && (actor->Op22QuickSlotSection(i) != entry.blinkSection ||
            u32(now - entry.blinkStart) > entry.blinkDuration))
        {
            entry.blinkActive = false;
            entry.blinkSection = nullptr;
        }
        if (!entry.frame || !entry.icon) continue;
        const bool ready = entry.iconReady && entry.section.size();
        u32 tint = entry.baseTint;
        bool animating = false;
        // Original ui_slow_blinking uses the continual clock's absolute phase
        // (not trigger-relative), assigning sampled alpha to icon and frame,
        // leaving keyboard and count labels alone. Use the actual asset.
        if (entry.blinkActive && ready && entry.section == entry.blinkSection)
        {
            if (!lookedUpCurve)
            {
                curve = LALib.FindItem("ui_slow_blinking");
                lookedUpCurve = true;
            }
            if (curve && std::isfinite(curve->fFPS) && curve->fFPS > 0.f &&
                curve->iFrameCount > 0 && !curve->Keys.empty() && curve->Keys.begin()->first == 0)
            {
                int animationFrame = 0;
                const u32 sample = curve->CalculateBGR(float(now) / 1000.f, animationFrame);
                tint = (tint & 0x00ffffffu) | (sample & 0xff000000u);
                animating = true;
            }
        }
        if (ready) entry.icon->SetTextureColor(tint);
        // Restore full normal frame alpha after the deadline rather than leave
        // the original final sampled frame tint stranded until a UI rebuild.
        if (auto* frameTexture = entry.frame->ui_cast_texture_owner())
            frameTexture->SetTextureColor(animating ? tint : 0xffffffffu);
    }
}

void CUIMainIngameWnd::UpdateQuickSlots()''')
  a=rep(a,'''\tTickQuickSlotsPanelFade();
\tTickQuickSlotsFx();''','''\tTickQuickSlotsPanelFade();
\tTickQuickSlotsFx();
    if (::Op22LegacyQuickSlotsEnabled()) TickOp22QuickHudAnimations();''')
  a=rep(a,'''void CUIMainIngameWnd::reset_ui()
{
\tm_pPickUpItem''','''void CUIMainIngameWnd::reset_ui()
{
    // Animation is transient acknowledgement, never imported from a save.
    for (auto& entry : m_op22QuickHudSlots)
    {
        entry.blinkActive = false;
        entry.blinkSection = nullptr;
        if (entry.icon) entry.icon->SetTextureColor(entry.baseTint);
        if (entry.frame)
            if (auto* frameTexture = entry.frame->ui_cast_texture_owner())
                frameTexture->SetTextureColor(0xffffffffu);
    }
\tm_pPickUpItem''')
 elif n.endswith('console_commands.cpp'):
  a=rep(a,'    CMD3(CCC_Mask32, "hud_qsp_empty_slot_visible", &g_op22QuickHudFlags, Op22QuickHudEmptyVisible);','''    CMD3(CCC_Mask32, "hud_qsp_empty_slot_visible", &g_op22QuickHudFlags, Op22QuickHudEmptyVisible);
    CMD4(CCC_Integer, "hud_qspanel_anim_time", &g_op22QuickHudAnimTime, 0, 8000);''')
 else:
  a=rep(a,'''    return nullptr;
}
}

bool CActor::Op22LegacyQuickSlotsEnabled() const''','''    return nullptr;
}

void op22_notify_quick_use(CActor* actor, u16 actorId, u8 index, const shared_str& section)
{
    // Eat/placement invokes scripts; do not dereference a removed actor or
    // notify a replacement level/current-view actor after returning.
    if (!g_pGameLevel || Level().Objects.net_Find(actorId) != actor ||
        Level().CurrentViewEntity() != actor) return;
    if (auto* ui = CurrentGameUI())
        if (ui->UIMainIngameWnd)
            ui->UIMainIngameWnd->Op22NotifyQuickSlotUse(index, section);
}
}

bool CActor::Op22LegacyQuickSlotsEnabled() const''')
  a=rep(a,'''    if (item->cast_eatable_item()) return inventory().Eat(item);''','''    const shared_str usedSection = Op22QuickSlotSection(index);
    const u16 actorId = ID();
    if (item->cast_eatable_item())
    {
        const bool used = inventory().Eat(item);
        if (used) op22_notify_quick_use(this, actorId, index, usedSection);
        return used;
    }''')
  a=rep(a,'''    const u16 id = item->object_id();
    const u16 actorId = ID();
    CObject* const identity''','''    const u16 id = item->object_id();
    CObject* const identity''')
  a=rep(a,'''    inv.Activate(slot);
    return true;
}

void CActor::ActorQuickSlotUse''','''    inv.Activate(slot);
    // Do not blink for a merely rejected activation. Slot movement is already
    // checked above; actual or queued native activation is the acceptance.
    if (g_pGameLevel && Level().Objects.net_Find(actorId) == this &&
        (inv.GetActiveSlot() == slot || inv.GetNextActiveSlot() == slot))
        op22_notify_quick_use(this, actorId, index, usedSection);
    return true;
}

void CActor::ActorQuickSlotUse''')
  # The use-only branch remains byte-identical and not acknowledged before event callback completion.
  assert a.count(b'return true; // dispatch, not a claim that arbitrary scripted use succeeded')==1
 assert b!=a
 rows.append((n,b,a))
raw=b''; files=[]; S.mkdir(parents=True,exist_ok=True)
for n,b,a in rows:
 raw+=b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(keepends=True),a.splitlines(keepends=True),fromfile=('a/'+n).encode(),tofile=('b/'+n).encode()));files.append({'file':n,'before_sha256':SHA(b),'after_sha256':SHA(a)});p=S/'isolated-postimages'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(a)
m={'scope':'native-legacy-quick-hud-animation','patch_sha256':SHA(raw),'source_commit':COMMIT,'requires_legacy_quick_hud_display':D,'requires_quick_backend_api':B,'files':files}
(S/'op22-native-legacy-quick-hud-animation.patch').write_bytes(raw);(S/'NATIVE_LEGACY_QUICK_HUD_ANIMATION.json').write_text(json.dumps(m,indent=2)+'\n')
sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
sections={x.splitlines()[0].decode():x for x in re.split(rb'(?m)^--- a/',raw)[1:]}
for n,b,a in rows:assert apply_delta(b,sections[n])==a,n
print('EXACT_SEQUENTIAL_REPLAY_PASS',json.dumps(m,indent=2))
