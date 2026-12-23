// Original OP g_cl_CheckControls FUN_18080a260 calls Exo drain before
// checking powered movement permission. Ordinary outfit and ordinary actor
// restrictions retain current behavior. No elapsed-time rescaling.
static bool Op22ExoAllowJump(CActor& actor)
{
    auto* exo = dynamic_cast<CExoOutfit*>(actor.GetOutfit());
    if (!exo)
        return true;
    exo->DrainBatteryJump();
    if (exo->BatteryAllowsPoweredMovement() || GodMode())
        return true;

    if (auto* ui = CurrentGameUI())
        ui->AddCustomStatic("cant_exo_jump", true, 3.0f);
    return false;
}

static bool Op22ExoAllowSprint(CActor& actor, u32 movement_state)
{
    auto* exo = dynamic_cast<CExoOutfit*>(actor.GetOutfit());
    if (!exo)
        return true;
    exo->DrainBatterySprint(movement_state);
    if (exo->BatteryAllowsPoweredMovement() || GodMode())
        return true;

    if (auto* ui = CurrentGameUI())
        ui->AddCustomStatic("cant_exo_sprint", true, 3.0f);
    return false;
}

