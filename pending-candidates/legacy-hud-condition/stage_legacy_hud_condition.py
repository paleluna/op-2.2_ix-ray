"""Future Wave14 OP original HUD/condition independence. Exact staged native+config changes, no live writes/build."""
from pathlib import Path
import argparse,difflib,hashlib,json,re,subprocess,sys,itertools
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();repo=a.repo;src=repo/'.local/ixray-source';dev=a.game_root.resolve(strict=True);assert dev.name.casefold().endswith(' dev');base='ebfe2458295a73b4e3e1c011576a5f621f629ce4';sha=lambda b:hashlib.sha256(b).hexdigest();assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==base
sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta

def rep(raw,old,new,count=1):
 if b'\r\n' in raw:old=old.replace(b'\n',b'\r\n');new=new.replace(b'\n',b'\r\n')
 assert raw.count(old)==count,(raw.count(old),old);return raw.replace(old,new,count)

def diff(rel,b,c):
 d=b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(True),c.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()));assert apply_delta(b,d)==c;return d

files={}
rel='src/xrGame/Actor_Flags.h';b=(src/rel).read_bytes();c=rep(b,b'extern Flags32 psActorFlags;\n',b'''extern Flags32 psActorFlags;\n// Explicit OP opt-in: original HUD visibility did not toggle actor conditions.\nbool Op22LegacyHudCondition();\n''');files[rel]=(b,c)
rel='src/xrGame/Actor.cpp';b=(src/rel).read_bytes();old=b'Flags32\t\t\tpsActorFlags={AF_DISABLE_CONDITION_TEST|AF_AUTO_PICKUP|AF_RUN_BACKWARD|AF_IMPORTANT_SAVE|AF_DISPLAY_VOICE_ICON| AF_HIT_SLOWMO };\n';new=old+b'''\n// Keep generic IX-Ray and multiplayer behavior unchanged. The OP config is\n// loaded with pSettings, so no change to global initialization or shared ABI.\nbool Op22LegacyHudCondition()\n{\n    return pSettings && g_pGamePersistent && IsGameTypeSingle() &&\n        pSettings->section_exist("op22_compatibility") &&\n        pSettings->line_exist("op22_compatibility", "legacy_hud_condition") &&\n        pSettings->r_bool("op22_compatibility", "legacy_hud_condition");\n}\n''';c=rep(b,old,new);files[rel]=(b,c)
rel='src/xrGame/Actor_Network.cpp';b=(src/rel).read_bytes();old=b'''\tif (Level().IsDemoPlay() && OnClient())\n\t{\n\t\tsetLocal(false);\n\t};\n\treturn\t\t\t\t\ttrue;\n''';new=old.replace(b'\treturn\t\t\t\t\ttrue;\n',b'''    // Actual successful local SP actor spawn: discard only the current\n    // engine's default HUD condition-freeze bit in OP original mode.\n    // Never touch AF_GOD_MODE, harm/invulnerability, or UI state.\n    if (g_actor == this && Local() && Op22LegacyHudCondition())\n    {\n        const bool disabled = psActorFlags.test(AF_DISABLE_CONDITION_TEST);\n        psActorFlags.set(AF_DISABLE_CONDITION_TEST, false);\n        Msg("~ [OP22 CONDITION] actor=%u legacy HUD independent condition-disable=%u->0 god=%u",\n            unsigned(ID()), unsigned(disabled), unsigned(psActorFlags.test(AF_GOD_MODE)));\n    }\n\treturn\t\t\t\t\ttrue;\n''');c=rep(b,old,new);files[rel]=(b,c)
rel='src/xrGame/level_script.cpp';b=(src/rel).read_bytes();c=rep(b,b'\tpsActorFlags.set(AF_DISABLE_CONDITION_TEST, true);\n',b'''    // OP original level.hide_indicators only changes UI/crosshair.\n    if (!Op22LegacyHudCondition())\n\t    psActorFlags.set(AF_DISABLE_CONDITION_TEST, true);\n''',2);c=rep(c,b'\tpsActorFlags.set(AF_DISABLE_CONDITION_TEST, false);\n',b'''    if (!Op22LegacyHudCondition())\n\t    psActorFlags.set(AF_DISABLE_CONDITION_TEST, false);\n''');files[rel]=(b,c)
crel='gamedata/configs/system.ltx';cb=(dev/crel).read_bytes();assert not re.search(rb'(?mi)^\s*\[op22_compatibility\]',cb);assert b'#include "mp\\artefacthunt_game.ltx"\r\n' in cb;cc=cb+b'\r\n[op22_compatibility]\r\nlegacy_hud_condition = true ; Original OP HUD visibility and condition rules are independent.\r\n'

def enabled(sp,settings,section,line,value):return sp and settings and section and line and value
D,G,O=1<<8,1,1<<5;checks=0
for sp,settings,section,line,value,local,main,success,disable,god,other in itertools.product((False,True),repeat=11):
 old=(D if disable else 0)|(G if god else 0)|(O if other else 0);opt=enabled(sp,settings,section,line,value)
 init=old&~D if opt and local and main and success else old
 expected=(old&~D) if all((sp,settings,section,line,value,local,main,success)) else old;assert init==expected
 for hidden in (True,False):
  actual=init if opt else (init|D if hidden else init&~D)
  assert (actual&~D)==(old&~D) and ((actual&D)==(init&D) if opt else bool(actual&D)==hidden)
  if opt and local and main and success:assert bool(actual&(D|G))==god
  checks+=1
assert enabled(True,True,True,True,True) and not enabled(False,True,True,True,True) and not enabled(True,True,False,False,True)
assert not re.search(rb'Op22LegacyHudCondition',files['src/xrGame/Actor.cpp'][0]);assert files['src/xrGame/Actor.cpp'][1].count(b'psActorFlags={AF_DISABLE_CONDITION_TEST')==1
patch=b''.join(diff(rel,b,c) for rel,(b,c) in files.items());cfgpatch=diff(crel,cb,cc);out=a.output;out.mkdir(parents=True,exist_ok=False)
np=out/'op22-native-legacy-hud-condition.patch';np.write_bytes(patch);cp=out/'op22-gamedata-legacy-hud-condition.patch';cp.write_bytes(cfgpatch)
nm={'source_commit':base,'patch_sha256':sha(patch),'files':[{'file':rel,'before_sha256':sha(b),'after_sha256':sha(c)} for rel,(b,c) in files.items()],'scope':'Future Wave14 only. Explicit OP system.ltx opt-in, SP only; successful local main actor spawn clears only current IX default AF_DISABLE_CONDITION_TEST, no HUD coupling under opt-in, preserve original HUD hide/show and hide_safe UI effects, generic IX/MP and explicit GodMode/harm APIs. No EngineExternal ABI, no serialization change.','validation':{'status':'PASS exact read-only replay and independent boolean mask model; native build/runtime pending','cases':checks}}
cm={'patch_sha256':sha(cfgpatch),'requires_native_sha256':sha(patch),'files':[{'file':crel,'before_sha256':sha(cb),'after_sha256':sha(cc)}],'scope':'Explicit OP-only opt-in config, default false in native helper. No original archive change.'}
(out/'NATIVE_LEGACY_HUD_CONDITION.json').write_text(json.dumps(nm,indent=2),encoding='ascii');(out/'GAMEDATA_LEGACY_HUD_CONDITION.json').write_text(json.dumps(cm,indent=2),encoding='ascii');(out/'system.after.ltx').write_bytes(cc)
subprocess.run(['git','-C',str(src),'apply','--check','--verbose',str(np)],check=True);assert all((src/k).read_bytes()==v[0] for k,v in files.items()) and (dev/crel).read_bytes()==cb
print(json.dumps({'native':nm,'gamedata':cm},indent=2))
