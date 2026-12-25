
local alias_root="c:/project/dev"
local aliases={["$fs_root$"]=alias_root}
function getFS()return {update_path=function(_,n)return aliases[n]end,path_exist=function(_,n)return aliases[n]~=nil end}end
function save_extension()return ".scop"end
local selectedH,selectedI="default_hud","default_medium"
local applied="default_hud"
local function manager(kind)
 local names=kind=="hud" and {"cop","default_hud"} or {"default","default_medium","project_x_medium"}
 return {enabled=function()return true end,current=function()return {get_name=function()return kind=="hud" and selectedH or selectedI end}end,
 profiles=function()
  local out={}for k,n in ipairs(names)do local val=n;out[k]={get_name=function()return val end}end
  return out
 end}
end
function get_multihuds()return manager("hud")end
function get_multiinvs()return manager("inv")end
local artAlias,artStock="on","true"
function get_console()return {get_string=function(_,k)if k=="hud_art_panel_visible" then return artAlias elseif k=="g_artefacts_on_hud" then return artStock end;return k=="g_current_hud" and selectedH or selectedI end}end
local wrongRect=false;local wrongPath=false
function GetTextureRect()if wrongRect then return{x1=0,y1=0,x2=0,y2=0}end;if applied=="cop"then return{x1=118,y1=426,x2=418,y2=726}end;return{x1=1024,y1=0,x2=1373,y2=241}end
function GetTextureName()if wrongPath then return"wrong"end;return"op22_skin\\huds\\"..applied.."\\textures\\ui\\ui_hud"end
function Frect()return{}end
function device()return{frame=180,dwtime_continual=200}end
local root={name="op22_p0_inv_default_medium",alive=true,shown=true,enabled=true,x1=0,y1=0,x2=1024,y2=768}
local bag={name="op22_p0_bag_default_medium",alive=true,shown=true,enabled=true,x1=0,y1=355,x2=1024,y2=767,parent=root}
root.bag=bag
local current=root
local function wrap(o)
 if not o then return nil end
 return setmetatable({}, {__eq=function()error("generic userdata __eq undefined")end,__index={
  IsAlive=function()return o.alive end,IsShown=function()return o.shown end,IsEnabled=function()return o.enabled end,
  WindowName=function()return o.name end,SetWindowName=function(_,v)o.name=v end,
  GetAbsoluteRect=function(_,r)r.x1=o.x1;r.y1=o.y1;r.x2=o.x2;r.y2=o.y2 end,
  GetParent=function()return wrap(o.parent)end,
  FindStatic=function(_,n)return o.bag and o.bag.name==n and wrap(o.bag)or nil end,
  GetHolder=function()return{TopInputReceiver=function()return wrap(current)end}end}})
end
level={main_input_receiver=function()return wrap(current)end}
local APP="_appdata_ixray_wave29_uiprofile_p0a03"
local SCRIPTS="_op22_wave29_uiprofile_scripts_p0a03"
local CONFIG="_op22_wave29_uiprofile_configs_p0a03"
local S={phase="world_start",sequence=0,shots=0,done=false,next=0,last=-1,registrations={}}
local function norm(p)return type(p)=="string" and p:gsub("\\","/"):lower():gsub("^%./",""):gsub("/+$","") or "" end
function guard()
 local fs=getFS();local root=norm(fs:update_path("$fs_root$",""));if root=="" then return false end
 local function exact(n,rel)if not fs:path_exist(n)then return false end;local p=norm(fs:update_path(n,""));return p==rel or p==root.."/"..rel end
 return exact("$app_data_root$",APP) and exact("$game_saves$",APP.."/savedgames") and exact("$game_settings$",APP.."/settings") and exact("$game_scripts$",SCRIPTS) and exact("$game_config$",CONFIG) and exact("$screenshots$",APP.."/screenshots") and exact("$logs$",APP.."/logs") and save_extension()==".scop"
end
local function emit(x) end
local function frame()return device().frame end
local function now()return device().dwtime_continual end
local function finite(x)return type(x)=="number" and x==x and math.abs(x)<100000000 end
local function selected()
 local h=assert(get_multihuds());local i=assert(get_multiinvs())
 assert(h:enabled() and i:enabled() and h:current() and i:current(),"actual profile manager disabled")
 local c=get_console();local hn=h:current():get_name();local inv=i:current():get_name()
 assert(c:get_string("g_current_hud")==hn and c:get_string("g_current_inventory")==inv,"actual selected console/manager mismatch")
 return hn,inv
end
local function roster()
 local function names(m)local out={};for _,p in pairs(m:profiles())do local n=p:get_name();assert(type(n)=="string" and not out[n],"invalid/duplicate actual native profile");out[n]=true end;return out end
 local h=names(get_multihuds());local i=names(get_multiinvs());assert(h.default_hud and h.cop and i.default_medium and i.project_x_medium and i.default,"required P0 native roster absent")
 local countH,countI=0,0;for _ in pairs(h)do countH=countH+1 end;for _ in pairs(i)do countI=countI+1 end
 assert(countH==2 and countI==3,"unexpected unqualified native profile exposed")
 emit("P0_PROFILE_ROSTER verified=true huds="..countH.." inventory="..countI)
end
local HUD_RECT={default_hud={1024,0,1373,241},cop={118,426,418,726}}
local function atlas(expected)
 local r=GetTextureRect("ui_hud_map");local t=norm(GetTextureName("ui_hud_map"));local a=HUD_RECT[expected]
 assert(a and r and math.abs(r.x1-a[1])<.01 and math.abs(r.y1-a[2])<.01 and math.abs(r.x2-a[3])<.01 and math.abs(r.y2-a[4])<.01,"actual applied atlas rectangle mismatch")
 assert(t=="op22_skin/huds/"..expected.."/textures/ui/ui_hud","actual applied atlas path mismatch "..t)
 emit(string.format("P0_NATIVE_APPLIED_ATLAS profile=%s path=%s rect=%.1f,%.1f,%.1f,%.1f",expected,t,r.x1,r.y1,r.x2,r.y2))
end
local function art_on(label)
 local c=get_console();local alias=c:get_string("hud_art_panel_visible");local stock=c:get_string("g_artefacts_on_hud")
 assert(alias=="on" and stock=="true","actual legacy art alias/stock boolean mismatch "..tostring(alias).."/"..tostring(stock))
 emit("P0_NATIVE_ART_SETTING_PASS phase="..label.." legacy="..alias.." underlying="..stock)
end
local function pair(h,i,applied)
 art_on("selected_pair_"..h.."_"..i)
 local a,b=selected();assert(a==h and b==i,"actual selected pair mismatch "..a.."/"..b)
 atlas(applied or h);emit("P0_SELECTED_PAIR hud="..a.." inventory="..b)
end
local function rect(w)local r=Frect();w:GetAbsoluteRect(r);return r end
local function valid_rect(r)return r and finite(r.x1) and finite(r.y1) and finite(r.x2) and finite(r.y2) and r.x2>r.x1 and r.y2>r.y1 end
local function full(w)
 if not w or not w:IsAlive() or not w:IsShown() then return false end
 local r=rect(w);return valid_rect(r) and math.abs(r.x1)<.05 and math.abs(r.y1)<.05 and math.abs(r.x2-1024)<.05 and math.abs(r.y2-768)<.05
end
local function inventory(expected)
 local t=level.main_input_receiver();local marker="op22_p0_inv_"..expected
 if not full(t) or t:WindowName()~=marker then return false end
 local b=t:FindStatic("op22_p0_bag_"..expected);if not b or not b:IsAlive() or not b:IsShown() then return false end
 local p=b:GetParent();if not p or not p:IsAlive() or p:WindowName()~=marker or not full(p) then return false end
 local r=rect(b);local e=expected=="project_x_medium" and {523,8,1013,768} or {0,355,1024,767}
 assert(valid_rect(r) and math.abs(r.x1-e[1])<.06 and math.abs(r.y1-e[2])<.06 and math.abs(r.x2-e[3])<.06 and math.abs(r.y2-e[4])<.06,"actual inventory bag geometry mismatch")
 emit(string.format("P0_NATIVE_INVENTORY_GEOMETRY profile=%s rect=%.2f,%.2f,%.2f,%.2f parent=%s",expected,r.x1,r.y1,r.x2,r.y2,p:WindowName()));return true
end
local function register_top(w,kind)
 assert(full(w) and w:IsEnabled(),"actual menu full receiver invalid")
 local h=w:GetHolder();assert(h,"menu holder absent");local t=h:TopInputReceiver()
 if not t or not full(t) then return false end
 if not w.op22_p0_nonce then
  S.sequence=S.sequence+1;w.op22_p0_old=w:WindowName();w.op22_p0_nonce="op22_p0_"..kind.."_"..frame().."_"..S.sequence
  w:SetWindowName(w.op22_p0_nonce)
 end
 if t:WindowName()~=w.op22_p0_nonce then t=h:TopInputReceiver();if not t or not full(t) or t:WindowName()~=w.op22_p0_nonce then return false end end
 assert(w:WindowName()==w.op22_p0_nonce,"actual menu receiver nonce mismatch");return true
end
local function restore_top(w)
 assert(w.op22_p0_nonce and w:WindowName()==w.op22_p0_nonce,"actual fixture nonce lost")
 w:SetWindowName(w.op22_p0_old or "");w.op22_p0_nonce=nil;w.op22_p0_old=nil
end

local function sets()
 aliases["$app_data_root$"]=alias_root.."/"..APP;aliases["$game_saves$"]=alias_root.."/"..APP.."/savedgames";aliases["$game_settings$"]=alias_root.."/"..APP.."/settings";aliases["$game_scripts$"]=alias_root.."/"..SCRIPTS;aliases["$game_config$"]=alias_root.."/"..CONFIG;aliases["$screenshots$"]=alias_root.."/"..APP.."/screenshots";aliases["$logs$"]=alias_root.."/"..APP.."/logs"
end
sets();assert(guard());aliases["$game_config$"]="wrong";assert(not guard());sets();aliases["$game_scripts$"]=nil;assert(not guard());sets()
roster();pair("default_hud","default_medium");artAlias="false";assert(not pcall(art_on,"wrong_alias"));artAlias="on";artStock="false";assert(not pcall(art_on,"wrong_stock"));artStock="true";art_on("valid");selectedH="cop";selectedI="project_x_medium";pair("cop","project_x_medium","default_hud");assert(not pcall(pair,"cop","project_x_medium"));applied="cop";pair("cop","project_x_medium")
wrongRect=true;assert(not pcall(atlas,"cop"));wrongRect=false;wrongPath=true;assert(not pcall(atlas,"cop"));wrongPath=false
assert(inventory("default_medium"));assert(not inventory("project_x_medium"));bag.parent={name="wrong",alive=true,shown=true,x1=0,y1=0,x2=1024,y2=768};assert(not inventory("default_medium"));bag.parent=root;bag.x1=1;assert(not pcall(inventory,"default_medium"));bag.x1=0;assert(inventory("default_medium"))
root.name="actual_main";local w=wrap(root);assert(register_top(w,"main"));assert(root.name==w.op22_p0_nonce);current={name="other",alive=true,shown=true,enabled=true,x1=0,y1=0,x2=1024,y2=768};assert(not register_top(w,"main"));current=root;assert(register_top(w,"main"));restore_top(w);assert(root.name=="actual_main")
print("P0 actual extracted guard/atlas/inventory/receiver model PASS")
