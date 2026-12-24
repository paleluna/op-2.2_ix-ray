import pathlib,os,hashlib
S=pathlib.Path(os.environ['SLOT14_STAGE']);R=pathlib.Path(os.environ['OP22_REPO']);p=R/'pending-candidates/legacy-shotgun-slot14/op22_slot14_diagnostic_probe.script';b=p.read_bytes();assert hashlib.sha256(b).hexdigest()=='fced45e1b6910c84e8119a6eb9ff87780b6d81b97496232fc8f261582c45ea88';s=b.decode('utf-8-sig').replace('\r\n','\n')
def rep(a,z):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,z,1)
rep('-- Isolated fictional inventory slot/selection parity, diagnostic baseline retry of report110. Root owns actual runtime.','-- Isolated fictional inventory slot/selection parity, report112 proven nonpersistent native bolt exception only.')
start=s.index('local function observe_inventory(a)');end=s.index('local function diagnostic_baseline(a)',start)
s=s[:start]+'''-- Only the intentional native transient actor supply is exempt from the ALife
-- persistent registry. CSE_ALifeItemBolt::can_save() is false and native
-- spawn_supplies gives exactly a physical bolt; level object identity remains
-- independently checked. No other unknown client item is accepted.
local function transient_bolt(a,k,o,s)
 if not(o and not s and o:section()=="bolt" and o:parent() and o:parent():id()==a:id() and item(a,6)==k and clsid and type(clsid.obj_bolt)=="number" and o:clsid()==clsid.obj_bolt)then return false end
 local live=level.object_by_id(k);return live and live:id()==k and live:section()=="bolt" and live:parent() and live:parent():id()==a:id() and live:clsid()==clsid.obj_bolt
end
local function observe_inventory(a)
 local inv=inventory(a);local map,rows={},{};local valid=true;local count=0;local ids={};local bolt=nil;for k in pairs(inv)do ids[#ids+1]=k end;table.sort(ids)
 for _,k in ipairs(ids)do
  count=count+1;local o=inv[k];local csec=o:section();local cp=id(o:parent());local s=server_object(k);local sid=s and s.id or 65535;local ss=s and s:section_name() or "none";local sp=s and s.parent_id or 65535
  local ok=type(csec)=="string" and csec:match("^[a-zA-Z0-9_]+$")~=nil and cp==a:id() and sid==k and ss==csec and sp==a:id()
  local kind="persistent"
  if transient_bolt(a,k,o,s) and not bolt then
   bolt=k;kind="native_transient_bolt";rows[#rows+1]=string.format("BASELINE_TRANSIENT_BOLT id=%d section=bolt client_parent=0 level_id=%d level_section=bolt level_parent=0 physical_slot=6 alife_registry_absent=true native_obj_bolt_class=true native_nonpersistent=true",k,k)
  else
   map[k]=csec;if not ok then kind="unknown";valid=false end
  end
  rows[#rows+1]=string.format("BASELINE_NATIVE_ITEM id=%d section=%s client_parent=%d server_id=%d server_section=%s server_parent=%d authoritative=%s kind=%s",k,csec,cp,sid,ss,sp,tostring(ok),kind)
 end
 local slots={};for k=1,26 do local o=a:item_in_slot(k);if o or k==2 or k==6 or k==14 then slots[#slots+1]=string.format("BASELINE_NATIVE_SLOT slot=%d id=%d section=%s",k,id(o),o and o:section() or "none") end end
 for _,l in ipairs(slots)do rows[#rows+1]=l end
 return map,rows,count,valid,bolt
end
local function exact_owner(a,items,id_,section)
 local o=items[id_];local s=server_object(id_);return o and o:section()==section and o:parent() and o:parent():id()==a:id() and s and s.id==id_ and s:section_name()==section and s.parent_id==a:id()
end
local function count_base()local n=0;for _ in pairs(base)do n=n+1 end;return n end
local function ownership_marker()return "exact_persistent_owned=true baseline_count="..count_base().." persistent_count="..(count_base()+2).." native_transient_bolt_id="..(run.bolt or 65535).." client_count="..(count_base()+2+(run.bolt and 1 or 0)) end
local function verify_inventory(a,want)
 local inv=inventory(a);local count=0;local bolt=nil
 for k,o in pairs(inv)do
  if run.bolt and k==run.bolt and not bolt and transient_bolt(a,k,o,server_object(k))then bolt=k
  else count=count+1;local expected=base[k] or (want and k==run.full and FULL) or (want and k==run.short and SHORT);if not(expected and exact_owner(a,inv,k,expected))then return false end end
 end
 if bolt~=run.bolt then return false end
 for k,s in pairs(base)do if not exact_owner(a,inv,k,s)then return false end end
 if want then return count==count_base()+2 and exact_owner(a,inv,run.full,FULL) and exact_owner(a,inv,run.short,SHORT) end
 return count==count_base()
end
''' + s[end:]
rep('local map,rows,count,authority=observe_inventory(a);local signature=serial(map);local detail=table.concat(rows,"|")','local map,rows,client_count,authority,bolt=observe_inventory(a);local count=client_count-(bolt and 1 or 0);local signature=serial(map);local detail=table.concat(rows,"|")')
rep('log("BASELINE_NATIVE_SNAPSHOT count="..count.." signature="..signature.." all_authoritative="..tostring(authority).." before_fixture_mutation=true")','log("BASELINE_NATIVE_SNAPSHOT client_count="..client_count.." persistent_count="..count.." signature="..signature.." all_classified="..tostring(authority).." native_transient_bolt_id="..(bolt or 65535).." before_fixture_mutation=true")')
rep('run.inconsistent_since=nil;if run.baseline_stable<5 then return false end','run.inconsistent_since=nil;if run.baseline_stable<5 then return false end;run.bolt=bolt')
rep('.." raw_required_ids_verified=true");return true\n end\n if item(a,14)', '.." raw_required_ids_verified=true native_transient_bolt_id="..(run.bolt or 65535));return true\n end\n if item(a,14)')
rep('..signature.." baseline_count=3 raw_required_ids_verified=true");return true','..signature.." baseline_count=3 raw_required_ids_verified=true native_transient_bolt_id="..(run.bolt or 65535));return true')
rep('..count.." all_authoritative=true before_fixture_mutation=true")','..count.." all_classified=true native_transient_bolt_id="..(run.bolt or 65535).." before_fixture_mutation=true")')
rep('..count_base().." raw_required_ids_verified=true");return true\nend','..count_base().." raw_required_ids_verified=true native_transient_bolt_id="..(run.bolt or 65535));return true\nend')
# V3 baseline acceptance is only persistent signature + verified transient ID. Root gate still for other extras.
out=S/'op22_slot14_bolt_diagnostic_probe.script';out.write_text(s,encoding='utf-8',newline='\n');print(out.name,hashlib.sha256(out.read_bytes()).hexdigest())
