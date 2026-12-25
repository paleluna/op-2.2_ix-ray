#!/usr/bin/env python3
"""Exact additive diagnostic replay; optional extracted native render contract, no game."""
from pathlib import Path
import argparse, hashlib, json, re, subprocess, sys, tempfile
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from verify_native_patch_chain import SRC, BASE, apply_delta
sha = lambda b: hashlib.sha256(b).hexdigest()

def check():
    m=json.loads((HERE/'NATIVE_GAMEOVER_DIAGNOSTIC.json').read_text(encoding='utf-8'))
    raw=(HERE/'op22-native-gameover-diagnostic.patch').read_bytes()
    assert sha(raw)==m['patch_sha256'] and m['source_commit']==BASE
    sections={s.splitlines()[0].decode():s for s in re.split(rb'(?m)^--- a/',raw)[1:]}
    out={}
    for r in m['files']:
        f=r['file']; before=(SRC/f).read_bytes()
        if sha(before)==r['after_sha256']:
            before=(ROOT/'.local/native-exact-backup'/m['patch_sha256']/f).read_bytes()
        assert sha(before)==r['before_sha256']
        sec=sections[f]; assert not any(l.startswith(b'-') and not l.startswith(b'---') for l in sec.splitlines()[1:])
        after=apply_delta(before,sec); assert sha(after)==r['after_sha256']; out[f]=after.decode('latin1').replace('\r\n','\n')
    # Diagnostic inserts only; exact old control-flow statements remain in all files.
    h=out['src/xrGame/ui/UIGameTutorial.h']; u=out['src/xrGame/ui/UIGameTutorial.cpp']; l=out['src/xrGame/level_script.cpp']
    assert 'if (g_tutorial_render_frame == Device.dwFrame)' in u and 'm_sequencer_items.front()->OnRender' in u
    assert 'legacy_loading_pause' in u and 'xr_strcmp(tutor_name, "game_over") == 0' in u
    assert l.index('start_skipped loading renderer active') < l.index('g_tutorial\t\t\t\t\t\t\t= new CUISequencer();')
    for marker in ('attached','render_suppressed','render_admitted','item_visibility','item_timer_started','item_stop','destroy'):
        assert '[OP22 GAMEOVER] '+marker in u
    assert 'g_op22_tutorial_render_owner->' not in u
    assert 'previous=%p' in l and 'g_tutorial->m_name' not in l.split('void start_tutorial(const char* name)',1)[1].split('void stop_tutorial()',1)[0]
    print('PASS 4 exact preimage/postimage, additive-only delta, opt-in and diagnostic marker checks')
    return h,u

PREFIX=r'''
#include <cassert>
#include <cstring>
#include <vector>
#include <iostream>
using u8=unsigned char; using u32=unsigned;
#define VERIFY(x) assert(x)
unsigned admitted=0,suppressed=0;
void Msg(const char* fmt,...) {
 if(std::strstr(fmt,"render_admitted")) ++admitted;
 if(std::strstr(fmt,"render_suppressed")) ++suppressed;
}
struct DeviceT{u32 dwFrame=1;} Device;
struct Window{bool shown=true;unsigned draws=0;bool IsShown()const{return shown;}void Draw(){++draws;}};
struct Item{unsigned renders=0;void OnRender(){++renders;}};
struct UIType{unsigned fonts=0; void RenderFont(){++fonts;}} ui;
UIType& UI(){return ui;}
struct CUISequencer{
 bool m_op22_gameover_diagnostics=false; u8 m_op22_gameover_trace_mask=0;
 Window window; Item item; Window* m_UIWindow=&window; std::vector<Item*> m_sequencer_items{&item};
 void OnRender();
'''
SUFFIX=r'''
int main(){
 CUISequencer normal, death; death.m_op22_gameover_diagnostics=true;
 // Existing first-owner behavior preserved; unrelated tutorial consumes frame.
 normal.OnRender(); death.OnRender(); assert(normal.item.renders==1 && death.item.renders==0 && suppressed==1 && admitted==0);
 ++Device.dwFrame;normal.OnRender();death.OnRender();assert(suppressed==1);
 // Reordered frame permits actual death draw; repeated same frame not duplicated.
 ++Device.dwFrame;death.OnRender();normal.OnRender();death.OnRender();assert(death.item.renders==1 && death.window.draws==1 && admitted==1 && suppressed==1);
 // Hidden window still invokes item renderer exactly as original IX code.
 ++Device.dwFrame;death.window.shown=false;death.OnRender();assert(death.item.renders==2 && death.window.draws==1 && admitted==1);
 // Stock non-opt-in remains silent and still renders.
 ++Device.dwFrame;normal.OnRender();assert(normal.item.renders==3 && admitted==1 && suppressed==1);
 // New game_over instance has independent one-shot mask.
 CUISequencer second;second.m_op22_gameover_diagnostics=true;
 ++Device.dwFrame;second.OnRender();assert(admitted==2 && second.window.draws==1);
 std::cout<<"PASS 5 extracted OnRender scenarios, diagnostic-only; not actual engine runtime\n";
}
'''

def main():
    p=argparse.ArgumentParser(); p.add_argument('--compile',action='store_true'); p.add_argument('--compiler',default='cl'); a=p.parse_args()
    h,u=check()
    if a.compile:
        trace,=re.findall(r'(?ms)^\s*bool OP22GameOverTraceOnce\(u8 bit\)\n\s*\{.*?^\t\}',h)
        enums,=re.findall(r'(?m)^\s*enum OP22GameOverTrace : u8 .*?;',h)
        render,=re.findall(r'(?ms)^static u32 g_tutorial_render_frame = 0;.*?^void CUISequencer::OnRender[^\n]*\n\{.*?^\}',u)
        with tempfile.TemporaryDirectory(prefix='op22-gameover-contract-') as td:
            d=Path(td); cpp=d/'test.cpp'; exe=d/'test.exe'; cpp.write_text(PREFIX+trace+'\n'+enums+'\n};\n'+render+'\n'+SUFFIX,encoding='utf-8')
            subprocess.run([a.compiler,'/nologo','/std:c++17','/EHsc','/W4','/WX',str(cpp),'/Fe:'+str(exe),'/Fo:'+str(d/'test.obj')],cwd=d,check=True)
            subprocess.run([str(exe)],cwd=d,check=True)
if __name__=='__main__':main()
