#!/usr/bin/env python3
"""Read-only input proof and scope-boundary checks, not C++/GPU execution."""
from pathlib import Path
from fractions import Fraction
import argparse,hashlib,json,struct
from dataclasses import dataclass,replace

EXPECTED_SHA="893affc3312f1171f9e80f04d9a31355ddcd0c5b3a88f6b2d5ea03ca6db14856"
EXPECTED_BLOCK=bytes.fromhex("ffff0000000000001084cf7baaababab")
EXPECTED_RGBA=(129,127,129,255)

@dataclass(frozen=True)
class Header:
    size:int; flags:int; height:int; width:int; pitch:int; depth:int; mips:int
    pfsize:int; pfflags:int; fourcc:bytes; caps2:int

def parse(data):
    assert len(data)>=128 and data[:4]==b"DDS "
    h=struct.unpack_from("<7I",data,4)
    pfs,pff=struct.unpack_from("<2I",data,76)
    return Header(*h,pfs,pff,data[84:88],struct.unpack_from("<I",data,112)[0]),data[128:]

def eligibility(h,n):
    if (h.size!=124 or h.pfsize!=32 or not(h.pfflags&4) or h.flags&0x800000
        or h.caps2!=0 or h.depth>1 or h.mips>1
        or not 1<=h.width<=4 or not 1<=h.height<=4 or (h.width,h.height)==(4,4)):
        return False
    expected={b"DXT1":8,b"DXT3":16,b"DXT5":16}.get(h.fourcc)
    return expected is not None and n==expected and (not(h.flags&0x80000) or h.pitch==expected)

def decode_bc3_first(data):
    """Independent 565 expansion and BC3 alpha/color selectors of texel x=0,y=0."""
    assert len(data)==16
    a0,a1=data[:2]; ai=int.from_bytes(data[2:8],"little")&7
    if a0>a1: a=[a0,a1]+[((7-i)*a0+i*a1)//7 for i in range(1,7)]
    else: a=[a0,a1]+[((5-i)*a0+i*a1)//5 for i in range(1,5)]+[0,255]
    c0,c1=struct.unpack_from("<HH",data,8); ci=int.from_bytes(data[12:16],"little")&3
    def components(x):return ((x>>11)&31,(x>>5)&63,x&31)
    def expand(c):return ((c[0]<<3)|(c[0]>>2),(c[1]<<2)|(c[1]>>4),(c[2]<<3)|(c[2]>>2))
    x0,x1=components(c0),components(c1);u,v=expand(x0),expand(x1)
    col=[u,v,tuple((2*x+y)//3 for x,y in zip(u,v)),tuple((x+2*y)//3 for x,y in zip(u,v))]
    integer=(*col[ci],a[ai])
    # A second rational endpoint interpolation reference for this actual texel.
    c=[tuple(Fraction(x,scale) for x,scale in zip(z,(31,63,31))) for z in (x0,x1)]
    rational_palette=[c[0],c[1],tuple((2*x+y)/3 for x,y in zip(*c)),tuple((x+2*y)/3 for x,y in zip(*c))]
    rational=tuple(round(x*255) for x in rational_palette[ci])+(a[ai],)
    return integer,rational

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--game-root",required=True,type=Path);args=parser.parse_args()
    root=args.game_root.resolve(strict=True);assert root.name.casefold().endswith(" dev")
    results={}
    for name in ("1_123_bump.dds","1_123_bump#.dds"):
        p=(root/"gamedata/textures/1"/name).resolve(strict=True);assert p.is_relative_to(root)
        data=p.read_bytes();sha=hashlib.sha256(data).hexdigest();h,bits=parse(data)
        assert sha==EXPECTED_SHA and bits==EXPECTED_BLOCK and (h.width,h.height,h.mips)==(1,1,1)
        assert eligibility(h,len(bits));integer,rational=decode_bc3_first(bits)
        assert integer==rational==EXPECTED_RGBA
        results[name]={"sha256":sha,"file_bytes":len(data),"payload_hex":bits.hex(),"rgba":integer,"rational_rgba":rational}
    cases={
      "valid_1x1_DXT5":(h,16,True),
      "valid_2x3_DXT1":(replace(h,width=2,height=3,pitch=8,fourcc=b"DXT1"),8,True),
      "valid_4x1_DXT3":(replace(h,width=4,height=1,fourcc=b"DXT3"),16,True),
      "no_regular_4x4":(replace(h,width=4,height=4),16,False),
      "no_larger_1x5":(replace(h,width=1,height=5,pitch=32),32,False),
      "no_zero_width":(replace(h,width=0),16,False),
      "no_mip_chain":(replace(h,mips=2),32,False),
      "no_cubemap":(replace(h,caps2=0x200),16,False),
      "no_volume":(replace(h,flags=h.flags|0x800000,depth=1),16,False),
      "no_dxt2":(replace(h,fourcc=b"DXT2"),16,False),
      "no_dxt4":(replace(h,fourcc=b"DXT4"),16,False),
      "no_dx10":(replace(h,fourcc=b"DX10"),16,False),
      "no_truncated":(h,15,False),
      "no_trailing_data":(h,17,False),
      "no_bad_header_size":(replace(h,size=123),16,False),
      "no_bad_pixel_format_size":(replace(h,pfsize=31),16,False),
      "no_bad_linear_pitch":(replace(h,pitch=15),16,False),
    }
    for k,(candidate,n,expected) in cases.items(): assert eligibility(candidate,n)==expected,k
    pfx=(root/"gamedata/textures/pfx/pioner_02.dds").resolve(strict=True);assert pfx.is_relative_to(root)
    px,payload=parse(pfx.read_bytes());assert not eligibility(px,len(payload))
    print(json.dumps({"actual_inputs":results,"predicate_reference_cases":len(cases),"large_odd_pfx_excluded":[px.width,px.height,len(payload)],"note":"CPU reference model; not production DirectXTex/D3D execution"},indent=2))

if __name__=="__main__":main()
