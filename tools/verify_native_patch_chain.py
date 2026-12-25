#!/usr/bin/env python3
"""Verify native patch chain against pinned IX-Ray and deployed source, optionally restoring a clean pinned checkout."""
from pathlib import Path
import hashlib,json,re,subprocess
ROOT=Path(__file__).resolve().parents[1]; SRC=ROOT/'.local/ixray-source'; BASE='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
ORDER=[('story-id','STORY_ID'),('time-table','TIME_TABLE'),('item-in-belt','ITEM_IN_BELT'),('time-diffmsec','TIME_DIFFMSEC'),('add-shape','ADD_SHAPE'),('valid-spawn-id','VALID_SPAWN_ID'),('iterate-alife-objects','ITERATE_ALIFE_OBJECTS'),('breakable-object','BREAKABLE_OBJECT'),('iterate-level-objects','ITERATE_LEVEL_OBJECTS'),('assign-story-id','ASSIGN_STORY_ID'),('belt-immunities','BELT_IMMUNITIES'),('movement-restriction','MOVEMENT_RESTRICTION'),('hud-icons','HUD_ICONS'),('addon-query','ADDON_QUERY'),('set-ini-lua-string','SET_INI_LUA_STRING'),('visual-name','VISUAL_NAME'),('ini-table','INI_TABLE'),('npc-loot-unload','NPC_LOOT_UNLOAD'),('addon-state','ADDON_STATE'),('empty-ruck','EMPTY_RUCK'),('gbox','GBOX'),('net-packet-init','NET_PACKET_INIT'),('alife-object-client','ALIFE_OBJECT_CLIENT'),('gbox-offline-registry','GBOX_OFFLINE_REGISTRY'),('dik-alt','DIK_ALT'),('is-artefact','IS_ARTEFACT'),('infoportion-disable','INFOPORTION_DISABLE'),('visibility','ACTOR_VISIBILITY'),('level-callbacks','LEVEL_CALLBACKS'),('current-ammo-section','CURRENT_AMMO_SECTION'),('legacy-nvp','LEGACY_NVP'),('on-object-hit','ON_OBJECT_HIT'),('nvp-const-getter','NVP_CONST_GETTER'),('id-to-action-name','ID_TO_ACTION_NAME'),('api-wave3','API_WAVE3'),('nvp-lua','NVP_LUA'),('save-ui-metadata','SAVE_UI_METADATA'),('generate-uuid','GENERATE_UUID'),('custom-spin-text','CUSTOM_SPIN_TEXT'),('enemy-see-actor','ENEMY_SEE_ACTOR'),('tiny-bc-dx9','TINY_BC_DX9'),('nvp-mask','NVP_MASK'),('netpacket-r-vec3','NETPACKET_R_VEC3'),('inventory-narrow','INVENTORY_NARROW'),('safe-autosave-archive','SAFE_AUTOSAVE_ARCHIVE'),('article-family','ARTICLE_FAMILY'),('inventory-snapshot','INVENTORY_SNAPSHOT'),('uuid-lua-string','UUID_LUA_STRING'),('after-objects-loaded','AFTER_OBJECTS_LOADED'),('netpacket-r-vec3-exact-arity','NETPACKET_R_VEC3_EXACT_ARITY'),('spawn-id-missing-sentinel','SPAWN_ID_MISSING_SENTINEL'),('personal-relation-server-id','PERSONAL_RELATION_SERVER_ID'),('fake-death-distance','FAKE_DEATH_DISTANCE'),('frameline-exact-vertex-count','FRAMELINE_EXACT_VERTEX_COUNT'),('alife-level-name','ALIFE_LEVEL_NAME'),('level-death-time','LEVEL_DEATH_TIME'),('ruck-condition-count', 'RUCK_CONDITION_COUNT'),('dialog-priority', 'DIALOG_PRIORITY'),('ui-hint-custom-hud', 'UI_HINT_CUSTOM_HUD'),('pda-plain-button', 'PDA_PLAIN_BUTTON'),('dialog-force-reload','DIALOG_FORCE_RELOAD'),('dialog-public-xml-load','DIALOG_PUBLIC_XML_LOAD'),('options-list-row-selection', 'OPTIONS_LIST_ROW_SELECTION'),('options-custom-trackbar', 'OPTIONS_CUSTOM_TRACKBAR'),('options-renderer-choices', 'OPTIONS_RENDERER_CHOICES'),('pda-cycle-filter', 'PDA_CYCLE_FILTER'),('current-language-lifetime','CURRENT_LANGUAGE_LIFETIME'),('ui-label','UI_LABEL'),('npc-direction-compat','NPC_DIRECTION_COMPAT'),('exo-runtime-mass','EXO_RUNTIME_MASS'),('keybinding-null-guards','KEYBINDING_NULL_GUARDS'),('plain-checkbox-draw','PLAIN_CHECKBOX_DRAW'),('map-authority','MAP_AUTHORITY'),('weather-format','WEATHER_FORMAT'),('r2-legacy-light','R2_LEGACY_LIGHT'),('start-stop-menu-null','START_STOP_MENU_NULL'),('restrictor-missing-runtime-id','RESTRICTOR_MISSING_RUNTIME_ID'),('inventory-radiation','INVENTORY_RADIATION'),('item-condition-sync','ITEM_CONDITION_SYNC'),('cse-set-health','CSE_SET_HEALTH'),('monster-species','MONSTER_SPECIES'),('item-use-only','ITEM_USE_ONLY'),('script-grid-core','SCRIPT_GRID_CORE'),('script-grid-tombstone-guard','SCRIPT_GRID_TOMBSTONE_GUARD'),('script-grid-legacy-layout','SCRIPT_GRID_LEGACY_LAYOUT'),('restrictor-release-cleanup','RESTRICTOR_RELEASE_CLEANUP'),('pda-addon-lifecycle','PDA_ADDON_LIFECYCLE'),('default-controls-transaction','DEFAULT_CONTROLS_TRANSACTION'),('actor-info-move-gate','ACTOR_INFO_MOVE_GATE'),('legacy-hud-condition','LEGACY_HUD_CONDITION'),('restrictor-authoritative-client-spawn','RESTRICTOR_AUTHORITATIVE_CLIENT_SPAWN'),('nullable-text-font','NULLABLE_TEXT_FONT'),('legacy-food-psy-health','LEGACY_FOOD_PSY_HEALTH'),('script-grid-callback-lifetime','SCRIPT_GRID_CALLBACK_LIFETIME'),('shotgun-slot14','SHOTGUN_SLOT14'),('legacy-satiety','LEGACY_SATIETY'),('legacy-outfit-repair-drop','LEGACY_OUTFIT_REPAIR_DROP'),('legacy-selection-suitable','LEGACY_SELECTION_SUITABLE'),('legacy-belt-place-change','LEGACY_BELT_PLACE_CHANGE'),('legacy-nano-suit-movement','LEGACY_NANO_SUIT_MOVEMENT'),('legacy-quick-slots-backend','LEGACY_QUICK_SLOTS_BACKEND'),('legacy-quick-ui','LEGACY_QUICK_UI'),('r1-reset-lifetime','R1_RESET_LIFETIME'),('legacy-quick-ui-cursor-lvalue','LEGACY_QUICK_UI_CURSOR_LVALUE'),('legacy-quick-hud-display','LEGACY_QUICK_HUD_DISPLAY'),('legacy-game-item-state','LEGACY_GAME_ITEM_STATE'),('legacy-quick-hud-animation','LEGACY_QUICK_HUD_ANIMATION'),('legacy-local-slot-callback-ordinary','LEGACY_LOCAL_SLOT_CALLBACK_ORDINARY'),('legacy-dressed-outfit-drop','LEGACY_DRESSED_OUTFIT_DROP'),('legacy-activate-slot','LEGACY_ACTIVATE_SLOT'),('legacy-loading-pause','LEGACY_LOADING_PAUSE'),('legacy-progressbar-setrange','LEGACY_PROGRESSBAR_SETRANGE'),('legacy-safe-ui-active-bindings','LEGACY_SAFE_UI_ACTIVE_BINDINGS'),('legacy-static-clipper','LEGACY_STATIC_CLIPPER'),('legacy-item-in-slot-object','LEGACY_ITEM_IN_SLOT_OBJECT'),('gameover-diagnostic','GAMEOVER_DIAGNOSTIC'),('legacy-actor-death','LEGACY_ACTOR_DEATH'),('save-menu-health-diagnostic','SAVE_MENU_HEALTH_DIAGNOSTIC'),('save-menu-sp-actor-preview','SAVE_MENU_SP_ACTOR_PREVIEW'),('legacy-buffered-keyboard','LEGACY_BUFFERED_KEYBOARD'),('legacy-window-focus','LEGACY_WINDOW_FOCUS'),('legacy-frame-window-logical-tiles','LEGACY_FRAME_WINDOW_LOGICAL_TILES'),('legacy-safe-progress-d3dx','LEGACY_SAFE_PROGRESS_D3DX'),('legacy-script-dialog-stop','LEGACY_SCRIPT_DIALOG_STOP'),('legacy-ui-profiles-p0','LEGACY_UI_PROFILES_P0'),('legacy-ui-profile-widgets-scale-p1','LEGACY_UI_PROFILE_WIDGETS_SCALE_P1'),('legacy-ui-profile-full-roster','LEGACY_UI_PROFILE_FULL_ROSTER')]
def sha(b):return hashlib.sha256(b).hexdigest()
def apply_delta(old,section):
    lines=old.splitlines(keepends=True);out=[];pos=0
    hunks=re.split(rb'(?m)^@@ ',section)[1:];assert hunks
    for h in hunks:
        hh,body=h.split(b'\n',1);m=re.match(rb'-(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@',hh);assert m,hh
        oldn=int(m[2] or 1);newn=int(m[4] or 1);start=int(m[1])-(1 if oldn else 0);assert start>=pos;out+=lines[pos:start];pos=start;ops=[]
        for l in body.splitlines(keepends=True):
            if l.startswith(b'\\ No newline at end of file'):
                code,data=ops[-1];ops[-1]=(code,data.rstrip(b'\n').rstrip(b'\r'));continue
            if l[:1] not in (b' ',b'+',b'-'):raise ValueError(l)
            ops.append((l[:1],l[1:]))
        assert sum(c!=b'+' for c,_ in ops)==oldn and sum(c!=b'-' for c,_ in ops)==newn
        for c,d in ops:
            if c!=b'+':assert lines[pos]==d,(pos,lines[pos],d);pos+=1
            if c!=b'-':out.append(d)
    return b''.join(out+lines[pos:])
def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--restore-clean', action='store_true',
                        help='Apply verified chain to a clean pinned checkout only')
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit('Run without -O so byte checks are enabled')
    assert subprocess.check_output(['git','-C',str(SRC),'rev-parse','HEAD']).decode().strip()==BASE
    # Windows resolves file names case-insensitively, but git show uses exact tree spelling.
    # Resolve each manifest path to one pinned Git path; retain raw patch path for hunk matching.
    tree=subprocess.check_output(['git','-C',str(SRC),'ls-tree','-r','--name-only','-z',BASE]).decode('utf-8').split('\0')
    tree_paths={}
    for rel in filter(None,tree):tree_paths.setdefault(rel.casefold(),[]).append(rel)
    state={};results=[];resolved={}
    for key,ident in ORDER:
        p=ROOT/f'patches/op22-native-{key}.patch';m=json.loads((ROOT/f'patches/NATIVE_{ident}.json').read_text(encoding='utf-8-sig'));diff=p.read_bytes();assert sha(diff)==m['patch_sha256'];assert m['source_commit']==BASE
        sections={}
        # Normalize only patch headers for newly added files; raw diff hash is checked above.
        parsed=re.sub(rb'(?m)^--- /dev/null\r?\n\+\+\+ b/([^\r\n]+)\r?\n',lambda m:b'--- a/'+m[1]+b'\n+++ b/'+m[1]+b'\n',diff)
        for sec in re.split(rb'(?m)^--- a/',parsed)[1:]:
            rel=sec.splitlines()[0].decode();sections[rel]=re.split(rb'(?m)^diff --git ',sec,1)[0]
        for rec in m.get('files',[m]):
            raw_rel=rec['file'];fold=raw_rel.casefold();matches=tree_paths.get(fold,[]);assert len(matches)<=1,(raw_rel,matches)
            rel=resolved.setdefault(fold,matches[0] if matches else raw_rel)
            if rel not in state:
                if rec['before_sha256'] is None:
                    assert not matches,raw_rel
                    state[rel]=b''
                else:
                    assert len(matches)==1,raw_rel
                    b=subprocess.check_output(['git','-C',str(SRC),'show',BASE+':'+rel]);candidate=[b,b.replace(b'\r\n',b'\n'),b.replace(b'\r\n',b'\n').replace(b'\n',b'\r\n')];state[rel]=next(v for v in candidate if sha(v)==rec['before_sha256'])
            assert (state[rel]==b'' if rec['before_sha256'] is None else sha(state[rel])==rec['before_sha256']),raw_rel;state[rel]=apply_delta(state[rel],sections[raw_rel]);assert sha(state[rel])==rec['after_sha256'],raw_rel
            results.append({'patch':p.name,'file':raw_rel,'canonical_git_file':rel,'before_sha256':rec['before_sha256'],'after_sha256':rec['after_sha256']})
    if args.restore_clean:
        git = ['git', '-C', str(SRC)]
        if subprocess.check_output(git + ['status', '--porcelain', '--untracked-files=all']):
            raise SystemExit('Restore requires an unmodified IX-Ray checkout')
        for rel in state:
            path = SRC / rel
            if not path.resolve().is_relative_to(SRC.resolve()) or path.is_symlink():
                raise SystemExit(f'Unsafe source path: {rel}')
            if rel not in tree and path.exists():
                raise SystemExit(f'New file already exists: {rel}')
        for rel, content in state.items():
            path = SRC / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    for rel,b in state.items():assert (SRC/rel).read_bytes()==b,rel
    print(json.dumps({'status':'verified','source_commit':BASE,'patch_count':len(ORDER),'source_file_count':len(state),'steps':results},indent=2))
if __name__=='__main__':main()
