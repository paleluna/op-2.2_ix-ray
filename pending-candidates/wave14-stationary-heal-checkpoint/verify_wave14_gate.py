#!/usr/bin/env python3
"""Wave14 healing: frozen incremental native chain, staged actual PE/PDB, historical Wave13 schema proof, and exact isolated config replay."""
from pathlib import Path
import hashlib,json,re,sys
H=Path(__file__).resolve().parent;R=H.parent.parent
sys.path.insert(0,str(H.parent/'wave13-intended-route'))
import verify_wave13_gate as old
from verify_wave13_gate import require,hf,readj,inside,assets,SCHEMA,REQUIRED_PE,EXTRA,COMMIT
BIN='bin_ixray_wave14'; PREVIEW='4715170d170df690f75dac2f444d0e1ee86a09321b0b5eb10252e4271d4a744e'
SYSTEM='system.ltx';SYSTEM_BEFORE='02de30042785d535fa720dd453dded3018154ddd99df0e480c65782e2a37ab71';SYSTEM_AFTER='520aa45f9d1115f4077950630dc87e2d0fbb98859dfaa3a7aaaa0e2203f76ef6'
sha=lambda x:hashlib.sha256(x).hexdigest()
def preview():
 p=R/'pending-candidates/wave14-critical-sequential-integration/WAVE14_CRITICAL_SEQUENCE_PREVIEW.json';require(hf(p)==PREVIEW,'frozen four-group preview changed');m=readj(p);require(m['native_count']==4 and m['native_unique_paths']==7 and m['gamedata_patch_count']==2 and m['final_config_sha']==SYSTEM_AFTER,'frozen Wave14 preview wrong');return m

def candidate_config(dev,clone=None):
 p=inside(dev/'gamedata/configs'/SYSTEM,dev);b=p.read_bytes();require(sha(b)==SYSTEM_BEFORE,'live original Wave13 system.ltx changed; this predeployment gate must leave it untouched');before=b
 sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
 steps=preview()['gamedata_steps'];done=[]
 for x in steps:
  q=R/'patches'/x['patch'];m=R/'patches'/x['manifest']
  # Prior to frozen patch promotion, static proof can use identical peer-reviewed pending files.
  if not q.exists():q=H.parent/x['folder']/x['patch']
  if not m.exists():m=H.parent/x['folder']/x['manifest']
  z=readj(m);raw=q.read_bytes();require(sha(raw)==x['patch_sha256']==z['patch_sha256'] and x['files']==z['files'] and z['requires_native_sha256']==x['requires_native_sha256'] and z.get('requires_prior_gamedata_patch_sha256')==x['requires_prior_gamedata_patch_sha256'],'exact paired config patch changed')
  rec=x['files'][0];require(rec['file']=='gamedata/configs/system.ltx' and len(x['files'])==1 and sha(b)==rec['before_sha256'],'config exact preimage differs');parts=re.split(rb'(?m)^--- a/',raw);require(len(parts)==2 and parts[1].startswith(b'gamedata/configs/system.ltx'), 'config target mismatch');b=apply_delta(b,parts[1]);require(sha(b)==rec['after_sha256'],'config exact after hash mismatch');done.append({'patch_sha':x['patch_sha256'],'required_native_sha':x['requires_native_sha256'],'before':rec['before_sha256'],'after':rec['after_sha256']})
 require(sha(b)==SYSTEM_AFTER and b.startswith(before) and len(re.findall(rb'(?mi)^\[op22_compatibility\]',b))==1 and len(re.findall(rb'(?m)^legacy_hud_condition = true ',b))==1 and len(re.findall(rb'(?m)^legacy_food_psy_health = true ',b))==1,'exact opt-in config reconstruction failed')
 if clone is not None:require(hf(inside(clone/SYSTEM,clone))==SYSTEM_AFTER,'isolated paired system.ltx changed')
 return b,{'live_original_sha':SYSTEM_BEFORE,'isolated_system_sha':SYSTEM_AFTER,'patches':done,'legacy_hud_condition':True,'legacy_food_psy_health':True}

def verify_pair_sources(chain_sha):
 require(re.fullmatch('[0-9a-f]{64}',chain_sha or ''),'root-approved exact Wave14 native chain SHA required');historical=old.verify_pair_sources();p=R/'docs/WAVE14_NATIVE_CHAIN_DEPLOYMENT.json';require(hf(p)==chain_sha,'wrong root-approved Wave14 chain SHA');m=readj(p);base=readj(R/'docs/WAVE13_NATIVE_CHAIN_DEPLOYMENT.json');require(m['status']=='verified' and m['source_commit']==COMMIT and m['patch_count'] in (93,94) and m['steps'][:len(base['steps'])]==base['steps'],'not exact Wave13 plus frozen Wave14 native chain')
 extra=m['steps'][len(base['steps']):];frozen=preview()['native_steps'];expect=[{'patch':x['patch'],**z} for x in frozen for z in x['files']];actual=[{k:x[k] for k in ('patch','file','before_sha256','after_sha256')} for x in extra if x['patch'] in {q['patch'] for q in frozen}];require(actual==expect,'frozen four-group Wave14 native delta not preserved')
 # Independently validate final exact source hashes, including any root-approved fifth group.
 last={}
 for x in m['steps']:last[x['canonical_git_file']]=x['after_sha256']
 require(len(last)==m['source_file_count'],'native final chain file cardinality differs');root=R/'.local/ixray-source';require(all(hf(inside(root/f,root))==v for f,v in last.items()),'actual native final source tree drift');require(re.search(rb'#define SPAWN_VERSION\s+u16\(137\)',(root/'src/xrServerEntities/xrServer_Objects.h').read_bytes()),'Wave14 native schema differs')
 for x in frozen:
  q=R/'patches'/x['patch'];require(hf(q)==x['patch_sha256'],'root-promoted exact native patch differs')
 return {'chain_sha':chain_sha,'patch_groups':m['patch_count'],'source_files':len(last),'historical_wave13':historical,'frozen_preview_sha':PREVIEW,'frozen_native':expect,'extra_steps':extra}

def verify_native(dev,stage,binname=BIN,previous=None,full=True,expected=None):
 stage=stage.resolve(strict=True);vr=(R/'docs/WAVE14_BUILD_VERIFIED.json').resolve(strict=True);require(stage==(R/'docs/WAVE14_BUILD_STAGE.json').resolve(strict=True) and binname==BIN,'wrong exact Wave14 stage report');m=readj(stage);v=readj(vr);build=v['build']
 require(expected and set(expected)=={'stage_sha','verified_sha','patch'} and hf(stage)==expected['stage_sha'] and hf(vr)==expected['verified_sha'] and build['patch']==expected['patch'],'root-approved exact current Wave14 stage/build identity required')
 require(m['target']=='dev/'+BIN and m['existing_bin_unchanged'] is True and m['build_directory']==v['directory'] and build['status']=='success' and build['commit']==COMMIT and build['configuration']=='RelWithDebInfo','not root-verified Wave14 native build')
 d=(dev/BIN).resolve(strict=True);require(d.parent==dev.resolve(strict=True),'unsafe staged native bin');files={x['name']:x for x in m['files']};pairs={x['binary']:x for x in v['verified_module_pdb_pairs']};require(len(files)==m['file_count']==len(m['files']) and set(REQUIRED_PE)==pairs.keys() and set((*REQUIRED_PE,*EXTRA))<=files.keys(),'incomplete Wave14 stage/PE/PDB report')
 if previous:require(previous['stage_sha']==expected['stage_sha'] and previous['verified_sha']==expected['verified_sha'],'native stage/build F5 proof changed')
 if full:
  sys.path.insert(0,str(R/'tools'));from read_pdb_ids import inspect as inspect_pe;from verify_local_build import pdb_id
 out={};stamps={};cvpairs={}
 def exact(n):
  f=inside(d/n,d);s=f.stat();x=files[n];require(s.st_size==x['size'],'native stage file size changed '+n);stamp={'size':s.st_size,'mtime_ns':s.st_mtime_ns}
  if full or previous is None:require(hf(f)==x['sha256'],'native stage SHA mismatch '+n)
  else:require(previous['file_stamps'][n]==stamp and previous['files'][n]==x['sha256'],'native stage changed since full verification '+n)
  out[n]=x['sha256'];stamps[n]=stamp;return f
 for n in (*REQUIRED_PE,*EXTRA):exact(n)
 for n in REQUIRED_PE:
  r=pairs[n];require(r['sha256']==files[n]['sha256'] and r['bytes']==files[n]['size'] and len(r['matching_pdbs'])==1,'verified PE mismatch '+n);pr=r['matching_pdbs'][0];p=pr['name'];require(p==n.rsplit('.',1)[0]+'.pdb' and p in files and pr['sha256']==files[p]['sha256'] and pr['bytes']==files[p]['size'],'verified PDB mismatch '+p);pdb=exact(p)
  if full:
   cv=inspect_pe(d/n)['codeview'];require(len(cv)==1 and cv[0]['pdb_name']==p,'actual PE CodeView mismatch '+n);guid,age=pdb_id(pdb);require(guid.lower()==cv[0]['guid'].lower()==pr['guid'].lower() and age==cv[0]['age']==pr['age'],'actual staged PE/PDB GUID/age mismatch '+n)
  else:guid,age=pr['guid'],pr['age'];require(previous['codeview'][n]=={'pdb':p,'guid':guid,'age':age},'PE/PDB verification identity changed')
  cvpairs[n]={'pdb':p,'guid':guid,'age':age}
 result={'bin':BIN,'stage_sha':expected['stage_sha'],'verified_sha':expected['verified_sha'],'files':out,'file_stamps':stamps,'codeview':cvpairs,'patch':expected['patch']}
 if previous:require(result==previous,'native exact Wave14 stage evidence differs')
 return result,d/'lua51.dll'

def verify_cse_evidence(dev,proof):
 # This is Wave13 historical schema evidence, NOT a new Wave14 exposure/condition proof.
 n,_=old.verify_native(dev,R/'docs/WAVE13_BUILD_STAGE.json',old.BIN);p=old.verify_cse_evidence(dev,proof,n);return {'scope':'historical_actual_Wave13_v137_item_fields_only_exposure_inconclusive','proof':p}

def native_condition_log(b):
 pattern=rb'^~?\s*\[OP22 CONDITION\] actor=0 legacy HUD independent condition-disable=(\d)->0 god=(\d)\s*$';rows=[]
 for i,l in enumerate(b.splitlines(),1):
  m=re.fullmatch(pattern,l)
  if m:rows.append({'line':i,'prior_disable':int(m[1]),'after_disable':0,'god':int(m[2]),'text':l.decode('ascii')})
 require(len(rows)==1 and rows[0]['prior_disable']==1 and rows[0]['god']==0,'actual native local actor spawn condition-disable 1->0 god=0 not uniquely proven');return rows[0]
