from __future__ import annotations
"""Verify story-navigation outputs against DEV source bytes without game launch or modification."""
import json,pathlib,collections,re,hashlib,subprocess
P=pathlib.Path(__file__).resolve().parent;D=pathlib.Path('C:/project/\u041e\u041f-2.2. dev/gamedata')
H=lambda b:hashlib.sha256(b).hexdigest()
def load(n):return json.loads((P/n).read_bytes())
def main():
 m=load('source_manifest.json');bad=[]
 for p,x in m['all_sources'].items():
  q=D/p
  if not q.exists() or H(q.read_bytes())!=x['sha256']:bad.append(p)
 assert not bad,bad
 lbl=load('short_labels.json');assert all(H((D/p).read_bytes())==x['sha256'] for p,x in lbl['source_files'].items())
 g=load('story_graph.json');N={x['id']:x for x in g['nodes']};A=collections.defaultdict(list);assert len(N)==g['meta']['nodes']
 for e in g['edges']:
  assert e[0] in N and e[1] in N and 1<=e[4]<=m['all_sources'][e[3]]['lines'];A[e[0]].append(e)
 items=sorted((e[1],e[5]) for e in A['callback:arhara_dialog.peshera_veshabar_have'] if e[2]=='requires_item_count')
 assert items==[('item:af_dik_1','count=5'),('item:af_part_monolit','count=1'),('item:af_power_3','count=1'),('item:af_vyvert_green','count=1'),('item:exo_military_outfit','count=1'),('item:karta_peschera','count=1'),('item:wpn_eagle_mark','count=1'),('item:wpn_usas20','count=1')]
 T=[e for e in A['callback:arhara_dialog.sidor_piyn_sms'] if e[2]=='starts_timer'];assert len(T)==1 and N[T[0][1]]['delay_seconds']==20.0 and any(e[1]=='callback:arhara_dialog.otkryvaem_door_sidora' and e[2]=='timer_callback' for e in A[T[0][1]])
 assert len(list((P/'locations').glob('*.md')))==65 and len(list((P/'quest_families').glob('*.md')))==10
 for f in ['README.md','CHAPTERS.md','LOCATIONS.md','QUEST_FAMILIES.md','NAVIGATION_CHECKLIST.md','START_HERE.md','VENDOR_TASKS.md']:
  for l in re.findall(r'\]\(([^)]+)\)',(P/f).read_text(encoding='utf-8')):assert (P/l).exists(),(f,l)
 geo=load('native_geography.json');assert H((D/'spawns/all.spawn').read_bytes())==geo['all_spawn']['sha256'] and H((D/'game.graph').read_bytes())==geo['graph']['sha256']
 cards=load('task_cards.json')['tasks'];dep=load('quest_dependencies.json')
 for e in dep['edges']:assert e['from_task'] in cards and e['to_task'] in cards and e['via_flag'] in N
 view=load('view_coverage.json');assert len(cards)==view['registered_task_cards']==1143 and len(dep['edges'])==635
 vm=load('vendor_task_metadata.json');assert len(vm['numeric'])==2557 and len(vm['vendor_order_to_story_id'])==98 and len(vm['legacy'])==150 and vm['counts']['legacy_listed']==148 and vm['counts']['missing_template_occurrences']==0 and not vm['unreachable_registry_definitions']
 assert all(H((D/p).read_bytes())==sha for p,sha in vm['source_sha256'].items())
 assert all(('task:'+x['xml_template_id']) in cards and x['xml_template_defined'] for x in vm['numeric'].values())
 assert len({x['xml_template_id'] for x in vm['numeric'].values()})==305
 assert H((P/'VERIFICATION_V1.json').read_bytes())=='2df390a94c8993c48d61d6d012cc794d3f4a5d096b2abee5bc2fe72847cebfb5'
 assert H((D.parent/'fsgame_wave25_normal_a01.ltx').read_bytes())=='ef6ab573df72de64bcdad449bc68284068fb9320c7d035e1ecf4a6f2f3a924f1'
 assert H((D.parent/'_appdata_ixray_wave24_questfix_a43/savedgames/quest43_persisted.scop').read_bytes())=='206a00f370146f98d91c5781147733bf516279472822be1b5b32085a6500975f'
 # Exact malformed source line documented, not silently counted as a registered include.
 s=(D/'configs/gameplay/characters_arhara.xml').read_bytes().decode('cp1251').splitlines();malformed=s[1969].strip();assert malformed.startswith('#include') and malformed.count('"')==1
 assert 'configs/gameplay/character_criticals_5.xml' in m['active_registered_xml']
 # CLI works as read-only task/query artifact.
 import sys
 cli=subprocess.run([sys.executable,str(P/'query_story.py'),'--task','storyline_eliminate_gunslinger'],capture_output=True,encoding='utf-8',env=__import__('os').environ|{'PYTHONDONTWRITEBYTECODE':'1','PYTHONIOENCODING':'utf-8'})
 if cli.returncode:
  import sys
  cli=subprocess.run([sys.executable,str(P/'query_story.py'),'--task','storyline_eliminate_gunslinger'],capture_output=True,encoding='utf-8',env=__import__('os').environ|{'PYTHONDONTWRITEBYTECODE':'1','PYTHONIOENCODING':'utf-8'})
 assert cli.returncode==0 and json.loads(cli.stdout)['card']['id']=='task:storyline_eliminate_gunslinger'
 vcli=subprocess.run([sys.executable,str(P/'query_story.py'),'--vendor','000000'],capture_output=True,encoding='utf-8',env=__import__('os').environ|{'PYTHONDONTWRITEBYTECODE':'1','PYTHONIOENCODING':'utf-8'});assert vcli.returncode==0 and json.loads(vcli.stdout)['numeric']['vendor_story_number']==3
 js=subprocess.run(['node',str(P/'verify_navigator.js')],cwd=P,capture_output=True,encoding='utf-8',env=__import__('os').environ)
 assert js.returncode==0 and 'OFFLINE JS+DATA DOM smoke PASS' in js.stdout,js.stderr
 receipt={'status':'PASS static source SHA/line anchors, native geography, HTML payload and actual JavaScript in simulated DOM, CLI and Markdown references','source_sha_verified':len(m['all_sources']),'localization_source_sha_verified':len(lbl['source_files']),'base_nodes':len(N),'base_edges':len(g['edges']),'view':view,'dependency_counts':dep['counts'],'dynamic_vendor_counts':vm['counts'],'previous_verification_sha256':H((P/'VERIFICATION_V1.json').read_bytes()),'known_wave25_and_a43_seed_sha_verified':True,'miner_literal_item_counts':items,'sidor_timer_event':T[0],'native_binary_sha':{'all.spawn':geo['all_spawn']['sha256'],'game.graph':geo['graph']['sha256']},'known_malformed_include':'configs/gameplay/characters_arhara.xml:1970 missing closing quote; target also included correctly elsewhere','js_smoke':js.stdout.splitlines(),'limits':['No browser rendering/physical UI claim: actual JS tested with VM and DOM simulation using real embedded payload.','No game launch, no original/DEV mutation, no Codex/CUA.','Source graph static; full plot ordering/mandatory dependencies and real runtime remain conditional.'],'artifact_hashes':{f.relative_to(P).as_posix():{'sha256':H(f.read_bytes()),'bytes':f.stat().st_size} for f in sorted(P.rglob('*')) if f.is_file() and f.name!='VERIFICATION.json' and '__pycache__' not in f.parts}}
 (P/'VERIFICATION.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps({k:v for k,v in receipt.items() if k!='artifact_hashes'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
