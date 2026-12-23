#!/usr/bin/env python3
"""Stage OP native combo-arrow atlas correction and six real script custom actions."""
from pathlib import Path
import argparse,hashlib,struct,difflib,importlib.util,json,re,sys,xml.etree.ElementTree as ET
def sha(x):return hashlib.sha256(x).hexdigest()
def req(x,m):
    if not x:raise ValueError(m)
def rep(b,old,new,name):
    req(b.count(old)==1,'anchor mismatch: '+name);return b.replace(old,new,1)
ARROW='gamedata/configs/ui/backend/combobox.xml'
KEYXML='gamedata/configs/ui/ui_keybinding.xml'
KEYLUA='gamedata/scripts/callbacks/key_handlers.script'
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',required=True,type=Path);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--lua-dll',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
    a=p.parse_args();dev=a.game_root.resolve(strict=True);repo=a.repo.resolve(strict=True)
    req(dev.name.casefold().endswith(' dev'),'DEV only');dst=a.output.resolve();req(not dst.exists() and not dst.is_relative_to(dev),'fresh staging only')
    sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
    spec=importlib.util.spec_from_file_location('fixture',repo/'tests/timer_pending_isolated/timer_pending_runtime_fixture_v2.py');h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
    old={rel:(dev/rel).read_bytes() for rel in (ARROW,KEYXML,KEYLUA)}
    atlas=(dev/'gamedata/configs/ui/ui_common.xml').read_bytes()
    req(atlas.count(b'<file_name>ui\\ui_common</file_name>')==1,'actual atlas file')
    shader=(dev/'gamedata/textures/ui/ui_common.dds').read_bytes();req(shader[:4]==b'DDS ','valid DDS')
    height,width=struct.unpack_from('<II',shader,12)
    # Original UI common file includes malformed unrelated old XML token;
    # parse exact individual texture nodes, never rewrite unrelated XML.
    rect={}
    for id in ('ui_cb_button_e','ui_cb_button_h','ui_cb_linetext_e_e','ui_cb_linetext_h_e','ui_checker_e','ui_checker_h','ui_checker_d','ui_checker_t'):
        nod=re.findall(rb'<texture\s+id="'+id.encode()+rb'"[^>]*/>',atlas)
        req(len(nod)==1,'atlas ID absent/ambiguous '+id)
        at=ET.fromstring(nod[0]).attrib
        x,y,w,hh=map(int,(at['x'],at['y'],at['width'],at['height']))
        req(x>=0 and y>=0 and w>0 and hh>0 and x+w<=width and y+hh<=height,'atlas bounds '+id)
        rect[id]=[x,y,w,hh]
    req(rect['ui_cb_button_e']==rect['ui_cb_linetext_e_e']==[186,180,25,23] and rect['ui_cb_button_h']==rect['ui_cb_linetext_h_e']==[277,206,25,23],'original exact corresponding arrows')
    req(all(rect[id][2:]==[30,23] for id in rect if id.startswith('ui_checker_')),'original checkbox glyph dimensions')
    req(b'id="ui_cb_arrow_e"' not in atlas and b'id="ui_cb_arrow_h"' not in atlas,'unexpected stock arrows')
    a1=rep(old[ARROW],b'<arrow>ui_cb_arrow</arrow>',b'<arrow>ui_cb_button</arrow>','actual 25x23 original arrows')
    req(ET.fromstring(a1).findtext('arrow')=='ui_cb_button','new XML')
    source=(repo/'.local/ixray-source/src/xrEngine/xr_level_controller.cpp').read_bytes()
    bindings=(repo/'.local/ixray-source/src/xrGame/key_binding_registrator_script.cpp').read_bytes()
    frame=(repo/'.local/ixray-source/src/xrUI/Widgets/UIComboBox.cpp').read_bytes()
    req(b'xr_strconcat(arrow_e, arrow, "_e")' in frame and b'xr_strconcat(arrow_h, arrow, "_h")' in frame,'native exact suffixes')
    keys=old[KEYXML];lua=old[KEYLUA]
    root=ET.fromstring(keys)
    aliases=[]
    for i in range(6):
        oldname=f'use_user_action{i}';modern=f'custom{i+1}'
        nodes=[n for n in root.iter('command') if n.get('exe')==oldname]
        req(len(nodes)==1,'one old action row '+oldname)
        req(not any(n.get('exe')==modern for n in root.iter('command')),'modern action already shown '+modern)
        req(re.search(rb'\{\s*"'+modern.encode()+rb'"\s*,\s*kCUSTOM'+str(i+1).encode()+rb'\s*,_sp',source),'actual native custom action '+modern)
        req(b'value("kCUSTOM'+str(i+1).encode()+b'"' in bindings,'actual exported custom enum')
        req(lua.count(b'["'+oldname.encode()+b'"]={')==1,'actual original action handler '+oldname)
        keys=rep(keys,b'exe="'+oldname.encode()+b'"',b'exe="'+modern.encode()+b'"','exact XML alias '+oldname)
        aliases.append({'old':oldname,'native':modern,'caption':nodes[0].get('id')})
    nl=b'\r\n' if b'\r\n' in lua else b'\n'
    alias_text=b'-- Existing native IX custom actions execute original OP Lua handlers; no new native actions or fake commands.'+nl+b'local op22_custom_aliases={'+nl+b''.join(b'\t["'+x['native'].encode()+b'"]="'+x['old'].encode()+b'",'+nl for x in aliases)+b'}'+nl+nl
    lua=rep(lua,b'function get_handler_action(action_id)',alias_text+b'function get_handler_action(action_id)','exact custom handler alias')
    lua=rep(lua,b'local handler_action=keys_action[action_name]',b'local handler_action=keys_action[op22_custom_aliases[action_name] or action_name]','exact action lookup')
    h.compile_only(lua,a.lua_dll.resolve(strict=True))
    root2=ET.fromstring(keys)
    for m in aliases:req(sum(n.get('id')==m['caption'] and n.get('exe')==m['native'] for n in root2.iter('command'))==1,'caption or mapping changed')
    new={ARROW:a1,KEYXML:keys,KEYLUA:lua};diff=b'';records=[]
    for rel,b in new.items():
        before=old[rel];d=b''.join(difflib.diff_bytes(difflib.unified_diff,before.splitlines(True),b.splitlines(True),fromfile=('a/'+rel).encode(),tofile=('b/'+rel).encode()))
        req(d and apply_delta(before,d)==b,'exact replay '+rel);diff+=d
        records.append({'file':rel,'before_sha256':sha(before),'after_sha256':sha(b)})
    m={'patch_sha256':sha(diff),'files':records,'scope':'Actual original combo-button atlas IDs mapped to native e/h arrow suffixes. Six legacy OP script-only actions re-bound to existing IX custom1..6 with unchanged original caption and Lua implementation. Remaining unported eleven original actions must display N/A through native guard; no fake native action.','atlas':{'dds_sha256':sha(shader),'size':[width,height],'xml_sha256':sha(atlas),'rectangles':rect},'custom_aliases':aliases}
    dst.mkdir(parents=True)
    (dst/'op22-gamedata-options-native-bindings.patch').write_bytes(diff)
    (dst/'GAMEDATA_OPTIONS_NATIVE_BINDINGS.json').write_text(json.dumps(m,indent=2),encoding='ascii')
    for rel,b in new.items():
        p=dst/'candidate'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
    print(json.dumps(m,indent=2))
if __name__=='__main__':main()
