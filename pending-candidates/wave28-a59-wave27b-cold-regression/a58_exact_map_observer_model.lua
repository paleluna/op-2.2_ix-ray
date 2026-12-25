local log={};local S={done=false,failed=false,phase="close",storage=1228,close_begin=1,close_end=0,direction="deposit",viewer=nil};local v={binderObject={object={id=function()return 1228 end}}};S.viewer=v;local function guard()return true end;local function emit(s)log[#log+1]=s end;local function has_map_spot()return 1 end;local count=1;local loc={ObjectID=function()return 1228 end,GetHint=function()return "parsed different"end,GetType=function()error("unsafe GetType must never run")end};local level={map_manager=function()return {MapLocationsForEach=function(_,_,_,f)for i=1,count do f(loc)end end}end};local function translate()return "empty"end
function viewer_map_hint(v,spot_type,text)
 if not guard() or S.done or S.failed or S.phase~="close" or v~=S.viewer then return end
 local ok,why=pcall(function()
  assert(v and v.binderObject and v.binderObject.object and v.binderObject.object:id()==S.storage and S.close_begin==1 and (S.close_end or 0)==0,"actual original map hint receiver mismatch")
  assert(type(spot_type)=="string" and has_map_spot(S.storage,spot_type)==1,"actual native serializable map spot absent")
  local count,actual,id,id_ok,hint_ok=0,nil,nil,false,false
  level.map_manager():MapLocationsForEach(spot_type,S.storage,function(loc)
   count=count+1
   if loc then id_ok,id=pcall(function()return loc:ObjectID()end);hint_ok,actual=pcall(function()return loc:GetHint()end)end
   return false
  end)
  -- MapLocationsForEach uses exact native registry key (spot_type,id), not uninitialized GetType member.
  assert(count==1,"actual exact native map registry count mismatch")
  local function raw_hex(s)local parts={};if type(s)~="string" then return "<"..type(s)..">" end;for i=1,math.min(#s,4096) do parts[#parts+1]=string.format("%02x",string.byte(s,i))end;return table.concat(parts)end
  local expected_arg=false
  if S.direction=="deposit" and type(text)=="string" then
   local expected=string.char(221,237,229,240,227,229,242,232,247,229,241,234,232,233,32,237,224,239,232,242,238,234,32,34,78,111,110,32,83,116,111,112,34)
   local p=string.find(text,expected,1,true);expected_arg=p~=nil and not string.find(text,expected,p+#expected,true)
  elseif S.direction=="withdraw" then expected_arg=text==translate("txt_safe_empty_storage") end
  S.hint_seen=(S.hint_seen or 0)+1;assert(S.hint_seen==1,"actual duplicate map hint")
  S.hint_ok=true
  emit("A58_NATIVE_ORIGINAL_MAP_HINT_ELIGIBILITY direction="..S.direction.." storage="..S.storage.." spot_type="..spot_type.." native_spot_count="..count.." native_id_ok="..tostring(id_ok).." native_id_type="..type(id).." native_id="..tostring(id).." native_get_type=SKIPPED_UNINITIALIZED_MEMBER raw_arg_len="..tostring(type(text)=="string" and #text or -1).." raw_arg_hex="..raw_hex(text).." raw_arg_expected="..tostring(expected_arg).." native_hint_ok="..tostring(hint_ok).." native_hint_len="..tostring(type(actual)=="string" and #actual or -1).." native_hint_hex="..raw_hex(actual).." native_hint_equals_original="..tostring(actual==text).." original_map_call_completed=true raw_packet_verification_required=true")
 end)
 if not ok then S.hint_error=tostring(why);pcall(emit,"A58_MAP_HINT_OBSERVER_ERROR "..S.hint_error)end
end
viewer_map_hint(v,"habar_location_safe","raw original argument");assert(S.hint_ok and S.hint_seen==1 and not S.hint_error and log[1]:find("native_hint_equals_original=false",1,true));S.hint_ok=nil;S.hint_seen=0;S.hint_error=nil;count=0;viewer_map_hint(v,"habar_location_safe","raw");assert(not S.hint_ok and S.hint_error);S.hint_ok=nil;S.hint_seen=0;S.hint_error=nil;count=2;viewer_map_hint(v,"habar_location_safe","raw");assert(not S.hint_ok and S.hint_error);S.hint_ok=nil;S.hint_seen=0;S.hint_error=nil;count=1;loc.ObjectID=function()error("wrapper getter")end;loc.GetHint=function()error("wrapper getter")end;viewer_map_hint(v,"habar_location_safe","raw");assert(S.hint_ok and S.hint_seen==1 and not S.hint_error)
