"""Finite read-only abstract model of legacy selection authority. No game objects, native build or gameplay."""
from dataclasses import dataclass,replace
import json,hashlib,itertools,pathlib
O=pathlib.Path(__file__).resolve().parent
@dataclass(frozen=True)
class State:
 active:int=1; next:int=1; slots:tuple=(0,11,22); blocked:tuple=(False,False,True); can:tuple=(False,True,True); owner:int=1; local:bool=True; alive:bool=True; live:frozenset=frozenset({11,22}); token:tuple=(); old_hidden:bool=False; hud_allows:bool=True
# object identity integers model address+ID+spawn generation; owner integer models owner identity/generation.
def target_valid(s,t):
 return bool(t and s.owner!=0 and s.owner==t[2] and s.local and s.alive and t[0] in (1,2) and s.slots[t[0]]==t[1] and t[1] in s.live and s.can[t[0]])
def has_auth(s):return bool(s.token and s.active!=s.next and s.next==s.token[0] and target_valid(s,s.token))
def clear(s):return replace(s,token=())
def cancel(s):return replace(s,next=s.active if s.token and s.next==s.token[0] and s.next!=s.active else s.next,token=())
def cancel_invalid(s):return cancel(s) if s.token and not has_auth(s) else s
def set_next(s,n,t=()):
 s=clear(s)
 if t and not target_valid(s,t):return replace(s,next=s.active)
 return replace(s,next=n,token=t if t and t[0]==n and s.active!=n else ())
def request(s,n,legacy=False):
 s=cancel(s)
 t=(n,s.slots[n],s.owner) if legacy and n and s.slots[n] else ()
 if not target_valid(s,t):
  t=()
  if legacy and s.local and s.alive and n and s.slots[n]:return s
 if n and s.slots[n] and s.blocked[n] and not t:return s
 if s.active==n or s.next==n:return set_next(s,n,t)
 if n and not s.can[n]:return s
 if not n or s.slots[n]:return set_next(s,n,t)
 return s
def lua_true_wrapper(s,n,sp=True,actor=True,owner=True):
 s=cancel(s) # even a declined newer true request supersedes old authority
 if not owner or s.owner==0:return s
 if not sp or not actor:return request(s,n) if 0<=n<=2 else s
 if not s.local or not s.alive:return s
 return request(s,0 if n==-1 or n>2 else n,True)
def slot_write(s,n,item):
 if s.token and s.token[0]==n:s=cancel(s)
 a=list(s.slots);a[n]=item
 return replace(s,slots=tuple(a),live=s.live|frozenset({item}) if item else s.live)
def owner_item_event(s,item):return cancel(s) if s.token and s.token[1]==item else s
def block_change(s,n,block):
 b=list(s.blocked);b[n]=block;s=replace(s,blocked=tuple(b));s=cancel_invalid(s)
 if block:
  if s.active and s.slots[s.active] and (s.blocked[s.active] or not s.can[s.active]):return request(s,0)
  if s.next and s.slots[s.next] and ((s.blocked[s.next] and not has_auth(s)) or not s.can[s.next]):return request(s,0)
 return s
# Update returns (next state, actual native activation identity, legacy override used).
def update(s,reenter=None):
 s=cancel_invalid(s)
 if s.active==s.next:return s,0,False
 n=s.next
 if (s.active and not s.old_hidden) or (n and not s.hud_allows):return s,0,False
 item=s.slots[n] if n else 0
 if not item:return replace(clear(s),active=n),0,False
 a=has_auth(s)
 if s.blocked[n] and not a:return request(s,s.active),0,False
 used=a and s.blocked[n]
 if a:
  committed=s.token; s=clear(s)
  if reenter:s=reenter(s)
  # All supplied callbacks mutate the source epoch. Absolute epoch values are abstracted away.
  if reenter or s.next!=committed[0] or not target_valid(s,committed):
   if s.next==committed[0] and not has_auth(s):s=set_next(s,s.active)
   return s,item,used
 return replace(clear(s),active=s.next),item,used
# Original true accepted request: deferred activation, even while target remains blocked.
s=State();q=request(s,2,True);assert q.active==1 and q.next==2 and has_auth(q)
q=block_change(q,2,True);assert has_auth(q) and q.next==2
q,item,use=update(q);assert q.active==1 and q.next==2 and item==0 and not use and has_auth(q)
q,item,use=update(replace(q,old_hidden=True));assert q.active==q.next==2 and item==22 and use and not q.token
# Ordinary same call declines blocked target; explicit false path is exactly ordinary model.
assert request(s,2,False)==s
# Own target moved/replaced, direct SetActiveSlot, Clear, reset, owner invalidation, new request all revoke authority.
q=request(s,2,True)
assert not slot_write(q,2,33).token and slot_write(q,2,33).next==1
assert not owner_item_event(q,22).token and owner_item_event(q,22).next==1
assert not request(q,2,False).token and request(q,2,False).next==1 # declined request cancels old special selection
assert not cancel(q).token and cancel(q).next==1
assert not has_auth(replace(q,owner=2)) and update(replace(q,owner=2,old_hidden=True))[1]==0
assert not has_auth(replace(q,live=frozenset({11}))) and update(replace(q,live=frozenset({11}),old_hidden=True))[1]==0
assert not has_auth(replace(q,alive=False)) and not has_auth(replace(q,local=False))
assert not request(replace(s,can=(False,True,False)),2,True).token
assert not request(replace(s,local=False),2,True).token
assert lua_true_wrapper(s,2,owner=False)==s
assert not lua_true_wrapper(replace(s,owner=0),2).token
assert lua_true_wrapper(replace(s,alive=False),2)==replace(s,alive=False)
assert lua_true_wrapper(s,2,sp=False)==request(s,2) and lua_true_wrapper(s,9,sp=False)==s
assert lua_true_wrapper(s,2,actor=False)==request(s,2)
assert lua_true_wrapper(s,-1)==request(s,0,True)
assert not lua_true_wrapper(replace(q:=request(s,2,True),alive=False),2).token
assert lua_true_wrapper(replace(q,local=False),2).next==q.active
# A synchronous superseding request cannot commit unrelated target (authorization already consumed once).
q=replace(request(s,2,True),old_hidden=True)
x,item,use=update(q,lambda a:request(a,0));assert x.active==1 and x.next==0 and item==22 and use and not x.token
x,item,use=update(q,lambda a:slot_write(a,2,33));assert x.active==1 and x.next==1 and item==22 and use and not x.token
# Even same-address/same-id physical rewrite changes commit epoch and cannot reuse authority.
x,item,use=update(q,lambda a:slot_write(a,2,22));assert x.active==1 and x.next==1 and item==22 and use and not x.token
# A distinct accepted reentrant legacy request may keep only its own new authority; outer commit stops.
x,item,use=update(q,lambda a:request(a,2,True));assert x.active==1 and x.next==2 and has_auth(x) and item==22 and use
# Exhaust reachable states under event permutations; authorization may sit dormant when external
# identity invalidates, but any actual override requires exact valid owned target at point of use.
ops={
 'legacy_slot1':lambda s:lua_true_wrapper(s,1),'legacy_slot2':lambda s:lua_true_wrapper(s,2),'legacy_no_active':lambda s:lua_true_wrapper(s,0),
 'modern_slot1':lambda s:request(s,1),'modern_slot2':lambda s:request(s,2),'modern_no_active':lambda s:request(s,0),
 'slot2_replace':lambda s:slot_write(s,2,33),'slot2_remove':lambda s:slot_write(s,2,0),'slot2_same_address_reacquire':lambda s:slot_write(owner_item_event(s,22),2,22),
 'slot1_replace':lambda s:slot_write(s,1,44),'take_drop_target':lambda s:owner_item_event(s,22),
 'owner_reset':lambda s:replace(cancel(s),owner=2),'owner_destroy':lambda s:replace(s,alive=False),'target_destroy':lambda s:replace(s,live=s.live-frozenset({22,33})),
 'SetActiveSlot0':lambda s:replace(clear(s),active=0,next=0),'Clear':lambda s:replace(cancel(s),slots=(0,0,0),owner=0),'load_reinit':cancel,
 'hide_ready':lambda s:replace(s,old_hidden=True),'hide_busy':lambda s:replace(s,old_hidden=False),'hud_block':lambda s:replace(s,hud_allows=False),'hud_allow':lambda s:replace(s,hud_allows=True),
 'block_slot1':lambda s:block_change(s,1,True),'block_slot2':lambda s:block_change(s,2,True),'unblock_slot2':lambda s:block_change(s,2,False),
 'can_gate_slot2':lambda s:replace(s,can=(False,True,False)),'grenade_next_override':lambda s:set_next(s,1),
}
initial={State(a,a,blocked=(False,b1,b2),old_hidden=h,hud_allows=allow,local=local) for a,b1,b2,h,allow,local in itertools.product((0,1,2),(False,True),(False,True),(False,True),(False,True),(False,True))}
seen=set(initial);front=set(initial);transitions=0;overrides=0;reentry_checks=0
for depth in range(6):
 new=set()
 for s in front:
  for name,op in ops.items():
   ns=op(s);transitions+=1
   if ns.token and ns.token!=s.token:assert name.startswith('legacy_') and has_auth(ns),(name,s,ns)
   if name.startswith('modern_') or name in ('owner_reset','SetActiveSlot0','Clear','load_reinit','grenade_next_override'):assert not ns.token,(name,ns)
   if name.startswith('slot2_') and s.token and s.token[0]==2:assert not ns.token and ns.next==ns.active,(name,s,ns)
   new.add(ns)
  ns,act,used=update(s);transitions+=1
  if used:
   assert has_auth(s) and s.slots[s.next]==act and s.owner==s.token[2] and act==s.token[1],(s,ns,act)
   assert not ns.token;overrides+=1
   for mutate in (lambda a:request(a,0),lambda a:slot_write(a,s.next,33 if act!=33 else 44),lambda a:slot_write(a,s.next,act),cancel,lambda a:replace(a,owner=2 if a.owner!=2 else 1)):
    rs,ra,ru=update(s,mutate);assert not rs.token and ra==act and ru;reentry_checks+=1
  new.add(ns)
 front=new-seen;seen|=new
 if not front:break
# Stock/no-authority parity: active/next/blocked behavior from modern request and update,
# independent simple reference; scope omits other unchanged native animation/placement gates.
def baseline_req(s,n):
 if n and s.slots[n] and s.blocked[n]:return s
 if s.active==n or s.next==n:return replace(s,next=n)
 if n and not s.can[n]:return s
 return replace(s,next=n) if not n or s.slots[n] else s
def baseline_update(s):
 if s.active==s.next:return s,0
 n=s.next
 if (s.active and not s.old_hidden) or (n and not s.hud_allows):return s,0
 item=s.slots[n] if n else 0
 if item and s.blocked[n]:return baseline_req(s,s.active),0
 return replace(s,active=n),item
parity=0
for s in seen:
 if s.token:continue
 for n in (0,1,2):assert request(s,n)==baseline_req(s,n);parity+=1
 n,act,use=update(s);assert (n,act)==baseline_update(s) and not use;parity+=1
proof={'model':'finite abstract ownership/slot/authorization model, not native runtime or compile','reachable_states':len(seen),'transition_cases':transitions,'blocked_authorized_commit_cases':overrides,'reentrant_mutation_checks':reentry_checks,'no_authority_modern_parity_checks':parity,'properties':['exact accepted item+owner identity required for blocked commit','authorization consumed before activation and never inherited by replacement; mutation-epoch checks same-address overwrite','ordinary requests cancel the entire old special selection even if declined','owner/reset/slot writes cancel special request','old hide/HUD gates retained','modern no-authority selection/update model parity','non-SP/no local actor/no valid target never gains authority; absent/unavailable owner declined; invalid fallback indices declined'],'limits':['abstract model does not prove all current animation lifecycle behavior','original replacement item could be activated by its raw slot; candidate deliberately refuses stale permission','original same-active item and other modern state machine differences unchanged','native compile and isolated runtime test required before deployment']}
p=O/'OFFLINE_TRANSIENT_AUTHORIZATION_MODEL.json'; data=(json.dumps(proof,indent=2)+'\n').encode(); p.write_bytes(data); print(json.dumps(proof,indent=2)); print('model proof SHA',hashlib.sha256(data).hexdigest())
