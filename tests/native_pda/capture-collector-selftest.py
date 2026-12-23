
import importlib.util,tempfile,json,time,os,struct,zlib
from pathlib import Path
spec=importlib.util.spec_from_file_location('collector',Path(__file__).with_name('collect-native-pda-captures.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def png(path,red):
    def chunk(tag,body):
        return struct.pack('>I',len(body))+tag+body+struct.pack('>I',zlib.crc32(tag+body)&0xffffffff)
    data=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',1920,1200,8,2,0,0,0))
    data+=chunk(b'IDAT',zlib.compress((b'\0'+bytes([red,0,0])*1920)*1200))+chunk(b'IEND',b'')
    path.write_bytes(data)

with tempfile.TemporaryDirectory(prefix='native-pda-capture-test-',dir=Path(__file__).parent) as t:
    temp=Path(t);dev=temp/'synthetic dev';shots=dev/'_appdata_ixray_/screenshots';shots.mkdir(parents=True)
    state=temp/'state';state.mkdir();tag='synthetic'
    old=shots/'ss_prior.jpg';old.write_bytes(b'old')
    snap=json.dumps({old.name:{'size':old.stat().st_size,'mtime_ns':old.stat().st_mtime_ns}},indent=2).encode()
    (state/'screenshots-before.json').write_bytes(snap)
    ep=dev/'_appdata_ixray_'/('op22_native_pda_'+tag+'.probe')
    now=int(time.time())
    requests=[]
    for i,phase in enumerate([m.PHASES[0],m.PHASES[2],m.PHASES[6]]):
        epoch=now+i*7;requests.append('TAB_STATE phase=%s index=%d id=mock section=mock'%(phase,m.PHASES.index(phase)));requests.append('CAPTURE_REQUEST phase=%s epoch=%d frame=%d tag=%s'%(phase,epoch,100+i*300,tag))
        f=shots/('ss_test_%d.png'%i)
        png(f,i)
        os.utime(f,(epoch+.2,epoch+.2))
    ep.write_text('\n'.join(requests+['PARTIAL NATIVE_PDA_DONE seen=3 geometry_valid=3 captured=3 skipped=4 reason=native_hide_complete']))
    manifest={'game_root':str(dev),'tag':tag,'capture':True,'hold_ms':7000,'screenshots_before_sha256':m.sha(snap),'evidence_rel':str(ep.relative_to(dev))}
    (state/'manifest.json').write_text(json.dumps(manifest),encoding='utf-8')
    meta,files=m.plan(dev,state);assert len(files)==3 and not (state/'captures').exists()
    extra=shots/'ss_extra.png';png(extra,10);os.utime(extra,(now+3,now+3))
    try:m.plan(dev,state);raise AssertionError('extra screenshot accepted')
    except ValueError:pass
    extra.unlink()
    m.copy(dev,state,meta,files)
    assert len(list((state/'captures').glob('*.png')))==3
    assert old.read_bytes()==b'old' and len(list(shots.glob('*.png')))==3
print('PASS: correlate three explicit captured tabs in partial sweep, old screenshot ignored, extra ambiguous screenshot rejected, tag copies exact and originals intact')
