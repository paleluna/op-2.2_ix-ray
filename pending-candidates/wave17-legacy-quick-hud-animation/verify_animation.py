from pathlib import Path
import hashlib, json, struct, sys, zlib, math, re
R,D,S=map(Path,sys.argv[1:]); sha=lambda b:hashlib.sha256(b).hexdigest(); O=D.parent/'OP-2.2'; mask=0xffffffff
sys.path.insert(0,str(R/'pending-candidates/wave17-legacy-quick-hud-display')); from original_archive_index import index
arc=O/'gamedata.db_adata_0'; mode,rows=index(arc); sz,dsize,crc,off=rows['lanims.xr']; assert (sz,dsize,crc,off)==(6665,6665,0xbfa9bd87,31210937)
with arc.open('rb') as f:f.seek(off);orig=f.read(sz)
asset=(D/'gamedata/lanims.xr').read_bytes(); assert orig==asset and zlib.crc32(asset)==crc and sha(asset)=='79a85350ebf6052c9fb2c6bc5edeaed10b7e5752671eb253a2ab400553c9c063'
def chunks(b):
 pos=0
 while pos<len(b):
  k,n=struct.unpack_from('<II',b,pos);pos+=8;assert pos+n<=len(b);yield k,b[pos:pos+n];pos+=n
 assert pos==len(b)
cl=dict(chunks(asset));assert cl[0]==b'\1\0'; matches=[]
for i,r in chunks(cl[1]):
 sub=dict(chunks(r)); common=sub[1];nz=common.index(b'\0');name=common[:nz];fps,frames=struct.unpack_from('<fI',common,nz+1)
 if name==b'ui_slow_blinking':
  keys=sub[2];n=struct.unpack_from('<I',keys)[0];ks=list(struct.iter_unpack('<II',keys[4:]));assert len(ks)==n; matches.append((i,fps,frames,ks))
assert matches==[(43,30.,30,[(0,0xffffffff),(15,0x647f7f7f),(29,0xffffffff)])]
_,fps,frames,keys=matches[0]
# Model actual asset's alpha keys. Intermediate rounding is left to native
# CLAItem::CalculateBGR, this tests boundaries/phase and the deadline model.
def frame(now):return math.floor((now/1000.)%(frames/fps)*fps)
def sample_key(now):
 f=frame(now);return dict(keys).get(f)
def okay(now,start,dur,same=True):return same and ((now-start)&mask)<=dur
def clamp(ms):return min(8000,max(0,ms))
def sample_tint(base,sample):return (base&0x00ffffff)|(sample&0xff000000)
assert [clamp(n) for n in [-1,0,1,2000,8000,8001]]==[0,0,1,2000,8000,8000]
assert okay(1000,1000,0) and not okay(1001,1000,0)
assert okay(3000,1000,2000) and not okay(3001,1000,2000)
assert okay(9000,1000,8000) and not okay(9001,1000,8000)
# Wrap exact: 0xfffffff0 + 40ms = 24 following wrap.
assert okay(24,0xfffffff0,40) and not okay(25,0xfffffff0,40) and not okay(23,0xfffffff0,40,False)
# Reuse restarts deadline, setting changes do not mutate duration already snapped.
assert not okay(3002,1000,2000) and okay(3002,3000,2000)
# Same absolute time, different actions' starts -> same native sample phase.
assert okay(1500,1000,2000) and okay(1500,1490,2000) and frame(1500)==15 and sample_key(1500)==0x647f7f7f
assert sample_key(1000)==0xffffffff and sample_key(1500)==0x647f7f7f and sample_key(1970)==0xffffffff
assert sample_tint(0xffffffff,0x647f7f7f)==0x64ffffff and sample_tint(0xffff6464,0x647f7f7f)==0x64ff6464
# Verify exact source scope guards and no generated callback/dispatch hook.
post=S/'isolated-postimages/src/xrGame'; a=(post/'ActorInput.cpp').read_bytes(); hud=(post/'ui/UIMainIngameWnd.cpp').read_bytes(); con=(post/'console_commands.cpp').read_bytes();
part=a[a.index(b'bool CActor::Op22UseQuickSlot'):a.index(b'void CActor::ActorQuickSlotUse')]
use_only=part[part.index(b'if (item->Op22UseOnly())'):part.index(b'const shared_str usedSection')]
assert b'Op22Notify' not in use_only and b'op22_notify_quick_use' not in use_only and b'GEG_OP22_PLAYER_ITEM_USE_ONLY' in use_only
assert b'if (used) op22_notify_quick_use' in part and b'inv.GetActiveSlot() == slot || inv.GetNextActiveSlot() == slot' in part
assert b'u32(now - entry.blinkStart) > entry.blinkDuration' in hud and b'curve->CalculateBGR(float(now) / 1000.f, animationFrame)' in hud and b'if (::Op22LegacyQuickSlotsEnabled()) TickOp22QuickHudAnimations();' in hud
assert b'frameTexture->SetTextureColor(animating ? tint : 0xffffffffu)' in hud and b'int g_op22QuickHudAnimTime = 2000;' in hud and b'CMD4(CCC_Integer, "hud_qspanel_anim_time", &g_op22QuickHudAnimTime, 0, 8000);' in con
script=(D/'gamedata/scripts/ui/ui_mm_opt_huds.script').read_bytes(); assert all(x in script for x in [b'SetMaxValue(8000)',b'SetMinValue(0)',b'SetStep(1)'])
print(json.dumps({'status':'source_asset_and_model_verified_not_compiled_not_runtime','source_asset':{'archive':arc.name,'offset':off,'size':sz,'crc32':f'{crc:08x}','sha256':sha(asset),'byte_identical_DEV':True,'curve_index':43,'fps':fps,'frames':frames,'keys':[(i,f'{c:08x}') for i,c in keys]},'original_setting':{'default_ms':2000,'min_ms':0,'max_ms':8000,'slider_step_ms':1},'model_checks':['duration-boundaries-0-2000-8000','unsigned-continual-wrap','same-phase-across-distinct-triggers','restart','changed-reference-cancel','base-RGB-preserved','normal-alpha-restored','success-only-not-dispatch','opt-in-frame-tick'],'exact_source_anchors':True},indent=2))
