#!/usr/bin/env python3
"""Exact narrow original OP actor_cant_move + lone jump movement gate.
No live writes, no engine build/launch. Uses pinned source and exact CRLF replay.
"""
from pathlib import Path
import argparse,difflib,hashlib,itertools,json,subprocess,sys
REL='src/xrGame/Actor_Movement.cpp'
BASE='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
BEFORE='9fe82509bea58cfe0834f06b009546bc15fefa3861af2937d90bbc52c15cdca6'
sha=lambda b:hashlib.sha256(b).hexdigest()
def req(v,m):
    if not v:raise ValueError(m)
def rep(raw,old,new):
    old=old.replace(b'\n',b'\r\n');new=new.replace(b'\n',b'\r\n')
    req(raw.count(old)==1,'exact native anchor mismatch');return raw.replace(old,new,1)
def edit(raw):
    req(sha(raw)==BEFORE and raw.count(b'\r\n')==raw.count(b'\n'),'unexpected pinned native preimage')
    out=rep(raw,b'''\t\t\tmstate_wf &= ~mcAnyMove;
\t\t\tmstate_wf &= ~mcJump;
\t\t}
\t}
\telse if (mstate_wf & mcAnyMove)''',b'''\t\t\tmstate_wf &= ~mcAnyMove;
\t\t\tmstate_wf &= ~mcJump;
\t\t}
        else if (IsGameTypeSingle() && (mstate_wf & mcJump))
        {
            // OP FUN_18080a260: a lone jump attempt must also obey CanMove.
            mstate_wishful &= ~mcJump;
            mstate_real &= ~mcJump;
            mstate_wf &= ~mcJump;
        }
\t}
\telse if (mstate_wf & mcAnyMove)''')
    st=out.index(b'bool CActor::CanMove()\r\n');end=out.index(b'void CActor::StopAnyMove()',st);part=out[st:end]
    req(part.count(b'if(mstate_wishful&mcAnyMove)')==2,'exact weight/stamina warning anchor count');part=part.replace(b'if(mstate_wishful&mcAnyMove)',b'if ((mstate_wishful & mcAnyMove) || (IsGameTypeSingle() && (mstate_wishful & mcJump)))')
    part=rep(part,b'''\tif (IsTalking())
\t{
\t\treturn false;
\t}

\treturn true;''',b'''\tif (IsTalking())
\t{
\t\treturn false;
\t}

    // Original OP FUN_180809240 checks this real SP quest info after
    // existing stamina/weight/talk restrictions. Do not clear the flag or
    // mutate movement settings; the original owning scripts release it.
    if (IsGameTypeSingle() && HasInfo("actor_cant_move"))
        return false;

\treturn true;''')
    return out[:st]+part+out[end:]

def model():
    # Original exact control mask from decomp 1103665-77, not current engine simulation.
    MOVE,JUMP=0xF,0x80
    def original(wf,wish,real,can):
        if not can:
            if wf&MOVE:wish&=~MOVE;real&=~MOVE;wf&=0xFFFFFF70
            if wf&JUMP:wish&=~JUMP;real&=~JUMP;wf&=~JUMP
        return wf,wish,real
    def staged(wf,wish,real,can,sp):
        if not can:
            if wf&MOVE:wish&=~MOVE;real&=~MOVE;wf&=~MOVE;wf&=~JUMP
            elif sp and wf&JUMP:wish&=~JUMP;real&=~JUMP;wf&=~JUMP
        return wf,wish,real
    checks=0
    for wf,wish,real,can in itertools.product(range(1<<15),[0,MOVE,JUMP,MOVE|JUMP,0x7fff], [0,MOVE,JUMP,MOVE|JUMP,0x7fff], [False,True]):
        req(original(wf,wish,real,can)==staged(wf,wish,real,can,True),'original SP control mask mismatch')
        baseline=(wf&~MOVE&~JUMP,wish&~MOVE,real&~MOVE) if not can and wf&MOVE else (wf,wish,real)
        req(baseline==staged(wf,wish,real,can,False),'MP baseline control mask changed');checks+=2
    def allowed(cant_walk,cant_weight,talking,sp,info,req_bits):
        if cant_walk:return False,'cant_walk' if (req_bits&MOVE or sp and req_bits&JUMP) else None
        if cant_weight:return False,'cant_walk_weight' if (req_bits&MOVE or sp and req_bits&JUMP) else None
        if talking:return False,None
        if sp and info:return False,None
        return True,None
    ctrls=0
    for cw,cwt,talk,sp,info,bits in itertools.product([False,True],repeat=6):
        action=JUMP if bits else 0
        a,w=allowed(cw,cwt,talk,sp,info,action)
        req(a==not_(cw or cwt or talk or (sp and info)),'original info gate mismatch')
        req(w==('cant_walk' if cw and bits and sp else 'cant_walk_weight' if cwt and not cw and bits and sp else None),'SP warning precedence and MP baseline')
        ctrls+=1
    req(allowed(False,False,False,False,True,MOVE)==(True,None),'MP negative control')
    req(allowed(False,False,False,True,False,MOVE)==(True,None),'normal SP negative control')
    req(staged(JUMP,JUMP,JUMP,False,True)==(0,0,0),'lone jump must be cleared')
    req(staged(MOVE|JUMP,MOVE|JUMP,MOVE|JUMP,False,True)==(0,JUMP,JUMP),'original combined request branch must remain exact')
    req(staged(JUMP,JUMP,JUMP,True,True)==(JUMP,JUMP,JUMP),'normal jump untouched')
    req(staged(JUMP,JUMP,JUMP,False,False)==(JUMP,JUMP,JUMP),'MP original baseline lone jump untouched')
    return {'status':'PASS synthetic exact original SP mask equivalence + unchanged MP control baseline (not engine runtime)','control_combinations':checks,'info_warning_combinations':ctrls}
def not_(v):return not v

def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();src=a.repo/'.local/ixray-source';req(not a.output.exists(),'fresh stage only');req(subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD'],text=True).strip()==BASE,'wrong pinned source')
    raw=(src/REL).read_bytes();out=edit(raw);sys.path.insert(0,str(a.repo/'tools'));from verify_native_patch_chain import apply_delta
    delta=b''.join(difflib.diff_bytes(difflib.unified_diff,raw.splitlines(True),out.splitlines(True),fromfile=('a/'+REL).encode(),tofile=('b/'+REL).encode()));req(delta and apply_delta(raw,delta)==out,'exact replay mismatch')
    a.output.mkdir(parents=True);patch=a.output/'op22-native-actor-info-move-gate.patch';patch.write_bytes(delta)
    obj={'source_commit':BASE,'patch_sha256':sha(delta),'files':[{'file':REL,'before_sha256':sha(raw),'after_sha256':sha(out)}],'scope':'Original OP actor_cant_move SP info check after existing stamina/weight/talk restrictions and original CanMove-false lone jump state clearing in SP only; preserve all MP baseline control/warning behavior. SP weight/stamina warning matches original jump-or-move input. Original Exo drain/gate unchanged.','validation':model()}
    (a.output/'NATIVE_ACTOR_INFO_MOVE_GATE.json').write_text(json.dumps(obj,indent=2)+'\n',encoding='ascii');subprocess.run(['git','-C',str(src),'apply','--check','--verbose',str(patch)],check=True);req((src/REL).read_bytes()==raw,'live source changed');print(json.dumps(obj,indent=2))
if __name__=='__main__':main()
