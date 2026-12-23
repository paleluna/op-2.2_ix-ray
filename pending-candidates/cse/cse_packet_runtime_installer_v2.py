#!/usr/bin/env python3
"""Baseline-vs-candidate actual CSE packet test in isolated fresh IX clones.
Prepares new aliases only. Parent runs engine. Baseline reads bounded prefixes,
never writes STATE/UPDATE; candidate writes only its new disposable bread after
all mandatory story read-only checks and logs exact native packet cursors.
"""
from pathlib import Path
import argparse,importlib.util,json,re,shutil
ROOT=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location('fixture_helpers',ROOT.parent.parent/'tests'/'timer_pending_isolated'/'timer_pending_runtime_fixture_v2.py');h=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(h)
require,sha,hashfile,put_new=h.require,h.sha,h.hashfile,h.put_new
PIN=json.loads((ROOT/'PATCH_MANIFEST.json').read_text(encoding='ascii'))
ACTOR='35899bb363462622fca8607acc449306bedd4a14bbddcf7d35483cbf29310c49'
HELPER='153c41c14db3e9ad9da8475a84351837ca3de70c5584ae4ca1dd4fda68f3081b'
GUARD=h.HEAD[h.HEAD.index('local __op22_tp_alias_signature'):h.HEAD.index('local function __op22_tp_get()')].replace('__op22_tp','__op22_cse').replace('OP22 TIMER','OP22 CSE').replace('op22_timer_@@TAG@@_@@MODE@@.probe','op22_cse_@@TAG@@.probe')
HEAD=r"""-- Isolated CSE baseline/candidate actual native packet probe; clone only.
local __op22_cse={done=false,ticks=0}
@@GUARD@@
local function __op22_cse_tick(self)
    if __op22_cse.done then return end
    __op22_cse.ticks=__op22_cse.ticks+1
    if __op22_cse.ticks<12 or not game_is_running() or level.main_input_receiver() then return end
    if not __op22_cse_guard() then return end
    local m=op22_cse_packet_fixture_helper
    local actor=self.object
    if __op22_cse.bread_id then
        local id=__op22_cse.bread_id
        local o=assert(alife():object(id),"disposable bread server object lost while waiting client ownership")
        assert(o.parent_id==actor:id() and o:section_name()=="bread" and (o:get_ini_lua_string() or "")=="")
        -- Server parent is set on creation, actual client attachment can be later.
        -- Read actual actor inventory; do not force switch/reparent or mutate time.
        local ready=false
        actor:iterate_inventory(function(dummy,item)
            if item and item:id()==id then ready=true;return true end
            return false
        end,actor)
        if not ready then
            if __op22_cse.ticks-__op22_cse.created_tick>=240 then __op22_cse_log("INCONCLUSIVE disposable bread client inventory ownership not established");__op22_cse.done=true end
            return
        end
        __op22_cse_log("CLIENT_PARENT_READY actual actor inventory membership id="..id)
        __op22_cse_log(assert(m.compare_bread_prefix(o,"@@MODE@@","@@TAG@@","@@APP@@","@@SCRIPTS@@")))
        if "@@MODE@@"=="baseline" then
            __op22_cse.done=true;__op22_cse_log("PASS baseline native cursor gap + upgrade count misread, no packet readback")
            return
        end
        __op22_cse_log("BEFORE_CANDIDATE_WRITE exact native cursor tests and story reads passed; only disposable bread id="..id)
        assert(m.roundtrip_existing_bread(actor,id,"@@TAG@@","@@APP@@","@@SCRIPTS@@"))
        __op22_cse_log("ROUNDTRIP_PASS native STATE/UPDATE byte identity, marker-only edit, restored exact id="..id)
        __op22_cse_log("PASS candidate actual current native schema and benign byte-exact roundtrip")
        __op22_cse.done=true;return
    end
    if not server_object("esc_zvezdochet") or not server_object("l01_escape_inventory_box_0003") then
        if __op22_cse.ticks==200 then __op22_cse_log("INCONCLUSIVE mandatory early story objects not registered") end
        return
    end
    assert(script_server_object_version()==7,"fixture preserves actual script version 7")
    local vendor=assert(m.compare_vendor_prefix("esc_zvezdochet","stalker_sakharov","@@MODE@@","@@TAG@@","@@APP@@","@@SCRIPTS@@"))
    __op22_cse_log(vendor)
    local shaxter,why=m.compare_vendor_prefix("peshera_shaxter","stalker_trader","@@MODE@@","@@TAG@@","@@APP@@","@@SCRIPTS@@")
    __op22_cse_log(shaxter or why)
    if "@@MODE@@"=="candidate" then
        local ok,reason=m.inspect_story_readonly("@@TAG@@","@@APP@@","@@SCRIPTS@@")
        assert(ok,reason or "mandatory story read-only decode failed")
        __op22_cse_log("STORY_READ_PASS full candidate vendor and cave storage box; no STATE_Read/UPDATE_Read on quest objects")
    end
    local existing=server_object("atp_bread1")
    if existing then
        __op22_cse_log(assert(m.compare_bread_prefix(existing,"@@MODE@@","@@TAG@@","@@APP@@","@@SCRIPTS@@")))
        __op22_cse_log("EXISTING_BREAD read-only actual original map entity")
    end
    if "@@MODE@@"=="baseline" and existing then
        __op22_cse.done=true;__op22_cse_log("PASS baseline native cursor gap + upgrade count misread, no packet readback")
        return
    end
    local o=assert(alife():create("bread",actor:position(),actor:level_vertex_id(),actor:game_vertex_id(),actor:id()))
    assert(o.parent_id==actor:id() and o:section_name()=="bread" and (o:get_ini_lua_string() or "")=="")
    __op22_cse_log("DISPOSABLE_BREAD caller-created actor-owned id="..o.id)
    __op22_cse.bread_id=o.id;__op22_cse.created_tick=__op22_cse.ticks
end
"""
def edit(raw,tag,app,scripts,mode):
    nl=b'\r\n' if b'\r\n' in raw else b'\n'
    anchor=b'function actor_binder:update250(delta)'+nl+b'\tTimer:update()'+nl+b'end'
    require(raw.count(anchor)==1,'actor update250 anchor changed; use pristine actor')
    head=HEAD.replace('@@GUARD@@',GUARD)
    for k,v in [('TAG',tag),('APP',app),('SCRIPTS',scripts),('MODE',mode)]:head=head.replace('@@'+k+'@@',v)
    require('@@' not in head,'unexpanded probe marker')
    body=anchor.replace(b'\tTimer:update()',b'\tTimer:update()'+nl+b'\t__op22_cse_tick(self)')
    return head.encode('ascii').replace(b'\n',nl)+raw.replace(anchor,body,1)
def apppaths(dev,tag):
    out={}
    for mode in ('baseline','candidate'):
        t=tag+'_'+mode;an='_appdata_ixray_cse_'+t;sn='_op22_cse_scripts_'+t;cn='fsgame_cse_'+t+'.ltx'
        out[mode]={'tag':t,'app':h.target(dev,an),'scripts':h.target(dev,sn),'config':h.target(dev,cn)}
    return out
def check(mode,paths,tag):
    x=paths[mode];app=x['app'];manifest=json.loads((app/'op22_cse_manifest.json').read_text(encoding='ascii'))
    require(manifest['tag']==x['tag'] and manifest['mode']==mode,'wrong fixture manifest')
    binder=x['scripts']/'binders/bind_actor.script';helper=x['scripts']/'op22_cse_packet_fixture_helper.script';schema=x['scripts']/'m_netpk.script'
    for p,k in [(binder,'actor_clone_sha'),(helper,'helper_sha'),(schema,'m_netpk_clone_sha'),(x['config'],'config_sha')]:require(hashfile(p)==manifest[k],'fixture file changed '+p.name)
    log=app/f'op22_cse_{x["tag"]}.probe';text=log.read_text(encoding='ascii')
    expected_gap=2 if mode=='baseline' else 0
    rows=re.findall(r'VENDOR_CURSOR mode=(\w+) name=(\w+) id=(\d+) start=(\d+) prefix_stop=(\d+) raw_graph_offset=(\d+) gap=(\d+) graph=(\d+) flags=([01]),([01]) state_total=(\d+)',text)
    require(len([row for row in rows if row[1]=='esc_zvezdochet'])==1,'mandatory real vendor cursor proof missing')
    for row in rows:
        require(row[0]==mode and int(row[6])==expected_gap and int(row[5])-int(row[4])==expected_gap and int(row[3])==2 and int(row[5])+2<=int(row[10]),'vendor cursor proof invalid')
    require(len([row for row in rows if row[1]=='peshera_shaxter'])==1 or text.count('INCONCLUSIVE vendor not registered: peshera_shaxter')==1,'shaxter availability not documented')
    breads=re.findall(r'BREAD_CURSOR mode=(\w+) id=(\d+) start=(\d+) stop=(\d+) state_total=(\d+) native_upgrade_count=0 (baseline_weight=0|candidate_upgrades=0)',text)
    require(breads,'native bread cursor proof missing')
    base_rows=re.findall(r'BREAD_BASE mode=(\w+) id=(\d+) raw_graph=(-?\d+) accessor_graph=(-?\d+) raw_node=(-?\d+) accessor_node=(-?\d+) raw_graph_bits=(\d+) accessor_graph_bits=(\d+) raw_node_bits=(\d+) accessor_node_bits=(\d+)',text)
    require(len(base_rows)==len(breads),'bread raw/accessor bit evidence missing')
    for row in base_rows:require(row[0]==mode and int(row[2])%65536==int(row[3])%65536==int(row[6])==int(row[7]) and int(row[4])%4294967296==int(row[5])%4294967296==int(row[8])==int(row[9]),'bread raw/accessor normalized bits mismatch')
    for row in breads:require(row[0]==mode and int(row[3])==int(row[4]) and int(row[3])-int(row[2])==8 and row[5]==('baseline_weight=0' if mode=='baseline' else 'candidate_upgrades=0'),'bread cursor proof invalid')
    if mode=='baseline':
        require(text.count('PASS baseline native cursor gap + upgrade count misread, no packet readback')==1 and 'BEFORE_CANDIDATE_WRITE' not in text and 'ROUNDTRIP_PASS' not in text,'baseline unexpectedly wrote packet back or lacked PASS')
    else:
        marks=('STORY_READ_PASS','DISPOSABLE_BREAD','CLIENT_PARENT_READY','BEFORE_CANDIDATE_WRITE','ROUNDTRIP_PASS','PASS candidate')
        require(all(text.count(k)==1 for k in marks) and [text.index(k) for k in marks]==sorted(text.index(k) for k in marks),'candidate marker sequence invalid')
        own=re.search(r'DISPOSABLE_BREAD caller-created actor-owned id=(\d+)',text);require(own and any(row[1]==own[1] for row in breads),'candidate disposable object cursor absent')
        require('actual actor inventory membership id='+own[1] in text and 'only disposable bread id='+own[1] in text and 'restored exact id='+own[1] in text,'candidate roundtrip object ID mismatch')
    print(json.dumps({'status':'PASS '+mode+' native packet runtime','tag':x['tag'],'fixture_log_sha256':hashfile(log),'vendor_rows':rows,'bread_rows':breads,'schema_sha256':manifest['m_netpk_clone_sha']},indent=2))
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--lua-dll',type=Path,required=True);p.add_argument('--tag',required=True);p.add_argument('--actor-sha',default=ACTOR);p.add_argument('--baseline-file',type=Path,help='verified pristine actor backup, dry-run only');p.add_argument('--seed-settings',action='store_true')
    g=p.add_mutually_exclusive_group(required=True);g.add_argument('--dry-run',action='store_true');g.add_argument('--prepare',action='store_true');g.add_argument('--check-baseline',action='store_true');g.add_argument('--check-candidate',action='store_true');a=p.parse_args()
    require(re.fullmatch(r'[a-z0-9_]{1,16}',a.tag),'new safe ASCII tag required');require(re.fullmatch('[a-fA-F0-9]{64}',a.actor_sha),'invalid actor SHA');require(not a.baseline_file or a.dry_run,'alternate binder only dry run')
    dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only');paths=apppaths(dev,a.tag)
    if a.check_baseline or a.check_candidate:check('baseline' if a.check_baseline else 'candidate',paths,a.tag);return
    src=(dev/'gamedata/scripts').resolve(strict=True);require(src.is_relative_to(dev),'unsafe script source');actor=src/'binders/bind_actor.script';schema=src/'m_netpk.script';cfg=dev/'fsgame.ltx'
    raw=(a.baseline_file.resolve(strict=True) if a.baseline_file else actor).read_bytes();require(sha(raw)==a.actor_sha.lower(),'actor source hash mismatch (restore temporary probes)')
    old=schema.read_bytes(); require(sha(old)==PIN['before_sha256'],'pristine schema hash mismatch'); import sys; sys.path.insert(0,str(ROOT.parent.parent/'tools')); from verify_native_patch_chain import apply_delta; patch=(ROOT/'m_netpk-combined.patch').read_bytes(); require(sha(patch)==PIN['candidates']['combined']['sha256'],'combined patch hash mismatch'); new=apply_delta(old,re.split(rb'(?m)^--- a/',patch)[1]);require(sha(new)==PIN['candidates']['combined']['after_sha256'],'schema exact candidate hash mismatch')
    helper=(ROOT/'m_netpk_native_runtime_fixture_v3.script').read_bytes();require(sha(helper)==HELPER,'staged runtime helper changed')
    require(not (src/'op22_cse_packet_fixture_helper.script').exists(),'helper name exists')
    rawcfg=cfg.read_bytes();dll=a.lua_dll.resolve(strict=True)
    binders={};conf={}
    for mode,x in paths.items():
        require(all(not x[k].exists() for k in ('app','scripts','config')),'fixture destination exists; choose new unique tag')
        binders[mode]=edit(raw,x['tag'],x['app'].name,x['scripts'].name,mode);conf[mode]=h.cfg_bytes(rawcfg,x['app'].name,x['scripts'].name);h.compile_only(binders[mode],dll)
    for b in (old,new,helper):h.compile_only(b,dll)
    if a.dry_run:print('PASS exact pristine + candidate m_netpk, both binders, helper Lua compile and fsgame alias rewrites; no writes');return
    h.no_engine();h.require_plain_tree(src);tree=h.tree_hash(src)
    for mode,x in paths.items():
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
        shutil.copytree(src,dest);rel='binders/bind_actor.script';(dest/rel).write_bytes(binders[mode]);put_new(dest/'op22_cse_packet_fixture_helper.script',helper)
        if mode=='candidate':(dest/'m_netpk.script').write_bytes(new)
        require(h.tree_hash(dest,(rel,'m_netpk.script','op22_cse_packet_fixture_helper.script'))==h.tree_hash(src,(rel,'m_netpk.script')),'unrelated clone changed')
        require(hashfile(dest/'m_netpk.script')==sha(new if mode=='candidate' else old),'schema clone mismatch');put_new(x['config'],conf[mode])
        data={'tag':x['tag'],'mode':mode,'actor_source_sha':sha(raw),'script_source_tree_sha':tree,'m_netpk_clone_sha':sha(old if mode=='baseline' else new),'actor_clone_sha':sha(binders[mode]),'helper_sha':sha(helper),'config_sha':sha(conf[mode]),'source_cfg_sha':sha(rawcfg)}
        put_new(app/'op22_cse_manifest.json',json.dumps(data,indent=2).encode('ascii'))
    require(h.tree_hash(src)==tree and cfg.read_bytes()==rawcfg,'live source changed independently while preparing')
    print('No live edits. Launch separate fresh campaigns with '+paths['baseline']['config'].name+' and '+paths['candidate']['config'].name)
if __name__=='__main__':main()
