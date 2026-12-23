bool ReadEjectableBatteryWeight(const shared_str& section, float& weight)
{
    const char* name = section.c_str();
    if (!name || !*name || !pSettings->section_exist(name) ||
        !pSettings->line_exist(name, "class") || !pSettings->line_exist(name, "inv_weight") ||
        !pSettings->line_exist(name, "cost"))
        return false;
    const char* cls = pSettings->r_string(name, "class");
    if (!cls || !*cls || xr_strlen(cls) > 8 ||
        !object_factory().IsNativeInventoryClass(pSettings->r_clsid(name, "class")))
        return false;
    weight = pSettings->r_float(name, "inv_weight");
    return std::isfinite(weight) && weight >= 0.f;
}

void CExoOutfit::PlayBatterySound(HUD_SOUND_ITEM& sound) const
{
    if (auto* actor = Actor())
    {
        HUD_SOUND_ITEM::StopSound(sound);
        HUD_SOUND_ITEM::PlaySound(sound, actor->Position(), actor, true);
    }
}

bool CExoOutfit::DischargeBattery(bool eject_item)
{
    // Original FUN_180905e30: only true creates the physical battery.
    // False is the script storage path; it returns state through Lua.
    if (HasInstalledBattery() && eject_item)
    {
        auto* actor = Actor();
        float weight = 0.f;
        if (!actor || !g_pGameLevel || !ReadEjectableBatteryWeight(m_battery_section, weight) ||
            !(m_battery_charge >= 0.f && m_battery_charge <= 1.f))
        {
            Msg("! ERROR EXO cannot eject non-materializable battery state");
            return false; // no spawn, no sound, no mass or installed-state change
        }

        const u16 parent = H_Parent() ? H_Parent()->ID() : actor->ID();
        if (parent == u16(-1))
            return false;
        CSE_Abstract* abstract = Level().spawn_item(m_battery_section.c_str(), actor->Position(),
            actor->ai_location().level_vertex_id(), parent, true);
        // The helper has created only a detached CSE; nothing is registered,
        // sent or owned until after this typed check and packet serialization.
        auto* item = abstract ? dynamic_cast<CSE_ALifeItem*>(abstract) : nullptr;
        if (!item)
        {
            if (abstract)
                F_entity_Destroy(abstract);
            Msg("! ERROR EXO cannot eject battery: section is not an inventory item");
            return false;
        }
        item->m_fCondition = m_battery_charge;

        NET_Packet packet;
        abstract->Spawn_Write(packet, true);
        Level().Send(packet, net_flags(true));
        F_entity_Destroy(abstract);

        setWeight(Weight() - weight); // already read/validated before Send
    }

    m_battery_charge = 0.f;
    m_battery_section = shared_str();
    PlayBatterySound(m_snd_accum_detach);
    SyncBatteryStateToServer();
    return true;
}

bool CExoOutfit::CanAttachBatteryItem(CInventoryItem* item)
{
    // Context menu and drag/drop use actual actor inventory ownership.
    // Never consume an unowned/foreign/helper/stale cell or self.
    auto* actor = Actor();
    auto* battery = item ? item->cast_game_object() : nullptr;
    float configured_weight = 0.f;
    return IsGameTypeSingle() && actor && g_pGameLevel && battery && battery != this &&
        Local() && !getDestroy() && !object_removed() && !is_helper_item() &&
        battery->Local() && !battery->getDestroy() && !battery->object_removed() && !item->is_helper_item() &&
        m_pInventory && m_pInventory == item->m_pInventory && H_Parent() == actor && battery->H_Parent() == actor &&
        AcceptsBatterySection(battery->cNameSect()) && ReadEjectableBatteryWeight(battery->cNameSect(), configured_weight) &&
        item->GetCondition() >= 0.f && item->GetCondition() <= 1.f;
}

bool CExoOutfit::AttachBatteryItem(CInventoryItem* item)
{
    // Supported original path: select a real physical accepted item.
    // Validate before ejecting an existing battery, including immediately
    // repeated clicks before the ordinary GE_DESTROY event completes.
    if (!CanAttachBatteryItem(item))
    {
        Msg("! ERROR EXO invalid physical battery item");
        return false;
    }
    auto* battery = item->cast_game_object();
    const float charge = item->GetCondition();
    const shared_str section = battery->cNameSect();
    float weight = 0.f;
    if (!ReadEjectableBatteryWeight(section, weight) || !DischargeBattery(true))
        return false;

    m_battery_charge = charge;
    m_battery_section = section;
    setWeight(Weight() + weight);
    PlayBatterySound(m_snd_accum_attach);
    SyncBatteryStateToServer();

    // CGameObject::DestroyObject marks removal and emits GE_DESTROY for
    // this actual object's ID, using the existing singleplayer event path.
    battery->DestroyObject();
    return true;
}

bool CExoOutfit::SetBatteryCharge(const char* section, float charge)
{
    // Original FUN_1809062a0 checks config section existence, not the
    // physical outfit allowlist. This is how scripted transfers work.
    // Valid calls provide a finite [0,1] condition. Reject bad args without
    // discarding an existing item or inventing a charge.
    if (!section || !*section || !pSettings->section_exist(section) ||
        !(charge >= 0.f && charge <= 1.f))
    {
        Msg("! ERROR EXO invalid scripted battery state");
        return false;
    }
    if (!DischargeBattery(true))
        return false;

    m_battery_charge = charge;
    m_battery_section = section;
    // Original scripted install does not add physical battery weight.
    PlayBatterySound(m_snd_accum_attach);
    SyncBatteryStateToServer();
    return true;
}

void CExoOutfit::UpdateBatteryCharge(float delta)
{
    // Original FUN_180905d90 updates the float, clamped to [0,1].
    // Also commit changed charge to the actual SP registry so a save inside
    // this same Lua/movement callback does not need to wait for net_Export.
    const float old_charge = m_battery_charge;
    m_battery_charge += delta;
    if (!(m_battery_charge >= 0.f))
        m_battery_charge = 0.f;
    else if (m_battery_charge > 1.f)
        m_battery_charge = 1.f;
    if (m_battery_charge != old_charge && Local() && IsGameTypeSingle())
        SyncBatteryStateToServer();
}