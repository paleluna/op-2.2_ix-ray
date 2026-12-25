
local paths={["$fs_root$"]="C:/fixture",["$app_data_root$"]="C:/fixture/"..APP,["$game_saves$"]="C:/fixture/"..APP.."/savedgames",["$game_scripts$"]="C:/fixture/"..SCRIPT,["$game_config$"]="C:/fixture/"..CONFIG,["$screenshots$"]="C:/fixture/"..APP.."/screenshots",["$logs$"]="C:/fixture/"..APP.."/logs",["$game_settings$"]="C:/fixture/"..APP.."/settings"}
function getFS()return {path_exist=function(_,n)return paths[n]~=nil end,update_path=function(_,n)return paths[n]end}end
function save_extension()return ".scop"end
assert(guard())
paths["$game_config$"]="C:/actual/gamedata"; assert(not guard())
paths["$game_config$"]="C:/fixture/"..CONFIG
local sha=string.rep("a",64)
local function token(seq,fr,verb,id,x,y,price)
 return table.concat({"A36",seq,fr,verb,id,x,y,sha,price},":")
end
local w="op22_a36_trade_wide";local s="op22_a36_trade_standard"
assert(gate_parse(token(1,111,"select_bag",39198,200,400,0),nil,1,111,w))
assert(not gate_parse(token(1,110,"select_bag",39198,200,400,0),nil,1,111,w))
assert(not gate_parse(token(1,111,"select_bag",39196,200,400,0),nil,1,111,w))
assert(not gate_parse(token(1,111,"select_bag",39198,700,400,0),nil,1,111,w))
assert(not gate_parse(token(1,111,"select_bag",39198,200,400,10),nil,1,111,w))
assert(not gate_parse(token(1,111,"select_bag",39198,200,400,0),"extra",1,111,w))
S.selected={x=200,y=400}
assert(gate_parse(token(2,112,"offer",39198,200,400,0),nil,2,112,w))
assert(not gate_parse(token(2,112,"offer",39198,250,400,0),nil,2,112,w))
assert(gate_parse(token(3,113,"select_offer",39198,420,350,28),nil,3,113,w))
assert(not gate_parse(token(3,113,"select_offer",39198,420,350,0),nil,3,113,w))
S.price=28;S.selected={x=420,y=350}
assert(gate_parse(token(4,114,"cancel",39198,420,350,28),nil,4,114,w))
assert(not gate_parse(token(4,114,"cancel",39198,420,350,29),nil,4,114,w))
assert(gate_parse(token(5,115,"confirm",39198,0,0,0),nil,5,115,w))
assert(not gate_parse(token(5,115,"confirm",39198,1,1,0),nil,5,115,w))
assert(not gate_parse(token(1,111,"select_bag",39198,200,400,0),nil,1,111,"modern"))
assert(gate_parse(token(1,111,"select_bag",39198,80,400,0),nil,1,111,s))
assert(not gate_parse(token(1,111,"select_bag",39198,335,400,0),nil,1,111,s))
