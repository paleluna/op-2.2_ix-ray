#!/usr/bin/env python3
"""Read-only preflight of pinned IX-Ray source, installed tools and latest dev logs."""
from pathlib import Path
import argparse, csv, hashlib, json, os, re, shutil, subprocess, sys
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'.local'/'reports'
PINNED='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
def capture(cmd):
 try:return subprocess.check_output(cmd,stderr=subprocess.STDOUT,text=True,timeout=12).strip()
 except (OSError,subprocess.SubprocessError):return None
def check_tools():
 tools={k:bool(shutil.which(k)) for k in ('cmake','ninja','cl','msbuild','cdb','windbg','git')}
 cmake=capture(['cmake','--version']) if tools['cmake'] else None
 tools['cmake_version']=cmake.splitlines()[0] if cmake else None
 p=Path(os.environ.get('ProgramFiles(x86)','C:/Program Files (x86)'))/'Microsoft Visual Studio'/'Installer'/'vswhere.exe'
 tools['vswhere']=p.is_file()
 vs=capture([str(p),'-latest','-products','*','-requires','Microsoft.VisualStudio.Component.VC.Tools.x86.x64','-property','installationPath']) if p.is_file() else None
 tools['vs_msvc_x64']=bool(vs)
 if vs:
  install=Path(vs); bundled=install/'Common7/IDE/CommonExtensions/Microsoft/CMake/CMake/bin/cmake.exe'
  tools['vs_cmake']=bundled.is_file()
  version=capture([str(bundled),'--version']) if bundled.is_file() else None
  tools['vs_cmake_version']=version.splitlines()[0] if version else None
  tools['installed_msvc_x64']=[k.parent.parent.parent.parent.name for k in sorted(install.glob('VC/Tools/MSVC/*/bin/Hostx64/x64/cl.exe'))]
  tools['vs_remote_debug_monitor']=(install/'Common7/IDE/Remote Debugger/x64/msvsmon.exe').is_file()
  tools['vs_ide_debugger']=(install/'Common7/IDE/devenv.exe').is_file()
 else:tools['vs_cmake']=False
 kit=Path(os.environ.get('ProgramFiles(x86)','C:/Program Files (x86)'))/'Windows Kits'/'10'/'Debuggers'/'x64'
 tools['windows_sdk_cdb']= (kit/'cdb.exe').is_file()
 tools['windows_sdk_versions']=[p.name for p in sorted((kit.parents[1]/'Include').glob('*')) if (p/'um/Windows.h').is_file()]
 return tools
def log_info(dev):
 logs=dev/'_appdata_ixray_'/'logs'
 candidates=sorted(logs.glob('*.log'),key=lambda p:p.stat().st_mtime,reverse=True)
 if not candidates:return {'status':'no_log'}
 p=candidates[0];b=p.read_bytes()
 for codec in ('utf-8-sig','cp1251','latin1'):
  try:s=b.decode(codec);break
  except UnicodeError:pass
 sections=Counter(re.findall(r"!!!DLTX ERROR Attemped to override section '([^']+)'",s))
 callbacks=sorted(set(re.findall(r'OP22 missing callback:\s*([A-Za-z_]\w*)',s)))
 stack=re.findall(r'(?m)^Frame\s+\d+:\s*[^\r\n]+',s)
 err=[m.group(0) for m in re.finditer(r'(?m)^\[error\](?:Expression|Function|Line|Description)\s*:[^\r\n]+',s)]
 runtime=re.findall(r'(?m)^\[LUA\] Error:[^\r\n]+',s)
 builds=[x.strip() for x in s.splitlines() if re.search(r'(?i)xrCore.*build|\bbuild\s+10\d{3}\b',x) and len(x)<180]
 last_script=re.findall(r'(?m)^\* loading script ([^\r\n]+)',s)
 return {'status':'observed_log','file':re.sub(r'-[^-]+\.log$','-local.log',p.name),'sha256':hashlib.sha256(b).hexdigest(),
 'build_markers':builds[:4],'runtime_errors':runtime[-5:],'fatal_fields':err[-6:],'stack':stack[-30:],'missing_dltx_sections':dict(sections),'missing_callbacks':callbacks,'last_scripts':last_script[-20:],
 'interpretation':'CScriptStorage::print_output is the reporting site, not a confirmed source of the C++ exception. Nearest-export offsets are not function identities. Last script loaded is not necessarily the failing script.'}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("--source-root",required=True,type=Path);ap.add_argument("--game-root",required=True,type=Path)
 a=ap.parse_args();source=a.source_root.resolve();game=a.game_root.resolve()
 if not game.name.endswith('dev') or not (game/'bin_ixray').is_dir():raise ValueError("Specify dev game folder")
 commit=capture(['git','-C',str(source),'rev-parse','HEAD'])
 files={p:(source/p).is_file() for p in ('CMakeLists.txt','CMakePresets.json','cmake/msvc.cmake','cmake/packages/nuget/nuget.cmake','src/CMakeLists.txt','.vsconfig')}
 source_complete=all(files.values())
 source_in_repo=source.is_relative_to(ROOT/'.local')
 tools=check_tools();bindir=game/'bin_ixray'
 pdbs=sorted(p.name for p in bindir.glob('*.pdb'))
 bins=[]
 for n in ('xrEngine.exe','xrGame.dll','xrScripts.dll','xrCore.dll','xrEngineCore.dll'):
  p=bindir/n
  if p.is_file():bins.append({'module':n,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
 blocked=[]
 if commit!=PINNED:blocked.append('source commit does not match pinned reference')
 if not source_complete:blocked.append('source checkout is sparse/incomplete for configure')
 if not source_in_repo:blocked.append('source tree outside repo; do not run build until copied/checked out under .local')
 if not tools['vs_msvc_x64']:blocked.append('Visual Studio 2022/MSVC x64 toolchain not detected')
 if not (tools['cmake'] or tools['vs_cmake']):blocked.append('CMake not detected; required >=3.26')
 if not (tools['cdb'] or tools['windbg'] or tools['windows_sdk_cdb'] or tools.get('vs_ide_debugger')):blocked.append('Standalone debugger client not detected (VS remote monitor is not a debugger client)')
 if not pdbs:blocked.append('No PDB files beside current IX-Ray binaries; verify original CI symbols or use matching newly built binary/PDB pairs')
 result={'pinned_expected':PINNED,'source_commit':commit,'source_build_files':files,'source_inside_repo_local':source_in_repo,'source_complete_for_configure':source_complete,'tools':tools,'current_symbols':pdbs,'current_binaries':bins,'blocking_issues':blocked,'latest_log':log_info(game),
 'build_plan':'CMake >=3.26, VS 17 2022 x64, Engine-x64-Windows preset, RelWithDebInfo first, Debug for additional assertions; only configure a complete pinned source inside .local. Do not mix PDBs from different builds.',
 'actions':'This preflight only reads source and dev game; writes report under repo .local.'}
 OUT.mkdir(parents=True,exist_ok=True);(OUT/'build-preflight.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":main()

