#!/usr/bin/env python3
"""Portable actual Wave11 v136 CSE fixture, isolated script/appdata clone only.
Preparing never launches engine or edits live binder/schema/config/ordinary saves.
Root runs fresh game using the guarded runner; --check verifies actual evidence.
"""
from pathlib import Path
import argparse,importlib.util,json,math,re,shutil,struct,sys
ROOT=Path(__file__).resolve().parent
DEFAULT_REPO=next((x for x in ROOT.parents if (x/'tools/verify_native_patch_chain.py').is_file()),Path(r'C:\2. Git\op-2.2_ix-ray'))
ACTOR='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49'
HELPER='387e1fed7ccaf72ed29df91808404e9ddbc225564d6944e0c50e6392e0b590c8'
SCHEMA_BEFORE='c9bdc3bdd37c169ecfaf068a0e5067605904956a28aa71ddc89b30c88be007ca'
SCHEMA_AFTER='a756026e0b99db0284ae1eb53322c980dffe8eb7b77e267225bde72cc83744a5'
SCHEMA_PATCH='e84b0aed7c10683f77ea5f6ab8f5a18c5b5c29d27db52c36e2533329636cdf9b'
BIN='bin_ixray_wave11'
HEAD=r"""-- Isolated Wave11 v136 CSE mass regression; clone only.
local __op22_mv={done=false,ticks=0,ready_ticks=0,saw_intro_busy=false}
@@GUARD@@
local function __op22_mv_tick(self)
    if __op22_mv.done then return end
    __op22_mv.ticks=__op22_mv.ticks+1
    local actor=self.object
    if not actor or not actor:alive() or not level.present() or level.name()~="l01_escape"
        or not game_is_running() or not app_ready() or device().precache_frame~=0 then return end
    -- Original intro_dream_done is set before native tutorial starts, not
    -- proof it finished. Observe genuine intro queued/active/hidden UI,
    -- then require stable full native readiness after the original on_stop4.
    local intro_done=has_info("intro_dream_done")
    local tutorial=game.has_active_tutorial()
    local paused=device():is_paused()
    local ui_shown=level.is_ui_shown()
    local retry_pending=Timer:has("op22_intro_dream_retry")
    if intro_done and (tutorial or paused or not ui_shown or retry_pending) then
        __op22_mv.saw_intro_busy=true
    end
    if __op22_mv.ticks<12 or not intro_done or not __op22_mv.saw_intro_busy or tutorial or paused or not ui_shown
        or retry_pending or has_info("paused_on_load") or level.main_input_receiver() or actor:is_talking() then
        __op22_mv.ready_ticks=0
        return
    end
    __op22_mv.ready_ticks=__op22_mv.ready_ticks+1
    if __op22_mv.ready_ticks<3 then return end
    if not __op22_mv_guard() then return end
    local m=op22_v136_mass_fixture_helper
    if __op22_mv.id then
        local id=__op22_mv.id
        local o=assert(alife():object(id),"disposable bread server object lost while waiting ownership")
        assert(o.parent_id==actor:id() and o:section_name()=="bread" and (o:get_ini_lua_string() or "")=="")
        local client=nil
        actor:iterate_inventory(function(dummy,item)
            if item and item:id()==id then client=item;return true end
            return false
        end,actor)
        if not client then
            if __op22_mv.ticks-__op22_mv.created_tick>=240 then __op22_mv_log("INCONCLUSIVE no disposable actor inventory client membership");__op22_mv.done=true end
            return
        end
        __op22_mv_log("CLIENT_PARENT_READY actual actor inventory membership id="..id)
        assert(m.disposable_bread_roundtrip(actor,client,id,"@@TAG@@","@@APP@@","@@SCRIPTS@@",__op22_mv_log))
        __op22_mv_log("PASS actual v136 CSE mass default false and native true override; both no-op byte exact")
        __op22_mv.done=true
        return
    end
    if not server_object("esc_zvezdochet") or not server_object("peshera_shaxter") or not server_object("l01_escape_inventory_box_0003") or not server_object("atp_bread1") then
        if __op22_mv.ready_ticks>=200 then __op22_mv_log("INCONCLUSIVE mandatory naturally registered map objects absent after intro");__op22_mv.done=true end
        return
    end
    assert(script_server_object_version()==7,"original script version7 must stay unchanged")
    __op22_mv_log("POST_INTRO_READY intro_dream_done=1 observed_busy=1 ui_shown=1 tutorial_active=0 paused=0 receiver=0 retry_pending=0 actor_talking=0 stable_ticks=3")
    __op22_mv_log(assert(m.story_readonly("@@TAG@@","@@APP@@","@@SCRIPTS@@")))
    __op22_mv_log(assert(m.legacy_bread_readonly("@@TAG@@","@@APP@@","@@SCRIPTS@@")))
    local o=assert(alife():create("bread",actor:position(),actor:level_vertex_id(),actor:game_vertex_id(),actor:id()))
    assert(o.parent_id==actor:id() and o:section_name()=="bread" and (o:get_ini_lua_string() or "")=="")
    __op22_mv_log("DISPOSABLE_BREAD caller-created actor-owned id="..o.id)
    __op22_mv.id=o.id;__op22_mv.created_tick=__op22_mv.ticks
end
"""
def deps(repo):
    spec=importlib.util.spec_from_file_location('fixture_helpers',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
    sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
    return h,apply_delta

def edit(raw,tag,app,scripts,h):
    nl=b'\r\n' if b'\r\n' in raw else b'\n'
    anchor=b'function actor_binder:update250(delta)'+nl+b'\tTimer:update()'+nl+b'end'
    h.require(raw.count(anchor)==1,'actor update250 anchor changed; use pristine actor')
    guard=h.HEAD[h.HEAD.index('local __op22_tp_alias_signature'):h.HEAD.index('local function __op22_tp_get()')].replace('__op22_tp','__op22_mv').replace('OP22 TIMER','OP22 MASS V136').replace('op22_timer_@@TAG@@_@@MODE@@.probe','op22_v136_mass_@@TAG@@.probe')
    head=HEAD.replace('@@GUARD@@',guard)
    for key,val in [('TAG',tag),('APP',app),('SCRIPTS',scripts)]:head=head.replace('@@'+key+'@@',val)
    h.require('@@' not in head,'unexpanded probe marker')
    body=anchor.replace(b'\tTimer:update()',b'\tTimer:update()'+nl+b'\t__op22_mv_tick(self)')
    return head.encode('ascii').replace(b'\n',nl)+raw.replace(anchor,body,1)

def paths(dev,tag,h):
    return {k:h.target(dev,v) for k,v in {'app':'_appdata_ixray_cse_'+tag,'scripts':'_op22_cse_scripts_'+tag,'config':'fsgame_cse_'+tag+'.ltx'}.items()}

def verify_original_spawn(dev,repo,h):
    evidence=json.loads((repo/'pending-candidates/cse/ALL_SPAWN_CSE.json').read_text(encoding='ascii'))
    record=evidence['records']['atp_bread1'];p=(dev/'gamedata/spawns/all.spawn').resolve(strict=True)
    h.require(p.is_relative_to(dev),'unsafe spawn source');raw=p.read_bytes()
    h.require(h.sha(raw)==evidence['all_spawn_sha256']=='6e6d87ebb7ec252f484a779dac6cbf4a953fa64fd57f3321280149a635eca5ae' and len(raw)==evidence['all_spawn_bytes'],'original v118 all.spawn hash/size changed')
    i=int(record['spawn_offset'],16);header=b'\x01\x00bread\0atp_bread1\0';j=i+len(header)
    h.require(raw[i:j]==header,'original v118 bread record name mismatch')
    ch,sz,k=struct.unpack_from('<IIH',raw,i-10);flags,vers=struct.unpack_from('<HH',raw,j+34)
    q=j+38+(2 if vers>120 else 0);sv,cl=struct.unpack_from('<HH',raw,q);q+=4+cl;sid,ss=struct.unpack_from('<HH',raw,q);q+=4
    state=raw[q:q+ss-2];end=i+k;u_ch,u_sz,u_k=struct.unpack_from('<IIH',raw,end);upd=raw[end+10:end+10+u_k]
    h.require(ch==0 and sz==k+2 and q+ss-2==end and u_ch==1 and u_sz==u_k+2 and vers==118 and sv==7 and len(state)==record['state_length']==58 and h.sha(state)==record['state_sha256'] and state[-4:].hex()=='0000803f' and len(upd)==record['update_length'] and h.sha(upd)==record['update_sha256'],'original v118 bread state/update record mismatch')
    return {'all_spawn_sha256':h.sha(raw),'source_record':record}

def schema_bytes(raw,repo,h,apply_delta):
    manifest=json.loads((repo/'patches/GAMEDATA_EXO_MASS_V136.json').read_text(encoding='utf-8-sig'))
    patch=(repo/'patches/op22-gamedata-exo-mass-v136.patch').read_bytes()
    h.require(manifest['patch_sha256']==SCHEMA_PATCH==h.sha(patch) and manifest['requires_native_version']==136 and manifest['files']==[{'file':'gamedata/scripts/m_netpk.script','before_sha256':SCHEMA_BEFORE,'after_sha256':SCHEMA_AFTER}],'paired v136 patch changed; re-audit fixture')
    state=h.sha(raw);h.require(state in (SCHEMA_BEFORE,SCHEMA_AFTER),'unsupported live schema hash')
    if state==SCHEMA_AFTER:return raw
    sec=re.split(rb'(?m)^--- a/',patch)[1:];h.require(len(sec)==1,'paired patch has multiple targets')
    new=apply_delta(raw,sec[0]);h.require(h.sha(new)==SCHEMA_AFTER,'v136 paired patch replay mismatch');return new

def check_evidence(log,h):
    lines=log.splitlines();h.require(len(lines)==17,'missing/duplicate fixture markers or incompletion')
    h.require(lines[0]=='POST_INTRO_READY intro_dream_done=1 observed_busy=1 ui_shown=1 tutorial_active=0 paused=0 receiver=0 retry_pending=0 actor_talking=0 stable_ticks=3','native post-intro readiness proof absent')
    lines=lines[1:]
    f=r'[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?'
    def match(i,pat):
        m=re.fullmatch(pat,lines[i]);h.require(m is not None,f'wrong marker order/data at line {i+1}: {lines[i]}');return m.groups()
    vendors=[]
    for i,name in ((0,'esc_zvezdochet'),(2,'peshera_shaxter')):
        row=match(i,rf'VENDOR_CURSOR mode=candidate name={name} id=(\d+) start=(\d+) prefix_stop=(\d+) raw_graph_offset=(\d+) gap=(\d+) graph=(\d+) flags=([01]),([01]) state_total=(\d+)')
        id_,start,stop,offset,gap,graph,flag1,flag2,total=map(int,row)
        h.require(start==2 and stop==offset and gap==0 and offset+2<=total and 0<=graph<65536,'vendor native cursor mismatch')
        h.require(match(i+1,rf'FULL_VENDOR_READ name={name} id=(\d+) no packet readback')==(str(id_),),'vendor identity drift')
        vendors.append({'name':name,'id':id_,'prefix_stop':stop,'gap':gap,'graph':graph,'body_flags':[flag1,flag2],'state_total':total})
    h.require(lines[4]=='STORY_READ_PASS vendors=2 cave_box=1 no STATE_Read/UPDATE_Read on quest entities','story read-only proof missing')
    masses=[]
    for i,role,flag in ((5,'legacy_map',0),(9,'default',0),(12,'changed',1)):
        row=match(i,rf'MASS_CURSOR role={role} id=(\d+) start=(\d+) stop=(\d+) total=(\d+) flag=([01]) mass=({f}) upgrades=0 graph_bits=(\d+) accessor_graph_bits=(\d+) node_bits=(\d+) accessor_node_bits=(\d+)')
        id_,start,stop,total,actual=map(int,row[:5]);mass=float(row[5]);g,ag,n,an=map(int,row[6:])
        h.require(start>2 and stop-start==13 and stop==total and actual==flag and math.isfinite(mass) and mass>=0 and 0<=g==ag<65536 and 0<=n==an<2**32,'mass field/cursor/native identity mismatch')
        masses.append({'role':role,'id':id_,'start':start,'stop':stop,'state_total':total,'flag':actual,'mass':mass,'graph_bits':g,'node_bits':n})
    original_id,original_mass=match(6,rf'LEGACY_MAP_READ_PASS name=atp_bread1 id=(\d+) original_version=118 default_mass=({f}) no packet readback')
    disposable,=match(7,r'DISPOSABLE_BREAD caller-created actor-owned id=(\d+)');client,=match(8,r'CLIENT_PARENT_READY actual actor inventory membership id=(\d+)')
    h.require(original_id==str(masses[0]['id']) and original_id!=disposable==client==str(masses[1]['id'])==str(masses[2]['id']),'original and disposable IDs not distinct/consistent')
    default=match(10,rf'DEFAULT_NOOP_PASS id=(\d+) default_mass=({f}) client_mass=({f}) state_bytes=(\d+) update_bytes=(\d+)')
    before=match(11,rf'BEFORE_WEIGHT_CHANGE id=(\d+) original_mass=({f}) requested_mass=({f}) actor_total=({f})')
    changed=match(13,rf'WEIGHT_CHANGE_PASS id=(\d+) original_mass=({f}) changed_mass=({f}) client_mass=({f}) total_before=({f}) total_after=({f}) state_bytes=(\d+) update_bytes=(\d+) only_mass_tail_changed=1')
    true=match(14,rf'TRUE_NOOP_PASS id=(\d+) override_mass=({f}) client_mass=({f}) native_state_and_update_exact=1')
    h.require(default[0]==before[0]==changed[0]==true[0]==disposable,'disposable roundtrip marker ID mismatch')
    old=masses[0]['mass'];new=masses[2]['mass'];w0,w1=map(float,changed[4:6])
    h.require(old==float(original_mass)==masses[1]['mass']==float(default[1])==float(default[2])==float(before[1])==float(changed[1]),'config default mass mismatch')
    h.require(old!=new==float(before[2])==float(changed[2])==float(changed[3])==float(true[1])==float(true[2]) and new<=10000,'native updated weight mismatch')
    h.require(float(before[3])==w0 and math.isfinite(w0) and math.isfinite(w1) and abs((w1-w0)-(new-old))<0.011,'actual actor total delta mismatch')
    h.require(int(default[3])==int(changed[6])==masses[1]['state_total']-2==masses[2]['state_total']-2 and int(default[4])==int(changed[7])>0,'native packet size mismatch')
    h.require(lines[15]=='PASS actual v136 CSE mass default false and native true override; both no-op byte exact','final PASS absent')
    return {'vendors':vendors,'mass_rows':masses,'disposable_id':int(disposable),'actor_total_before':w0,'actor_total_after':w1,'state_bytes':int(default[3]),'update_bytes':int(default[4])}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo-root',type=Path,default=DEFAULT_REPO);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--lua-dll',type=Path,required=True);p.add_argument('--tag',required=True);p.add_argument('--actor-sha',default=ACTOR);p.add_argument('--seed-settings',action='store_true');p.add_argument('--runtime-report',type=Path,help='controlled runner JSON after close; required for final runtime report validation');g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check',action='store_true');a=p.parse_args()
    repo=a.repo_root.resolve(strict=True);h,apply_delta=deps(repo);require=h.require
    require(re.fullmatch(r'mass[a-z0-9_]{0,12}',a.tag),'new isolated mass* tag required');require(re.fullmatch('[a-fA-F0-9]{64}',a.actor_sha),'invalid actor SHA')
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only');x=paths(dev,a.tag,h)
    src=(dev/'gamedata/scripts').resolve(strict=True);require(src.is_relative_to(dev),'unsafe script source');actor=src/'binders/bind_actor.script';schema=src/'m_netpk.script';cfg=dev/'fsgame.ltx';dll=a.lua_dll.resolve(strict=True)
    before=h.hashfile(schema);new=schema_bytes(schema.read_bytes(),repo,h,apply_delta);raw=actor.read_bytes();require(h.sha(raw)==a.actor_sha.lower(),'actor source hash mismatch; restore temporary probes')
    helper=(ROOT/'m_netpk_v136_mass_runtime_fixture.script').read_bytes();require(h.sha(helper)==HELPER,'fixture helper hash mismatch');rawcfg=cfg.read_bytes();probe=edit(raw,a.tag,x['app'].name,x['scripts'].name,h);conf=h.cfg_bytes(rawcfg,x['app'].name,x['scripts'].name);orig=verify_original_spawn(dev,repo,h)
    for b in (new,helper,probe):h.compile_only(b,dll)
    if a.check:
        require(dll.parent==(dev/BIN).resolve(strict=True),'checker must use exact Wave11 bin')
        m=json.loads((x['app']/'op22_v136_mass_manifest.json').read_text(encoding='ascii'))
        require(m['tag']==a.tag and m['bin']==BIN and m['source_record']==orig['source_record'] and m['all_spawn_sha256']==orig['all_spawn_sha256'],'fixture manifest identity mismatch')
        for path,key in ((x['scripts']/'binders/bind_actor.script','actor_clone_sha'),(x['scripts']/'op22_v136_mass_fixture_helper.script','helper_sha'),(x['scripts']/'m_netpk.script','schema_clone_sha'),(x['config'],'config_sha'),(dll.parent/'xrEngine.exe','engine_sha'),(dll.parent/'xrGame.dll','game_sha'),(dll,'lua_sha')):require(h.hashfile(path)==m[key],'isolated fixture/bin changed: '+path.name)
        require(m['schema_clone_sha']==SCHEMA_AFTER and m['helper_sha']==HELPER,'fixture candidate changed')
        log=x['app']/f'op22_v136_mass_{a.tag}.probe';data=check_evidence(log.read_text(encoding='ascii'),h)
        report_ok=False
        if a.runtime_report:
            rp=a.runtime_report.resolve(strict=True);require(rp.is_relative_to((repo/'.local/reports/runtime').resolve(strict=True)),'runner proof must be actual local runtime report')
            rt=json.loads(rp.read_text(encoding='utf-8-sig'));require(rt['bin']==BIN and '-fsltx '+x['config'].name in rt['command'] and 'server(all/single/alife/new)' in rt['command'] and rt['engine_sha256'].lower()==m['engine_sha'] and rt['exit_code']==0 and rt['reached_new_game'] and rt['log_present'] and not rt['fatal_fields'] and not rt['class_registration'] and rt['dltx_errors']==0,'controlled runtime report missing/failed/used wrong bin or nonfresh save')
            actual_log=x['app']/'logs'/rt['log_file'];require(actual_log.is_file() and h.hashfile(actual_log)==rt['log_sha256'].lower(),'runner engine log mismatch')
            report_ok=True
        print(json.dumps({'status':'PASS actual v136 CSE native mass fixture','runner_clean_exit_verified':report_ok,'tag':a.tag,'probe_sha256':h.hashfile(log),'schema_sha256':SCHEMA_AFTER,'all_spawn_sha256':orig['all_spawn_sha256'],'original_map_record':orig['source_record'],'data':data},indent=2));return
    require(not (src/'op22_v136_mass_fixture_helper.script').exists(),'helper name exists in live scripts')
    require(all(not z.exists() for z in x.values()),'fixture destination already exists; choose new tag')
    if a.dry_run:
        print(json.dumps({'status':'PASS exact paired v136 schema, helper/binder Lua syntax and alias guard; original v118 record verified; no writes','live_schema_sha':before,'candidate_schema_sha':SCHEMA_AFTER,'original_record':orig,'lua_dll':str(dll)},indent=2));return
    require(dll.parent==(dev/BIN).resolve(strict=True),'prepare needs actual staged Wave11 bin')
    engine=dll.parent/'xrEngine.exe';game=dll.parent/'xrGame.dll';require(engine.is_file() and game.is_file(),'Wave11 engine/game DLL missing')
    h.no_engine();h.require_plain_tree(src);tree=h.tree_hash(src)
    app=x['app'];app.mkdir();dest=x['scripts']
    for name in ('savedgames','logs','screenshots','settings'):(app/name).mkdir()
    if a.seed_settings:
        base=(dev/'_appdata_ixray_').resolve(strict=True);require(base.is_relative_to(dev),'unsafe settings source')
        for name in ('user.ltx','ixr_options.ixr','ixr_options.ltx'):
            f=base/name
            if f.is_file():require(f.resolve().is_relative_to(base),'unsafe settings link');shutil.copy2(f,app/name)
        if (base/'settings').is_dir():
            for f in (base/'settings').glob('*.ltx'):
                require(f.resolve().is_relative_to(base/'settings'),'unsafe settings path');shutil.copy2(f,app/'settings'/f.name)
    shutil.copytree(src,dest);rel='binders/bind_actor.script';(dest/rel).write_bytes(probe);h.put_new(dest/'op22_v136_mass_fixture_helper.script',helper);(dest/'m_netpk.script').write_bytes(new)
    require(h.tree_hash(dest,(rel,'m_netpk.script','op22_v136_mass_fixture_helper.script'))==h.tree_hash(src,(rel,'m_netpk.script')),'unrelated clone changed');require(h.hashfile(dest/'m_netpk.script')==SCHEMA_AFTER,'clone candidate hash mismatch');h.put_new(x['config'],conf)
    data={'tag':a.tag,'bin':BIN,'engine_sha':h.hashfile(engine),'game_sha':h.hashfile(game),'lua_sha':h.hashfile(dll),'actor_source_sha':h.sha(raw),'script_source_tree_sha':tree,'live_schema_sha':before,'schema_clone_sha':SCHEMA_AFTER,'actor_clone_sha':h.sha(probe),'helper_sha':HELPER,'config_sha':h.sha(conf),'source_cfg_sha':h.sha(rawcfg),**orig}
    h.put_new(app/'op22_v136_mass_manifest.json',json.dumps(data,indent=2).encode('ascii'))
    require(h.tree_hash(src)==tree and cfg.read_bytes()==rawcfg,'live source changed independently while preparing')
    print('No live edits. Launch fresh isolated Wave11 only with '+x['config'].name+'; appdata '+app.name)
if __name__=='__main__':main()
