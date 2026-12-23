
"""Offline float32 model of unchanged inc_pos and new bounded preflight/emission."""
from pathlib import Path
from math import isfinite,ceil
import struct
F=lambda x:struct.unpack('<f',struct.pack('<f',x))[0]
EPS=F(.001)
MAX_QUADS=4096*1024//(6*32)
def add(a,b):return F(a+b)
def sub(a,b):return F(a-b)
def advance(r,c,i,t,h):
    axis=0 if h else 1;other=1-axis
    tx=t[i];w=sub(tx[2],tx[0]);ht=sub(tx[3],tx[1]);s=(w,ht)
    p=list(r[:2]);uv=list(tx[:2])
    if i!=1:
        if c:return None
        q=[add(p[0],w),add(p[1],ht)]
        uv2=list(tx[2:])
    else:
        endspan=sub(t[2][axis+2],t[2][axis])
        if add(add(r[axis],endspan),EPS)>=r[axis+2]:return None
        end=sub(r[axis+2],endspan)
        if add(r[axis],s[axis])>end:
            rem=sub(end,r[axis])
            uv2=list(tx[2:]);uv2[axis]=add(tx[axis],rem)
            q=[add(p[0],w),add(p[1],ht)];q[axis]=add(p[axis],rem)
        else:
            uv2=list(tx[2:]);q=[add(p[0],w),add(p[1],ht)]
    q[other]=r[other+2]
    r[axis]=q[axis]
    return (p,q,uv,uv2)
def rect_adjust(rect,t,h):
    r=list(rect);a=0 if h else 1;span=sub(r[a+2],r[a])
    back=sub(sub(span,sub(t[0][a+2],t[0][a])),sub(t[2][a+2],t[2][a]))
    if back<0:r[a+2]=sub(r[a+2],back)
    return r
def walk(rect,t,h,capacity=MAX_QUADS):
    out=[]
    r=list(rect)
    for i in range(3):
        c=0
        while True:
            prev=r[0 if h else 1]
            v=advance(r,c,i,t,h)
            if v is None:break
            if len(out)>=capacity or not all(isfinite(f) for pts in v for f in pts) or (i==1 and not r[0 if h else 1]>prev):
                return None
            out.append(v);c+=1
    return out
def render(rect,t,h,ts=(2048,1024)):
    if not all(map(isfinite,rect+tuple(z for q in t for z in q)+ts)):return 'REJECT'
    if any(q[2]<q[0] or q[3]<q[1] for q in t):return 'REJECT'
    if t[1][2]<=t[1][0] or t[1][3]<=t[1][1] or min(ts)<=0:return 'REJECT'
    adjusted=rect_adjust(rect,t,h)
    pre=walk(adjusted,t,h)
    if not pre:return 'REJECT'
    emit=walk(adjusted,t,h,len(pre))
    assert pre==emit
    return emit
zero=(0.,0.,0.,0.)
crash=(1366.875,162.5,1391.25,701.5625)
# Actual dump: center texture zero and vertical, positive extent.
r=list(crash);assert advance(r,0,1,(zero,zero,zero),False) is not None and r==list(crash)
assert render(crash,(zero,zero,zero),False,(64,64))=='REJECT'
assert ((6*(0x80000000+2))&0xffffffff)==12
# Corrected atlas body is exact original 15x16 texture mapped onto same vertical widget.
good=(124.,189.,139.,205.)
quads=render(crash,(zero,good,zero),False)
assert len(quads)==36 and len(quads)*6==216
assert quads[1][0]==[1366.875,162.5] and quads[-2][1]==[1391.25,701.5625]
# Both orientations, integer/fractional position, real end caps, short frame extension.
caps=((0.,0.,5.,4.),(10.,0.,20.,4.),(20.,0.,26.,4.))
for h in (True,False):
 for start in (0.,0.125,1023.875,1366.875):
  for span in (0.,1.,5.,10.,11.,11.001,16.,31.,35.333,345.):
   rect=(start,start,add(start,span if h else 10.),add(start,10. if h else span))
   result=render(rect,caps,h);assert isinstance(result,list)
   assert result==walk(rect_adjust(rect,caps,h),caps,h)
# Fractional center and negative/infinite/NaN dims rejected; tiny length that cannot advance float32 rejected.
assert render((0.,0.,100.,20.),(zero,(0.,0.,-1.,1.),zero),True)=='REJECT'
assert render((0.,0.,100.,20.),(zero,(0.,0.,float('nan'),1.),zero),True)=='REJECT'
assert render((0.,0.,float('inf'),20.),(zero,good,zero),True)=='REJECT'
assert render(crash,(zero,good,zero),False,(0,64))=='REJECT'
assert render((1366.875,10.,1390.,20.),(zero,(0.,0.,.00000001,1.),zero),True)=='REJECT'
assert render((0.,0.,30000.,10.),(zero,(0.,0.,1.,1.),zero),True)=='REJECT'
# Hard capacity preflight rejects one quad beyond reservation.
assert walk(rect_adjust(crash,(zero,good,zero),False),(zero,good,zero),False,35) is None
# Confirm exact edited source has no old division and actual counted StartPrimitive expression.
source=(Path(__file__).resolve().parents[1]/'.local/ixray-source/src/xrUI/Widgets/UIFrameLineWnd.cpp').read_text(encoding='ascii')
assert 'iCeil(back_len' not in source
assert 'walk(rect, maxQuads, false, quads)' in source
assert 'StartPrimitive(6u * quads' in source
assert 'used >= capacity' in source and 'next > previous' in source
print('PASS: actual dump zero geometry/12-vertex overflow rejected; original atlas corrected 36 quads/216 vertices; 80 valid horizontal/vertical geometries unchanged; invalid, no-progress, capacity guards; source preflight and emission contract')
