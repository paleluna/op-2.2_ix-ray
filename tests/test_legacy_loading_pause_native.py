#!/usr/bin/env python3
"""Wave20 exact patch replay and focused C++ contract test (not full-engine runtime)."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from verify_native_patch_chain import BASE, SRC, apply_delta

def sha(b):
    return hashlib.sha256(b).hexdigest()

def one_delta(name, ident, before):
    patch = (ROOT / "patches" / name).read_bytes()
    manifest = json.loads((ROOT / "patches" / ident).read_text(encoding="utf-8"))
    rec, = manifest["files"]
    assert sha(patch) == manifest["patch_sha256"] and sha(before) == rec["before_sha256"]
    section, = re.split(rb"(?m)^--- a/", patch)[1:]
    assert section.splitlines()[0].decode() == rec["file"]
    result = apply_delta(before, section)
    assert sha(result) == rec["after_sha256"]
    return result, manifest

def extract(source, name):
    text = source.decode("latin-1").replace("\r\n", "\n")
    matches = re.findall(r"(?ms)^void CGamePersistent::" + name + r"[ \t]*\(\)\n\{.*?^\}", text)
    assert len(matches) == 1, name
    return matches[0]

PREFIX = r'''
#include <algorithm>
#include <cassert>
#include <cstring>
#include <iostream>
#include <string>
#include <vector>
#ifndef _WIN32
#include <strings.h>
#define _stricmp strcasecmp
#endif
#define VERIFY(x) assert(x)
struct CGamePersistent;
struct Event {
    using Handler = void (CGamePersistent::*)();
    CGamePersistent* instance = nullptr;
    Handler fn = nullptr;
    void bind(CGamePersistent* p, Handler h) { instance = p; fn = h; }
    Event& operator=(int value) { assert(value == 0); instance = nullptr; fn = nullptr; return *this; }
    bool empty() const { return fn == nullptr; }
    void invoke() const;
};
std::vector<std::string> seen;
void Msg(const char* s, ...) {
    if (std::strstr(s,"[OP22 LOADING]")) seen.emplace_back("legacy_handoff");
}
struct DeviceState { unsigned dwPrecacheFrame = 0; } Device;
struct LevelState { bool bReady = true; } level, *g_pGameLevel = &level;
constexpr int eGameIDSingle = 1;
constexpr int OtherGame = 2;
int g_keypress_on_start = 1;
struct Settings {
    bool section = true, key = true, enabled = true;
    bool section_exist(const char* s) const { assert(std::strcmp(s,"op22_compatibility") == 0); return section; }
    bool line_exist(const char* s, const char* k) const {
        assert(std::strcmp(s,"op22_compatibility") == 0 && std::strcmp(k,"legacy_loading_pause") == 0); return key;
    }
    bool r_bool(const char* s,const char* k) const {
        assert(std::strcmp(s,"op22_compatibility") == 0 && std::strcmp(k,"legacy_loading_pause") == 0); return enabled;
    }
} settings, *pSettings = &settings;
struct App {
    void SetLoadStageTitle(const char* title) { assert(title[0] == 0); seen.emplace_back("title_cleared"); }
} app, *pApp = &app;
struct Renderer {
    bool registered = true, b_need_user_input = true;
    void stop() {
        if (!registered) return;
        seen.emplace_back("renderer_stop");
        registered = false; b_need_user_input = false;
    }
} load_screen_renderer;
struct CUISequencer {
    Event m_on_destroy_event;
    bool active = false;
    void Start(const char* name) { active = true; seen.emplace_back(std::string("start:") + name); }
    bool IsActive() const { return active; }
};
template<class T> void xr_delete(T*& p) { delete p; p = nullptr; }
bool callback_available = true;
namespace luabind {
template<class T> struct functor { void operator()() const { seen.emplace_back("native_ready"); } };
}
struct ScriptEngine {
    bool functor(const char* name, luabind::functor<void>&) const {
        assert(std::strcmp(name, "___ixr_engine_callbacks.load_screen_press_any_key") == 0);
        return callback_available;
    }
};
struct AI { ScriptEngine script_engine() const { return {}; } };
AI ai() { return {}; }
struct CGamePersistent {
    struct Params { int m_e_game_type = eGameIDSingle; const char* m_new_or_load = "new"; } m_game_params;
    Event m_intro_event;
    CUISequencer* m_intro = nullptr;
    void SetDiscordStatus() {}
    void game_loaded();
    void update_game_loaded();
    void start_game_intro();
    void update_game_intro();
};
void Event::invoke() const {
    // The delegate may replace itself during execution.
    auto p = instance; auto h = fn;
    assert(h); (p->*h)();
}
'''
SUFFIX = r'''
int count(const std::string& k) { return static_cast<int>(std::count(seen.begin(),seen.end(),k)); }
std::size_t position(const std::string& k) {
    auto it=std::find(seen.begin(),seen.end(),k); assert(it!=seen.end());
    return static_cast<std::size_t>(it-seen.begin());
}
struct Fixture {
    CGamePersistent game;
    Fixture() {
        seen.clear(); g_pGameLevel=&level; level.bReady=true; g_keypress_on_start=1;
        settings={}; pSettings=&settings; load_screen_renderer={}; callback_available=true;
    }
    ~Fixture() { xr_delete(game.m_intro); }
    void tick(unsigned frame) {
        Device.dwPrecacheFrame=frame;
        // Exact relevant OnFrame scheduling/renderer conditions; unrelated engine loop omitted.
        if (Device.dwPrecacheFrame==5 && game.m_intro_event.empty())
            game.m_intro_event.bind(&game,&CGamePersistent::game_loaded);
        if (!game.m_intro_event.empty()) game.m_intro_event.invoke();
        if (Device.dwPrecacheFrame==0 && !game.m_intro && game.m_intro_event.empty())
            load_screen_renderer.stop();
    }
    void countdown_to_two() { for(unsigned f: {5u,4u,3u,2u}) tick(f); }
    void countdown_to_zero() { countdown_to_two(); tick(1); tick(0); }
    void finish_intro() { assert(game.m_intro); game.m_intro->active=false; tick(0); }
    void assert_release_once() {
        assert(count("legacy_handoff")==1 && count("renderer_stop")==1 && count("native_ready")==1);
        assert(position("legacy_handoff") < position("renderer_stop"));
        assert(position("renderer_stop") < position("native_ready"));
        assert(!load_screen_renderer.registered && !load_screen_renderer.b_need_user_input);
        assert(count("start:game_loaded")==0);
    }
};
int main() {
    // Actual candidate functions, legacy new: no early release, no stock wait, no swallowed event.
    {
        Fixture f; f.countdown_to_two();
        assert(f.game.m_intro_event.fn == &CGamePersistent::game_loaded);
        assert(seen.empty() && load_screen_renderer.registered && !f.game.m_intro);
        f.tick(1);
        assert(f.game.m_intro_event.fn == &CGamePersistent::game_loaded && seen.empty());
        f.tick(0); f.assert_release_once();
        assert(count("start:intro_game")==1 && position("native_ready")<position("start:intro_game"));
        assert(f.game.m_intro_event.fn == &CGamePersistent::update_game_intro && f.game.m_intro);
        f.tick(0); f.finish_intro(); f.tick(0); f.assert_release_once();
        assert(f.game.m_intro_event.empty() && !f.game.m_intro && count("start:intro_game")==1);
        std::cout << "PASS legacy new precache / readiness / original intro event lifetime\n";
    }
    // A real reload should release the loader once without running fresh-game intro.
    {
        Fixture f; f.game.m_game_params.m_new_or_load="load"; f.countdown_to_zero(); f.assert_release_once();
        assert(count("start:intro_game")==0 && !f.game.m_intro);
        assert(f.game.m_intro_event.fn == &CGamePersistent::update_game_intro);
        f.tick(0); f.tick(0); f.assert_release_once();
        assert(f.game.m_intro_event.empty() && !f.game.m_intro);
        std::cout << "PASS legacy reload no fresh intro, readiness once\n";
    }
    // Stock IX waits for actual sequencer destruction; absent section/key, null settings or false flag.
    for(int variant=0;variant<4;++variant) {
        Fixture f;
        if(variant==0) settings.section=false;
        if(variant==1) settings.key=false;
        if(variant==2) settings.enabled=false;
        if(variant==3) pSettings=nullptr;
        f.countdown_to_two();
        assert(count("start:game_loaded")==1 && f.game.m_intro && f.game.m_intro_event.empty());
        f.tick(1); f.tick(0);
        assert(!count("native_ready") && !count("legacy_handoff") && load_screen_renderer.registered);
        auto real_destroy=f.game.m_intro->m_on_destroy_event; real_destroy.invoke();
        assert(count("renderer_stop")==1 && count("native_ready")==1 && count("start:intro_game")==1);
        assert(f.game.m_intro_event.fn == &CGamePersistent::update_game_intro);
        f.finish_intro(); assert(f.game.m_intro_event.empty());
    }
    std::cout << "PASS default false / section missing / key missing / null settings stock route\n";
    // Existing gates retain priority: MP, keypress disabled, no native input request, no ready level.
    for(int variant=0;variant<5;++variant) {
        Fixture f;
        if(variant==0) f.game.m_game_params.m_e_game_type=OtherGame;
        if(variant==1) g_keypress_on_start=0;
        if(variant==2) load_screen_renderer.b_need_user_input=false;
        if(variant==3) level.bReady=false;
        if(variant==4) g_pGameLevel=nullptr;
        f.countdown_to_zero();
        assert(!count("native_ready") && !count("legacy_handoff") && !count("start:game_loaded") &&
               !count("start:intro_game") && count("renderer_stop")==1);
        assert(f.game.m_intro_event.empty() && !f.game.m_intro);
    }
    std::cout << "PASS original non-SP / no input / no ready gates unchanged\n";
    {
        Fixture f; callback_available=false; f.countdown_to_zero();
        assert(count("renderer_stop")==1 && count("legacy_handoff")==1 && !count("native_ready"));
        assert(count("start:intro_game")==1); f.finish_intro();
        std::cout << "PASS absent script callback retains native intro\n";
    }
    std::cout << "PASS 12 extracted-method contract scenarios; not real engine/renderer/input execution\n";
}
'''

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wave18-config", type=Path, help="Optional original isolated system.ltx, read-only exact paired replay")
    parser.add_argument("--compile", action="store_true", help="Compile/run the extracted functions in a stubbed C++ contract harness")
    parser.add_argument("--compiler", default="cl", help="MSVC compiler in developer environment, or explicit g++")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O so byte assertions remain enabled")
    rel = "src/xrGame/GamePersistent.cpp"
    before = subprocess.check_output(["git", "-C", str(SRC), "show", BASE+":"+rel])
    after, native = one_delta("op22-native-legacy-loading-pause.patch", "NATIVE_LEGACY_LOADING_PAUSE.json", before)
    assert (SRC/rel).read_bytes() == after
    # Verify the surrounding stock scheduler conditions and unchanged downstream contracts.
    for token in (b"Device.dwPrecacheFrame==5 && m_intro_event.empty()", b"Device.dwPrecacheFrame==0 && !m_intro && m_intro_event.empty()"):
        assert token in after and token in before
    for name in ("update_game_loaded", "start_game_intro", "update_game_intro"):
        assert extract(before, name) == extract(after, name)
    native_sha = native["patch_sha256"]
    paired = json.loads((ROOT/"patches/GAMEDATA_LEGACY_LOADING_PAUSE.json").read_text(encoding="utf-8"))
    assert paired["requires_native_patch_sha256"] == native_sha
    assert sha((ROOT/"patches/op22-gamedata-legacy-loading-pause.patch").read_bytes()) == paired["patch_sha256"]
    if args.wave18_config:
        c0=args.wave18_config.read_bytes()
        c1,_=one_delta("op22-gamedata-legacy-loading-pause.patch", "GAMEDATA_LEGACY_LOADING_PAUSE.json", c0)
        assert c1 == c0 + b"legacy_loading_pause = true ; Original OP loading pause and intro flow, no extra IX game_loaded tutorial.\r\n"
        assert c0.count(b"[op22_compatibility]") == 1 and c1.count(b"[op22_compatibility]") == 1
        print("PASS exact isolated config append; no file changes")
    print("PASS exact native patch replay and unchanged downstream native methods")
    if args.compile:
        methods = "\n\n".join(extract(after, name) for name in
            ("game_loaded","update_game_loaded","start_game_intro","update_game_intro"))
        local=ROOT/".local"
        local.mkdir(exist_ok=True)
        out=Path(tempfile.mkdtemp(prefix="wave20-loading-harness-",dir=local))
        source=out/"loading_contract.cpp"
        source.write_text(PREFIX+"\n"+methods+"\n"+SUFFIX, encoding="utf-8", newline="\n")
        exe=out/"loading_contract.exe"
        name=Path(args.compiler).stem.lower()
        if name=="cl":
            cmd=[args.compiler,"/nologo","/std:c++17","/EHsc","/W4","/WX",str(source),"/Fe:"+str(exe),"/Fo:"+str(out/"loading_contract.obj")]
        else:
            cmd=[args.compiler,"-std=c++17","-Wall","-Wextra","-Werror",str(source),"-o",str(exe)]
        subprocess.run(cmd, check=True, cwd=out)
        subprocess.run([str(exe)],check=True,cwd=out)
        print("Harness retained at",out)
    else:
        print("C++ harness not compiled; run --compile in compiler developer environment")

if __name__=="__main__":
    main()
