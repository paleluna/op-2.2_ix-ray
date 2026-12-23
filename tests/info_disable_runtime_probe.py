#!/usr/bin/env python3
"""Install the agent's isolated infoportion-disable regression fixture in DEV only."""
from pathlib import Path
import argparse,json,os
from ini_string_runtime_probe import atomic,sha,ROOT
BACKUP=ROOT/'.local/info-disable-probe'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'gamedata').is_dir():raise ValueError('dev only')
 scripts=dev/'gamedata/scripts';module=(scripts/'op22_info_disable_probe.script').resolve();assert module.is_relative_to(scripts.resolve());meta=BACKUP/'hashes.json'
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8'))
  if m.get('game_root') and Path(m['game_root']).resolve()!=dev:raise ValueError('probe belongs to a different dev root')
  restore_plan=[]
  for rec in m['files']:
   path=(dev/rec['file']).resolve(strict=True);assert path.is_relative_to(dev/'gamedata');old=(BACKUP/path.name).read_bytes();assert sha(old)==rec['before'];assert sha(path.read_bytes()) in (rec['after'],rec['before']);restore_plan.append((path,old))
  if module.exists():assert sha(module.read_bytes())==m['module_sha256']
  for path,old in restore_plan:
   atomic(path,old);assert path.read_bytes()==old
  if module.exists():module.unlink()
  print('Info-disable fixture removed, original hashes verified');return
 assert not module.exists();BACKUP.mkdir(parents=True,exist_ok=True);records=[];changes=[]
 for rel in ('gamedata/configs/gameplay/info_new.xml','gamedata/scripts/binders/bind_actor.script'):
  path=(dev/rel).resolve(strict=True);assert path.is_relative_to(dev/'gamedata');old=path.read_bytes();nl=b'\r\n' if b'\r\n' in old else b'\n'
  if path.suffix=='.xml':
   anchor=b'</game_information_portions>';assert old.count(anchor)==1 and b'op22_ixray_probe_info_disable_20261223' not in old;new=old.replace(anchor,b'\t<info_portion id="op22_ixray_probe_info_disable_20261223"/>'+nl+anchor,1)
  else:
   anchor=b'\tamk.oau_watchdog = 0'+nl+b'\tamk.oau_reason=""'+nl+b'end';assert old.count(anchor)==1;new=old.replace(anchor,anchor[:-3]+b'\top22_info_disable_probe.tick(self.object)'+nl+b'end',1)
  back=BACKUP/path.name;assert not back.exists() or back.read_bytes()==old;back.write_bytes(old);records.append({'file':rel,'before':sha(old),'after':sha(new)});changes.append((path,new))
 source=(ROOT/'tests/fixtures/op22_info_disable_probe.script').read_bytes();meta.write_text(json.dumps({'game_root':str(dev),'files':records,'module_sha256':sha(source)},indent=2)+'\n',encoding='utf-8');atomic(module,source)
 for path,b in changes:atomic(path,b)
 print('Info-disable fixture installed')
if __name__=='__main__':main()
