#!/usr/bin/env python3
"""Map the recorded xrGame export-relative stack into exact PE RVAs and x64 unwind bounds.
A runtime-function range is not a source-level name or proof of root cause.
"""
from pathlib import Path
import argparse, csv, hashlib, json, re, struct
ROOT=Path(__file__).resolve().parents[1]

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);a=p.parse_args()
    dev=a.game_root.resolve(strict=True)
    if not dev.name.casefold().endswith(' dev'):raise ValueError('Dev game only')
    report=json.loads((ROOT/'docs/BUILD_PREFLIGHT.json').read_text(encoding='utf-8'))
    expected=next(x['sha256'] for x in report['current_binaries'] if x['module']=='xrGame.dll')
    b=(dev/'bin_ixray'/'xrGame.dll').read_bytes()
    if hashlib.sha256(b).hexdigest()!=expected:raise ValueError('Binary SHA differs from observed stack build')
    u16=lambda q:struct.unpack_from('<H',b,q)[0];u32=lambda q:struct.unpack_from('<I',b,q)[0];u64=lambda q:struct.unpack_from('<Q',b,q)[0]
    pe=u32(0x3c);assert b[pe:pe+4]==b'PE\x00\x00' and u16(pe+4)==0x8664
    n=u16(pe+6);o=pe+24;assert u16(o)==0x20b;opt=u16(pe+20);dd=o+112;base=u64(o+24)
    secs=[]
    for i in range(n):
        q=o+opt+i*40; name=b[q:q+8].rstrip(b'\0').decode('ascii');vsz,vr,rs,ro=struct.unpack_from('<IIII',b,q+8);chars=u32(q+36);secs.append((name,vr,max(vsz,rs),ro,rs,chars))
    def raw(rva):
        for name,vr,size,ro,rs,_ in secs:
            if vr<=rva<vr+size and rva-vr<rs:return ro+rva-vr
        raise ValueError(f'No file-backed RVA {rva:#x}')
    def string(rva):
        q=raw(rva);e=b.index(0,q);return b[q:e].decode('ascii')
    ex=u32(dd);sz=u32(dd+4);q=raw(ex)
    ne=u32(q+24);funcs=raw(u32(q+28));names=raw(u32(q+32));ords=raw(u32(q+36));exports={}
    for i in range(ne):
        name=string(u32(names+i*4));address=u32(funcs+u16(ords+i*2)*4)
        if not ex<=address<ex+sz:exports[name]=address
    export=exports['xrFactory_Destroy'];pdata=u32(dd+3*8);psize=u32(dd+3*8+4);pr=raw(pdata)
    ranges=[struct.unpack_from('<III',b,pr+i) for i in range(0,psize-11,12)]
    rows=[]
    for line in report['latest_log']['stack']:
        m=re.fullmatch(r'Frame (\d+): xrGame!xrFactory_Destroy\+0x([0-9a-fA-F]+)',line)
        if not m:continue
        rva=export+int(m[2],16);sec=next((x for x in secs if x[1]<=rva<x[1]+x[2]),None)
        if not sec or not sec[5]&0x20000000:raise ValueError('Derived stack RVA outside executable section')
        spans=[x for x in ranges if x[0]<=rva<x[1]]; begin,end,unwind=spans[0] if len(spans)==1 else (None,None,None)
        hx=lambda x:hex(x) if x is not None else ''
        rows.append(dict(frame=int(m[1]),module='xrGame.dll',export_anchor='xrFactory_Destroy',export_rva=hx(export),offset=hx(int(m[2],16)),stack_rva=hx(rva),preferred_va=hx(base+rva),section=sec[0],runtime_function_begin_rva=hx(begin),runtime_function_end_rva=hx(end),unwind_info_rva=hx(unwind),range_matches=len(spans),binary_sha256=expected))
    if not rows:raise ValueError('No matching frames')
    out=ROOT/'docs'/'RUNTIME_STACK_RVAS.csv'
    with out.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n");w.writeheader();w.writerows(rows)
    print(json.dumps(rows,indent=2))
if __name__=='__main__':main()
