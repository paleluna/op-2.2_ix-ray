-- Exact state_matches and checked_inventory extracted; mocked native inputs only.
local asserted=0;local function yes(x)assert(x);asserted=asserted+1 end;local function no(x)yes(not x)end
local owner={iterate_inventory=function(self,fun,arg)for i=1,self.count do fun(self,{id=function()return i end})end end,count=4}
local n=0;checked_inventory(owner,function(o)n=n+1 end);yes(n==4)
n=0;no(pcall(checked_inventory,owner,function(o)n=n+1;if n==2 then error("callback")end end));yes(n==2)
local unknown={count=1,iterate_inventory=function(self,fun,arg)fun(self,nil)end};no(pcall(checked_inventory,unknown,function()end))
owner.count=2050;no(pcall(checked_inventory,owner,function()end));owner.count=1
local bad={iterate_inventory=function()error("native iterator fail")end};no(pcall(checked_inventory,bad,function()end))
local actor={};local partner={};local arows="ACTOR";local slots="SLOTS";local active=3;local money=100;local P="PARTNER";local beer=0;local owns=false;local nw=50;local ui_actor="100 RU";local ui_p="50 RU";local flags="f";local TARGET=39198
S={baseline={actor_without="ACTOR16",inv="ACTOR",slots="SLOTS",active=3,money=100,other=50,partner="PARTNER",partner_plus="PARTNER_PLUS",partner_beer_count=0},story="f",sale_price=28,buy_price=35}
function finite(x)return type(x)=="number" and x==x and math.abs(x)<100000000 end
function snapshot(a,missing)return arows,slots,active,money end
function partner_snapshot(n)return P,{[TARGET]=owns},beer end
function wallet_text()return ui_actor,ui_p end
function receipt_flags()return flags end
function partner:money()return nw end
yes(state_matches(actor,{},partner,"tag",false,false));owns=true;no(pcall(state_matches,actor,{},partner,"tag",false,false));owns=false
arows="ACTOR16";money=128;nw=22;P="PARTNER_PLUS";owns=true;beer=1;ui_actor="128 RU";ui_p="22 RU";yes(state_matches(actor,{},partner,"tag",true,false))
nw=21;ui_p="21 RU";no(pcall(state_matches,actor,{},partner,"tag",true,false));nw=22;ui_p="? RU";no(pcall(state_matches,actor,{},partner,"tag",true,false));ui_p="22 RU";beer=2;no(pcall(state_matches,actor,{},partner,"tag",true,false));beer=1
money=93;nw=57;arows="ACTOR";P="PARTNER";owns=false;beer=0;ui_actor="93 RU";ui_p="57 RU";yes(state_matches(actor,{},partner,"tag",true,true))
flags="changed";no(pcall(state_matches,actor,{},partner,"tag",true,true));flags="f";slots="changed";no(pcall(state_matches,actor,{},partner,"tag",true,true));slots="SLOTS";active=9;no(pcall(state_matches,actor,{},partner,"tag",true,true))
print("A55_EXACT_INVENTORY_MONEY_MODEL_PASS assertions="..asserted)
