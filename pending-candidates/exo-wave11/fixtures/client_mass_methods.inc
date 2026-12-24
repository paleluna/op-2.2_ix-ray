void CInventoryItem::setWeight(float value)
{
    if (!IsGameTypeSingle())
    {
        m_weight = value;
        return;
    }
    // Original FUN_18087cc80 clamps actual item weight to [0,10000].
    // The persistent A-Life entity is the same server object when online
    // (Process_spawn receives the registered entity pointer); update it
    // synchronously in SP, including save in the same Lua callback.
    if (!std::isfinite(value))
    {
        Msg("! ERROR OP22 invalid inventory mass for %s", object().Name());
        return;
    }
    m_weight = std::clamp(value, 0.f, 10000.f);
    m_has_runtime_mass = true;
    if (const auto* sim = ai().get_alife())
    {
        auto* entry = sim->objects().object(object_id(), true);
        if (auto* item = dynamic_cast<CSE_ALifeItem*>(entry))
        {
            item->m_fMass = m_weight;
            item->m_has_runtime_mass = true;
        }
        else if (entry)
        {
            Msg("! WARNING OP22 runtime mass has no corresponding CSE_ALifeItem for %s", object().Name());
        }
    }
    if (m_pInventory)
    {
        m_pInventory->CalcTotalWeight();
        m_pInventory->InvalidateState();
    }
}
bool CInventoryItem::install_upgrade(const char* section)
{
    const float previous_weight = m_weight;
    const bool result = install_upgrade_impl(section, false);
    // Explicit runtime weight is absolute. If a later ordinary IX upgrade
    // changes it, preserve the new actual value; net_Spawn resets the flag
    // while reconstructing upgrades, then restores the stored override.
    if (m_has_runtime_mass && m_weight != previous_weight)
        setWeight(m_weight);
    return result;
}