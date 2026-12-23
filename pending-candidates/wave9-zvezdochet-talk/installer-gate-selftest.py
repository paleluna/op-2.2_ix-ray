from pathlib import Path
import tempfile,json
import zvez_talk_probe_installer as i
import release_zvez_talk_gate as g
with tempfile.TemporaryDirectory(prefix='zvez-talk-gate-test-',dir=Path(__file__).parent) as t:
    temp=Path(t);root=temp/'synthetic dev';binder=root/i.REL
    binder.parent.mkdir(parents=True);logs=root/'_appdata_ixray_/logs';logs.mkdir(parents=True)
    old=logs/'ixray-old.log';old.write_bytes(b'* End of synchronization A[1] R[1]\n'*2)
    raw=b'function actor_binder:update(delta)\r\n\tamk.oau_watchdog = 0\r\n\tamk.oau_reason=""\r\nend\r\nfunction actor_binder:net_destroy()\r\nend\r\n';binder.write_bytes(raw);state=temp/'state'
    planned=i.plan(root,state,'selftest',1000,7000,True,True)[-1];assert not state.exists() and binder.read_bytes()==raw
    i.apply(root,state,'selftest',1000,7000,True,True)
    meta=json.loads((state/'manifest.json').read_text());assert meta['allow_single_native_use'] is True;_,module,evidence=i.paths(root,'selftest');gate=i.gate_path(evidence)
    marker=('OP22_ZVEZ_TALK_SESSION='+meta['session_token']+'\n[OP22-ZVEZ-TALK] MODULE_LOADED\n').encode();evidence.write_bytes(marker)
    assert i.sha(binder.read_bytes())==planned['binder_after'] and i.sha(module.read_bytes())==planned['module_sha256']
    try:g.release(root,state,old,False);raise AssertionError('stale log accepted')
    except ValueError:pass
    new=logs/'ixray-new.log';new.write_bytes(b'* End of synchronization A[1] R[1]\n')
    try:g.release(root,state,new,False);raise AssertionError('first sync accepted')
    except ValueError:pass
    new.write_bytes(new.read_bytes()+b'* Game Loading Timer: Finished\n* End of synchronization A[1] R[1]\n')
    evidence.write_bytes(b'wrong session\n')
    try:g.release(root,state,new,False);raise AssertionError('wrong probe token accepted')
    except ValueError:pass
    evidence.write_bytes(marker);report=g.release(root,state,new,False);assert report['sync_marker_lines']==[1,3] and not gate.exists()
    g.release(root,state,new,True);assert gate.read_bytes()==i.gate_bytes(meta['session_token'])
    gate.write_bytes(b'altered');prev=binder.read_bytes();m=module.read_bytes()
    try:i.restore(root,state);raise AssertionError('changed gate restore accepted')
    except ValueError:pass
    assert binder.read_bytes()==prev and module.read_bytes()==m
    gate.write_bytes(i.gate_bytes(meta['session_token']));i.restore(root,state)
    assert binder.read_bytes()==raw and not gate.exists() and not module.exists() and evidence.read_bytes()==marker
    i.restore(root,state)
print('PASS: plan read-only, exact apply, reject stale log/first sync/wrong token, second-sync gate and report, CAS gate conflict prevalidation, exact restore/idempotent restore')
