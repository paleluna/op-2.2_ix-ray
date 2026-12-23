local text={};local talk_pass=true;local flag=false;local now=0
local function emit(s)text[#text+1]=s end
local function has_info(s)assert(s=="zvezdochet_talk_start");return flag end
local function time_global()return now end
local function net_packet()
 local p={data={},size=0,read=1}
 function p:w_begin(_)self.size=2 end
 function p:add(value,bytes)self.data[#self.data+1]=value;self.size=self.size+bytes end
 function p:w_tell()return self.size end
 function p:r_seek(offset)assert(offset==2);self.read=1 end
 function p:pop()local v=self.data[self.read];self.read=self.read+1;return v end
 p.r_u8=p.pop;p.r_u16=p.pop;p.r_u32=p.pop;p.r_float=p.pop;p.r_stringZ=p.pop
 function p:r_eof()return self.read==#self.data+1 end
 return p
end
-- Pure observation of the exact seven first-dialog restrictors. The native
-- SPC_RS_S server factory uses CSE_ALifeSpaceRestrictor; STATE_Write only
-- serializes into our private new packet. Never STATE_Read, set shapes or spawn.
local restrictor_specs={
 {marker="buusty_dialog.koshmar_peshera",x=-136.4626464,y=2.6658339,z=27.6743106,node=7033,graph=2866,radius=8.0,cond="on_actor_inside = {+zvezdochet_talk_start} nil %=buusty_dialog.koshmar_peshera%"},
 {marker="arhara_dialog.moroz_sms",x=-225.412872314453,y=-20.2424755096436,z=-147.42,node=29122,graph=47,radius=10.35,cond="on_actor_inside = nil %=arhara_dialog.moroz_sms%"},
 {marker="arhara_dialog.kanal_sms",x=88.9789886474609,y=-7.53719186782837,z=305.2,node=385782,graph=190,radius=20.05,cond="on_actor_inside = nil %=arhara_dialog.kanal_sms%"},
 {marker="arhara_dialog.garbage_adren_sms",x=-159.426651000977,y=.0154429972171783,z=2.05,node=59896,graph=318,radius=12.05,cond="on_actor_inside = nil %=arhara_dialog.garbage_adren_sms%"},
 {marker="arhara_dialog.gar_naemn_grup1_sms",x=144.31184387207,y=-3.50784492492676,z=146.11,node=301238,graph=374,radius=8.75,cond="on_actor_inside = nil %=arhara_dialog.gar_naemn_grup1_sms +sval_naem_grup1%"},
 {marker="arhara_dialog.lysyi_sms",x=27.4400005340576,y=1.11000001430511,z=231.35,node=200762,graph=359,radius=20.05,cond="on_actor_inside = nil %=arhara_dialog.lysyi_sms%"},
 {marker="arhara_dialog.sidor_piyn_sms1",x=-249.147430419922,y=-24.8009071350098,z=-134.543884277344,node=10444,graph=7,radius=2.2,cond="on_actor_inside = {-arhara_shaxter_start} nil %=arhara_dialog.sidor_piyn_sms1%"}
}
local function restr_packet(o,sp,ini)
 local p=net_packet();p:w_begin(0);o:STATE_Write(p)
 -- header(2), base prefix(18), stringZ, story IDs(8), count/type/sphere/restrictor(19).
 local expected=2+18+#ini+1+8+19
 local size=p:w_tell();if size~=expected then return false,"packet_size="..size.." expected="..expected end
 p:r_seek(2)
 local graph=p:r_u16();p:r_float();p:r_u32()
 local node=p:r_u32();p:r_u32()
 local read_ini=p:r_stringZ()
 p:r_u32();p:r_u32()
 local count=p:r_u8();local typ=p:r_u8()
 if count~=1 or typ~=0 then return false,"shape_count="..count.." type="..typ end
 local x,y,z,radius=p:r_float(),p:r_float(),p:r_float(),p:r_float()
 local rt=p:r_u8()
 local valid=p:r_eof() and graph==sp.graph and node==sp.node and ini==read_ini and math.abs(x)<.0001 and math.abs(y)<.0001 and math.abs(z)<.0001 and math.abs(radius-sp.radius)<.0001
 return valid,string.format("graph=%d/%d node=%d/%d count=%d type=%d center=(%.4f,%.4f,%.4f) radius=%.4f/%.4f restrictor_type=%d eof=%s exact_ini=%s",graph,sp.graph,node,sp.node,count,typ,x,y,z,radius,sp.radius,rt,tostring(p:r_eof()),tostring(ini==read_ini))
end
local function restrictor_scan(label)
 local scans={}
 for i,sp in ipairs(restrictor_specs) do scans[i]={ids={},valid=0} end
 local visited=0
 alife():iterate_alife_objects(function(o)
  if not o or o:section_name()~="space_restrictor" then return end
  visited=visited+1
  local ini=o:get_ini_lua_string()
  if type(ini)~="string" then return end
  for i,sp in ipairs(restrictor_specs) do
   if string.find(ini,sp.marker,1,true) then
    local expected="[logic]\nactive = sr_idle\n[sr_idle]\n"..sp.cond
    local pos=o.position
    local pos_ok=pos and math.abs(pos.x-sp.x)<.03 and math.abs(pos.y-sp.y)<.03 and math.abs(pos.z-sp.z)<.03
    local exact_ini=ini==expected
    local item=scans[i];item.ids[#item.ids+1]=o.id
    local ok,details=false,"skip_packet_for_nonexact_source"
    if pos_ok and exact_ini then ok,details=restr_packet(o,sp,ini) end
    if ok then item.valid=item.valid+1 end
    emit(string.format("QUEST_RESTRICTOR_READONLY phase=%s marker=%s id=%d exact_pos=%s exact_ini=%s native_shape=%s %s",label,sp.marker,o.id,tostring(pos_ok),tostring(exact_ini),tostring(ok),details))
   end
  end
 end)
 for i,sp in ipairs(restrictor_specs) do
  local item=scans[i]
  table.sort(item.ids)
  emit("QUEST_RESTRICTOR_COUNT phase="..label.." marker="..sp.marker.." count="..#item.ids.." exact_native_shape_count="..item.valid.." ids="..table.concat(item.ids,","))
 end
 emit("QUEST_RESTRICTOR_SCAN_END phase="..label.." space_restrictors_visited="..visited)
end
local restr_before=false
local restr_after_at
local restr_after=false
local function observe_restrictors()
 if not talk_pass then return end
 if not restr_before and not has_info("zvezdochet_talk_start") then
  restr_before=true
  local ok,err=pcall(restrictor_scan,"BEFORE")
  if not ok then emit("QUEST_RESTRICTOR_OBSERVER_ERROR phase=BEFORE "..tostring(err)) end
 end
 if not restr_after and has_info("zvezdochet_talk_start") then
  if not restr_after_at then restr_after_at=time_global()+3500 end
  if time_global()>=restr_after_at then
   restr_after=true
   local ok,err=pcall(restrictor_scan,"AFTER")
   if not ok then emit("QUEST_RESTRICTOR_OBSERVER_ERROR phase=AFTER "..tostring(err)) end
  end
 end
end

function alife()
 return {iterate_alife_objects=function(_,cb)
  if flag then
   for i,sp in ipairs(restrictor_specs) do
    local ini="[logic]\nactive = sr_idle\n[sr_idle]\n"..sp.cond
    local o={id=100+i,position={x=sp.x,y=sp.y,z=sp.z},section_name=function()return "space_restrictor" end,get_ini_lua_string=function()return ini end,
      STATE_Write=function(_,p)
       p:add(sp.graph,2);p:add(0,4);p:add(0,4);p:add(sp.node,4);p:add(0,4);p:add(ini,#ini+1);p:add(0,4);p:add(0,4);p:add(1,1);p:add(0,1);p:add(0,4);p:add(0,4);p:add(0,4);p:add(sp.radius,4);p:add(0,1)
      end}
     cb(o)
   end
  end
 end}
end
observe_restrictors();observe_restrictors()
flag=true;observe_restrictors();now=3600;observe_restrictors();observe_restrictors()
local t=table.concat(text,"\n")
local before=0;local after=0;local scans=0
for l in t:gmatch("[^\n]+") do
 if l:find("QUEST_RESTRICTOR_COUNT phase=BEFORE",1,true) and l:find(" count=0 exact_native_shape_count=0",1,true) then before=before+1 end
 if l:find("QUEST_RESTRICTOR_COUNT phase=AFTER",1,true) and l:find(" count=1 exact_native_shape_count=1",1,true) then after=after+1 end
 if l:find("QUEST_RESTRICTOR_SCAN_END",1,true) then scans=scans+1 end
end
assert(before==7 and after==7 and scans==2,t)
print("PASS read-only restrictor observer simulated exact native packets 7 absent before, 7 exact after, two scans only")
