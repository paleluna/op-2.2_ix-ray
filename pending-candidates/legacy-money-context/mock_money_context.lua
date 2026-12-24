-- Mocked dispatch only: no actual game/real currency changes.
local trace={};local items={};local server={};local actor_id=7;local next_tag=58001;local calls={single=0,all=0};local original_failure=false
local function signal(s) trace[#trace+1]=s end
function printf(...) end
function SendScriptCallback(name,box,item,mode,tag)
 signal(name..":"..tostring(tag))
 if name=="on_actor_menu_prop_box_click" and box and box.change_on_signal then box:AddItem("other signal",99)end
end
function translate(s)return s end
ui_events={INVENTORY_EAT_ACTION=12}
local actor={alive=function()return true end,id=function()return actor_id end}
db={actor=actor};op22_compat={each_item=function(a,cb) for _,v in ipairs(items)do cb(v)end end};function alife()return {object=function(self,id)return server[id]end}end
local function new_item(id,sect,owner,name)
 local o={item_id=id,sect=sect,owner=owner or actor_id,n=name or (sect.."_"..id)}
 function o:id()return self.item_id end;function o:section()return self.sect end;function o:name()return self.n end
 function o:parent()return {id=function()return self.owner end}end
 server[id]={parent_id=o.owner,online=true,section_name=function()return o.sect end};items[#items+1]=o;return o
end
local function gone(o)
 server[o:id()]=nil;for i,v in ipairs(items)do if v==o then table.remove(items,i);break end end
end
callback_ui={unpack_single_money=function(owner,item)assert(owner==nil);calls.single=calls.single+1;signal("original_single:"..item:id());if original_failure then error("original failure after dispatch")end end,
 unpack_all_money=function(owner,item)assert(owner==nil);calls.all=calls.all+1;signal("original_all:"..item:id())end}
local function new_box()
 local box={rows={{tag=ui_events.INVENTORY_EAT_ACTION,text="stock use"},{tag=5,text="stock drop"}},alive=true}
 function box:IsAlive()return self.alive end
 function box:GetItemsCount()return #self.rows end
 function box:GetItemTagByIdx(i)return self.rows[i+1].tag end
 function box:AddItem(text,pos)
  signal("add:"..text);if self.fail_add then return 0 end
  local tag=next_tag;next_tag=next_tag+13
  table.insert(self.rows,math.min(pos+1,#self.rows+1),{tag=tag,text=text});return tag
 end
 function box:RemoveItem(tag)for i,v in ipairs(self.rows)do if v.tag==tag then table.remove(self.rows,i);return end end end
 function box:GetSelectedItem()if not self.selected then return nil end;local tag=self.selected;return {GetTAG=function()return tag end}end
 function box:find(t)for _,v in ipairs(self.rows)do if v.text==t then return v.tag end end end
 return box
end
local function check(n,v)assert(v,n);print("PASS "..n)end
local s1="ui_unpack_single_money";local sa="ui_unpack_all_money"
local function fill(o,mode)local b=new_box();prop_box_add_items(b,o,mode or 1);return b end
local function click(b,o,tag,mode)b.selected=tag;prop_box_clicked(b,o,mode or 1)end
local x=new_item(101,"medkit")
local b=fill(x);check("nonmoney preserves original rows/signal",#b.rows==2 and b:find("stock use")==12);click(b,x,5);check("nonmoney no action",calls.single==0 and calls.all==0)
local m=new_item(201,"money_loot");b=fill(m);local t=b:find(s1);check("single actual assigned tag/no all/preserve drop",t and t>=58001 and not b:find(sa) and not b:find("stock use") and b:find("stock drop")==5);click(b,m,t);click(b,m,t);check("single original handler exactly once",calls.single==1 and calls.all==0)
b=fill(m);check("pending queued release blocks new action and stock use",not b:find(s1) and not b:find("stock use"));gone(m)
local m1=new_item(202,"money_euro");local m2=new_item(203,"money_euro");b=fill(m1);local all=b:find(sa);check("two real owned matching packs expose all",b:find(s1) and all and all~=b:find(s1));click(b,m1,all);click(b,m1,all);check("all original exactly once",calls.all==1);b=fill(m2);check("all pending sibling protected",not b:find(s1));gone(m1);gone(m2)
local a=new_item(204,"money_usa");local a2=new_item(205,"money_usa");b=fill(a);local oldtag=b:find(s1);local b2=fill(a2);click(b,a,oldtag);check("new fill invalidates stale tag",calls.single==1);b=fill(a);local stale=b:find(s1);actor_menu_mode(0);click(b,a,stale);check("mode lifecycle invalidates old tag",calls.single==1)
b=fill(a);click(b,a2,b:find(s1));check("wrong current item ID rejected",calls.single==1);b=fill(a);a.n="changed_name";click(b,a,b:find(s1));check("wrong current item identity rejected",calls.single==1);a.n="money_usa_204"
b=fill(a);actor_id=8;click(b,a,b:find(s1));actor_id=7;check("another actor ownership rejected",calls.single==1)
b=fill(a);server[a:id()].parent_id=8;click(b,a,b:find(s1));server[a:id()].parent_id=7;check("authoritative parent mismatch rejected",calls.single==1)
b=fill(a);server[a:id()].online=false;click(b,a,b:find(s1));server[a:id()].online=true;check("offline CSE rejected",calls.single==1)
b=fill(a);a.owner=8;click(b,a,b:find(s1));a.owner=7;check("client parent mismatch rejected",calls.single==1)
b=fill(a);b.change_on_signal=true;click(b,a,b:find(s1));check("existing signal menu mutation invalidates pending dispatch",calls.single==1)
b=fill(a);local alltag=b:find(sa);gone(a2);click(b,a,alltag);check("all rechecks actual present count",calls.all==1)
b=new_box();b.fail_add=true;prop_box_add_items(b,a,1);check("failed dynamic tag leaves stock use available",b:find("stock use")==12 and not b:find(s1));b=fill(a,2);check("non-inventory mode unchanged",not b:find(s1) and #b.rows==2)
b=fill(a);local bad=b:find(s1);original_failure=true;assert(not pcall(click,b,a,bad));original_failure=false;click(b,a,bad);check("original error not retried",calls.single==2);gone(a)
local m3=new_item(206,"money_loot");local m4=new_item(207,"money_loot");b=fill(m3);click(b,m3,b:find(s1));b=fill(m4);check("pending sibling prevents all but other single still possible",b:find(s1) and not b:find(sa));click(b,m4,b:find(s1));check("other single independent original",calls.single==4);gone(m3);gone(m4)
local reuse=new_item(206,"money_loot",nil,"money_loot_new206");b=fill(reuse);check("reused new identity can unpack after prior release",b:find(s1)~=nil)
check("all calls only original two routines and signals preserved",calls.all==1 and calls.single==4 and #trace>40)
print("MOCKED_MONEY_CONTEXT_DISPATCH_PASS")