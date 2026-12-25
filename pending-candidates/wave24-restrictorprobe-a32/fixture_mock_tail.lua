for j=1,5000 do
 t=t+33;f=f+1;tick(actor);if movement then pos.x=pos.x+.04 end;dispatch()
 if table.concat(logs):find("A32_DONE",1,true) then break end
end
local s=table.concat(logs)
if scenario=="pass" then
 assert(s:find("A32_DONE PASS",1,true),s);assert(created==1 and released==1 and saves[APP.."/savedgames/op22_a32_pending.scop"] and saves[APP.."/savedgames/op22_a32_released.scop"])
elseif scenario=="collision" then assert(s:find("test_story_id_exists",1,true) and created==0 and released==0,s)
elseif scenario=="no_client" then assert(s:find("client_not_registered",1,true) and created==1 and released==0,s)
elseif scenario=="duplicate" then assert(s:find("callback_enter_bad_state",1,true) and created==1 and released==0,s)
elseif scenario=="stale_release" then assert(s:find("registry_release_incomplete",1,true) and created==1 and released==1,s)
elseif scenario=="blocked_before" then assert(s:find("pending_original_save_gate",1,true) and created==1 and released==0 and next(saves)==nil,s)
elseif scenario=="blocked_after" then assert(s:find("released_original_save_gate",1,true) and created==1 and released==1 and saves[APP.."/savedgames/op22_a32_pending.scop"] and not saves[APP.."/savedgames/op22_a32_released.scop"],s)
end
