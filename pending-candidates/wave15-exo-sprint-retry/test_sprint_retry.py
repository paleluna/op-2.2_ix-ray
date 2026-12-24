import unittest,pathlib,importlib.util
p=pathlib.Path(__file__).parent/'exo_sprint_retry_fixture.py';s=importlib.util.spec_from_file_location('sprint_fixture',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def phase(n,charged,ordinary=False,depleted=False):
 return f'{n}_PASS pulses=1 real_move=true real_sprint={str(charged).lower()} real_jump=false warning_seen={str(ordinary or depleted).lower()} charge_before={0 if depleted else .8:.9f} charge_after={0 if depleted else .799998 if charged else .799999225:.9f} delta={0 if depleted else .00000203 if charged else .000000775:.9f} max_pulse_delta={0 if depleted else .00000203 if charged else .000000775:.9f} expected_moving_cost=0.000000750 expected_additive_sprint_floor=0.000002030 expected_jump_cost=0.000450000 real_jump_cost_match=false jump_matched_delta=0.000000000 real_walk_cost_match={str(ordinary).lower()} walk_matched_delta=0.000000775 real_sprint_additive_seen={str(charged).lower()} sprint_observed_delta={.00000203 if charged else 0:.9f} mask_set_count={int(ordinary)} mask_restore_count={int(ordinary)} section=akkumulytor native_raw_q8={0 if depleted else 204} power_before=1.0000000 power_after=1.0000000 power_delta=0.0000000 distance=0.01000 reason=model-only'
def fixture():
 l=['MOVEMENT_INPUT_PASS exo=1189 native_q8=204 client_charge=0.8','SPRINT_BINDING_PROVEN action_ordinal=7 dik=27 reverse_action=7 actual_DIK_X=true native_export_absent=true actual_binding_unblocked=true physical_key_clear=true']
 for name,c,o,d in [('CHARGED_SPRINT',True,False,False),('ORDINARY_MASK_SPRINT',False,True,False),('DEPLETED_SPRINT',False,False,True)]:
  if d:l.append('DEPLETED_FIXTURE_SETUP exo=1189 before=.799997 native_state_update_q8=0 installed_section_retained=true public_update_charge_only=true no_story_writes=true')
  l.append(f'SPRINT_NATIVE_INPUT phase={name} pulse=1 action_ordinal=7 sprint_dik=27 forward_dik=26 toggle_sent=true forward_pressed=true forward_held=true');l.append(phase(name,c,o,d))
 l.append('SPRINT_RETRY_DONE PASS CHARGED_SPRINT=PASS ORDINARY_MASK_SPRINT=PASS DEPLETED_SPRINT=PASS native_action_ordinal=7 no_story_writes=true source_save_read_only=true original_mask_restore=true reason=model-only');return l
class Guard(unittest.TestCase):
 def test_model_pass(self):self.assertEqual(m.markers(fixture())['status'],'ACTUAL_SPRINT_ONLY_RETRY_PASS')
 def test_partial_before_binding(self):self.assertEqual(m.markers(['SPRINT_RETRY_DONE PARTIAL CHARGED_SPRINT=NOT_RUN ORDINARY_MASK_SPRINT=NOT_RUN DEPLETED_SPRINT=NOT_RUN native_action_ordinal=7 no_story_writes=true source_save_read_only=true original_mask_restore=true reason=hazard'])['status'],'ACTUAL_SPRINT_ONLY_RETRY_PARTIAL')
 def test_missing_binding(self):self.assertRaises(ValueError,m.markers,[x for x in fixture() if not x.startswith('SPRINT_BINDING_PROVEN')])
 def test_wrong_ordinal(self):self.assertRaises(ValueError,m.markers,[x.replace('action_ordinal=7','action_ordinal=8') for x in fixture()])
 def test_wrong_dik(self):self.assertRaises(ValueError,m.markers,[x.replace('sprint_dik=27','sprint_dik=28') for x in fixture()])
 def test_missing_input(self):self.assertRaises(ValueError,m.markers,[x for x in fixture() if not x.startswith('SPRINT_NATIVE_INPUT phase=CHARGED_SPRINT')])
 def test_no_first_toggle(self):self.assertRaises(ValueError,m.markers,[x.replace('toggle_sent=true','toggle_sent=false') for x in fixture()])
 def test_false_restriction_pass(self):self.assertRaises(ValueError,m.markers,[x.replace('ORDINARY_MASK_SPRINT_PASS pulses=1 real_move=true real_sprint=false','ORDINARY_MASK_SPRINT_PASS pulses=1 real_move=true real_sprint=true') for x in fixture()])
 def test_mask_restore_missing(self):self.assertRaises(ValueError,m.markers,[x.replace('mask_set_count=1 mask_restore_count=1','mask_set_count=1 mask_restore_count=0') for x in fixture()])
 def test_depletion_missing(self):self.assertRaises(ValueError,m.markers,[x for x in fixture() if not x.startswith('DEPLETED_FIXTURE_SETUP ')])
 def test_reject_unrelated_action(self):self.assertRaises(ValueError,m.markers,fixture()+['NATIVE_INVENTORY_OPEN_REQUEST bound_dik=12'])
if __name__=='__main__':unittest.main(verbosity=2)
