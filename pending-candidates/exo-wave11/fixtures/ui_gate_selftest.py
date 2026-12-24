#!/usr/bin/env python3
"""Isolated synthetic gate-validation tests, no actual game/GUI claims."""
from pathlib import Path
import tempfile,importlib.util,json
from types import SimpleNamespace
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('installer',ROOT/'exo_wave11_runtime_installer.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
with tempfile.TemporaryDirectory(prefix='op22-exo-synthetic-gate-') as d:
    dev=Path(d).resolve()
    x=m.paths(dev,'mock01');app=x['app'];scripts=x['scripts'];app.mkdir();scripts.mkdir()
    (app/'screenshots').mkdir();(scripts/'binders').mkdir()
    files=[(scripts/m.ACT_REL,'actor_clone_sha'),(scripts/m.HELPER,'helper_clone_sha'),(scripts/'m_netpk.script','schema_clone_sha'),(x['cfg'],'cfg_clone_sha')]
    meta={'tag':'mock01','mode':'physical','app':app.name,'scripts':scripts.name,'cfg':x['cfg'].name,'save_name':x['save']}
    for p,k in files:
        p.write_bytes(k.encode());meta[k]=m.hashfile(p)
    (app/'op22_exo_manifest.json').write_text(json.dumps(meta))
    log=app/'op22_exo_mock01_create.probe'
    log.write_text('NATIVE_UI_OPEN actual_inventory_receiver=true bound_dik=12\nUI_CAPTURE prefix=op22_exo_mock01_create_0_open_render actual_receiver=op22_exo_mock01_create root_rect=0,0,1024,768\n')
    shot=app/'screenshots'/'op22_exo_mock01_create_0_open_render.png';shot.write_bytes(b'synthetic nonimage gate metadata test')
    def args(**changes):
        a=dict(tag='mock01',phase='create',sequence=1,verb='select_exo',x=500.,y=200.,screenshot=shot.name);a.update(changes);return SimpleNamespace(**a)
    def denied(**changes):
        try:m.ui_step(x,args(**changes))
        except (ValueError,OSError):return
        raise AssertionError('unsafe gate accepted '+repr(changes))
    denied(x=1024)
    denied(phase='reload')
    denied(verb='eject')
    denied(screenshot='../wrong.png')
    denied(sequence=2)
    denied(screenshot='missing.png')
    m.ui_step(x,args())
    gate=app/'op22_exo_mock01_create_step_001.txt'
    assert gate.read_text().split()==['mock01','create','1','select_exo','500.000','200.000',m.hashfile(shot)]
    denied()
    log.write_text(log.read_text()+'UI_CAPTURE prefix=op22_exo_mock01_create_1_select_exo actual_receiver=op22_exo_mock01_create root_rect=0,0,1024,768\n')
    denied(sequence=2,verb='equip') # stale prior screenshot
    shot2=app/'screenshots'/'op22_exo_mock01_create_1_select_exo.jpg';shot2.write_bytes(b'synthetic step2')
    m.ui_step(x,args(sequence=2,verb='equip',screenshot=shot2.name))
    assert (app/'op22_exo_mock01_create_step_002.txt').is_file()
    print('EXO_UI_GATE_SELFTEST PASS: synthetic only; exact phase/sequence/latest capture/hash, coordinates/path/replay refused')