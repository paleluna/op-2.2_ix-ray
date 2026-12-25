from pathlib import Path
import argparse,hashlib,struct,zlib,json,math,statistics
# Actual native PNG pixel statistics, no new screenshots, no image editing or synthetic output.
R=Path(__file__).resolve().parents[2]; D=next(x for x in Path(r'C:\project').iterdir() if x.name.endswith('. dev'))
def need(x,m):
 if not x:raise ValueError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def decode(p,h):
 b=p.read_bytes();need(sha(b)==h,'foreign actual native PNG')
 need(b[:8]==b'\x89PNG\r\n\x1a\n','not PNG');w,hh,depth,kind,cm,fm,il=struct.unpack('>IIBBBBB',b[16:29]);need((w,hh,depth,kind,cm,fm,il)==(1920,1080,8,2,0,0,0),'unsupported actual native PNG')
 i=8;chunks=[]
 while i<len(b):
  n=struct.unpack_from('>I',b,i)[0];t=b[i+4:i+8];d=b[i+8:i+8+n];need(i+12+n<=len(b),'bad PNG chunk');need(zlib.crc32(t+d)&0xffffffff==struct.unpack_from('>I',b,i+8+n)[0],'PNG CRC mismatch')
  if t==b'IDAT':chunks.append(d)
  i+=n+12
 stride=w*3;raw=zlib.decompress(b''.join(chunks));need(len(raw)==(stride+1)*hh,'bad PNG scanlines');prev=bytearray(stride);rows=[]
 def paeth(a,b,c):
  p=a+b-c;pa,pb,pc=abs(p-a),abs(p-b),abs(p-c)
  return a if pa<=pb and pa<=pc else b if pb<=pc else c
 for y in range(hh):
  off=y*(stride+1);f=raw[off];r=bytearray(raw[off+1:off+1+stride]);need(0<=f<=4,'bad PNG filter')
  if f:
   for x in range(stride):
    a=r[x-3] if x>=3 else 0;bb=prev[x];c=prev[x-3] if x>=3 else 0
    q=a if f==1 else bb if f==2 else (a+bb)//2 if f==3 else paeth(a,bb,c)
    r[x]=(r[x]+q)&255
  rows.append(r);prev=r
 return rows
# Logical original Advancer XML exact coords (health and weapon both x870 y663). Focus on native right aligned counter,
# ammo-type and genuine shotgun shell icon. Bounds in native image exclude frame edge.
REGIONS={'counter_logical_narrow':[986,727,1017,754],'counter_full_original_static_ammo':[870,727,1017,757],'ammo_type_logical':[931,696,1017,714],'shell_icon_logical':[870,716,923,753],'health_control_red':[886,679,1018,686]}
def stats(rows,r):
 x1,y1,x2,y2=r;x1,x2=math.ceil(x1*1920/1024),math.floor(x2*1920/1024);y1,y2=math.ceil(y1*1080/768),math.floor(y2*1080/768)
 rgb=[tuple(rows[y][x*3:x*3+3]) for y in range(y1,y2) for x in range(x1,x2)]
 l=[(54*a+183*b+19*c)/256 for a,b,c in rgb];sl=sorted(l); bright=[max(v)-min(v)<=24 and min(v)>=90 for v in rgb];warm=[r>g+15 and r>b+15 and r>=90 for r,g,b in rgb]
 return dict(pixel_rect=[x1,y1,x2,y2],pixels=len(rgb),luma_mean=round(statistics.mean(l),3),luma_median=round(statistics.median(l),3),luma_p95=round(sl[int(.95*(len(sl)-1))],3),luma_max=round(max(l),3),bright_neutral=sum(bright),red_orange=sum(warm))
def main():
 a=argparse.ArgumentParser();a.add_argument('--mode',choices=('warm','cold_restore'),required=True);a.add_argument('--v3-png',type=Path,required=True);a.add_argument('--v3-sha',required=True);x=a.parse_args()
 prior=R/'docs'/('WAVE29_FULL33_F3301_'+('WARM' if x.mode=='warm' else 'COLD')+'_ACTUAL_VISUAL_RAW_CFG_VERIFIED.json');pr=json.loads(prior.read_bytes());need(pr['status'].startswith('PASS_F33_01_') and pr['official_measured_frames']==300 and pr['official_errors']==0,'prior qualified receipt not exact')
 obs=next(z for z in pr['captures'] if z['label']==('apply_hud' if x.mode=='warm' else 'baseline_hud'))
 v2=Path(obs['path']);v3=x.v3_png.resolve();need(v3.parent==(D/'_appdata_ixray_wave29_uiprofile_f3301v3a01/screenshots').resolve(),'foreign V3 screenshot path')
 r2=decode(v2,obs['sha256']);r3=decode(v3,x.v3_sha);out={}
 for k,r in REGIONS.items():
  b=stats(r2,r);a=stats(r3,r);out[k]={'v2':b,'v3':a,'delta_bright_neutral':a['bright_neutral']-b['bright_neutral'],'delta_red_orange':a['red_orange']-b['red_orange'],'delta_luma_p95':round(a['luma_p95']-b['luma_p95'],3)}
 print(json.dumps(dict(status='ACTUAL_V2_V3_NATIVE_PNG_READONLY_COMPARISON_VISUAL_REVIEW_REQUIRED',mode=x.mode,prior_v2_receipt_sha256=sha(prior.read_bytes()),prior_v2_png_sha256=obs['sha256'],prior_v2_capture_frame=obs['frame'],v3_png=str(v3),v3_sha256=x.v3_sha,regions=out,scope='Separate actual process snapshots of same genuine seed/selected profile/weapon and verified markers, not exact frame-time identity. Objective luminance and pixel counts support human legibility review, not proof original pixel-perfect renderer or source color modifications. No PNG modifications.'),ensure_ascii=True,indent=2))
if __name__=='__main__':main()

