#!/usr/bin/env python3
"""Temporary passive keyboard export probe; only real inputs count, DEV only."""
import argparse,json,re,pathlib
from gbox_persistence_probe import atomic,sha,syntax_check,require,repo_root

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',type=pathlib.Path,required=True);p.add_argument('--tag',required=True);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True);require(dev.name.casefold().endswith(' dev'),'DEV only');require(re.fullmatch(r'[A-Za-z0-9_-]{1,60}',a.tag),'unsafe tag');r=repo_root();path=(dev/'gamedata/scripts/binders/bind_actor.script').resolve(strict=True);require(path.is_relative_to(dev/'gamedata'),'unsafe binder path');base=r/'.local/keyboard-runtime-probe'/a.tag;meta=base/'meta.json';old=base/'bind_actor.script';current=path.read_bytes()
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8')); original=old.read_bytes();require(m['path']==str(path) and sha(original)==m['before'] and sha(current) in (m['before'],m['after']),'restore hash conflict');atomic(path,original);require(path.read_bytes()==original,'restore failed');print('Keyboard probe restored exact SHA',m['before']);return
 logfile=f'_appdata_ixray_/op22_keyboard_{a.tag}.probe';require(not (dev/logfile).exists() and not base.exists(),'tag already used');require(b'__op22_key_probe_tick' not in current and b'__op22_p_' not in current and b'op22_actor_events_runtime_probe' not in current and b'__op22_chrdiag' not in current,'foreign probe active');nl=b'\r\n' if b'\r\n' in current else b'\n';source=(r/'tests/fixtures/op22_keyboard_passive_probe.lua').read_bytes().decode('ascii');head=r"""local function __op22_key_probe_create()
@@SOURCE@@
end
local __op22_key_probe_state, __op22_key_probe_begin, __op22_key_probe_instance = 0, 0, nil
local function __op22_key_probe_mark(s)
 local f=assert(io.open("@@LOG@@","ab")); f:write(s.."\n"); f:close()
end
local function __op22_key_probe_tick()
 if __op22_key_probe_state==0 then
  __op22_key_probe_state=1
  local ok,err=pcall(function()
   __op22_key_probe_instance=__op22_key_probe_create()
   __op22_key_probe_instance.check_registration()
   __op22_key_probe_mark("REGISTRATION_PASS")
   __op22_key_probe_instance.install_passive_observer()
   __op22_key_probe_begin=time_global()
   __op22_key_probe_state=2
  end)
  if not ok then __op22_key_probe_mark("REGISTRATION_OR_OBSERVER_FAIL "..tostring(err)) end
 elseif __op22_key_probe_state==2 and time_global()-__op22_key_probe_begin>=45000 then
  __op22_key_probe_state=3
  local p=__op22_key_probe_instance
  local ok,pass=pcall(p.finish_passive_observer)
  __op22_key_probe_mark("OBSERVATION "..tostring(ok and pass).." presses="..tostring(p.presses).." releases="..tostring(p.releases).." lookups="..tostring(p.action_lookups))
 end
end
""".replace('@@SOURCE@@',source).replace('@@LOG@@',logfile).encode('ascii').replace(b'\n',nl);anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end';require(current.count(anchor)==1,'binder anchor changed');edited=head+current.replace(anchor,anchor[:-3]+b'\t__op22_key_probe_tick()'+nl+b'end',1);syntax_check(edited,dev/'bin/xrLua.dll');base.mkdir(parents=True,exist_ok=False);old.write_bytes(current);m={'path':str(path),'before':sha(current),'after':sha(edited)};meta.write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8');require(path.read_bytes()==current,'concurrent binder change');atomic(path,edited);require(sha(path.read_bytes())==m['after'],'apply failed');print('Keyboard file marker probe installed; Lua syntax verified')
if __name__=='__main__':main()
