static bool SyncOp22ItemCondition(const CInventoryItem& inventory_item)
{
    if (!IsGameTypeSingle())
        return false;
    const auto* sim = ai().get_alife();
    if (!sim)
        return false;
    auto* entry = sim->objects().object(inventory_item.object_id(), true);
    auto* item = dynamic_cast<CSE_ALifeItem*>(entry);
    if (!item || item->s_name != inventory_item.object().cNameSect())
        return false;
    const float condition = inventory_item.GetCondition();
    if (!std::isfinite(condition))
        return false;
    item->m_fCondition = condition;
    return true;
}

void CInventoryItem::ChangeCondition(float fDeltaCondition)
{
	m_fCondition += fDeltaCondition;
	clamp(m_fCondition, 0.0f, 1.0f);
    SyncOp22ItemCondition(*this);
}

void CInventoryItem::net_Export(NET_Packet& P)
{
	//copy from CPhysicObject
	if (object().H_Parent() || IsGameTypeSingle())
	{
		P.w_u8(0);

        // Preserve actor-export synchronization (including direct native
        // SetCondition assignments), but do not queue an older SP condition
        // event behind a later immediate ChangeCondition update. MP and any
        // non-registered fallback keep the original async event behavior.
		if (g_actor && this->parent_id() == g_actor->ID() && !SyncOp22ItemCondition(*this))
		{
			CGameObject* obj = cast_game_object();
			NET_Packet stpk;
			obj->u_EventGen(stpk, GE_SYNC_ALIFEITEM, obj->ID());
			stpk.w_float(m_fCondition);
			obj->u_EventSend(stpk, net_flags(false));
		}

		return;
	}
}
