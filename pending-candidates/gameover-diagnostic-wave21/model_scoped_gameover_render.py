#!/usr/bin/env python3
"""Offline proposed scope model only. No native/source/runtime modifications.
Model preserves current IX global guard for all non-opt-in game_over sequencers,
while opted-in game_over may render once per object per frame independent of others.
No claim the real missing death screen is caused by a nested sequencer.
"""
from itertools import product
import json
from collections import Counter

# Two ordinary tutorials and two distinct game_over instances, either enabled or not.
OBJS=('older','normal','death1','death2')

def run(events,opt_in):
    global_frame=0  # exact legacy static initial value, including frame-0 behavior
    own_frames={}  # unset: even frame 0 may draw once for opt-in game_over
    admitted=[]
    skipped=[]
    for frame,obj,shown in events:
        scoped=opt_in and obj.startswith('death')
        if scoped:
            if own_frames.get(obj)==frame:
                skipped.append((frame,obj,'own'));continue
            own_frames[obj]=frame
        else:
            if global_frame==frame:
                skipped.append((frame,obj,'global'));continue
            global_frame=frame
        # Both stock and proposal call the sequence item even when parent is hidden.
        admitted.append((frame,obj,shown,True))  # final flag: item OnRender executed
    return admitted,skipped

def main():
    count=0
    for n in range(1,7):
      for seq in product(OBJS,repeat=n):
       for frame0 in (0,1):
        for split in range(n+1):
         ev=[(frame0+int(i>=split),o,bool(i%2)) for i,o in enumerate(seq)]
         # Non-opt-in is exact global guard; at most one call per nonzero frame.
         stock,stock_skips=run(ev,False)
         assert all(x[2]=='global' for x in stock_skips)
         assert max(Counter(x[0] for x in stock).values(),default=0)<=1
         assert not any(x[0]==0 for x in stock)
         scoped,skips=run(ev,True)
         ordinary=[x for x in ev if not x[1].startswith('death')]
         expected,_=run(ordinary,False)
         assert [x for x in scoped if not x[1].startswith('death')]==expected
         deaths={(f,o) for f,o,_ in ev if o.startswith('death')}
         assert Counter((f,o) for f,o,_,_ in scoped if o.startswith('death'))==Counter({x:1 for x in deaths})
         assert all(item for _,_,_,item in scoped)
         assert all(('own' if o.startswith('death') else 'global')==why for _,o,why in skips)
         count+=1
    # Regression-specific orders and initial frame; isolated stock trace unchanged.
    a,_=run([(1,'older',True),(1,'death1',True),(1,'death1',True)],True)
    assert [x[1] for x in a]==['older','death1']
    a,_=run([(1,'death1',True),(1,'older',False),(1,'normal',True)],True)
    assert [x[1] for x in a]==['death1','older'] and a[-1][3]
    print(json.dumps({'status':'PASS_OFFLINE_PROPOSAL_ONLY','exhaustive_traces':count,'invariants':['ordinary projection exactly stock','one admitted call per opted-in game_over instance/frame','non-opt-in unchanged','hidden still calls item renderer','duplicate own guard','both registration orders','frame zero handled'],'runtime':'not established','priority':'unchanged; equal priority std::sort order not guaranteed','hidden_state':'unchanged; actual causal evidence required'},indent=2))
if __name__=='__main__':main()
