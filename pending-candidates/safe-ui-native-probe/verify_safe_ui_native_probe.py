#!/usr/bin/env python3
"""Read-only plan/token renderer and temporary exact binder replay; no live installation."""
from pathlib import Path
import argparse,ctypes,hashlib,json,re,subprocess,tempfile,xml.etree.ElementTree as ET
D=Path(__file__).resolve().parent;R=D.parent.parent;M=json.loads((D/'SAFE_UI_NATIVE_PROBE.json').read_text());H=lambda x:hashlib.sha256(x).hexdigest()
def render_module(appdata_alias,tag):
    assert re.fullmatch(r'_appdata_ixray_[A-Za-z0-9_]{1,60}',appdata_alias)
    assert re.fullmatch(r'[A-Za-z0-9_]{1,40}',tag)
    s=(D/M['module_relative']).read_bytes();assert H(s)==M['module_template_sha256']
    for old,new in ((b'__OP22_APPDATA_ALIAS__',appdata_alias.encode()),(b'__OP22_TAG__',tag.encode())):
        assert s.count(old)==1;s=s.replace(old,new,1)
    assert b'__OP22_' not in s
    return s

def syntax(script,name):
    dll=ctypes.CDLL(str(R/'.local/build/Engine-x64-Windows/bin/RelWithDebInfo/lua51.dll'));P=ctypes.c_void_p
    for n,args,res in [('luaL_newstate',[],P),('luaL_loadbuffer',[P,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p],ctypes.c_int),('lua_tolstring',[P,ctypes.c_int,ctypes.POINTER(ctypes.c_size_t)],ctypes.c_char_p),('lua_close',[P],None)]: f=getattr(dll,n);f.argtypes=args;f.restype=res
    L=dll.luaL_newstate();assert L
    try: assert dll.luaL_loadbuffer(L,script,len(script),name.encode())==0,dll.lua_tolstring(L,-1,None)
    finally:dll.lua_close(L)

def verify(appdata_alias,tag):
    module=render_module(appdata_alias,tag);syntax(module,'@safe-ui-probe')
    assert not re.search(rb'\b(?:give_info|disable_info|got_item|lost_item|create|release|transfer_item|save_game|start_stop_menu|GetHolder|db\.actor|alife\(|get_console|execute)\s*\(',module), 'unexpected gameplay API'
    assert b'hud:AddDialogToRender(root)' in module and b'h:RemoveDialogToRender(root)' in module and b'root:Enable(false)' in module
    source=Path(M['source_script_alias'])/'binders/bind_actor.script';before=source.read_bytes();assert H(before)==M['binder_before_sha256'];patch=D/'op22-test-safe-ui-native-binder.patch';assert H(patch.read_bytes())==M['binder_patch_sha256']
    with tempfile.TemporaryDirectory(prefix='op22-safe-ui-probe-') as name:
        t=Path(name);p=t/M['binder_file'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(before)
        def apply(*args):subprocess.run([r'C:\Program Files\Git\cmd\git.exe','apply','--whitespace=nowarn',*args,str(patch)],cwd=t,check=True)
        apply('--check');apply();after=p.read_bytes();assert H(after)==M['binder_after_sha256'];syntax(after,'@actual-isolated-binder');assert after.count(b'op22_safe_ui_native_probe.tick(self.object)')==1 and after.count(b'op22_safe_ui_native_probe.stop("actor_net_destroy")')==1
        apply('--reverse','--check');apply('--reverse');assert p.read_bytes()==before and source.read_bytes()==before
    root=source.parent.parent.parent;xml=root/'_op22_wave21_candidate_configs_a05'/M['config_xml'];raw=xml.read_bytes();assert H(raw)==M['config_xml_sha256'];tree=ET.fromstring(raw.decode('cp1251'))
    bg=tree.find('storage_inv/background_frame');assert bg is not None
    ls=bg.find('list');pb=bg.find('frame_filling');assert ls.attrib['height']=='664' and ls.attrib['item_height']=='19';assert pb.attrib['min']=='0' and pb.attrib['max']=='0'
    print(json.dumps({'status':'PASS_OFFLINE_ONLY','appdata_alias':appdata_alias,'tag':tag,'binder_before':M['binder_before_sha256'],'binder_after':M['binder_after_sha256'],'rendered_module_sha256':H(module),'module_bytes':len(module),'xml_sha256':M['config_xml_sha256'],'real_native_runtime':'pending','genuine_safe':'pending','next':'stage only into fresh authorized alias; no actual gamedata edits'},indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--appdata-alias',default='_appdata_ixray_safe_ui_fixture_test');p.add_argument('--tag',default='offline_check');a=p.parse_args();verify(a.appdata_alias,a.tag)
