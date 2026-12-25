import pathlib,importlib.util,unittest,tempfile
P=pathlib.Path(__file__).parent/'slot14_wave15_diagnostic_fixture.py';s=importlib.util.spec_from_file_location('slot14diag',P);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def snapshot(extra=False):
 base=dict(m.p.BASE)
 if extra:base[40000]='bread'
 sig=m.baseline_sig(base);lines=[f'BASELINE_NATIVE_SNAPSHOT count={len(base)} signature={sig} all_authoritative=true before_fixture_mutation=true']
 for k,sec in sorted(base.items()):lines.append(f'BASELINE_NATIVE_ITEM id={k} section={sec} client_parent=0 server_id={k} server_section={sec} server_parent=0 authoritative=true')
 lines+=['BASELINE_NATIVE_SLOT slot=2 id=39450 section=wpn_pm','BASELINE_NATIVE_SLOT slot=14 id=65535 section=none'];return sig,lines
class Guards(unittest.TestCase):
 def test_valid_exact(self):
  sig,l=snapshot();self.assertEqual(m.validate_snapshot(l,sig,len(l))['actual_owned'],m.p.BASE)
 def test_valid_extra_snapshot(self):
  sig,l=snapshot(True);self.assertEqual(m.validate_snapshot(l,sig,len(l))['actual_owned'][40000],'bread')
 def test_missing_required(self):self.assertRaises(ValueError,m.baseline_map,'1:device_torch,39450:wpn_pm')
 def test_wrong_parent(self):
  sig,l=snapshot();l=[x.replace('server_parent=0','server_parent=1') for x in l];self.assertRaises(ValueError,m.validate_snapshot,l,sig,len(l))
 def test_wrong_server_section(self):
  sig,l=snapshot();l=[x.replace('server_section=device_pda','server_section=other') for x in l];self.assertRaises(ValueError,m.validate_snapshot,l,sig,len(l))
 def test_missing_native_slot(self):
  sig,l=snapshot();l=l[:-1];self.assertRaises(ValueError,m.validate_snapshot,l,sig,len(l))
 def test_automatic_extra_rejected(self):
  sig,l=snapshot(True);l.append(f'BASELINE_ACCEPTED mode=automatic_exact signature={sig} baseline_count=4 raw_required_ids_verified=true');self.assertRaises(ValueError,m.check_baseline,{},l,'create',(1111,2222))
 def test_extra_requires_gate(self):
  sig,l=snapshot(True);l.append(f'BASELINE_EXTRA_REVIEW_REQUIRED signature={sig} baseline_count=4 all_authoritative=true before_fixture_mutation=true');l.append(f'BASELINE_ACCEPTED mode=root_reviewed signature={sig} baseline_count=4 raw_required_ids_verified=true')
  with tempfile.TemporaryDirectory() as d:
   x={'app':pathlib.Path(d),'tag':'t_create'}
   with self.assertRaises((ValueError,FileNotFoundError)):m.check_baseline(x,l,'create',(1111,2222))
   (x['app']/'op22_slot14_t_create_baseline_gate.txt').write_text(f't_create approve {sig}\n',encoding='ascii');self.assertEqual(m.check_baseline(x,l,'create',(1111,2222))['baseline_owned'][40000],'bread')
if __name__=='__main__':unittest.main(verbosity=2)
