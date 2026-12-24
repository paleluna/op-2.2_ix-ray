import pathlib,importlib.util,unittest,tempfile
P=pathlib.Path(__file__).parent/'slot14_wave15_bolt_fixture.py';s=importlib.util.spec_from_file_location('slot14bolt',P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def snapshot(bolt=458,extra=False):
 base=dict(m.p.BASE)
 if extra:base[40000]='bread'
 sig=m.baseline_sig(base);lines=[f'BASELINE_NATIVE_SNAPSHOT client_count={len(base)+(bolt!=65535)} persistent_count={len(base)} signature={sig} all_classified=true native_transient_bolt_id={bolt} before_fixture_mutation=true']
 for k,sec in sorted(base.items()):lines.append(f'BASELINE_NATIVE_ITEM id={k} section={sec} client_parent=0 server_id={k} server_section={sec} server_parent=0 authoritative=true kind=persistent')
 if bolt!=65535:
  lines += [f'BASELINE_TRANSIENT_BOLT id={bolt} section=bolt client_parent=0 level_id={bolt} level_section=bolt level_parent=0 physical_slot=6 alife_registry_absent=true native_obj_bolt_class=true native_nonpersistent=true',f'BASELINE_NATIVE_ITEM id={bolt} section=bolt client_parent=0 server_id=65535 server_section=none server_parent=65535 authoritative=false kind=native_transient_bolt']
 lines+=['BASELINE_NATIVE_SLOT slot=2 id=39450 section=wpn_pm',f'BASELINE_NATIVE_SLOT slot=6 id={bolt} section={"bolt" if bolt!=65535 else "none"}','BASELINE_NATIVE_SLOT slot=14 id=65535 section=none'];return sig,lines
class Guards(unittest.TestCase):
 def test_valid_native_bolt(self):
  sig,l=snapshot();z=m.validate_snapshot(l,sig,len(l));self.assertEqual(z['actual_owned'],m.p.BASE);self.assertEqual(z['actual_client_count'],4);self.assertEqual(z['native_transient_bolt_id'],458)
 def test_no_bolt(self):
  sig,l=snapshot(65535);self.assertIsNone(m.validate_snapshot(l,sig,len(l))['native_transient_bolt'])
 def test_reload_new_id(self):
  sig,l=snapshot(1234);self.assertEqual(m.validate_snapshot(l,sig,len(l))['native_transient_bolt_id'],1234)
 def test_wrong_physical_slot(self):
  sig,l=snapshot();l=[x.replace('slot=6 id=458','slot=5 id=458') for x in l];self.assertRaises(ValueError,m.validate_snapshot,l,sig,len(l))
 def test_wrong_actual_class(self):
  sig,l=snapshot();l=[x.replace('native_obj_bolt_class=true','native_obj_bolt_class=false') for x in l];self.assertRaises(ValueError,m.validate_snapshot,l,sig,len(l))
 def test_level_identity_mismatch(self):
  sig,l=snapshot();l=[x.replace('level_id=458','level_id=459') for x in l];self.assertRaises(ValueError,m.validate_snapshot,l,sig,len(l))
 def test_ALife_present_rejected(self):
  sig,l=snapshot();l=[x.replace('server_id=65535 server_section=none','server_id=458 server_section=bolt') for x in l];self.assertRaises(ValueError,m.validate_snapshot,l,sig,len(l))
 def test_wrong_client_parent(self):
  sig,l=snapshot();l=[x.replace('id=458 section=bolt client_parent=0','id=458 section=bolt client_parent=1') for x in l];self.assertRaises(ValueError,m.validate_snapshot,l,sig,len(l))
 def test_duplicate_bolt_rejected(self):
  sig,l=snapshot();j=next(x for x in l if x.startswith('BASELINE_TRANSIENT_BOLT'));l.append(j);self.assertRaises(ValueError,m.validate_snapshot,l,sig,len(l))
 def test_missing_required(self):self.assertRaises(ValueError,m.baseline_map,'1:device_torch,39450:wpn_pm')
 def test_auto_extra_rejected(self):
  sig,l=snapshot(extra=True);l.append(f'BASELINE_ACCEPTED mode=automatic_exact signature={sig} baseline_count=4 raw_required_ids_verified=true native_transient_bolt_id=458');self.assertRaises(ValueError,m.check_baseline,{},l,'create',(1111,2222))
 def test_valid_auto_exact_bolt(self):
  sig,l=snapshot();l.append(f'BASELINE_ACCEPTED mode=automatic_exact signature={sig} baseline_count=3 raw_required_ids_verified=true native_transient_bolt_id=458');z=m.check_baseline({},l,'create',(1111,2222));self.assertEqual(z['baseline_owned'],m.p.BASE);self.assertEqual(z['actual_snapshot']['native_transient_bolt_id'],458)
 def test_reject_bolt_claimed_persistent(self):
  sig,l=snapshot();l=[x.replace('kind=native_transient_bolt','kind=persistent') for x in l];self.assertRaises(ValueError,m.validate_snapshot,l,sig,len(l))
if __name__=='__main__':unittest.main(verbosity=2)
