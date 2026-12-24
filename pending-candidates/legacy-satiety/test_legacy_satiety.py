#!/usr/bin/env python3
"""Independent original/C++ satiety behavior model plus exact hunk replay; native build/runtime not claimed."""
from pathlib import Path
import argparse, itertools, json, struct, hashlib, subprocess, sys, math

def require(ok,msg):
 if not ok:raise ValueError(msg)
sha=lambda b:hashlib.sha256(b).hexdigest();f=lambda x:struct.unpack('<f',struct.pack('<f',x))[0];add=lambda a,b:f(a+b);mul=lambda a,b:f(a*b)
VAR=f(.000010);HP=f(.0001);PW=f(.000055)
def step(s,v,dt):return max(0.,min(1.,f(s-mul(v,dt)))) if s>0 else s
# Old native literal operation order, generic and MP intact.
def baseline(s,crit,v,dt,compatible,harm,disabled,boost,h=0.,p=0.):
 if not compatible:return s,h,add(p,mul(add(PW,boost),dt))
 s=step(s,v,dt)
 if harm and not disabled:
  sign=f(f(s-crit)/f(1-crit if s>=crit else crit));h=add(h,mul(mul(HP,sign),dt));p=add(p,mul(mul(add(PW,boost),s),dt))
 return s,h,p
# Candidate modeled after exact reviewed branch source.
def candidate(s,crit,v,dt,compatible,sp,setting,god,alive,local,view,harm,bleed,disabled,boost,h=0.,p=0.):
 if not compatible:return baseline(s,crit,v,dt,compatible,harm,disabled,boost,h,p)
 legacy=sp and setting
 if legacy and (god or not alive or not(local or view)):return s,h,p
 if not legacy:return baseline(s,crit,v,dt,compatible,harm,disabled,boost,h,p)
 s=step(s,v,dt)
 if disabled:return s,h,p
 if not bleed and harm:h=add(h,mul(mul(HP,1 if s>0 else -1),dt))
 p=add(p,mul(PW,dt))
 if harm:p=add(p,mul(mul(boost,s),dt))
 return s,h,p
# Independent original binary-derived reference (satiety decrement then sign; unconditional original flat power, previous bleeding flag and server+harm gate).
def original(s,v,dt,alive,local,view,god,harm,bleed,h=0.,p=0.):
 if god or not alive or not(local or view):return s,h,p
 t=s
 if t>0:t=f(t-f(v*dt));t=min(1.,max(0.,t))
 if not bleed:
  delta=f(f(HP*(1. if t>0 else -1.))*dt) if harm else 0.
  h=f(h+delta)
 p=f(p+f(f(f(PW*1.)*1.)*dt))
 return t,h,p

def main():
 q=argparse.ArgumentParser();q.add_argument('--repo',type=Path,required=True);q.add_argument('--game-root',type=Path,required=True);q.add_argument('--stage',type=Path,required=True);q.add_argument('--output',type=Path,required=True);a=q.parse_args();r=a.repo;s=a.stage;sys.path.insert(0,str(r/'tools'));from verify_native_patch_chain import apply_delta
 native=json.loads((s/'NATIVE_LEGACY_SATIETY.json').read_text());cfg=json.loads((s/'GAMEDATA_LEGACY_SATIETY.json').read_text());src=r/'.local/ixray-source';require(subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==native['source_commit'],'source commit mismatch');verify=[]
 for m,p,root in ((native,s/'op22-native-legacy-satiety.patch',src),(cfg,s/'op22-gamedata-legacy-satiety.patch',a.game_root)):
  d=p.read_bytes();require(sha(d)==m['patch_sha256'],'patch hash mismatch');rec=m['files'][0];path=root/rec['file'];raw=path.read_bytes();require(sha(raw)==rec['before_sha256'],'source mismatch');after=apply_delta(raw,d.split(b'--- a/',1)[1]);require(sha(after)==rec['after_sha256'] and path.read_bytes()==raw,'exact replay or source mutation');verify.append((raw,after))
 raw,after=verify[0];i=after.index(b'void CActorCondition::UpdateSatiety()');j=after.index(b'void CActorCondition::UpdateThirst()',i);fn=after[i:j];require(b'IsGameTypeSingle()' in fn and b'"legacy_satiety", false' in fn and b'!m_bIsBleeding && can_be_harmed' in fn and b'Satiety.Current > 0.0f ? 1.0f : -1.0f' in fn and b'm_fDeltaPower += Satiety.PowerBoost * m_fDeltaTime;' in fn and b'm_fBoostPowerRestore * Satiety.Current * m_fDeltaTime;' in fn and b'AF_DISABLE_CONDITION_TEST' in fn,'reviewed expression/gate mismatch')
 # Old generic branch retained byte-for-byte; no unrelated UI getter/header/logic modifications.
 rawend=raw.index(b'\tfloat satiety_health_koef',raw.index(b'void CActorCondition::UpdateSatiety()'));newend=after.index(b'\tfloat satiety_health_koef',i);require(raw[rawend:]==after[newend:],'generic suffix changed');require(raw[:raw.index(b'\tif (Satiety.Current > 0)',raw.index(b'void CActorCondition::UpdateSatiety()'))]==after[:after.index(b'    // OP\'s original UpdateSatiety',i)],'generic prefix changed')
 config_before,config_after=verify[1];require(config_before.count(b'[op22_compatibility]')==config_after.count(b'[op22_compatibility]')==1 and config_after.count(b'legacy_satiety = true')==1,'config section mismatch')
 cfgactor=a.game_root/'gamedata/configs/creatures/actor.ltx';require(sha(cfgactor.read_bytes())=='f4aabc0979a9967c07f557bafb849abdf50699fe942e1495bba6699645ecefdf','original exact actor config mismatch')
 n=0;generic=0;orig=0;boostcases=0;disabledcases=0
 # Variation=.000010 actual, several initial and post-clamp states, dt extremes, all boolean gates.
 for initial,crit,dt,flags in itertools.product((0.,.000001,.00001,.5,1.),(0.,.3,.5),(0.,1.,100.,200000.),itertools.product((False,True),repeat=9)):
  compatible,sp,setting,god,alive,local,view,harm,bleed=flags
  for disabled,boost in ((False,0.),(False,f(.0002)),(True,0.)):
   x=f(initial);c=f(crit);d=f(dt);h0=f(.015);p0=f(-.025)
   res=candidate(x,c,VAR,d,compatible,sp,setting,god,alive,local,view,harm,bleed,disabled,boost,h0,p0);n+=1
   if not (compatible and sp and setting):require(res==baseline(x,c,VAR,d,compatible,harm,disabled,boost,h0,p0),'generic/MP opt-out baseline changed');generic+=1;continue
   if god or not alive or not(local or view):require(res==(x,h0,p0),'original inactive/god gate mismatch');orig+=1;continue
   if disabled:require(res==(step(x,VAR,d),h0,p0),'modern explicit condition disable behavior changed');disabledcases+=1;continue
   expected=original(x,VAR,d,alive,local,view,god,harm,bleed,h0,p0)
   if boost:
    # Separate modern IX-only term, unchanged existing harm gate and multiplier.
    legacy_s,legacy_h,legacy_p=expected;expected=(legacy_s,legacy_h,add(legacy_p,mul(mul(boost,legacy_s),d)) if harm else legacy_p);boostcases+=1
   else:orig+=1
   require(res==expected,'legacy original base/modern boost mismatch')
 boundaries=[]
 for initial in (0.,.000001,.00001,.5,1.):
  for harm,bleed in itertools.product((False,True),repeat=2):
   x=f(initial);result=candidate(x,0.,VAR,1.,True,True,True,False,True,True,False,harm,bleed,False,0.);old=baseline(x,0.,VAR,1.,True,harm,False,0.);boundaries.append({'initial':x,'post_decrement':result[0],'harm':harm,'bleeding':bleed,'legacy_hp':result[1],'legacy_power':result[2],'old_ix_hp':old[1],'old_ix_power':old[2]})
 require(any(x['initial']==0 and x['harm'] and not x['bleeding'] and x['legacy_hp']<0 and x['old_ix_hp']==0 for x in boundaries),'zero starvation not proven');require(any(not x['harm'] and x['legacy_power']>0 and x['old_ix_power']==0 for x in boundaries),'flat power at harmfalse not proven')
 report={'status':'exact native source/config replay and independent binary-derived operation/gate model PASS; native compile/runtime untested','cases':n,'generic_or_mp_unchanged':generic,'original_base_or_inactive_cases':orig,'modern_boost_separation_cases':boostcases,'explicit_disabled_cases':disabledcases,'native_patch_sha':native['patch_sha256'],'config_patch_sha':cfg['patch_sha256'],'actor_config_sha':sha(cfgactor.read_bytes()),'boundary_cases':boundaries}
 a.output.write_text(json.dumps(report,indent=2)+'\n');print({k:v for k,v in report.items() if k!='boundary_cases'})
if __name__=='__main__':main()
