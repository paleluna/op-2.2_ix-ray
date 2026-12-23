#!/usr/bin/env python3
"""Pure staged candidate checks. No file modifications, game/build/real FS calls.
Native semantics only model-tested; UI code actually executed in a fake Lua FS.
"""
from pathlib import Path
import argparse,ctypes,hashlib,json,re,xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
MOCK=r"""
-- Disable real external Lua capabilities; all FS and UI operations below are mocks.
io=nil;os=nil;package=nil;require=nil;dofile=nil;loadfile=nil;debug=nil
function class(name) return function(base) _G[name]={} end end
CUIListItemEx={};CUIScriptWnd={}
function save_extension() return ".scop" end
FS={FS_ListFiles=1,FS_RootOnly=2,FS_sort_by_modif_down=3}
function bit_or(a,b) return a+b end
function translate(s) return s end
function old_user_name() return "fake" end
local files={"sample.scop","legacy.sav","sample.dds","unknown.scop","invalid.scop"}
local deleted={};local seen_masks={};local committed={};local list_freed=false
local function listing(mask)
    local out={}
    for _,name in ipairs(files) do
        if (mask=="*.scop" and string.sub(name,-5)==".scop") or mask==name then
            local obj={name=name}
            function obj:NameFull() return self.name end
            function obj:ModifDigitOnly() return "20.12.2026 10:00:00" end
            function obj:Size() return 100 end
            table.insert(out,obj)
        end
    end
    local list={items=out}
    function list:Size() return #self.items end
    function list:GetAt(i) return self.items[i+1] end
    function list:Sort() end
    function list:Free() list_freed=true end
    return list
end
local fake={}
function fake:file_list_open_ex(path, flags, mask)
    assert(path=="$game_saves$");table.insert(seen_masks,mask);return listing(mask)
end
function fake:file_list_open(path, flags) return listing("*.scop") end
function fake:exist(path,name)
    assert(path=="$game_saves$")
    for _,f in ipairs(files) do if name==f then return {} end end
end
function fake:file_delete(path,name)
    assert(path=="$game_saves$");table.insert(deleted,name)
end
function getFS() return fake end
local wrap_count=0;db={};local known=true;local unknown=nil;local has_dev_mode=true;local native_error=false
function valid_saved_game(fname) return fname~="invalid" end
function CSavedGameWrapper(fname)
    wrap_count=wrap_count+1
    assert(fname=="sample" or fname=="unknown")
    local flag=known;if fname=="unknown" then flag=nil end
    local object={game_time=function()return {get_table=function()return {day=5,month=3,year=2012,hour=6,min=7}end}end,
        level_name=function()return "l01_escape"end,actor_health=function()return 0.75 end}
    if has_dev_mode then object.dev_mode=function()if native_error then error("native metadata failure")end;return flag end end
    return object
end
string.clear=function(s)return s end;string.trim=function(s)return s end
"""
TESTS=r"""
local a={names={}}
function a:AddItemToList(name,date) table.insert(self.names,name) end
load_dialog.FillList(a)
assert(#a.names==3 and a.names[1]=="sample" and a.names[2]=="unknown" and a.names[3]=="invalid")
assert(seen_masks[#seen_masks]=="*.scop")
local t=file_data("sample");assert(db.dev_mode==true and string.find(t,"ui_save_dev_mode",1,true))
known=false;t=file_data("sample");assert(db.dev_mode==false and not string.find(t,"ui_save_dev_mode",1,true))
t=file_data("unknown");assert(db.dev_mode==nil and string.find(t,"ui_save_dev_mode_unknown",1,true))
known=true;has_dev_mode=false;db.dev_mode=true;t=file_data("sample");assert(db.dev_mode==nil and string.find(t,"ui_save_dev_mode_unknown",1,true),"old wrapper missing dev_mode should be unknown")
has_dev_mode=true;native_error=true;local ok,why=pcall(function()file_data("sample")end);assert(not ok and string.find(why,"native metadata failure",1,true),"native method errors must stay visible");native_error=false
local prior=wrap_count;t=file_data("invalid");assert(t=="ui_load_metadata_invalid" and wrap_count==prior and db.dev_mode==nil)
assert(file_data("legacy")=="no file data","legacy .sav must not be mistaken for IX-Ray save")
delete_save_game("sample")
assert(deleted[1]=="sample.scop" and deleted[2]=="sample.dds" and #deleted==2,"delete selects current extent only")
ui_load_dialog={saved_games_limit_set_error=saved_games_limit_set_error}
local b={names={}}
function b:AddItemToList(name,date)table.insert(self.names,name)end
save_dialog.FillList(b)
assert(#b.names==3 and b.names[1]=="sample" and seen_masks[#seen_masks]=="*.scop")
local msg,entered,save_called=nil,"sample",nil
local dialog={message_box={Init=function(self,id)msg=id end},owner={Show=function()end}}
function dialog:GetFrameWindow()return {}end
function dialog:GetEditBox()return {GetText=function()return entered end}end
function dialog:GetHolder()return {start_stop_menu=function()end}end
function dialog:SaveFile(name)save_called=name end
save_dialog.OnButton_ok_clicked(dialog)
assert(dialog.mbox_mode==1 and msg=="message_box_file_already_exist" and not save_called and list_freed)
entered="fresh";save_dialog.OnButton_ok_clicked(dialog);assert(save_called=="fresh")
"""

def check_lua(dll_path,load_source,save_source):
    dll=ctypes.CDLL(str(dll_path));P=ctypes.c_void_p
    for n,args,restype in [('luaL_newstate',[],P),('luaL_openlibs',[P],None),('luaL_loadbuffer',[P,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p],ctypes.c_int),('lua_pcall',[P,ctypes.c_int,ctypes.c_int,ctypes.c_int],ctypes.c_int),('lua_tolstring',[P,ctypes.c_int,ctypes.POINTER(ctypes.c_size_t)],ctypes.c_char_p),('lua_close',[P],None)]:
        f=getattr(dll,n);f.argtypes=args;f.restype=restype
    state=dll.luaL_newstate();assert state
    try:
        dll.luaL_openlibs(state)
        # Same chunk keeps mock state in lexical locals; only mocked FS/UI touched.
        merged=MOCK.encode()+b'\n'+load_source+b'\n'+save_source+b'\n'+TESTS.encode()
        assert dll.luaL_loadbuffer(state,merged,len(merged),b'@save_ui_mock')==0, dll.lua_tolstring(state,-1,None)
        assert dll.lua_pcall(state,0,0,0)==0,dll.lua_tolstring(state,-1,None)
    finally:dll.lua_close(state)


def native_model_tests():
    def read(data):
        if data is None or len(data)<2 or not 1<=data[0]<=3:return None
        return data[1]!=0
    for data,expected in [(None,None),(b'',None),(b'\x01',None),(b'\x00\x01',None),(b'\x04\x00',None),(b'\x01\x00',False),(b'\x01\x01',True),(b'\x02\x00op\x00',False),(b'\x03\x02op\x00time\x00',True)]:assert read(data) is expected
    def merged(prior,current):
        if current is True:return True
        if current is None and prior is not True:return None
        return prior
    for prior,current,result in [(False,False,False),(False,True,True),(True,False,True),(None,False,None),(None,True,True),(None,None,None),(False,None,None),(True,None,True),(True,True,True)]:assert merged(prior,current) is result



def sha(data): return hashlib.sha256(data).hexdigest()


def require(ok,message):
    if not ok: raise ValueError(message)


def apply_in_memory(source, hunks):
    """Strict byte-for-byte unified patch application, no filesystem writes."""
    lines=source.splitlines(keepends=True);result=[];cursor=0
    for header,body in hunks:
        m=re.fullmatch(rb'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@[^\r\n]*[\r\n]*',header)
        require(m is not None,'unrecognized patch hunk')
        start=int(m[1]);old_len=int(m[2] or 1);new_len=int(m[4] or 1)
        start=start if old_len==0 else start-1
        require(cursor<=start<=len(lines),'invalid patch hunk location')
        result.extend(lines[cursor:start]);cursor=start;old_count=new_count=0
        for line in body:
            op,content=line[:1],line[1:]
            require(op in (b' ',b'+',b'-'),'unsupported patch line')
            if op!=b'+':
                require(cursor<len(lines) and lines[cursor]==content,'patch preimage differs at line '+str(cursor+1))
                cursor+=1;old_count+=1
            if op!=b'-':result.append(content);new_count+=1
        require(old_count==old_len and new_count==new_len,'patch hunk length mismatch')
    result.extend(lines[cursor:]);return b''.join(result)


def split_patch(patch):
    files={};name=None;hunks=[];current=None;lines=patch.splitlines(keepends=True);i=0
    while i<len(lines):
        line=lines[i]
        if line.startswith(b'--- a/'):
            name=line[6:].strip().decode('ascii');require(name not in files,'duplicate patch target')
            i+=1;require(i<len(lines) and lines[i].startswith(b'+++ b/') and lines[i][6:].strip().decode('ascii')==name,'patch target mismatch')
            hunks=[];files[name]=hunks;current=None
        elif line.startswith(b'@@ '):
            require(name is not None,'hunk before path');current=(line,[]);hunks.append(current)
        else:
            require(current is not None,'unrecognized patch row');current[1].append(line)
        i+=1
    return files


def verify_patch(root, patch_path, manifest_path):
    manifest=json.loads(manifest_path.read_text(encoding='utf-8'))
    patch=patch_path.read_bytes();require(sha(patch)==manifest['patch_sha256'],'patch SHA mismatch')
    targets=split_patch(patch);rows=manifest['files'];require(set(targets)=={r['file'] for r in rows},'manifest/patch targets mismatch')
    result={}
    for r in rows:
        path=(root/r['file']).resolve(strict=True);require(path.is_relative_to(root),'unsafe target path')
        src=path.read_bytes();digest=sha(src)
        if digest==r['before_sha256']:
            data=apply_in_memory(src,targets[r['file']]);status='replayed in RAM'
        elif digest==r['after_sha256']:
            data=src;status='already applied, read only'
        else:raise ValueError('Unrecognized pre/post image: '+r['file'])
        require(sha(data)==r['after_sha256'],'candidate SHA mismatch: '+r['file'])
        require(sha(path.read_bytes())==digest,'source mutated during test')
        result[r['file']]=data;print('verified',r['file'],status)
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--engine-source',type=Path);a=p.parse_args();dev=a.game_root.resolve(strict=True)
    require(dev.name.casefold().endswith(' dev'),'DEV only')
    patches=ROOT/'patches'
    data=verify_patch(dev,patches/'op22-gamedata-save-ui.patch',patches/'GAMEDATA_SAVE_UI_METADATA.json')
    for name,value in data.items():
        if name.endswith('.script'):require(not re.search(rb'\.sav\b',value),'legacy extension remains: '+name)
    if a.engine_source:
        verify_patch(a.engine_source.resolve(strict=True),patches/'op22-native-save-ui-metadata.patch',patches/'NATIVE_SAVE_UI_METADATA.json')
    else:
        m=json.loads((patches/'NATIVE_SAVE_UI_METADATA.json').read_text(encoding='utf-8'))
        require(sha((patches/'op22-native-save-ui-metadata.patch').read_bytes())==m['patch_sha256'],'native patch SHA mismatch')
    check_lua(dev/'bin/xrLua.dll',data['gamedata/scripts/ui/ui_load_dialog.script'],data['gamedata/scripts/ui/ui_save_dialog.script'])
    tree=ET.fromstring(data['gamedata/configs/text/ui.xml'])
    for key in ('ui_save_dev_mode_unknown','ui_load_metadata_invalid'):
        nodes=tree.findall(f'.//string[@id="{key}"]');require(len(nodes)==1,'translation missing/duplicated')
        require(all(nodes[0].find(k) is not None for k in ('rus','eng','ukr','fra','pln')),'translation languages missing')
    native_model_tests()
    print('PASS: hash-checked in-memory patch replay (no full game files tracked), actual Lua mocked UI, XML, 18 native metadata model cases. No game/build/file mutations.')
if __name__=='__main__':main()
