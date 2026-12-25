#!/usr/bin/env python3
"""Synthetic negative checker controls only; no native runtime or game file writes."""
from pathlib import Path
import importlib.util,runpy
p=Path(__file__).with_name('wave14_movement_fixture.py');s=importlib.util.spec_from_file_location('fixture14',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
runpy.run_path(str(m.REPO/'pending-candidates/wave13-exo-movement/test_movement_checker.py'),run_name='__main__')
base='CHECKPOINT_INPUT_PASS exo=1189 equipped=true raw_q8=204 mass=18 medkit=39451 original_unique=true health=0.08100000 power=0.8 satiety=0.5'
use='CHECKPOINT_NATIVE_INPUT action=kUSE_MEDKIT dik=47 press_ok=true release_ok=true';effect='CHECKPOINT_MEDKIT_REAL_PASS id=39451 absent_server=true absent_inventory=true health_before=0.08100000 health_after=0.38100000 delta=0.30000000';f5='CHECKPOINT_NATIVE_INPUT action=kQUICK_SAVE dik=62 press_ok=true release_ok=true';request='CHECKPOINT_QUICKSAVE_REQUEST health=0.38500000 power=0.5 satiety=0.4 equipped_exo=1189 raw_q8=204 medkit_consumed=true epoch=1798049000 frame=820';term='CHECKPOINT_DONE PASS medkit_dispatches=1 quicksave_dispatches=1 no_story_writes=true no_actor_setters=true external_native_save_verification_required=true reason=ordinary_F5_dispatched_actual_file_external_check'
l=[base,use,effect,f5,request,term];assert m.checkpoint_markers(l)['consumed'] is True
pres=[base.replace('0.08100000','0.38100000'),'CHECKPOINT_MEDKIT_PRESERVED naturally_safe_hp=true',f5,request.replace('consumed=true','consumed=false'),term.replace('medkit_dispatches=1','medkit_dispatches=0')];assert m.checkpoint_markers(pres)['consumed'] is False
invalid=[l[:-1],l[:2]+l[3:],l[:3]+[f5.replace('dik=62','dik=63')]+l[4:],[base,effect,use,f5,request,term],[base,use,effect.replace('absent_server=true','absent_server=false'),f5,request,term],[base,use,effect.replace('delta=0.30000000','delta=0.00000000'),f5,request,term],[base,use,effect,f5,request.replace('satiety=0.4','satiety=0.3'),term],[base,use,effect,f5,request.replace('raw_q8=204','raw_q8=0'),term],[base.replace('equipped=true','equipped=false'),use,effect,f5,request,term],l+[term],l[:4]+[request,term.replace('no_actor_setters=true','no_actor_setters=false')],pres[:2]+[use]+pres[2:]]
for i,t in enumerate(invalid):
 try:m.checkpoint_markers(t)
 except (ValueError,KeyError,StopIteration,IndexError):continue
 raise AssertionError('false checkpoint evidence accepted '+str(i))
j='CHARGED_JUMP_PASS pulses=1 real_jump=true real_jump_cost_match=true jump_matched_delta=.00045 expected_jump_cost=.00045 delta=.00045 charge_before=.8 charge_after=.79955 distance=.2 section=akkumulytor mask_set_count=0 mask_restore_count=0';m.check_charged_jump(j)
for i,(a,b) in enumerate([('pulses=1','pulses=2'),('real_jump=true','real_jump=false'),('real_jump_cost_match=true','real_jump_cost_match=false'),('jump_matched_delta=.00045','jump_matched_delta=.00001'),('expected_jump_cost=.00045','expected_jump_cost=.00002'),('delta=.00045','delta=.0009'),('charge_after=.79955','charge_after=.8'),('distance=.2','distance=2.0'),('section=akkumulytor','section=none'),('mask_set_count=0','mask_set_count=1')]):
 try:m.check_charged_jump(j.replace(a,b))
 except (ValueError,KeyError):continue
 raise AssertionError('false charged jump evidence accepted '+str(i))
print('PASS Wave14 synthetic controls: 2 checkpoint valid cases + 12 invalid rejected; 1 charged jump valid + 10 invalid rejected; historical movement 8 valid + 11 invalid checked. No native runtime.')
