#!/usr/bin/env python3
"""Temporary traceback inside the actual OP visitor; explicitly rethrow error."""
from pathlib import Path
import argparse,json
from ini_string_runtime_probe import atomic,sha,ROOT
BACKUP=ROOT/'.local/inventory-callback-trace-probe'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--game-root',required=True,type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument('--apply',action='store_true');g.add_argument('--restore',action='store_true');a=p.parse_args();dev=a.game_root.resolve(strict=True)
 if not dev.name.casefold().endswith(' dev') or not (dev/'bin_ixray_emptyruck').is_dir():raise ValueError('dev only')
 path=(dev/'gamedata/scripts/op22_compat.script').resolve(strict=True);assert path.is_relative_to(dev/'gamedata');cur=path.read_bytes();old=BACKUP/path.name;meta=BACKUP/'hashes.json'
 if a.restore:
  m=json.loads(meta.read_text(encoding='utf-8'));b=old.read_bytes();assert sha(b)==m['before'] and sha(cur) in (m['after'],m['before']);atomic(path,b);assert path.read_bytes()==b;print('Visitor trace probe restored, hash verified');return
 assert not (dev/'_appdata_ixray_/op22_inventory_callback_trace.log').exists();nl=b'\r\n' if b'\r\n' in cur else b'\n';anchor=b'return owner:iterate_inventory(function(_,item) visitor(item); return false end,owner)';assert cur.count(anchor)==1
 block=br"""return owner:iterate_inventory(function(_,item)
        local ok,err=xpcall(function() visitor(item) end,function(e)
            local msg=debug.traceback(tostring(e),2)
            local f=assert(io.open("_appdata_ixray_/op22_inventory_callback_trace.log","a")); f:write(msg.."\n"); f:close()
            return msg
        end)
        if not ok then error(err,0) end
        return false
    end,owner)"""
 new=cur.replace(anchor,block.replace(b'\n',nl),1);BACKUP.mkdir(parents=True,exist_ok=True);assert not old.exists() or old.read_bytes()==cur;old.write_bytes(cur);meta.write_text(json.dumps({'before':sha(cur),'after':sha(new)},indent=2)+'\n',encoding='utf-8');atomic(path,new);print('Visitor trace probe installed')
if __name__=='__main__':main()
