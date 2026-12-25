import unittest,importlib.util,pathlib,os
p=pathlib.Path(__file__).parent/'slot14_fixture_plan.py';spec=importlib.util.spec_from_file_location('slot14_fixture_plan',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def fixture(mode='create'):
 f,s=1111,2222;d='a'*64
 l=['DISPOSABLE_CREATED full=1111 short=2222 actor=0 exact_seed_three_owned=true','NATIVE_OWNERSHIP_PASS full=1111 short=2222 exact_all_five_owned=true slot14=65535 slot2=39450'] if mode=='create' else ['RELOAD_NATIVE_SLOT_PASS full=1111 slot14=1111 short=2222 slot2=2222 exact_all_five_owned=true']
 l+=['NATIVE_LEGACY_UI_OPEN actual_receiver=true selected_item_export_unavailable=true root_rect=0,0,1024,768']
 if mode=='create':l += [f'NATIVE_UI_ACTION_CLICK action=equip_full id={f} actual_native_input=true screenshot_sha={d}',f'NATIVE_SLOT_CHANGE_PASS action=equip_full id={f} slot14={f} slot2=39450 exact_all_five_owned=true',f'NATIVE_UI_ACTION_CLICK action=equip_short id={s} actual_native_input=true screenshot_sha={d}',f'NATIVE_SLOT_CHANGE_PASS action=equip_short id={s} slot14={f} slot2={s} exact_all_five_owned=true']
 l+=['NATIVE_UI_CLOSE_PASS slot14=1111 slot2=2222','NATIVE_HOTKEY_PASS action=kWPN_4 active_id=1111 slot14=1111 slot2=2222','NATIVE_HOTKEY_PASS action=kWPN_4 active_id=65535 slot14=1111 slot2=2222','NATIVE_HOTKEY_PASS action=kWPN_2 active_id=2222 slot14=1111 slot2=2222']
 if mode=='create': l+=['NATIVE_QUICKSAVE_REQUEST full=1111 short=2222 active=2222 epoch=1 external_file_verification_required=true']
 l+=[f'SLOT14_DONE PASS mode={mode} full=1111 short=2222 real_ui_full={str(mode=="create").lower()} real_ui_short={str(mode=="create").lower()} no_story_writes=true no_actor_setters=true no_fire=true reason=fixture-model-only']
 return l
class Markers(unittest.TestCase):
 def test_model_create(self):self.assertEqual(m.check_markers(fixture(),'create')['full'],1111)
 def test_model_reload(self):self.assertEqual(m.check_markers(fixture('reload'),'reload')['short'],2222)
 def test_reject_partial(self):
  l=fixture();l[-1]=l[-1].replace('PASS','PARTIAL');self.assertRaises(ValueError,m.check_markers,l,'create')
 def test_reject_missing_real_ui(self):
  l=fixture();l=[x for x in l if not x.startswith('NATIVE_UI_ACTION_CLICK action=equip_short')];self.assertRaises(ValueError,m.check_markers,l,'create')
 def test_reject_fake_screenshot(self):
  l=fixture();l=[x.replace('a'*64,'x'*64) for x in l];self.assertRaises(ValueError,m.check_markers,l,'create')
 def test_reject_wrong_active_id(self):
  l=fixture();l=[x.replace('active_id=1111','active_id=2222') for x in l];self.assertRaises(ValueError,m.check_markers,l,'create')
 def test_reject_lost_owned_item(self):
  l=fixture();l=[x.replace('NATIVE_SLOT_CHANGE_PASS action=equip_short id=2222 slot14=1111 slot2=2222 exact_all_five_owned=true','NATIVE_SLOT_CHANGE_PASS action=equip_short id=2222 slot14=1111 slot2=2222 exact_all_five_owned=false') for x in l];self.assertRaises(ValueError,m.check_markers,l,'create')
 def test_reject_reload_creation(self):
  l=fixture('reload');l.insert(0,'DISPOSABLE_CREATED full=1111 short=2222');self.assertRaises(ValueError,m.check_markers,l,'reload')
if __name__=='__main__':unittest.main(verbosity=2)
