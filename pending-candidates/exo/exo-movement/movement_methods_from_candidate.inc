
namespace
{
constexpr float op22_exo_charge_epsilon = 0.00001f; // original PE RVA c52b88
constexpr float op22_exo_empty_move_power_scale = 400.f; // RVA c52ea0

float ExoChargeCost(float rate, float condition)
{
    // Original valid-condition formula is exactly rate / condition, once
    // per attempted control operation, not dt-scaled. At condition=0 the
    // positive mathematical limit drains all charge/power; use a finite
    // saturating cost to avoid injecting NaN from 0/0 or infinities into
    // the current condition accumulator. Normal finite inputs unchanged.
    if (condition == 0.f)
        return rate > 0.f ? 1.f : 0.f;
    return rate / condition;
}
}

void CExoOutfit::DrainBatteryMoving(CActor& actor, u32 movement_state)
{
    const float cost = ExoChargeCost(m_discharge_moving, GetCondition());
    // Original FUN_180904800 mask 0x700 is fall/landing/landing2.
    if (!(movement_state & (ACTOR_DEFS::mcFall | ACTOR_DEFS::mcLanding | ACTOR_DEFS::mcLanding2)))
        UpdateBatteryCharge(-cost);
    // Original depleted/absent battery still permits walking, but drains
    // actor power. This fallback is outside the airborne charge mask.
    if (!BatteryAllowsPoweredMovement() || !HasInstalledBattery())
        actor.conditions().ChangePower(-cost * op22_exo_empty_move_power_scale);
}

void CExoOutfit::DrainBatterySprint(u32 movement_state)
{
    // Original FUN_1809049c0; moving and sprint drain are additive.
    if (!(movement_state & (ACTOR_DEFS::mcFall | ACTOR_DEFS::mcLanding | ACTOR_DEFS::mcLanding2)))
        UpdateBatteryCharge(-ExoChargeCost(m_discharge_sprint, GetCondition()));
}

void CExoOutfit::DrainBatteryJump()
{
    // Original FUN_180904970; no airborne mask on a valid jump attempt.
    UpdateBatteryCharge(-ExoChargeCost(m_discharge_jump, GetCondition()));
}

bool CExoOutfit::BatteryAllowsPoweredMovement() const
{
    // Original FUN_180904700/180904780 check charge magnitude only.
    // Installed-but-depleted remains distinct from no installed section.
    return std::abs(m_battery_charge) >= op22_exo_charge_epsilon;
}
