from pathlib import Path
import hashlib,argparse,re,json
H=lambda b:hashlib.sha256(b).hexdigest()
a=argparse.ArgumentParser();a.add_argument('--repo',required=True,type=Path);a.add_argument('--game',required=True,type=Path);x=a.parse_args();g=x.game;r=x.repo
p=g/'bin_decompiled/modules/xrGame.dll/pseudocode.c';b=p.read_bytes();assert H(b)=='5925245a354098fe92a3f2d4ee57c9bfec131a22bf96c402b940a3169f0b39cb';t=b.decode('utf-8',errors='replace')
def f(addr):
 return re.search(r'/\* FUNCTION FUN_'+addr+r' @ '+addr+r' \*/([\s\S]*?)/\* FUNCTION',t)[1]
checks={
 '180033c90':['*param_1 = 0x400;','param_1[1] = 0;'],
 '180033d10':['*param_1 = param_2;','param_1[1] = 0;'],
 '180034c90':['*local_28 = *param_2;','local_28[1] = uVar1;','local_28[8] = 0;'],
 '1805d4a80':['local_48 < 0x400','FUN_18002b4a0(&local_28,&DAT_180d46ec0,local_28,local_24);','FUN_1800345d0(param_1 + 2,local_30);'],
 '1805d4b50':['FUN_1805d4a80(param_1);','*(int *)(param_1 + 0x20) = *(int *)(param_1 + 0x20) + 1','*(undefined4 *)(param_1 + 0x20) = 0;','*(uint *)(param_1 + 0x20) * 4'],
 '1800359b0':['FUN_1805d4b50(param_1,0);'], '1800359d0':['FUN_1805d4b50(param_1,1);'],
 '1805d4840':['FUN_1805d1850()','FUN_180034c90(local_res10,local_res18);','FUN_1805d4a80(uVar2);'],
 '1805d4910':['FUN_1805d1850()','FUN_180034c30(local_res10);','FUN_1805d4a80(uVar2);'],
 '1805d49d0':['FUN_1805d1850()','FUN_180034bd0()','FUN_1805d4a80(uVar2);'],
 '18002b4a0':['(local_44 - local_48) + 1','FUN_18002b670(local_28)','FUN_18002b720(local_28,'],
 '18002b720':['return (ulonglong)local_24 % (ulonglong)param_2;','local_28 / param_2 <= local_24 / param_2'],
 '18002b8b0':['uVar1 ^ uVar1 >> 0xb','(uVar1 & 0x13a58ad) << 7','(uVar1 & 0x1df8c) << 0xf','uVar1 ^ uVar1 >> 0x12'],
 '1805d43a0':['find_chunk(param_2,0xd','IReader::r_stringZ','FUN_1805d4c30(uVar2,param_2);'],
 '1805d4530':['open_chunk(param_2,0xd)','IWriter::w_stringZ','FUN_1805d4ce0'],
 '1805d4c30':['param_1[1] = uVar1;','*param_1 = uVar1;','param_1[8] = uVar1;','FUN_1800345d0(param_1 + 2,&local_14);'],
 '1805d4ce0':['w_u32(param_2,param_1[1]);','w_u32(param_2,*param_1);','w_u32(param_2,param_1[8]);','IWriter::w_u32(param_2,*local_50);']
}
for addr,ls in checks.items():
 s=f(addr)
 for fragment in ls:assert fragment in s,(addr,fragment)
a1=g/'gamedata/scripts/cycle_task.script';a2=g/'gamedata/scripts/treasure.script';assert H(a1.read_bytes())=='15d610056dc553912f8e531570d81c5d425720dd5d0a64fc2fa12e8de7b3f815' and H(a2.read_bytes())=='98886ed9f3d60172396645bcb48d5a5817e877c5c50e4b14416c312d3b1e3661';assert b'queue:get_next()' in a1.read_bytes() and b'pr_queues()' in a1.read_bytes() and b'queue:get_next()' in a2.read_bytes() and b'pr_queues()' in a2.read_bytes();n=(r/'.local/ixray-source/src/xrScripts/script_engine_script.cpp').read_bytes();assert b'def("generate_uuid", &op22_generate_uuid)' in n and b'thread_local std::random_device entropy;' in n
out={'status':'OFFLINE_ORIGINAL_QUEUE_CONTRACT_VERIFIED','original_decompile_sha256':H(b),'exact_function_checks':checks,'script_sources':{'cycle_task.script':H(a1.read_bytes()),'treasure.script':H(a2.read_bytes())},'native_uuid_source_sha256':H(n),'original_saved_chunk':'0xD manager u32 count then each UUID stringZ; per queue min/max/cursor/count/all u32 sequence values','original_shape':'1024 independent uniform inclusive values at constructor; preview cursor unchanged, ordinary read increments cursor then wraps. Same fixed sequence retained and original field/sequence serialized. Original separate MT19937-derived uniform stream. Default0..1024, single max0..max, double inclusive lo..hi.'};print(json.dumps(out,indent=2))
