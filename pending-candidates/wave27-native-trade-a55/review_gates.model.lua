-- Executed after exact gate definitions extracted from A55 controller.
local paths={["$fs_root$"]="C:/fixture",["$app_data_root$"]="C:/fixture/"..APP,["$game_saves$"]="C:/fixture/"..APP.."/savedgames",["$game_scripts$"]="C:/fixture/"..SCRIPT,["$game_config$"]="C:/fixture/"..CONFIG,["$screenshots$"]="C:/fixture/"..APP.."/screenshots",["$logs$"]="C:/fixture/"..APP.."/logs",["$game_settings$"]="C:/fixture/"..APP.."/settings"}
function getFS()return {path_exist=function(_,n)return paths[n]~=nil end,update_path=function(_,n)return paths[n]end}end
function save_extension()return ".scop"end
local asserted=0
local function yes(x)assert(x);asserted=asserted+1 end
local function no(x)yes(not x)end
yes(guard());paths["$game_config$"]="C:/actual/gamedata";no(guard());paths["$game_config$"]="C:/fixture/"..CONFIG
local sha=string.rep("a",64)
local function token(seq,fr,verb,id,x,y,our,theirs)
 return table.concat({"A55",seq,fr,verb,id,x,y,sha,our,theirs},":")
end
local w="op22_a55_trade_wide";local s="op22_a55_trade_standard"
local function g(seq,verb,x,y,p,q,mode)return gate_parse(token(seq,111,verb,39198,x,y,p,q),nil,seq,111,mode or w)end
yes(g(1,"select_bag",200,400,0,0));no(gate_parse(token(1,110,"select_bag",39198,200,400,0,0),nil,1,111,w))
no(gate_parse(token(1,111,"select_bag",39196,200,400,0,0),nil,1,111,w));no(g(1,"select_bag",700,400,0,0));no(g(1,"select_bag",200,400,10,0));no(g(1,"select_bag",200,400,0,1))
no(gate_parse(token(1,111,"select_bag",39198,200,400,0,0),"extra",1,111,w));S.selected={x=200,y=400};yes(g(2,"offer",200,400,0,0));no(g(2,"offer",250,400,0,0))
yes(g(3,"select_offer",420,350,28,0));no(g(3,"select_offer",420,350,0,0));no(g(3,"select_offer",420,350,28,1))
S.price=28;S.selected={x=420,y=350};yes(g(4,"cancel",420,350,28,0));no(g(4,"cancel",420,350,29,0));yes(g(5,"confirm",0,0,0,0));no(g(5,"confirm",1,1,0,0))
no(g(1,"select_bag",200,400,0,0,"modern"));yes(g(1,"select_bag",80,400,0,0,s));no(g(1,"select_bag",335,400,0,0,s))
no(g(8,"sale_perform",430,730,28,0));S.optional="sale_only";S.cancel_pass=true;S.baseline={finite_wallet=true,partner_beer=false,other=50,money=100}
yes(g(8,"sale_perform",430,730,28,0));S.baseline.finite_wallet=false;no(g(8,"sale_perform",430,730,28,0));S.baseline.finite_wallet=true;S.baseline.partner_beer=true;no(g(8,"sale_perform",430,730,28,0));S.baseline.partner_beer=false;S.baseline.other=27;no(g(8,"sale_perform",430,730,28,0));S.baseline.other=1000;S.price=251;no(g(8,"sale_perform",430,730,251,0));S.price=28
S.sold=true;S.sale_price=28;no(g(8,"sale_perform",430,730,28,0));yes(g(9,"sale_confirm",0,0,0,0));no(g(12,"buy_perform",430,730,0,35));S.optional="sale_buyback";S.sale_pass=true
yes(g(10,"select_partner_bag",700,500,0,0));yes(g(10,"select_partner_bag",750,500,0,0,s));no(g(10,"select_partner_bag",600,500,0,0));S.selected={x=700,y=500};yes(g(11,"buy_offer",700,500,0,0));no(g(11,"buy_offer",750,500,0,0));yes(g(12,"buy_perform",430,730,0,35));no(g(12,"buy_perform",430,730,0,129));no(g(12,"buy_perform",430,730,1,35));no(g(12,"buy_perform",430,730,0,251));S.bought=true;no(g(12,"buy_perform",430,730,0,35));yes(g(13,"buy_confirm",0,0,0,0));yes(g(14,"leave",555,730,0,0))
print("A55_EXACT_REVIEW_GATES_PASS assertions="..asserted)
