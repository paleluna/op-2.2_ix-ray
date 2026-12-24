void CSE_ALifeItem::STATE_Write				(NET_Packet &tNetPacket)
{
	inherited1::STATE_Write		(tNetPacket);
	inherited2::STATE_Write		(tNetPacket);
    // Canonical v136, after native condition+upgrades and before subclass
    // fields. Rat also derives CSE_ALifeInventoryItem but is not this class.
    tNetPacket.w_u8(m_has_runtime_mass ? 1 : 0);
    tNetPacket.w_float(m_fMass);
    // v137 adds signed radiation after the complete v136 mass tail.
    tNetPacket.w_float(m_inventory_radiation);
}

void CSE_ALifeItem::STATE_Read				(NET_Packet &tNetPacket, u16 size)
{
	inherited1::STATE_Read		(tNetPacket, size);
	if ((m_tClassID == CLSID_OBJECT_W_BINOCULAR) && (m_wVersion < 37)) {
		tNetPacket.r_u16		();
		tNetPacket.r_u16		();
		tNetPacket.r_u8			();
	}
	inherited2::STATE_Read		(tNetPacket, size);
    m_has_runtime_mass = false;
    if (m_wVersion >= 136 && s_flags.test(M_SPAWN_FLAG_A))
    {
        R_ASSERT2(tNetPacket.inistream || (tNetPacket.r_tell() <= tNetPacket.B.count &&
            tNetPacket.r_elapsed() >= sizeof(u8) + sizeof(float)), "OP22 inventory mass state truncated");
        const u8 override_mass = tNetPacket.r_u8();
        const float mass = tNetPacket.r_float();
        R_ASSERT2(override_mass <= 1 && std::isfinite(mass) && mass >= 0.f &&
            (!override_mass || mass <= 10000.f), "OP22 inventory mass state invalid");
        m_has_runtime_mass = override_mass != 0;
        if (m_has_runtime_mass)
            m_fMass = mass;
        else
            m_fMass = pSettings->r_float(s_name, "inv_weight");
    }
    // Original OP map version 118 predates dynamic radiation (OP CSE
    // FUN_1809bf220 reads it only for >121). Prior IX v135/v136 do not
    // contain this field either. Reset to the section default for them.
    m_inventory_radiation = READ_IF_EXISTS(pSettings, r_float, s_name, "inventory_radiation", 0.f);
    if (m_wVersion >= 137 && s_flags.test(M_SPAWN_FLAG_A))
    {
        R_ASSERT2(tNetPacket.inistream || (tNetPacket.r_tell() <= tNetPacket.B.count &&
            tNetPacket.r_elapsed() >= sizeof(float)), "OP22 inventory radiation state truncated");
        const float radiation = tNetPacket.r_float();
        R_ASSERT2(std::isfinite(radiation), "OP22 inventory radiation state invalid");
        m_inventory_radiation = radiation;
    }
}

CSE_ALifeItemExoOutfit::CSE_ALifeItemExoOutfit(const char* section)
    : inherited(section)
{
}

void CSE_ALifeItemExoOutfit::STATE_Write(NET_Packet& packet)
{
    inherited::STATE_Write(packet);
    packet.w_stringZ(m_battery_section);
    packet.w_float_q8(m_battery_charge, 0.f, 1.f);
}

void CSE_ALifeItemExoOutfit::STATE_Read(NET_Packet& packet, u16 size)
{
    const u32 state_begin = packet.inistream ? 0 : packet.r_tell();
    inherited::STATE_Read(packet, size);
    m_battery_section = shared_str();
    m_battery_charge = 0.f;
    m_legacy_ix_no_battery = false;
    // Original FUN_1809ba5e0: version-118 map template has no battery tail.
    if (m_wVersion <= 123)
        return;

    // STATE size includes its two-byte length (Spawn_Read, and OP m_netpk
    // starts its own packet at offset 2). Validate the NUL and q8 before
    // calling r_stringZ, which otherwise searches outside the entity state.
    if (!packet.inistream)
    {
        const u32 current = packet.r_tell();
        R_ASSERT2(current >= state_begin && current <= packet.B.count &&
            size >= sizeof(u16) && current - state_begin <= size - sizeof(u16),
            "EXO invalid state size");
        const u32 tail = size - sizeof(u16) - (current - state_begin);
        // Pre-Exo IX v135 mapped equ_exo to generic outfit. Only an exact
        // zero-length STATE tail identifies that format, never a partial one.
        if (m_wVersion == 135 && s_flags.test(M_SPAWN_FLAG_A) && tail == 0)
        {
            m_legacy_ix_no_battery = true;
            return;
        }
        R_ASSERT2(tail >= 2 && tail <= packet.r_elapsed(), "EXO missing or truncated battery state");
        u32 length = 0;
        while (length + 1 < tail && packet.B.data[current + length] != 0)
            ++length;
        R_ASSERT2(length + 2 == tail && packet.B.data[current + length] == 0,
            "EXO battery state must contain bounded string and exactly one charge byte");
    }

    packet.r_stringZ(m_battery_section);
    packet.r_float_q8(m_battery_charge, 0.f, 1.f);
}

void CSE_ALifeItemExoOutfit::UPDATE_Write(NET_Packet& packet)
{
    inherited::UPDATE_Write(packet);
    packet.w_float_q8(m_battery_charge, 0.f, 1.f);
}

void CSE_ALifeItemExoOutfit::UPDATE_Read(NET_Packet& packet)
{
    inherited::UPDATE_Read(packet);
    // Original FUN_1809ba410: old separately length-delimited map UPDATE
    // may omit charge. Live clones and fresh saves use the current version.
    if (m_wVersion <= 123 && !packet.inistream && packet.r_eof())
        return;
    if (m_wVersion == 135 && m_legacy_ix_no_battery)
    {
        R_ASSERT2(!packet.inistream && packet.r_eof(), "EXO legacy IX generic UPDATE has unexpected bytes");
        return;
    }

    R_ASSERT2(packet.inistream || (packet.r_tell() <= packet.B.count &&
        packet.r_elapsed() >= sizeof(u8)), "EXO update missing battery charge");
    packet.r_float_q8(m_battery_charge, 0.f, 1.f);
}

void CSE_ALifeItemExoOutfit::FillProps(const char* pref, PropItemVec& values)
{
    inherited::FillProps(pref, values);
}

