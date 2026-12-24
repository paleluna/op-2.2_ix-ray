import pathlib,os,hashlib
S=pathlib.Path(os.environ['SLOT14_STAGE']);R=pathlib.Path(os.environ['OP22_REPO']);p=R/'pending-candidates/legacy-shotgun-slot14/op22_slot14_probe.script';b=p.read_bytes();assert hashlib.sha256(b).hexdigest()=='76c8c9bc12e254ae87771bde6475785331d9092be8450c60853db85419b9f15b';s=b.decode('utf-8-sig').replace('\r\n','\n')
def rep(a,z):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,z,1)
rep('-- Isolated fictional inventory slot/selection parity; root owns actual runtime.','-- Isolated fictional inventory slot/selection parity, diagnostic baseline retry of report110. Root owns actual runtime.')
rep('local FULL,SHORT="wpn_izh43","wpn_izh43_obrez"','local FULL,SHORT="wpn_izh43","wpn_izh43_obrez"\nlocal SEALED_BASELINE="@@BASELINE@@"')
start=s.index('local base={[1]');end=s.index('local function spawn(a,section,expected_slot)',start)
s=s[:start]+'''local required={[1]="device_torch",[2]="device_pda",[39450]="wpn_pm"}
local base={[1]="device_torch",[2]="device_pda",[39450]="wpn_pm"}
local function serial(t)
 local ids={};for k in pairs(t)do ids[#ids+1]=k end;table.sort(ids);local x={};for _,k in ipairs(ids)do x[#x+1]=k..":"..t[k] end;return table.concat(x,",")
end
local function parse_signature(s)
 local out={};for k,v in s:gmatch("(%d+):([a-zA-Z0-9_]+)")do k=tonumber(k);assert(k and k<65535 and not out[k]);out[k]=v end
 assert(serial(out)==s,"noncanonical sealed baseline signature");for k,v in pairs(required)do assert(out[k]==v,"required baseline identity missing")end;return out
end
local function observe_inventory(a)
 local inv=inventory(a);local map,rows={},{};local valid=true;local count=0;local ids={};for k in pairs(inv)do ids[#ids+1]=k end;table.sort(ids)
 for _,k in ipairs(ids)do
  count=count+1;local o=inv[k];local csec=o:section();local cp=id(o:parent());local s=server_object(k);local sid=s and s.id or 65535;local ss=s and s:section_name() or "none";local sp=s and s.parent_id or 65535
  local ok=type(csec)=="string" and csec:match("^[a-zA-Z0-9_]+$")~=nil and cp==a:id() and sid==k and ss==csec and sp==a:id()
  map[k]=csec;rows[#rows+1]=string.format("BASELINE_NATIVE_ITEM id=%d section=%s client_parent=%d server_id=%d server_section=%s server_parent=%d authoritative=%s",k,csec,cp,sid,ss,sp,tostring(ok));valid=valid and ok
 end
 local slots={};for k=1,26 do local o=a:item_in_slot(k);if o or k==2 or k==14 then slots[#slots+1]=string.format("BASELINE_NATIVE_SLOT slot=%d id=%d section=%s",k,id(o),o and o:section() or "none") end end
 for _,l in ipairs(slots)do rows[#rows+1]=l end
 return map,rows,count,valid
end
local function exact_owner(a,items,id_,section)
 local o=items[id_];local s=server_object(id_);return o and o:section()==section and o:parent() and o:parent():id()==a:id() and s and s.id==id_ and s:section_name()==section and s.parent_id==a:id()
end
local function count_base()local n=0;for _ in pairs(base)do n=n+1 end;return n end
local function ownership_marker()return "exact_all_owned=true baseline_count="..count_base().." actor_count="..(count_base()+2) end
local function verify_inventory(a,want)
 local inv=inventory(a);local count=0;for k,o in pairs(inv)do count=count+1;local expected=base[k] or (want and k==run.full and FULL) or (want and k==run.short and SHORT);if not(expected and exact_owner(a,inv,k,expected))then return false end end
 for k,s in pairs(base)do if not exact_owner(a,inv,k,s)then return false end end
 if want then return count==count_base()+2 and exact_owner(a,inv,run.full,FULL) and exact_owner(a,inv,run.short,SHORT) end
 return count==count_base()
end
local function diagnostic_baseline(a)
 local map,rows,count,authority=observe_inventory(a);local signature=serial(map);local detail=table.concat(rows,"|")
 if detail~=run.baseline_observation then
  run.baseline_observation=detail;run.baseline_stable=0;log("BASELINE_NATIVE_SNAPSHOT count="..count.." signature="..signature.." all_authoritative="..tostring(authority).." before_fixture_mutation=true");for _,l in ipairs(rows)do log(l)end
 else run.baseline_stable=(run.baseline_stable or 0)+1 end
 local required_ok=true;for k,sec in pairs(required)do if map[k]~=sec then required_ok=false end end
 if not authority or not required_ok then
  run.inconsistent_since=run.inconsistent_since or now();if now()-run.inconsistent_since>=5000 then terminal(false,"native_baseline_required_identity_or_authority_inconsistent");return false end;return false
 end
 run.inconsistent_since=nil;if run.baseline_stable<5 then return false end
 if MODE=="reload"then
  base=parse_signature(SEALED_BASELINE);local want={};for k,sec in pairs(base)do want[k]=sec end;want[run.full]=FULL;want[run.short]=SHORT
  if serial(want)~=signature or not verify_inventory(a,true) or item(a,14)~=run.full or item(a,2)~=run.short then terminal(false,"actual_sealed_reload_baseline_slot_or_ownership_mismatch");return false end
  log("BASELINE_ACCEPTED mode=sealed_reload signature="..serial(base).." baseline_count="..count_base().." raw_required_ids_verified=true");return true
 end
 if item(a,14)~=65535 then terminal(false,"native_baseline_slot14_already_occupied");return false end
 for k,sec in pairs(map)do if sec==FULL or sec==SHORT then terminal(false,"native_baseline_contains_test_section");return false end end
 if count==3 then
  base=parse_signature(signature);if not verify_inventory(a,false) then terminal(false,"native_baseline_changed_before_create");return false end
  log("BASELINE_ACCEPTED mode=automatic_exact signature="..signature.." baseline_count=3 raw_required_ids_verified=true");return true
 end
 if count<3 then terminal(false,"native_baseline_required_count_inconsistent");return false end
 if run.pending_baseline~=signature then
  run.pending_baseline=signature;run.baseline_wait=now();log("BASELINE_EXTRA_REVIEW_REQUIRED signature="..signature.." baseline_count="..count.." all_authoritative=true before_fixture_mutation=true")
 end
 local f=io.open(APP.."/op22_slot14_"..TAG.."_baseline_gate.txt","r")
 if not f then if now()-run.baseline_wait>90000 then terminal(false,"native_extra_baseline_not_approved");return false end;return false end
 local line=f:read("*l");local extra=f:read("*l");f:close()
 local tag,approved=(line or ""):match("^([a-z0-9_]+) approve ([a-zA-Z0-9_:,]+)$")
 if extra or tag~=TAG or approved~=signature then terminal(false,"root_baseline_gate_mismatch_or_native_inventory_changed");return false end
 base=parse_signature(approved);if not verify_inventory(a,false)then terminal(false,"native_baseline_changed_after_review");return false end
 log("BASELINE_ACCEPTED mode=root_reviewed signature="..serial(base).." baseline_count="..count_base().." raw_required_ids_verified=true");return true
end
''' + s[end:]
rep('assert(verify_inventory(a,true));if p.verb=="equip_full"','if not verify_inventory(a,true)then terminal(false,"native_ownership_changed_during_UI");return end;if p.verb=="equip_full"')
rep('.." exact_all_five_owned=true");run.pending=nil','.." "..ownership_marker());run.pending=nil')
rep(' assert(verify_inventory(a,true))\n local required=', ' if not verify_inventory(a,true)then terminal(false,"native_ownership_changed_before_UI_input");return end\n local required=')
rep('  if MODE=="create"then assert(verify_inventory(a,false) and item(a,14)==65535,"wrong genuine healed seed");run.full=spawn(a,FULL,13);run.short=spawn(a,SHORT,1);assert(run.full~=run.short);log("DISPOSABLE_CREATED full="..run.full.." short="..run.short.." actor="..a:id().." exact_seed_three_owned=true");run.phase="spawn_wait";run.wait=now();return end\n  assert(MODE=="reload" and verify_inventory(a,true) and item(a,14)==run.full and item(a,2)==run.short,"actual sealed reload slot/ownership mismatch");log("RELOAD_NATIVE_SLOT_PASS full="..run.full.." slot14="..item(a,14).." short="..run.short.." slot2="..item(a,2).." exact_all_five_owned=true");open_inventory(a);return', '''  if not diagnostic_baseline(a)then return end
  if MODE=="create"then run.full=spawn(a,FULL,13);run.short=spawn(a,SHORT,1);assert(run.full~=run.short);log("DISPOSABLE_CREATED full="..run.full.." short="..run.short.." actor="..a:id().." raw_required_ids_verified=true baseline_count="..count_base());run.phase="spawn_wait";run.wait=now();return end
  assert(MODE=="reload");log("RELOAD_NATIVE_SLOT_PASS full="..run.full.." slot14="..item(a,14).." short="..run.short.." slot2="..item(a,2).." "..ownership_marker());open_inventory(a);return''')
rep(' exact_all_five_owned=true slot14="..item(a,14)', ' "..ownership_marker().." slot14="..item(a,14)')
rep(' assert(verify_inventory(a,true));if run.phase=="opening"then',' if not verify_inventory(a,true)then terminal(false,"native_disposable_or_baseline_ownership_changed");return end;if run.phase=="opening"then')
# Preserve original native key checks, UI gating and save/reload behavior. No error propagation for controlled baseline mismatch.
out=S/'op22_slot14_diagnostic_probe.script';out.write_text(s,encoding='utf-8',newline='\n');print(out.name,hashlib.sha256(out.read_bytes()).hexdigest())
