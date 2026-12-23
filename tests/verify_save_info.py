#!/usr/bin/env python3
"""Read-only validation of actual IX-Ray .scop SII chunk via safe LZO decoding."""
from pathlib import Path
import argparse,ctypes,datetime,hashlib,json,re,struct


def inspect(path,lzo):
    blob=path.read_bytes()
    if len(blob)<=12:raise ValueError('truncated save')
    magic,version,size=struct.unpack_from('<III',blob)
    if magic!=0xffffffff or version!=6 or not 0<size<=512*1024*1024:
        raise ValueError(f'not a supported bounded IX-Ray v6 save: {magic:#x}/{version}/{size}')
    decomp=ctypes.CDLL(str(lzo)).lzo1x_decompress_safe
    decomp.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.POINTER(ctypes.c_size_t),ctypes.c_void_p]
    decomp.restype=ctypes.c_int
    out=ctypes.c_size_t(size);buf=ctypes.create_string_buffer(size)
    status=decomp(blob[12:],len(blob)-12,buf,ctypes.byref(out),None)
    if status or out.value!=size:raise ValueError(f'safe LZO decode failed: {status}, {out.value}/{size}')
    data=buf.raw;pos=0;chunks=[];found=[];game_time=None
    while pos<len(data):
        if len(data)-pos<8:raise ValueError('truncated chunk header')
        cid,length=struct.unpack_from('<II',data,pos);pos+=8
        if pos+length>len(data):raise ValueError('chunk size exceeds save payload')
        chunks.append({'id':hex(cid),'length':length})
        if cid==0xc:found.append(data[pos:pos+length])
        if cid==5:
            if length<16:raise ValueError("time metadata shorter than u64+2 float")
            ts,factor,normal=struct.unpack_from("<Qff",data,pos)
            try: iso=(datetime.datetime(1,1,1)+datetime.timedelta(milliseconds=ts)).isoformat()
            except OverflowError: iso=None
            game_time={"saved_time_ms":ts,"iso":iso,"time_factor":factor,"normal_time_factor":normal}
        pos+=length
    if len(found)>1:raise ValueError('duplicate SII chunk')
    sii=found[0] if found else None
    mode='unknown';sii_version=None
    if sii and len(sii)>=2 and 1<=sii[0]<=3:
        sii_version=sii[0];mode='true' if sii[1] else 'false'
    return {'file':path.name,'sha256':hashlib.sha256(blob).hexdigest(),'header_version':version,'decoded_size':size,'chunks':chunks,'sii_version':sii_version,'sii_hex':sii.hex() if sii is not None else None,'dev_mode':mode,'game_time':game_time}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--save',required=True);p.add_argument('--expect',required=True,choices=('true','false','unknown'));p.add_argument('--lzo-dll',required=True,type=Path);p.add_argument('--expect-saved-time-ms',type=int);a=p.parse_args()
    dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev') or not re.fullmatch(r'op22_[A-Za-z0-9_-]+',a.save):raise ValueError('unique DEV test save only')
    save_dir=(dev/'_appdata_ixray_/savedgames').resolve(strict=True);path=(save_dir/(a.save+'.scop')).resolve(strict=True)
    if not save_dir.is_relative_to(dev) or not path.is_relative_to(save_dir):raise ValueError('unsafe save path')
    result=inspect(path,a.lzo_dll.resolve(strict=True));print(json.dumps(result,indent=2))
    assert result['dev_mode']==a.expect,(result['dev_mode'],a.expect)
    if a.expect_saved_time_ms is not None:
        assert result['game_time'] and result['game_time']['saved_time_ms']==a.expect_saved_time_ms, 'saved game timestamp mismatch'
if __name__=='__main__':main()
