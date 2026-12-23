#!/usr/bin/env python3
"""Independent offline mock and installer/helper checks; no game launch or live writes."""
import argparse,ctypes,json,struct,tempfile,time,zlib
from pathlib import Path
from zvez_talk_probe_installer import apply,restore
from release_zvez_talk_gate import release
from reviewed_quest_key import save_capture,select
def reject(f):
    try:f()
    except (ValueError,FileExistsError):return
    raise AssertionError('unexpected acceptance')
def png():
    def chunk(t,x):return struct.pack('>I',len(x))+t+x+struct.pack('>I',zlib.crc32(t+x)&0xffffffff)
    w,h=1920,1200
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress((b'\x00'+b'\x00'*(w*3))*h))+chunk(b'IEND',b'')
def synthetic():
    # Entire test inside our exact newly created temporary root, not user DEV.
    with tempfile.TemporaryDirectory(prefix='op22-firstquest-synthetic-') as td:
        root=Path(td).resolve();dev=root/'sample dev';state=root/'state'
        binder=dev/'gamedata/scripts/binders/bind_actor.script';binder.parent.mkdir(parents=True)
        original=b'function actor_binder:update()\n\tamk.oau_watchdog = 0\n\tamk.oau_reason=""\nend\nfunction actor_binder:net_destroy()\nend\n';binder.write_bytes(original)
        appdata=dev/'_appdata_ixray_';(appdata/'logs').mkdir(parents=True);(appdata/'screenshots').mkdir()
        apply(dev,state,'synthetic',1000,7000,True,True,True,True)
        meta=json.loads((state/'manifest.json').read_text(encoding='utf-8'));e=dev/meta['evidence_rel'];e.write_text('OP22_ZVEZ_TALK_SESSION='+meta['session_token']+'\n',encoding='ascii')
        log=appdata/'logs/ixray-synthetic.log';log.write_bytes(b'* End of synchronization A[1] R[1]\n')
        reject(lambda:release(dev,state,log,True));log.write_bytes(b'* End of synchronization A[1] R[1]\n* End of synchronization A[1] R[1]\n');release(dev,state,log,True)
        with e.open('a',encoding='ascii') as o:o.write('QUEST_UI_CAPTURE step=1 epoch='+str(int(time.time()))+' frame=100 partner_id=42 tag=synthetic\n')
        reject(lambda:save_capture(dev,state,1))
        shot=appdata/'screenshots/ss_synthetic.png';shot.write_bytes(png())
        save_capture(dev,state,1)
        m=json.loads((state/'quest_captures/1/capture.json').read_text())
        reject(lambda:select(dev,state,1,1,'0'*64))
        select(dev,state,1,1,m['sha256'])
        reject(lambda:select(dev,state,1,1,m['sha256']))
        with e.open('a',encoding='ascii') as o:o.write('QUEST_NUMBER_PRESS step=1 key=1\n')
        reject(lambda:select(dev,state,1,1,m['sha256']))
        restore(dev,state)
        assert binder.read_bytes()==original and not list(appdata.glob('*quest_*.cmd'))
        restore(dev,state)
        print('PASS synthetic helper: missing screenshot/wrong SHA/duplicate/consumed commands rejected, one exact command, cleanup verified and idempotent.')
def lua_tests(dll_path):
    p=Path(__file__).resolve().parent
    dll=ctypes.CDLL(str(dll_path.resolve(strict=True)))
    dll.luaL_newstate.restype=ctypes.c_void_p
    dll.luaL_openlibs.argtypes=[ctypes.c_void_p]
    dll.luaL_loadbuffer.argtypes=[ctypes.c_void_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p];dll.luaL_loadbuffer.restype=ctypes.c_int
    dll.lua_pcall.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int];dll.lua_pcall.restype=ctypes.c_int
    dll.lua_tolstring.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p];dll.lua_tolstring.restype=ctypes.c_char_p
    dll.lua_close.argtypes=[ctypes.c_void_p]
    fixture=p/'op22_zvez_talk_probe.script'
    for name in ('nav-selftest.lua','quest-selftest.lua','restrictors-selftest.lua'):
        l=dll.luaL_newstate();assert l;dll.luaL_openlibs(l)
        try:
            prefix=('arg={[1]='+json.dumps(fixture.as_posix())+'}\n').encode()
            code=prefix+(p/name).read_bytes()
            rc=dll.luaL_loadbuffer(l,code,len(code),('@'+name).encode())
            if not rc:rc=dll.lua_pcall(l,0,0,0)
            if rc:raise RuntimeError(dll.lua_tolstring(l,-1,None).decode(errors='replace'))
        finally:dll.lua_close(l)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--lua-dll',required=True,type=Path);a=p.parse_args()
    lua_tests(a.lua_dll);synthetic();print('PASS all portable offline mocks and synthetic file gates. NO ACTUAL GAME RUNTIME CLAIM.')
if __name__=='__main__':main()

