#!/usr/bin/env python3
"""Read only original OP archive records for original money unpack-all close behavior."""
from pathlib import Path
import sys,hashlib,json,re
repo,orig,dev=map(Path,sys.argv[1:4])
parser=repo/'compatibility-audit/original-actor-health/read_original_archive.py'
env={'__name__':'archive_reader'};exec(compile(parser.read_text(encoding='utf-8').split("\nwant=['spawns/all.spawn'")[0],str(parser),'exec'),env)
wanted=('scripts/zvuki.script','scripts/callbacks/callback_ui.script')
found={}
for name in ('gamedata.db_bdata_0','gamedata.dbz_patch'):
 path=orig/name
 rows,mode,hs=env['index'](path)
 for key in wanted:
  if key not in rows:continue
  record=rows[key];data=env['extract'](path,record);devdata=(dev/'gamedata'/key).read_bytes()
  def body(b,fn):return re.search(rb'(?ms)^function '+fn+rb'\([^\n]*\n.*?^end\r?$',b).group(0).replace(b'\r\n',b'\n')
  if key.endswith('zvuki.script'):
   fun=body(data,b'use_snd');current=body(devdata,b'use_snd')
   assert b'if has_info("ui_inventory") then' in fun and b'level.start_stop_menu(level.main_input_receiver(), true)'in fun
   money=next(x for x in data.splitlines() if re.match(rb'\s*money_loot\s*=',x))
   dev_money=next(x for x in devdata.splitlines()if re.match(rb'\s*money_loot\s*=',x))
   assert money==dev_money
   assert fun==current
   relevant={'original_close_function_sha256':hashlib.sha256(fun).hexdigest(),'active_dev_function_exact':True,'money_sound_mapping_exact':True}
  else:
   allfn=body(data,b'unpack_all_money');singlefn=body(data,b'unpack_single_money')
   allcur=body(devdata,b'unpack_all_money');singlecur=body(devdata,b'unpack_single_money')
   assert allfn.count(b'zvuki.use_snd(clicked_object)')==allcur.count(b'zvuki.use_snd(clicked_object)')==2 and b'zvuki.use_snd' not in singlefn and b'zvuki.use_snd' not in singlecur
   relevant={'original_all_sound_calls':2,'dev_all_sound_calls':2,'original_single_sound_calls':0,'dev_single_sound_calls':0}
  real,comp,crc,offset=record
  found[key]={'archive':name,'record':key,'offset':offset,'bytes':real,'crc32':f'{crc:08x}','sha256':hashlib.sha256(data).hexdigest(),'active_dev_sha256':hashlib.sha256(devdata).hexdigest(),'whole_file_byte_exact':data==devdata,**relevant}
assert set(found)==set(wanted)
print(json.dumps(found,indent=2))

