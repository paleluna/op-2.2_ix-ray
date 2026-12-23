void CInventoryItem::SetInventoryRadiation(float value)
{
    // OP FUN_18087b430 stores the signed value without a range clamp and
    // sends event 0x34 to its CSE item. Reject non-finite invalid inputs;
    // negative values are legitimate (radiation-removing inventory items).
    if (!std::isfinite(value))
    {
        Msg("! ERROR OP22 invalid inventory radiation for %s", object().Name());
        return;
    }
    m_inventory_radiation = value;
    // The local SP CSE is the persistent registered object. Update it now
    // instead of relying on an asynchronous event before a same-tick save.
    if (IsGameTypeSingle())
    {
        if (const auto* sim = ai().get_alife())
        {
            auto* entry = sim->objects().object(object_id(), true);
            if (auto* item = dynamic_cast<CSE_ALifeItem*>(entry))
                item->m_inventory_radiation = value;
            else if (entry)
                Msg("! WARNING OP22 runtime radiation has no corresponding CSE_ALifeItem for %s", object().Name());
        }
    }
}

void Actor::apply_exposure(float f_update_time)
{
    // OP FUN_1807fb790 applies each owned item's signed inventory radiation
    // at this same accumulated restore tick, after belt/outfit effects.
    // m_all is IX's authoritative ownership list; scan it instead of
    // maintaining an extra pointer list with duplicate/drop lifecycle risk.
    // This covers ordinary items, ruck, belt and slots exactly once.
    if (IsGameTypeSingle())
    {
        for (const PIItem item : inventory().m_all)
        {
            if (item && item->InventoryRadiation() != 0.f)
                conditions().ChangeRadiation(item->InventoryRadiation() * f_update_time);
        }
    }
}
