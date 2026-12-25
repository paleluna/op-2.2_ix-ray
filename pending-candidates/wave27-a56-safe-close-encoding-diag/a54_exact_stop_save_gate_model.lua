local state={top=nil,hud=true,close_begin=1,close_end=1,save=false,biz=false,hide=true,open=false,no_save=false};local S={viewer={},phase="close",storage=1228,close_begin=1,close_end=1,close_registration=1,close_registration_mapped=true};local logs={};local emit=function(t)logs[#logs+1]=t end;local guard=function()return true end;local function info(n)if n=="save_prohibited" then return state.save elseif n=="biznes_remove_special_item" then return state.biz elseif n=="ui_rukzak_hide" then return state.hide elseif n=="ui_rukzak" then return state.open else return false end end;local has_info=info;local a={is_talking=function()return false end,has_info=function(_,n)if state.client_mismatch and n=="ui_rukzak_hide" then return false end;return info(n)end};local db={actor=a};local level={main_input_receiver=function()return state.top end,is_ui_shown=function()return state.hud end,indicators_shown=function()return state.hud end};local Timer={has=function()return state.no_save end};local game={has_active_tutorial=function()return false end};local device=function()return {precache_frame=0,is_paused=function()return false end,frame=10}end;local op22_a34_autopause={gameplay_ready=function()return state.hud and state.top==nil end};local u3_utils={can_save=function()return state.top==nil end};local ui_events={WINDOW_STOP_DIALOG=107}
local function close_state(a)
 local top=level.main_input_receiver();local name="<none>";if top then local ok,n=pcall(function()return top:WindowName()end);name=ok and tostring(n) or "<unavailable>" end
 local timer_ok=Timer and type(Timer.has)=="function";local no_save=nil;if timer_ok then no_save=Timer:has("no_save") end
 local game_ready=op22_a34_autopause.gameplay_ready(a);local can_save=u3_utils.can_save();local hud=level.is_ui_shown();local indicators=level.indicators_shown()
 local s={top=name,no_receiver=(top==nil),same_viewer=(top==S.viewer),hud=hud,indicators=indicators,gameplay=game_ready,can_save=can_save,timer_ok=timer_ok,no_save=no_save,paused=device():is_paused(),precache=device().precache_frame,actor_talking=a:is_talking(),tutorial=game.has_active_tutorial(),close_begin=S.close_begin or 0,close_end=S.close_end or 0,observer_error=S.close_observer_error}
 local names={"save_prohibited","biznes_remove_special_item","ui_rukzak","ui_rukzak_hide","actor_cant_move","paused_on_load"}
 for _,n in ipairs(names) do s["server_"..n]=has_info(n);s["client_"..n]=a:has_info(n) end
 s.stop_value=ui_events.WINDOW_STOP_DIALOG;s.registration_observed=S.close_registration or 0;s.registration_mapped=S.close_registration_mapped==true
 local parts={};for k,v in pairs(s)do parts[#parts+1]=k.."="..tostring(v)end;table.sort(parts)
 local text=table.concat(parts," ").." no_save_type="..type(no_save).." stop_event="..tostring(ui_events.WINDOW_STOP_DIALOG).." stop_event_type="..type(ui_events.WINDOW_STOP_DIALOG)
 return s,text
end
local function close_readback(a,label,always)
 local s,text=close_state(a)
 if always or S.close_last~=text then S.close_last=text;emit("A53_CLOSE_GATE "..label.." frame="..device().frame.." "..text) end
 return s
end
local function close_observe(v,which)
 if not guard() or S.done or S.failed or S.phase~="close" or v~=S.viewer then return end
 local ok,why=pcall(function()
  assert(v and v.binderObject and v.binderObject.object and v.binderObject.object:id()==S.storage,"actual closure identity mismatch")
  if which=="begin" then S.close_begin=(S.close_begin or 0)+1 else S.close_end=(S.close_end or 0)+1 end
  local s=close_readback(db.actor,"ORIGINAL_CLOSEVIEWER_"..which,true)
  assert(v:IsShown() and s.top=="StorageViewer" and not s.no_receiver,"actual original CloseViewer not dispatched before holder removal/hide")
  emit("A54_ORIGINAL_CLOSEVIEWER_PRE_HIDE phase="..which.." actual_shown=true actual_receiver=StorageViewer")
 end)
 if not ok then S.close_observer_error=tostring(why);pcall(emit,"A53_CLOSE_OBSERVER_ERROR "..S.close_observer_error)end
end
function viewer_close_begin(v)close_observe(v,"begin")end
function viewer_close_end(v)close_observe(v,"end")end
local function save_ready(a)
 local s=close_readback(a,"after_close",false)
 return s.no_receiver and s.gameplay and s.can_save and s.hud and s.timer_ok and s.no_save==false and
     s.close_begin==1 and s.close_end==1 and not s.observer_error and s.stop_value==107 and s.registration_observed==1 and s.registration_mapped and
     s.server_save_prohibited==false and s.client_save_prohibited==false and
     s.server_biznes_remove_special_item==false and s.client_biznes_remove_special_item==false and
     s.server_ui_rukzak_hide==true and s.client_ui_rukzak_hide==true and
     s.server_ui_rukzak==false and s.client_ui_rukzak==false
end

assert(save_ready(a));S.close_begin=0;assert(not save_ready(a));S.close_begin=1;S.close_end=0;assert(not save_ready(a));S.close_end=1;state.client_mismatch=true;assert(not save_ready(a));state.client_mismatch=false;state.save=true;assert(not save_ready(a));state.save=false;state.biz=true;assert(not save_ready(a));state.biz=false;state.hide=false;assert(not save_ready(a));state.hide=true;state.open=true;assert(not save_ready(a));state.open=false;state.no_save=true;assert(not save_ready(a));state.no_save=false;state.hud=false;assert(not save_ready(a));state.hud=true;state.top={WindowName=function()return "StorageViewer"end};assert(not save_ready(a));state.top=nil;S.close_observer_error="diagnostic";assert(not save_ready(a));S.close_observer_error=nil;assert(save_ready(a))
ui_events.WINDOW_STOP_DIALOG=nil;assert(not save_ready(a));ui_events.WINDOW_STOP_DIALOG=87;assert(not save_ready(a));ui_events.WINDOW_STOP_DIALOG=107;S.close_registration=0;assert(not save_ready(a));S.close_registration=2;assert(not save_ready(a));S.close_registration=1;S.close_registration_mapped=false;assert(not save_ready(a));S.close_registration_mapped=true;assert(save_ready(a))
