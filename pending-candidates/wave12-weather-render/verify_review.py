"""Independent read-only review of the exact source/shader deltas and actual Wave11 evidence."""
from pathlib import Path
import argparse,hashlib,struct,datetime,json,re,subprocess,sys,zlib,math
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',required=True,type=Path);p.add_argument('--dev',required=True,type=Path);p.add_argument('--original',required=True,type=Path);p.add_argument('--stage',required=True,type=Path);a=p.parse_args();repo=a.repo.resolve(strict=True);dev=a.dev.resolve(strict=True);original=a.original.resolve(strict=True);stage=a.stage.resolve(strict=True);assert dev.name.lower().endswith(' dev') and dev!=original and not stage.is_relative_to(dev) and not stage.is_relative_to(original)
sha=lambda b:hashlib.sha256(b).hexdigest();src=repo/'.local/ixray-source';sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta,BASE
sys.path.insert(0,str(repo/'tests'));import audit_save_envelope as save_codec
assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==BASE
patches=[('op22-native-weather-format.patch','NATIVE_WEATHER_FORMAT.json',src),('op22-native-r2-legacy-light.patch','NATIVE_R2_LEGACY_LIGHT.json',src),('op22-gamedata-r2-legacy-light.patch','GAMEDATA_R2_LEGACY_LIGHT.json',dev)];new={};original_bytes={}
for patch,man,root in patches:
 m=json.loads((stage/man).read_bytes());d=(stage/patch).read_bytes();assert sha(d)==m['patch_sha256'];sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',d)[1:]};assert set(sections)=={x['file'] for x in m['files']}
 for f in m['files']:
  rel=f['file'];b=(root/rel).read_bytes();assert sha(b)==f['before_sha256'];v=apply_delta(b,sections[rel]);assert sha(v)==f['after_sha256'];original_bytes[rel]=b;new[rel]=v
fmt='src/xrEngine/Environment_misc.cpp';b=original_bytes[fmt];v=new[fmt];assert v.count(b'old_style = oldStyle;')==1 and b'old_style = oldStyle;' not in b;assert b'old_style\t\t\t= false;' in b and b'old_style = A.old_style;' in v;assert b'create_descriptor(executionTime, pSettings, envSection)' in v and b'env.back()->old_style = true;' in v
hdr=(src/'src/xrEngine/Environment.h').read_bytes();assert b'*this\t\t\t= src;' in hdr
# Independently model all actual loader classes; no shader/lighting values changed by format fix.
formats=[]
for name,config,section,explicit in [('legacy cycle',True,True,False),('modern cycle',True,False,False),('legacy FX',True,True,True),('modern FX',True,False,False),('no-config sentinel',False,False,False)]:
 before=explicit;after=explicit or (config and section);assert after== (name in ('legacy cycle','legacy FX'));formats.append([name,before,after])
# Actual original binary + original archive payload bytes, independent of copied stage.
pe=(original/'bin/xrRender_R2.dll').read_bytes();assert sha(pe)=='d2eb093d0f251df4c6c8adef72197de21f597df8d1f6245e2ac20d5a810ddfd2';assert struct.unpack_from('<f',pe,0x7f6e0)[0]==2.;eps=struct.unpack_from('<f',pe,0x7f5b0)[0];assert math.isclose(eps,1e-5,rel_tol=1e-7)
records=[('gamedata.db_bdata_0',50652685,22237,0x5d5f49cd,'configs/weathers/weather_cloudy_dark_rain.ltx','a6b8e54358ee9e5ed565de73403a4221cf321663cd6712b35995fb410a75c644'),('gamedata.db_adata_0',38639997,8164,0x13dd36ed,'shaders/r2/combine_1.ps','56d849d3f93c5e9313147eeeedfdd1864fe905e781c75a1648e30fcc6c6fe1e8'),('gamedata.db_adata_0',38724772,7207,0x2565a09f,'shaders/r2/hmodel.h','0a55bb003667a7432a51a207bf2f100ba03eea1defcbdd6bcc95849ca72dd8c2')]
for archive,offset,n,crc,rel,h in records:
 with (original/archive).open('rb') as f:f.seek(offset);payload=f.read(n)
 assert len(payload)==n and zlib.crc32(payload)==crc and sha(payload)==h and payload==(dev/'gamedata'/rel).read_bytes(),rel
# Confirm actual capture input/save, time, and exact original WeatherManager composite.
save=(dev/'_appdata_ixray_postquest_pq01/savedgames/firstquest_native.scop').read_bytes();assert sha(save)=='e0eb03872fe4f7b68c698bffb47e37078323078d627719b3af87ee634e79c2c0'
data=save_codec.decode(save,save_codec.decoder(repo/'.local/build/Engine-x64-Windows/bin/RelWithDebInfo/lzo2.dll'));chunks=save_codec.chunks(data);ts,factor,normal=struct.unpack_from('<Qff',data,chunks[5][0]);date=datetime.datetime(1,1,1)+datetime.timedelta(milliseconds=ts);assert date.isoformat()=='2012-05-01T07:35:26.360000' and (factor,normal)==(5.,2.)
weather=b'cloudy_dark_rain,cloudy_dark:0,storm:0,cloudy_dark_rain:0,clear:0,cloudy_light:0,cloudy_light_rain:0,clear_alt:0\x00';assert data.count(weather)==1 and struct.unpack_from('<I',data,data.index(weather)+len(weather))[0]==7
# Native original field offsets in decompiled functions, corroborated directly against PE constants above.
mod=dev/'bin_decompiled/modules';r2=(mod/'xrRender_R2.dll/pseudocode.c').read_text(encoding='utf-8',errors='replace');e=(mod/'XR_3DA.exe/pseudocode.c').read_text(encoding='utf-8',errors='replace');assert 'fVar36 = DAT_1800809b0;' in r2 and 'fVar24 = DAT_180094050 * DAT_180080ae0;' in r2 and 'lVar10 + 0x1d8' in r2 and 'lVar10 + 0x220' in r2;assert 'this + 0x48' in e and 'this + 0x90' in e and 'this + 0x9c' in e
# Read exact actual cached bytecode, not an inference from config flags. Optional compiler proof files generated separately.
cache=next((dev/'_appdata_ixray_postquest_pq01/shaders_cache/r2').glob('combine_1_*.ps/*')).read_bytes();assert sha(cache)=='d4c7cfa12a172134d7d49d775bac333bb589a73bb08edac6480549faa8fb2722' and cache[8:12]==bytes.fromhex('0003ffff') and all(x+b'\x00' in cache for x in (b'L_sky_color',b'L_lumscale',b'L_hemi_color')) and b'L_soc_legacy_environment\x00' not in cache
screen=repo/'.local/agent-staging/actor-events/wave11-postquest-pq01/postquest_HUD.png';assert sha(screen.read_bytes())=='f98ee535361e71bf0523e55974c08f45d117a12306db84d023ee69a416b0f6e8'
# Original waveform formula and guarded modern fallback, same console hemi setting for A/B.
def old(sky,hemi_scale):return (sky*2+eps)*2*hemi_scale
def current(sky,sky_scale,hemi_scale):return sky*sky_scale*hemi_scale
controls=[]
for mode,legacy in [('old',True),('modern',False)]:
 for legacy_flag,soc_flag,diffuse_flag,bgra_flag in [(True,True,True,False),(False,True,True,False),(True,False,True,False),(True,True,False,False),(True,True,True,True)]:
  gate=legacy and legacy_flag and soc_flag and diffuse_flag and not bgra_flag
  for sky in (0.,.39,.89,.95,1.0):
   x=old(sky,.95) if gate else current(sky,1.2,.95);assert x==(old(sky,.95) if mode=='old' and legacy_flag and soc_flag and diffuse_flag and not bgra_flag else current(sky,1.2,.95));controls.append(gate)
assert controls.count(True)==5 and controls.count(False)==45
fx={}
for case in ('active','modern','bgra','forward'):
 b=(stage/(case+'-before.cso')).read_bytes();v=(stage/(case+'-after.cso')).read_bytes();assert (v!=b)==(case=='active') and (b'L_soc_legacy_environment\x00' in v)==(case=='active');fx[case]={'before_sha256':sha(b),'after_sha256':sha(v),'byte_identical':b==v}
# Formula check uses source known 07 and 08, not a claim of exact frame (time advanced after save).
frac=(35*60+26.36)/3600;sky=.89+(.95-.89)*frac;hemi=.3647+(.5922-.3647)*frac
print(json.dumps({'status':'PASS static exact delta replay, provenance, independent loader/lighting model and offline shader compiler guards; NOT runtime visual parity','legacy_formats':formats,'old_original_pe_constants':[2.,eps],'captured_save_time':date.isoformat(),'captured_weather':weather.decode().rstrip('\x00'),'formula_controls':len(controls),'at_saved_time':{'sky':sky,'hemi':hemi,'original_exact_units_same_ix_setting':old(sky,.95),'active_ix_units':current(sky,1.2,.95),'active_over_same_settings_squared_ratio':(current(sky,1.2,.95)/old(sky,.95))**2,'original_current_profile_units':old(sky,.8)},'shader_controls':fx},indent=2))
