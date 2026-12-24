import pathlib,hashlib,os
R=pathlib.Path(r'C:\2. Git\op-2.2_ix-ray');S=pathlib.Path(os.environ['SPRINT_STAGE']);p=R/'pending-candidates/wave14-exo-movement/op22_exo_movement_probe.script';b=p.read_bytes();assert hashlib.sha256(b).hexdigest()=='d9d746d764514536e58ee60ea78666d7ddbe1a5d3d6d5ada87dcf784cf10d4cc';s=b.decode('ascii').replace('\r\n','\n')
def rep(a,z):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,z,1)
rep('-- Isolated Wave14 test: actual healthy canonical v137 physical checkpoint, real native inputs only, no story/info writes or output save.','-- Isolated sprint-only retry of report104: actual healthy canonical v137 physical checkpoint, real native inputs only, no story/info writes or output save.')
rep('local EID=1189','''local EID=1189
-- Native xr_level_controller.h exact ordinal (zero-based EGameActions). The
-- native Lua key_bindings exporter omits this name; actual DIK_X is bound in
-- the exact historical profile and verified both ways before native dispatch.
local SPRINT_ACTION=7
local function action_id(name)
    if name=="kSPRINT_TOGGLE" then return SPRINT_ACTION end
    return key_bindings[name]
end''')
rep('local action=key_bindings[n];if type(action)=="number" and any_binded_key_for_action_pressed_c(action)~=false then return false end','local action=action_id(n);if type(action)=="number" and any_binded_key_for_action_pressed_c(action)~=false then return false end')
rep('for _,n in ipairs({"DIK_MOUSE_1","DIK_MOUSE_2","DIK_MOUSE_3"})do', 'for _,n in ipairs({"DIK_MOUSE_1","DIK_MOUSE_2","DIK_MOUSE_3","DIK_X"})do')
rep('local action=key_bindings[name];if type(action)~="number" or level.is_block_action(action)~=false or any_binded_key_for_action_pressed_c(action)~=false then return end\n    for slot=0,1 do local code=bind_to_dik(action,slot);if type(code)=="number" and code>0 and dik_to_bind(code)==action and key_state(code)==false then return code end end','''local action=action_id(name);if type(action)~="number" or level.is_block_action(action)~=false or any_binded_key_for_action_pressed_c(action)~=false then return end
    if name=="kSPRINT_TOGGLE" then
        local k=DIK_keys.DIK_X
        if type(k)~="number" or k<=0 or key_state(k)~=false or dik_to_bind(k)~=SPRINT_ACTION then return end
        for slot=0,1 do if bind_to_dik(SPRINT_ACTION,slot)==k then return k end end
        return
    end
    for slot=0,1 do local code=bind_to_dik(action,slot);if type(code)=="number" and code>0 and dik_to_bind(code)==action and key_state(code)==false then return code end end''')
start=s.index('local phases={');end=s.index('local function finish(a,reason)',start);s=s[:start]+'''local phases={
    {name="CHARGED_SPRINT",mode="sprint"},
    {name="ORDINARY_MASK_SPRINT",mode="sprint",ordinary=true,warning="cant_hunger_jump_sprint"},
    {name="DEPLETED_SPRINT",mode="sprint",depleted=true,warning="cant_exo_sprint"},
}
'''+s[end:]
rep('    all=all and run.results.INVENTORY_INFO=="PASS"\n    log("MOVEMENT_TEST_DONE "..(all and "PASS" or "PARTIAL").." "..table.concat(order," ").." INVENTORY_INFO="..(run.results.INVENTORY_INFO or "NOT_RUN").." ACTOR_CANT_MOVE_NATIVE_GATE_INDEPENDENT_NOT_PROVED modal_input_not_forwarded=true no_story_writes=true source_save_read_only=true reason="..reason)','    log("SPRINT_RETRY_DONE "..(all and "PASS" or "PARTIAL").." "..table.concat(order," ").." native_action_ordinal=7 no_story_writes=true source_save_read_only=true original_mask_restore=true reason="..reason)')
start=s.index('local function stage_inventory(a)');end=s.index('local function conclude(a,p,tr,ok,reason)',start);s=s[:start]+s[end:]
rep('    local f=bound("kFWD");local j=bound("kJUMP");local sprint=bound("kSPRINT_TOGGLE")\n    tr.pulse_before=assert(state(a));local good=false\n    if p.mode=="jump" then good=press(j)\n    elseif p.mode=="walk" then good=press(f) and hold(f)\n    elseif p.mode=="sprint" then\n        good=(wish(a,EMoveCommand.mcSprint) or press(sprint)) and press(f) and hold(f)\n    end\n    if not good then release_all();restore_mask();conclude(a,p,tr,false,"native binding/press/hold unavailable");return end\n    tr.pulses=tr.pulses+1;tr.pending=true','''    local f=bound("kFWD");local sprint=bound("kSPRINT_TOGGLE")
    tr.pulse_before=assert(state(a));local toggled=not wish(a,EMoveCommand.mcSprint)
    local toggle_ok=sprint~=nil and f~=nil and (not toggled or press(sprint));local fwd_ok=toggle_ok and press(f);local hold_ok=fwd_ok and hold(f)
    if not hold_ok then
        log(string.format("SPRINT_NATIVE_INPUT_ABORT phase=%s action_ordinal=7 sprint_dik=%s forward_dik=%s toggle_sent=%s toggle_ok=%s forward_pressed=%s forward_held=%s",p.name,tostring(sprint),tostring(f),tostring(toggled),tostring(toggle_ok),tostring(fwd_ok),tostring(hold_ok)))
        release_all();restore_mask();conclude(a,p,tr,false,"native binding/press/hold unavailable");return
    end
    assert(sprint and f,"actual bound sprint/forward required")
    tr.pulses=tr.pulses+1;tr.pending=true
    log(string.format("SPRINT_NATIVE_INPUT phase=%s pulse=%d action_ordinal=7 sprint_dik=%d forward_dik=%d toggle_sent=%s forward_pressed=true forward_held=true",p.name,tr.pulses,sprint,f,tostring(toggled)))''')
# Remove unrelated branches: proof threshold for three sprint phases is unchanged.
for prefix in ['    if s.move and not s.sprint and close(pulse_delta,tr.moving_cost,0.00000015)', '    if p.name=="CHARGED_JUMP" and (s.jump or s.jumpseq)', '    if p.name=="CHARGED_WALK" and tr.walk_cost_match', '    if p.name=="CHARGED_JUMP" then', '    if p.name=="ORDINARY_MASK_JUMP" and tr.warn', '    if p.name=="DEPLETED_JUMP" and tr.warn', '    if p.name=="DEPLETED_WALK" and tr.move']:
 lines=[x for x in s.splitlines(True) if x.startswith(prefix)];assert len(lines)==1,prefix;s=s.replace(lines[0],'',1)
rep('    if run.phase=="inventory_open" or run.phase=="inventory_close" then stage_inventory(a);return end\n','')
rep('        assert(not ActorMenu.get_actor_menu(),"fixture expects actual OP legacy inventory")\n        local k=bound("kINVENTORY");if not k or not press(k) then result("INVENTORY_INFO",false,"native inventory bind unavailable");release_all();next_phase(a);return end\n        release_all();run.phase="inventory_open";run.inventory_time=now();log("NATIVE_INVENTORY_OPEN_REQUEST bound_dik="..k.." normal legacy UI")\n        return','''        assert(key_bindings.kSPRINT_TOGGLE==nil,"native Lua sprint export unexpectedly changed; require exact source gate")
        local k=bound("kSPRINT_TOGGLE");if not k then finish(a,"verified actual sprint key X binding unavailable");return end
        log("SPRINT_BINDING_PROVEN action_ordinal=7 dik="..k.." reverse_action=7 actual_DIK_X=true native_export_absent=true actual_binding_unblocked=true physical_key_clear=true")
        next_phase(a);return''')
out=S/'op22_exo_sprint_retry_probe.script';out.write_text(s,encoding='ascii',newline='\n');print(out.name,hashlib.sha256(out.read_bytes()).hexdigest())
