#!/usr/bin/env python3
"""Disposable DEV-only actual IX encyclopedia article save/load test with unique fixture."""
import argparse,json,re,pathlib,time
from gbox_persistence_probe import atomic,sha,syntax_check,require,repo_root

def cas(path,before,new):
 for attempt in range(4):
  require(path.read_bytes()==before,'concurrent binder change')
  try:atomic(path,new);return
  except PermissionError:
   if attempt==3:raise
   time.sleep(1)

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=pathlib.Path);p.add_argument('--tag',required=True);p.add_argument('--save',required=True);p.add_argument('--mode',choices=('create','load'),required=True);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only');require(re.fullmatch(r'[A-Za-z0-9_-]{1,60}',a.tag),'unsafe tag');require(re.fullmatch(r'op22_article_[A-Za-z0-9_-]{1,60}',a.save),'unique article fixture name required');r=repo_root();path=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True);require(path.is_relative_to(dev/'gamedata'),'unsafe binder path');save=(dev/'_appdata_ixray_/savedgames'/(a.save+'.scop')).resolve();require(save.is_relative_to((dev/'_appdata_ixray_/savedgames').resolve()),'unsafe save path');base=r/'.local/article-runtime-probe'/a.tag/a.mode;meta=base/'meta.json';old=base/'bind_actor.script';current=path.read_bytes()
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8')); original=old.read_bytes();require(m['path']==str(path) and sha(original)==m['before'] and sha(current) in (m['before'],m['after']),'restore hash conflict');cas(path,current,original);require(path.read_bytes()==original,'restore failed');
  if m.get('input_sha'):require(sha(save.read_bytes())==m['input_sha'],'input save changed')
  print('Article test restored original binder SHA',m['before']);return
 logfile=f'_appdata_ixray_/op22_article_{a.tag}_{a.mode}.probe';require(not (dev/logfile).exists() and not base.exists(),'tag already used');require((not save.exists()) if a.mode=='create' else save.is_file(),'fresh output or existing test input required');require(all(x not in current for x in (b'__op22_p_',b'__op22_key_probe_tick',b'op22_actor_events_runtime_probe',b'__op22_chrdiag',b'__op22_suite_tick',b'__op22_article_tick')),'foreign probe active');nl=b'\r\n' if b'\r\n' in current else b'\n';source=(r/'tests/fixtures/op22_article_runtime_fixture.lua').read_text(encoding='ascii');head=r"""local function __op22_article_mark(s)
 local f=assert(io.open("@@LOG@@","ab"));f:write(tostring(s).."\n");f:close()
end
local function __op22_article_fixture()
 local function log(s) __op22_article_mark(s) end
@@SOURCE@@
end
local __op22_article_count,__op22_article_state=0,0
local function __op22_article_tick(actor)
 __op22_article_count=__op22_article_count+1
 if __op22_article_count==1 then __op22_article_mark("FIRST_ACTOR_UPDATE") end
 if __op22_article_count>=100 and __op22_article_state==0 then
   __op22_article_state=1
   local p=__op22_article_fixture()
   if @@CREATE@@ then
     __op22_article_mark("PREPARE benign article")
     assert(p.prepare(actor,"DISPOSABLE_IX_WORLD"))
     __op22_article_mark("ARTICLE_CREATE_READBACK_PASS priorities 0,1,2")
     get_console():execute("save @@SAVE@@")
   else
     __op22_article_mark("VERIFY actual loaded article")
     assert(p.verify(actor))
     __op22_article_mark("ARTICLE_RELOAD_PASS priorities 0,1,2")
     __op22_article_state=2
   end
 elseif @@CREATE@@ and __op22_article_state==1 and getFS():exist("$game_saves$","@@SAVE@@"..save_extension()) then
   assert(__op22_article_fixture().verify(actor));__op22_article_state=2
   __op22_article_mark("ARTICLE_REAL_SAVE_PASS")
 end
end
""".replace('@@LOG@@',logfile).replace('@@SOURCE@@',source).replace('@@CREATE@@','true' if a.mode=='create' else 'false').replace('@@SAVE@@',a.save).encode('ascii').replace(b'\n',nl);anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end';require(current.count(anchor)==1,'binder anchor changed');edited=head+current.replace(anchor,anchor[:-3]+b'\t__op22_article_tick(self.object)'+nl+b'end',1);syntax_check(edited,dev/'bin/xrLua.dll');base.mkdir(parents=True,exist_ok=False);old.write_bytes(current);m={'path':str(path),'before':sha(current),'after':sha(edited),'input_sha':sha(save.read_bytes()) if a.mode=='load' else None};meta.write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8');cas(path,current,edited);require(sha(path.read_bytes())==m['after'],'apply failed');print('Article fixture installed; Lua syntax verified')
if __name__=='__main__':main()
