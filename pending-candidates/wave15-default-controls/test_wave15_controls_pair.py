from pathlib import Path
import sys,hashlib,types,importlib.util,json,shutil
repo,dev,home=map(Path,sys.argv[1:]);helper=Path(__file__).with_name('visible_options_installer.py');spec=importlib.util.spec_from_file_location('controls',helper);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);h=m.load_file('fixture',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');a=types.SimpleNamespace(repo=repo,bin='bin_ixray_wave15',schema='disabled-bones-false-only');src=dev/'gamedata/configs';live,target,values,before,after,groups,labels=m.paired_wave15(a,h,dev,src);assert target==m.SYSTEM15 and len(values)==7 and all(g['state']=='clone_replayed_exact' for g in groups)
fake=home/'wave15_paired_controls_simulated_live';fake.mkdir(exist_ok=True)
for rel,b in values.items():
 p=fake/'gamedata/configs'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b);assert h.hashfile(p)==after[rel]
post=m.paired_wave15(a,h,fake,fake/'gamedata/configs');assert post[0]==m.SYSTEM15 and post[1]==m.SYSTEM15 and not post[2] and post[3]==post[4]==after and all(g['state'].startswith('already_exact') for g in post[5]) and post[6]==labels
# Independent rejection controls on home-only simulated tree. Restore each temp byte after negative.
def reject(path,b,reason):
 orig=path.read_bytes();path.write_bytes(b)
 try:
  try:m.paired_wave15(a,h,fake,fake/'gamedata/configs')
  except ValueError as e:assert reason in str(e),str(e)
  else:raise AssertionError('foreign/mixed state accepted')
 finally:path.write_bytes(orig)
reject(fake/'gamedata/configs/text/rus/ui_st_keybinding.xml',(src/'text/rus/ui_st_keybinding.xml').read_bytes(),'mixed pre/postimages')
reject(fake/'gamedata/configs/system.ltx',values['system.ltx']+b'\n','must be exact 520aa')
reject(fake/'gamedata/configs/ui/inventory_new.xml',values['ui/inventory_new.xml']+b'\n','unexpected or partial paired config preimage')
# Generated Lua exact text checks: four labels per locale, ASCII escapes derived only from source target bytes.
script=m.labels_lua(labels);assert b'count=4 exact=true' in script and script.count(b'kb_weapon')==8;h.compile_only(script,dev/'bin_ixray_wave15/lua51.dll')
result={'status':'PASS_OFFLINE_EXACT_PAIRED_WAVE15_PREIMAGE_AND_ALREADY_LIVE_BRANCHES','simulation':'The already-live branch was tested only on a separate home-located seven-file isolated simulated tree populated from exact approved postimages, never deployed to DEV.','preimage_system':live,'target_system':target,'schema':'81d29909fbecdc6cabee0b20006425def4c6f7bbe6e2e3dfb957a5d9aa016a3a','preimage_hashes':before,'target_hashes':after,'exact_groups':groups,'matching_live_postimage_branch':post[5],'negative_controls':['mixed RU/EN label group refused','unknown system hash refused','foreign inventory UI hash refused'],'native_label_values_cp1251_hex':labels,'actual_Wave15_Lua_compiler':'PASS','actual_runtime':'not launched'}
(home/'WAVE15_CONTROLS_PAIRED_DRY_PLAN.json').write_text(json.dumps(result,ensure_ascii=True,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2))
