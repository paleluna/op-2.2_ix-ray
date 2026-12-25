local S={storage=1228};local logs={};local emit=function(t)logs[#logs+1]=t end;local guard=function()return true end;local ui_events={};local v={WindowName=function()return "StorageViewer"end,binderObject={object={id=function()return 1228 end}}}
function viewer_close_registration(v)
 if not guard() or S.failed or S.done or not S.storage then return end
 local ok,why=pcall(function()
  if v and v.binderObject and v.binderObject.object and v.binderObject.object:id()==S.storage then
   S.close_registration=(S.close_registration or 0)+1
   emit("A53_NATIVE_STOP_REGISTRATION_OBSERVE safe_id="..S.storage.." viewer_name="..tostring(v:WindowName()).." event_value="..tostring(ui_events.WINDOW_STOP_DIALOG).." event_type="..type(ui_events.WINDOW_STOP_DIALOG).." callback_count="..S.close_registration)
  end
 end)
 if not ok then S.close_observer_error=tostring(why);pcall(emit,"A53_REGISTRATION_OBSERVER_ERROR "..S.close_observer_error)end
end
viewer_close_registration(v);assert(S.close_registration==1 and logs[1]:find("event_type=nil",1,true));ui_events.WINDOW_STOP_DIALOG=87;viewer_close_registration(v);assert(S.close_registration==2 and logs[2]:find("event_value=87",1,true) and logs[2]:find("event_type=number",1,true));local q={binderObject={object={id=function()return 999 end}}};viewer_close_registration(q);assert(S.close_registration==2)
