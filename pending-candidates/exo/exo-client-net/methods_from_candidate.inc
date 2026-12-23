void CExoOutfit::Load(const char* section)
{
    inherited::Load(section);
    // Original FUN_180905710: rates default to zero, optional accepted list.
    m_discharge_moving = READ_IF_EXISTS(pSettings, r_float, section, "discharge_moving", 0.f);
    m_discharge_sprint = READ_IF_EXISTS(pSettings, r_float, section, "discharge_sprint", 0.f);
    m_discharge_jump = READ_IF_EXISTS(pSettings, r_float, section, "discharge_jump", 0.f);

    m_battery_sections.clear();
    if (pSettings->line_exist(section, "batteries"))
    {
        _SequenceToList(m_battery_sections, pSettings->r_string(section, "batteries"));
        R_ASSERT3(!m_battery_sections.empty(), "Batteries must be specified for", section);
    }
}

bool CExoOutfit::AcceptsBatterySection(const shared_str& section) const
{
    return std::find(m_battery_sections.begin(), m_battery_sections.end(), section)
        != m_battery_sections.end();
}

bool CExoOutfit::net_Spawn(CSE_Abstract* server_object)
{
    if (!inherited::net_Spawn(server_object))
        return false;

    // Original FUN_180904b00 restores section/charge only when this outfit
    // has configured battery support.
    if (HasBatterySections())
    {
        const auto* exo = dynamic_cast<const CSE_ALifeItemExoOutfit*>(server_object);
        R_ASSERT2(exo, "Invalid CSE_ALifeItemExoOutfit for CExoOutfit::net_Spawn");
        if (!exo)
            return false;
        m_battery_section = exo->m_battery_section;
        m_battery_charge = exo->m_battery_charge;
    }
    return true;
}

void CExoOutfit::net_Export(NET_Packet& packet)
{
    inherited::net_Export(packet);
    // Original FUN_180904ab0: inherited outfit and one q8 charge byte.
    packet.w_float_q8(m_battery_charge, 0.f, 1.f);
}

void CExoOutfit::net_Import(NET_Packet& packet)
{
    inherited::net_Import(packet);
    // Original FUN_180904a20: section is restored by Spawn, not UPDATE.
    R_ASSERT2(packet.r_elapsed() >= sizeof(u8), "EXO client update missing battery charge");
    packet.r_float_q8(m_battery_charge, 0.f, 1.f);
}

void CExoOutfit::SyncBatteryStateToServer() const
{
    // Original FUN_180904c90 -> FUN_18001fe20 (CALifeObjectRegistry::object).
    // The persistent A-Life entity, not a transient online entity pointer,
    // is the authority for section/charge transport into save or offline.
    const auto* sim = ai().get_alife();
    if (!sim)
        return;

    auto* entry = sim->objects().object(ID(), true);
    if (!entry)
        return;

    auto* exo = dynamic_cast<CSE_ALifeItemExoOutfit*>(entry);
    if (!exo)
    {
        Msg("! WARNING server_entry is not CSE_ALifeItemExoOutfit for [%s].", Name());
        return;
    }
    exo->m_battery_section = m_battery_section;
    exo->m_battery_charge = m_battery_charge;
}
