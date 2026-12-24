import unittest,importlib.util,pathlib,types
P=pathlib.Path(__file__).parent/'slot14_wave15_runtime_fixture.py';spec=importlib.util.spec_from_file_location('slot14_runtime',P);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def lines(mode='create'):
 out=['NATIVE_KEY action=kINVENTORY dik=23 actual_bound=true','NATIVE_LEGACY_UI_OPEN actual_receiver=true','NATIVE_KEY action=kINVENTORY dik=23 actual_bound=true','NATIVE_UI_CLOSE_PASS slot14=1111 slot2=2222','NATIVE_KEY action=kWPN_4 dik=5 actual_bound=true','NATIVE_HOTKEY_PASS action=kWPN_4 active_id=1111 slot14=1111 slot2=2222','NATIVE_KEY action=kWPN_4 dik=5 actual_bound=true','NATIVE_HOTKEY_PASS action=kWPN_4 active_id=65535 slot14=1111 slot2=2222','NATIVE_KEY action=kWPN_2 dik=3 actual_bound=true','NATIVE_HOTKEY_PASS action=kWPN_2 active_id=2222 slot14=1111 slot2=2222']
 if mode=='create':out.append('NATIVE_KEY action=kQUICK_SAVE dik=62 actual_bound=true')
 return out
class RuntimeGuards(unittest.TestCase):
 def test_model_create(self):self.assertEqual(len(m.native_dispatch_evidence(lines(),'create')),6)
 def test_model_reload(self):self.assertEqual(len(m.native_dispatch_evidence(lines('reload'),'reload')),5)
 def test_reject_missing_dispatch(self):
  x=lines();x.pop(4);self.assertRaises(ValueError,m.native_dispatch_evidence,x,'create')
 def test_reject_fake_dispatch_binding(self):
  x=lines();x[4]=x[4].replace('actual_bound=true','actual_bound=false');self.assertRaises(ValueError,m.native_dispatch_evidence,x,'create')
 def test_reject_early_observation(self):
  x=lines();x[4],x[5]=x[5],x[4];self.assertRaises(ValueError,m.native_dispatch_evidence,x,'create')
 def test_reject_reload_quicksave(self):self.assertRaises(ValueError,m.native_dispatch_evidence,lines(),'reload')
 def test_old_build_refused(self):
  a=types.SimpleNamespace(bin='bin_ixray_wave14',stage_sha='a'*64,verified_sha='b'*64,build_patch='wave14-baseline');self.assertRaisesRegex(ValueError,'root-confirmed',m.verify_stage,pathlib.Path('.'),a)
 def test_missing_root_stage_sha_refused(self):
  a=types.SimpleNamespace(bin='bin_ixray_wave15',stage_sha='',verified_sha='b'*64,build_patch='wave15-new');self.assertRaisesRegex(ValueError,'root-confirmed',m.verify_stage,pathlib.Path('.'),a)
if __name__=='__main__':unittest.main(verbosity=2)
