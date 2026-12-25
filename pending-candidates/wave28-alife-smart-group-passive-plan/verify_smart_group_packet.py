#!/usr/bin/env python3
"""Read-only bounded CSE+Lua smart-terrain packet comparator, real Cordon 5363 only."""
from pathlib import Path
import argparse, datetime, hashlib, importlib.util, json, math
ROOT=Path(__file__).resolve().parents[2]
REF=ROOT/'compatibility-audit/ORIGINAL_SMART_GROUP_RUNTIME_TEST_CONTRACT.json'
PARSER=ROOT/'pending-candidates/wave13-v137-runtime/v137_runtime_fixture.py'
REF_SHA='0d92f5d2d8820c873430dcba5d707ab0e4dbaeaf7bb5fa28b0694b36e258b3cd'
PARSER_SHA='d8ba4d1f31ca23ef2623d3c5c3d1971aae467abfc0c2d70e56450b2ba31527be'
def require(x,msg):
    if not x: raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def rb(p):
    b=p.take('B');require(b in (0,1),'invalid bool byte');return bool(b)
def ctime(p):
    y=p.take('B')
    if y==0:return None
    m,d,h,mi,s,ms=p.take('BBBBBH');datetime.datetime(2000+y,m,d,h,mi,s,ms*1000)
    return [2000+y,m,d,h,mi,s,ms]
def alife_base(p):
    g,d,dc,node,flags=p.take('HfIII');require(math.isfinite(d),'nonfinite base distance');custom=p.z();story,spawn=p.take('II')
    return {'graph':g,'node':node,'story_id':story,'spawn_story_id':spawn,'customdata_bytes':len(custom.encode('cp1251'))}
def parse_group(row,Packet):
    require(row['section']=='smart_terrain','unexpected group section')
    p=Packet(row['state']);base=alife_base(p);n=p.take('B');require(0<n<=255,'bad shape count')
    for i in range(n):
        kind=p.take('B');require(kind in (0,1),'unknown shape kind');p.skip(16 if kind==0 else 48)
    restrictor=p.take('B');prefix=p.p
    duration,idle,working=ctime(p),ctime(p),rb(p)
    members={};common=None
    if working:
        casualties,state=p.take('BB');state_begin=ctime(p);pop,comed,nonex,njob=p.take('BBBB');timers=[list(p.take('III')) for _ in range(njob)]
        count=p.take('B')
        for i in range(count):
            id,group,squad=p.take('HBB');exclusive=rb(p);stay=ctime(p);begin,didnt=rb(p),rb(p);job=p.take('B')
            require(id not in members,'duplicate roster ID')
            require(job<=njob,'job index out of bounds')
            members[id]={'id':id,'original_group':group,'original_squad':squad,'exclusive':exclusive,'stay_end':stay,'begin_job':begin,'didnt_begin_job':didnt,'job_index':job}
        locked=rb(p);common={'casualties':casualties,'state':state,'state_begin':state_begin,'population':pop,'population_comed':comed,'population_nonexclusive':nonex,'job_count':njob,'job_timers':timers,'npc_count':count,'population_locked':locked}
    rp=rb(p);rp_time=None;rp_ids=[]
    if rp:
        rp_time=ctime(p)
        while p.rest():rp_ids.append(p.take('H'))
    require(not p.rest(),'unexpected smart terrain STATE tail')
    return {'id':row['id'],'name':row['name'],'section':row['section'],**base,'native_state_prefix_bytes':prefix,'shape_count':n,'restrictor_type':restrictor,'duration_end':duration,'idle_end':idle,'gulag_working':working,'common':common,'members':members,'respawner_present':rp,'respawner_time':rp_time,'respawner_ids':rp_ids,'state_bytes':len(row['state']),'state_sha256':row['state_sha']}
def parse_human(row,Packet):
    # CSE_ALifeHumanStalker::STATE_Write -> TraderAbstract then MonsterAbstract; deliberate stop after reciprocal fields.
    p=Packet(row['state']);money=p.take('I');spec=p.z();flags=p.take('I');profile=p.z();community,rank,reputation=p.take('iii');name=p.z();take,closed=p.take('BB');require(take in (0,1) and closed in (0,1),'invalid trader bools')
    base=alife_base(p);visual=p.z();vf=p.take('B');team,squad,group,hp=p.take('BBBf');require(math.isfinite(hp),'nonfinite NPC health')
    for _ in range(2):
        count=p.take('I');require(count<=4096,'invalid dynamic restrictor vector');p.skip(count*2)
    killer=p.take('H');death=p.take('Q');outstr=p.z();instr=p.z();smart=p.take('H');task=rb(p)
    return {'id':row['id'],'name':row['name'],'section':row['section'],'native_team_squad_group':[team,squad,group],'native_health':hp,'native_smart_id':smart,'native_task_reached':task,'native_reciprocal_prefix_bytes':p.p,'remaining_subclass_tail_bytes':len(p.rest()),'state_sha256':row['state_sha']}
def compare_group(ref,rows,Packet,mode):
    rid=ref['id'];require(rid in rows,'target smart-terrain ID absent');actual=parse_group(rows[rid],Packet);drift=[]
    def same(k,a,b):
        if a!=b:drift.append({'field':k,'actual':a,'reference':b})
    for k in ('name','section','graph','node','story_id','gulag_working','respawner_present'):
        same(k,actual[k],ref[k])
    if mode=='seed':
        for k in ('state_bytes','state_sha256','native_state_prefix_bytes','duration_end','idle_end','respawner_time','respawner_ids'):same(k,actual[k],ref[k])
    if actual['common'] is not None and ref['common'] is not None:
        for k in ('casualties','state','population','population_comed','population_nonexclusive','job_count','npc_count','population_locked'):
            same(k,actual['common'][k],ref['common'][k])
        if mode=='seed':
            for k in ('state_begin','job_timers'):same(k,actual['common'][k],ref['common'][k])
    refmembers={m['id']:m for m in ref['members']};same('roster_ids',sorted(actual['members']),sorted(refmembers));members=[]
    for mid in sorted(actual['members']):
        d=actual['members'][mid]; refm=refmembers.get(mid)
        if refm is None:continue
        if mid not in rows:drift.append({'field':'member_missing','id':mid});continue
        # Never parse unrelated/reused native subclass as this expected human.
        row=rows[mid]
        if row['name']!=refm['name'] or row['section']!=refm['section']:
            drift.append({'field':'member_identity','id':mid,'actual':[row['name'],row['section']],'reference':[refm['name'],refm['section']]});continue
        n=parse_human(row,Packet);d.update(n)
        for k in ('name','section','original_group','original_squad','exclusive','begin_job','didnt_begin_job','job_index','native_smart_id','native_team_squad_group','native_health'):
            same(f'{mid}.{k}',d[k],refm[k])
        if mode=='seed':
            for k in ('stay_end','native_task_reached','state_sha256'):same(f'{mid}.{k}',d[k],refm[k])
        members.append(d)
    actual['members']=members
    return {'group':actual,'drift':drift,'status':'EXACT_STABLE_SCOPE' if not drift else 'PARTIAL_AUTHORED_OR_UNEXPLAINED_DRIFT_NOT_PASS'}
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--save',required=True,type=Path);ap.add_argument('--expected-sha',required=True);ap.add_argument('--lzo-dll',required=True,type=Path);ap.add_argument('--mode',required=True,choices=('seed','post'));args=ap.parse_args()
    require(sha(REF.read_bytes())==REF_SHA and sha(PARSER.read_bytes())==PARSER_SHA,'pinned reference or parser changed');ref=json.loads(REF.read_bytes());before=sha(args.save.read_bytes());require(before==args.expected_sha,'unexpected source save hash');require(args.mode!='seed' or before==ref['real_seed']['sha256'],'not exact reference seed')
    spec=importlib.util.spec_from_file_location('v137_reference',PARSER);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    h,env,rows=mod.records(ROOT,args.save,args.lzo_dll,137);require(h==before,'save changed during parsing')
    result=compare_group(ref['primary'],rows,mod.Packet,args.mode)
    optional=[]
    # Negative/optional raw checks are mandatory for the exact seed, but independent observations in later post saves.
    if args.mode=='seed':
        for k in ('optional_single_member_control','negative_raw_control'):optional.append(compare_group(ref[k],rows,mod.Packet,'seed'))
    require(sha(args.save.read_bytes())==before,'save mutated');ok=(result['status']=='EXACT_STABLE_SCOPE' and all(v['status']=='EXACT_STABLE_SCOPE' for v in optional))
    out={'status':'PASS_EXACT_NATIVE_RAW_STABLE_SMART_GROUP' if ok else 'PARTIAL_NOT_PASS','mode':args.mode,'save_sha256':h,'native_registry_objects':env['objects'],'primary':result,'seed_other_controls':optional,'limits':'Raw CSE/script state only; native online/offline cycle and separate cold runtime must be independently observed. Timers may legitimately change, native task_reached is not begin_job. Never initialize or synthesize group.'}
    print(json.dumps(out,ensure_ascii=True,indent=2));raise SystemExit(0 if ok else 2)
if __name__=='__main__':main()
