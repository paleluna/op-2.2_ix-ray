#!/usr/bin/env python3
'''Read-only exact patch replay, actual Lua mock, synthetic native algorithm model. No real saves.''' 
from pathlib import Path
import argparse,ctypes,hashlib,json,re,struct
ROOT=Path(__file__).resolve().parents[1]

def sha(x):return hashlib.sha256(x).hexdigest()

def replay(before,patch):
    lines=before.splitlines(keepends=True);rows=patch.splitlines(keepends=True);result=[];cursor=0;i=2
    assert rows[0].startswith(b'--- a/') and rows[1].startswith(b'+++ b/')
    while i<len(rows):
        m=re.fullmatch(rb'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@[^\r\n]*[\r\n]*',rows[i]);assert m;n=int(m[2] or 1);start=int(m[1])-(1 if n else 0);expected=int(m[4] or 1);assert cursor<=start<=len(lines);result.extend(lines[cursor:start]);cursor=start;i+=1;x=y=0
        while i<len(rows) and not rows[i].startswith(b'@@ '):
            op,d=rows[i][:1],rows[i][1:];assert op in (b' ',b'+',b'-')
            if op!=b'+':assert lines[cursor]==d;cursor+=1;x+=1
            if op!=b'-':result.append(d);y+=1
            i+=1
        assert x==n and y==expected
    return b''.join(result+lines[cursor:])

def verify(source_root,patch_name,manifest_name):
    p=ROOT/'patches'/patch_name;m=json.loads((ROOT/'patches'/manifest_name).read_text(encoding='utf-8'));patch=p.read_bytes();assert sha(patch)==m['patch_sha256'];row=m['files'][0]
    path=(source_root/row['file']).resolve(strict=True);assert path.is_relative_to(source_root);before=path.read_bytes();digest=sha(before)
    if digest==row['before_sha256']:after=replay(before,patch)
    elif digest==row['after_sha256']:after=before
    else:raise ValueError('unexpected source SHA: '+row['file'])
    assert sha(after)==row['after_sha256'] and sha(path.read_bytes())==digest
    return after,patch

MOCK=r'''
-- No actual OS, IO, source deletion, or file-loading capabilities.
io=nil;os=nil;package=nil;require=nil;dofile=nil;loadfile=nil;debug=nil
local fs={};local messages={};local calls={};local return_value="День 3. Автосейв Кордон - Свалка (2).scop"
function getFS()return fs end
function save_extension()return ".scop"end
function old_user_name()return "Игрок"end
function translate(s)
    if s=="ui_autosave_day" then return "День" end
    if s=="ui_autosave" then return "Автосейв" end
    return s
end
game={days=function()return 2 end}
string.clear=function(s)return s end
function log(fmt,msg)messages[#messages+1]=msg and string.format(fmt,msg) or fmt end
function fs:op22_archive_autosave(source,base,ext)
    assert(source=="Игрок_autosave.scop" and base=="День 3. Автосейв Кордон - Свалка" and ext==".scop","encoded component mismatch")
    calls[#calls+1]={source,base,ext};return return_value
end
function fs:file_copy()error("unsafe legacy copy")end
function fs:file_delete()error("source deletion forbidden")end
function fs:file_rename()error("unsafe FS rename")end
'''
TEST=r'''
local ok,name=copy_autosave("Кордон","Свалка");assert(ok and name==return_value and #calls==1 and messages[#messages]:find("original retained",1,true))
return_value="";assert(not copy_autosave("Кордон","Свалка") and #calls==2)
local native=fs.op22_archive_autosave;fs.op22_archive_autosave=nil;assert(not copy_autosave("Кордон","Свалка") and #calls==2 and messages[#messages]:find("unavailable",1,true))
fs.op22_archive_autosave=native;local ext=save_extension;save_extension=nil;assert(not copy_autosave("Кордон","Свалка") and #calls==2);save_extension=function()return nil end;assert(not copy_autosave("Кордон","Свалка") and #calls==2);save_extension=ext
fs.op22_archive_autosave=function()error("native defect visible")end;local ok,why=pcall(function()copy_autosave("Кордон","Свалка")end);assert(not ok and why:find("native defect visible",1,true))
'''

def mock_lua(candidate,dll_path):
    dll=ctypes.CDLL(str(dll_path));P=ctypes.c_void_p
    for n,args,restype in [('luaL_newstate',[],P),('luaL_openlibs',[P],None),('luaL_loadbuffer',[P,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p],ctypes.c_int),('lua_pcall',[P,ctypes.c_int,ctypes.c_int,ctypes.c_int],ctypes.c_int),('lua_tolstring',[P,ctypes.c_int,ctypes.POINTER(ctypes.c_size_t)],ctypes.c_char_p),('lua_close',[P],None)]:f=getattr(dll,n);f.argtypes=args;f.restype=restype
    state=dll.luaL_newstate();assert state
    try:
        dll.luaL_openlibs(state);src=MOCK.encode('utf-8')+b'\n'+candidate+b'\n'+TEST.encode('utf-8');result=dll.luaL_loadbuffer(state,src,len(src),b'@safe_autosave_native_mock');assert result==0,dll.lua_tolstring(state,-1,None);result=dll.lua_pcall(state,0,0,0);assert result==0,dll.lua_tolstring(state,-1,None)
    finally:dll.lua_close(state)

def model_tests():
    source='source.scop';base='архив';extension='.scop';payload=struct.pack('<III',0xffffffff,6,100000)+b'\0\xffabc'*20000
    def header(data):
        return len(data)>12 and struct.unpack_from('<III',data)[0:2]==(0xffffffff,6) and struct.unpack_from('<I',data,8)[0]>0
    # Reference policy only; C++ is not executed by this fixture.
    def archive(files,fault=None):
        if source not in files or not header(files[source]):return None
        temp=None
        for i in range(1,65):
            dest=base+('' if i==1 else f' ({i})')+extension
            if dest in files and header(files[dest]) and files[dest]==files[source]:return dest
            if dest in files:continue
            if temp is None:
                for t in range(1,17):
                    cand=base+f'.op22-copy-{t}'
                    if cand in files:continue
                    if fault=='copy_fail':files[cand]=b'partial';return None
                    files[cand]=files[source];temp=cand;break
                if temp is None:return None
                if fault=='corrupt_temp':files[temp]=b'X'+files[temp][1:]
                if not header(files[temp]) or files[temp]!=files[source]:return None
            if fault=='race':files[dest]=b'EXTERNAL';fault=None;continue
            if fault=='publish_fail':continue
            assert dest not in files;files[dest]=files.pop(temp)
            if fault=='source_changed':files[source]=b'new source'
            return dest if header(files[dest]) and files[dest]==files[source] else None
        return None
    for fault in (None,'copy_fail','corrupt_temp','race','publish_fail','source_changed'):
        files={source:payload};dest=archive(files,fault)
        assert source in files
        if fault is None:assert dest==base+extension and files[dest]==payload and files[source]==payload
        elif fault=='race':assert dest==base+' (2)'+extension and files[base+extension]==b'EXTERNAL' and files[dest]==payload
        elif fault=='source_changed':assert dest is None and files[source]==b'new source' and files[base+extension]==payload
        else:assert dest is None and files[source]==payload and not any(k.endswith(extension) and k!=source for k in files)
    files={source:payload,base+extension:b'Z'+payload[1:]};old=files[base+extension];dest=archive(files);assert dest==base+' (2)'+extension and files[base+extension]==old and files[source]==payload
    files={source:payload,base+extension:payload};assert archive(files)==base+extension and len(files)==2
    files={source:payload,base+'.op22-copy-1':b'OTHER TEMP'};dest=archive(files);assert files[base+'.op22-copy-1']==b'OTHER TEMP' and files[dest]==payload and files[source]==payload
    files={};assert archive(files) is None and files=={}
    files={source:b''};assert archive(files) is None and files[source]==b''
    for wrong in (struct.pack('<III',0xffffffff,16,1)+b'x', struct.pack('<III',0xffffffff,6,0)+b'x', struct.pack('<III',0xffffffff,6,1)):
        files={source:wrong};assert archive(files) is None and files=={source:wrong}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);p.add_argument('--engine-source',required=True,type=Path);p.add_argument('--lua-dll',required=True,type=Path);a=p.parse_args();dev=a.game_root.resolve(strict=True);assert dev.name.casefold().endswith(' dev')
    script,_=verify(dev,'op22-gamedata-safe-autosave-archive.patch','GAMEDATA_SAFE_AUTOSAVE_ARCHIVE.json');cpp,patch=verify(a.engine_source.resolve(strict=True),'op22-native-safe-autosave-archive.patch','NATIVE_SAFE_AUTOSAVE_ARCHIVE.json')
    added=b'\n'.join(l[1:] for l in patch.splitlines() if l.startswith(b'+') and not l.startswith(b'+++'))
    assert b'CopyFileW(source.c_str(), candidate.c_str(), TRUE)' in added and b'MoveFileExW(temporary.c_str(), destination.c_str(), MOVEFILE_WRITE_THROUGH)' in added
    assert not re.search(rb'\b(?:DeleteFileW|file_delete|std::filesystem::remove)\s*\(',added)
    assert b'Platform::ANSI_TO_TCHAR_U8(root)' in added and b'Platform::ANSI_TO_TCHAR_U8(archive_base)' in added
    assert b'header[1] == ALIFE_VERSION' in added and b'op22_current_save_header(temporary)' in added
    mock_lua(script,a.lua_dll.resolve(strict=True));model_tests();print('PASS: exact native/Lua patches replayed in memory; actual Lua Unicode caller/missing API/visible error mocks; 14 native reference-model cases; no real saves accessed and no game/build.')
if __name__=='__main__':main()
