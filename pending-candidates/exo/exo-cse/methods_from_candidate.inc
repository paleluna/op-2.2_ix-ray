////////////////////////////////////////////////////////////////////////////
// CSE_ALifeItemExoOutfit (OP-2.2)
////////////////////////////////////////////////////////////////////////////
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
        R_ASSERT2(tail >= 2 && tail <= packet.r_elapsed(), "EXO missing or truncated battery state");
        u32 length = 0;
        while (length + 1 < tail && packet.B.data[current + length] != 0)
            ++length;
        R_ASSERT2(length + 1 < tail, "EXO battery state has no bounded string terminator and charge");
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

    R_ASSERT2(packet.inistream || (packet.r_tell() <= packet.B.count &&
        packet.r_elapsed() >= sizeof(u8)), "EXO update missing battery charge");
    packet.r_float_q8(m_battery_charge, 0.f, 1.f);
}

#ifndef XRGAME_EXPORTS
void CSE_ALifeItemExoOutfit::FillProps(const char* pref, PropItemVec& values)
{
    inherited::FillProps(pref, values);
}
#endif // #ifndef XRGAME_EXPORTS

