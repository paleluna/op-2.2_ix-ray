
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
        if (!actor || !g_pGameLevel || !pSettings->section_exist(m_battery_section.c_str()))
        {
            Msg("! ERROR EXO cannot eject battery without a live actor/level and valid section");
            return false;
        }

        const u16 parent = H_Parent() ? H_Parent()->ID() : actor->ID();
        CSE_Abstract* abstract = Level().spawn_item(m_battery_section.c_str(), actor->Position(),
            actor->ai_location().level_vertex_id(), parent, true);
        auto* item = abstract ? abstract->cast_inventory_item() : nullptr;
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

        setWeight(Weight() - pSettings->r_float(m_battery_section.c_str(), "inv_weight"));
    }

    m_battery_charge = 0.f;
    m_battery_section = shared_str();
    PlayBatterySound(m_snd_accum_detach);
    SyncBatteryStateToServer();
    return true;
}

bool CExoOutfit::AttachBatteryItem(CInventoryItem* item)
{
    // Supported original path: the UI selects a real physical accepted item.
    // Validate before ejecting an existing battery, so an invalid caller
    // cannot make the owner lose it. Use current DestroyObject's removal
    // guard plus the same GE_DESTROY path to avoid duplicate consumption.
    auto* battery = item ? item->cast_game_object() : nullptr;
    if (!battery || battery == this || !battery->Local() ||
        battery->getDestroy() || battery->object_removed() ||
        !Actor() || !g_pGameLevel || !AcceptsBatterySection(battery->cNameSect()))
    {
        Msg("! ERROR EXO invalid physical battery item");
        return false;
    }

    const float charge = item->GetCondition();
    const shared_str section = battery->cNameSect();
    if (!(charge >= 0.f && charge <= 1.f))
    {
        Msg("! ERROR EXO invalid physical battery condition");
        return false;
    }
    if (!DischargeBattery(true))
        return false;

    m_battery_charge = charge;
    m_battery_section = section;
    setWeight(Weight() + pSettings->r_float(section.c_str(), "inv_weight"));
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
    // Original FUN_180905d90 only updates the float, clamped to [0,1].
    // Persistence follows the real client UPDATE protocol; no spawned item.
    m_battery_charge += delta;
    if (!(m_battery_charge >= 0.f))
        m_battery_charge = 0.f;
    else if (m_battery_charge > 1.f)
        m_battery_charge = 1.f;
}
