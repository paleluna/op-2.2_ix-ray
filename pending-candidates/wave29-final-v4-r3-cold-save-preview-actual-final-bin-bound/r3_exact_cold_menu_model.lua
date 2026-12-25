-- Exact extracted R3 cold menu/source callbacks, all objects mocked. No game calls.
local APP="isolated";local NAME="r3_cave_seed";local S={phase="waiting",observed=0};local F,T=100,0;local loaded=false;local raw=.602753878;local cap="";local text="";local label="Health";local selected=-1;local count=1;local rowname=NAME;local top=nil;local logs={};local actions={};local n=0
local function pass()n=n+1 end;local function bad(f)local ok=pcall(f);assert(not ok,"invalid accepted");pass()end
local function guard()return true end;local function frame()return F end;local function now()return T end;local function finite(v)return type(v)=="number" and v==v and math.abs(v)<100000000 end;local function size(p)if p:find(".scop",1,true)then return 3939958 end end;local function emit(s)logs[#logs+1]=s end;local function fail(err)S.failed=true end
level={present=function()return loaded end};db={};function alife()if loaded then return {} end end;function device()return {precache_frame=0}end;function translate(k)return label end;function CSavedGameWrapper(name)assert(name==NAME);return {actor_health=function()return raw end,level_name=function()return "peshera" end}end
function get_console()return {execute=function(_,x)assert(x=="screenshot op22_r3_preview");actions[#actions+1]=x end}end
local holder={TopInputReceiver=function()return top end};local function root(name)return {name=name,IsAlive=function()return true end,IsShown=function()return true end,IsEnabled=function()return true end,GetHolder=function()return holder end,WindowName=function(self)return self.name end,SetWindowName=function(self,v)self.name=v end}end
local w=root("main_original");local d=root("load_original");top=w
local item={fn={GetText=function()return rowname end}};local list={IsAlive=function()return true end,IsShown=function()return true end,IsEnabled=function()return true end,GetSize=function()return count end,GetItem=function(_,i)assert(i==0);return item end,GetSelectedItem=function()return selected end}
d.GetListWnd=function(_,name)assert(name=="list_window");return list end;d.file_caption={IsAlive=function()return true end,GetText=function()return cap end};d.file_data={IsAlive=function()return true end,GetText=function()return text end}
local function cold()return not level.present() and alife()==nil and (not db or not db.actor) end
local function phase(p,timeout,delay)S.phase=p;S.deadline=now()+timeout;S.next=now()+(delay or 0);S.minframe=frame()+3 end
local function due()assert(now()<=S.deadline,"bounded real UI phase timeout "..S.phase);return now()>=S.next and frame()>=S.minframe end
local function live_top(w,tag)
 if not w or not w:IsAlive() or not w:IsShown() or not w:IsEnabled() then return false end
 local holder=w:GetHolder();if not holder then return false end
 local top=holder:TopInputReceiver();if not top or not top:IsAlive() or not top:IsShown() then return false end
 -- Temporary metadata identity only. Restore immediately even on false result. No text setter or input here.
 local old=w:WindowName();if type(old)~="string" then return false end
 local nonce="op22_r3_"..tag.."_"..frame();assert(old~=nonce,"duplicate native metadata nonce")
 w:SetWindowName(nonce);local ok,res=pcall(function()return w:WindowName()==nonce and top:WindowName()==nonce end)
 w:SetWindowName(old);assert(w:WindowName()==old,"native root metadata not restored")
 return ok and res==true
end
function record_main(w,fn)if guard() and S.phase=="waiting" and type(fn)=="function"then S.main={owner=w,fn=fn}end end
function record_load(w,fn)if guard() and S.phase=="opening" and type(fn)=="function"then S.load={owner=w,fn=fn}end end
function record_list(w,fn)if guard() and S.phase=="opening" and type(fn)=="function"then S.list={owner=w,fn=fn}end end
local function get_row(w)
 local list=w:GetListWnd("list_window");assert(list and list:IsAlive() and list:IsShown() and list:IsEnabled() and list:GetSize()==1,"exact sole native save row unavailable")
 local item=list:GetItem(0);assert(item and item.fn and item.fn:GetText()==NAME,"wrong actual native saved-game row")
 return list,item
end
local function read_preview(w)
 assert(cold(),"preview no longer cold" );local list=get_row(w);assert(list:GetSelectedItem()==0 and w.file_caption and w.file_data and w.file_caption:IsAlive() and w.file_data:IsAlive() and w.file_caption:GetText()==NAME,"actual original selected preview caption missing")
 local data=w.file_data:GetText();local label=translate("ui_load_health")..": 60%";assert(type(data)=="string" and data:find(label,1,true),"actual original native health UI text is not 60 percent")
 local sg=CSavedGameWrapper(NAME);local hp=sg:actor_health();assert(finite(hp) and math.abs(hp-.602753878)<.000001 and sg:level_name()=="peshera","cold genuine SP save wrapper mismatch")
 return hp
end
function observe_preview(w,item)
 if not guard() or S.failed or S.phase~="selecting" then return end
 local ok,err=xpcall(function()
  assert(item==NAME and S.list and S.list.owner==w and S.list.fn==w.OnListItemClicked and S.observed==0,"unexpected actual original LIST_ITEM_CLICKED receiver")
  local hp=read_preview(w);S.observed=1;emit(string.format("R3_ORIGINAL_LIST_CALLBACK frame=%d name=%s cold=true raw_hp=%.9f rendered_pct=60 actual_original_text=true",frame(),NAME,hp))
 end,(debug and debug.traceback)or tostring)
 if not ok then fail(err)end
end
local function main_step(w)
 if S.failed or S.done or S.phase~="waiting" then return end
 if not cold() or not S.main or S.main.owner~=w or not live_top(w,"main") or w.OnButton_load_clicked~=S.main.fn then return end
 if device().precache_frame~=0 then return end
 assert(size(APP.."/savedgames/"..NAME..".scop")==3939958 and not size(APP.."/savedgames/"..NAME..".dds"),"exact genuine no-thumbnail input required")
 local sg=CSavedGameWrapper(NAME);local hp=sg:actor_health();assert(finite(hp) and math.abs(hp-.602753878)<.000001 and sg:level_name()=="peshera","cold SP wrapper mismatch before actual original load UI")
 emit(string.format("R3_COLD_WRAPPER frame=%d raw_hp=%.9f level=peshera no_level=true no_alife=true",frame(),hp))
 local fn=S.main.fn;S.main=nil;phase("opening",15000,0);emit("R3_ORIGINAL_REGISTERED_MAIN_LOAD_CALLBACK frame="..frame());fn(w)
end
local function load_step(w)
 if S.failed or S.done or (S.phase~="opening" and S.phase~="preview") then return end
 if not due() then return end
 assert(cold() and S.list and S.load and S.list.owner==w and S.load.owner==w and S.list.fn==w.OnListItemClicked and S.load.fn==w.OnButton_load_clicked,"original load dialog registered closure identity mismatch")
 if not live_top(w,"load") then return end
 local list,item=get_row(w)
 if S.phase=="opening" then
  local k=list:GetSelectedItem();assert(k==-1 or k==0,"actual native selected row invalid")
  S.phase="selecting";local result=list:NextItem(false,k==0);assert(result==true and list:GetSelectedItem()==0 and S.observed==1 and not S.failed,"actual native list navigation did not dispatch original callback")
  local hp=read_preview(w);emit(string.format("R3_ACTUAL_NATIVE_LIST_SELECTED frame=%d index=0 method=NextItem callback_count=1 raw_hp=%.9f",frame(),hp))
  get_console():execute("screenshot op22_r3_preview");emit("R3_CAPTURE label=cold_preview frame="..frame().." epoch="..os.time().." rendered_pct=60");phase("preview",15000,1000);return
 end
 assert(S.observed==1 and list:GetSelectedItem()==0,"actual original selected row changed");read_preview(w)
 local fn=S.load.fn;S.list=nil;S.load=nil;phase("loading",120000,0);emit("R3_ORIGINAL_REGISTERED_NATIVE_LOAD_CALLBACK frame="..frame().." selected="..NAME.." actual_cold=true no_direct_console_start=true");fn(w)
end

local function advance(ms)F=F+3;T=T+ms end
function d:OnListItemClicked()cap=NAME;text="opaque; "..label..": 60%";observe_preview(self,NAME)end
function d:OnButton_load_clicked()assert(selected==0);actions[#actions+1]="load";loaded=true;top=nil end
function w:OnButton_load_clicked()assert(w.name=="main_original");actions[#actions+1]="main_load";record_load(d,d.OnButton_load_clicked);record_list(d,d.OnListItemClicked);top=d end
function list:NextItem(selectOnly,loop)assert(selectOnly==false and (selected==-1 and loop==false or selected==0 and loop==true));selected=0;d:OnListItemClicked();return true end
record_main(w,w.OnButton_load_clicked);assert(live_top(w,"main") and w.name=="main_original");pass();top=d;assert(not live_top(w,"wrong") and w.name=="main_original");pass();top=w
raw=0;bad(function()main_step(w)end);raw=.602753878;main_step(w);assert(S.phase=="opening" and #actions==1 and not loaded and d.name=="load_original");pass()
advance(1);rowname="wrong";bad(function()load_step(d)end);rowname=NAME;count=2;bad(function()load_step(d)end);count=1;load_step(d);assert(S.observed==1 and S.phase=="preview" and selected==0 and #actions==2 and not loaded);pass()
text="Health: 0%";bad(function()read_preview(d)end);text="Health: 60%";cap="wrong";bad(function()read_preview(d)end);cap=NAME;raw=0;bad(function()read_preview(d)end);raw=.602753878;assert(read_preview(d)==raw);pass();loaded=true;bad(function()read_preview(d)end);loaded=false;advance(1000);load_step(d);assert(loaded and S.phase=="loading" and actions[3]=="load" and #actions==3 and d.name=="load_original");pass();load_step(d);assert(#actions==3);pass()
print("R3 EXACT EXTRACTED SOURCE MODEL PASS count="..n);assert(n==14)
