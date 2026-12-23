
from pathlib import Path
import tempfile,importlib.util
spec=importlib.util.spec_from_file_location('installer',Path(__file__).with_name('native_pda_probe_installer.py'))
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
with tempfile.TemporaryDirectory(prefix='native-pda-installer-test-',dir=Path(__file__).parent) as t:
    temp=Path(t);root=temp/'synthetic dev';binder=root/mod.REL
    binder.parent.mkdir(parents=True);(root/'_appdata_ixray_').mkdir()
    raw=b'function actor_binder:update(delta)\r\n\tamk.oau_watchdog = 0\r\n\tamk.oau_reason=""\r\nend\r\nfunction actor_binder:net_destroy()\r\nend\r\n'
    binder.write_bytes(raw);state=temp/'state'
    planned=mod.plan(root,state,'selftest',8000,4000)[-1]
    assert not state.exists() and binder.read_bytes()==raw and not (root/mod.MODULE).exists()
    mod.apply(root,state,'selftest',8000,4000)
    assert mod.sha(binder.read_bytes())==planned['binder_after']
    assert mod.sha((root/mod.MODULE).read_bytes())==planned['module_sha256']
    # Restore prevalidate both targets before any change.
    module=root/mod.MODULE;original=module.read_bytes();module.write_bytes(original+b'-- changed')
    prev=binder.read_bytes()
    try:mod.restore(root,state);raise AssertionError('conflict not blocked')
    except ValueError:pass
    assert binder.read_bytes()==prev and module.read_bytes()!=original
    module.write_bytes(original)
    mod.restore(root,state);assert binder.read_bytes()==raw and not module.exists()
    mod.restore(root,state);assert binder.read_bytes()==raw
    binder.write_bytes(raw.replace(b'\tamk.oau_reason=""',b'\tamk.oau_reason=""\r\n\t__op22_suite_tick(self.object)'))
    try:mod.plan(root,temp/'state2','selftest2',8000,4000);raise AssertionError('suite not blocked')
    except ValueError:pass
print('PASS: plan read-only, exact apply, conflicting module prevalidation, restore, idempotent restore, active suite isolation')
