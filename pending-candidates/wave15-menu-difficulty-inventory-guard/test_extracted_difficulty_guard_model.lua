local level={}
local world=false;local set_calls=0;local set_value;local fail_set=false
function level.present()return world end
local function setter_console_param(k,v)assert(k=="g_game_difficulty");set_calls=set_calls+1;if fail_set then error("native console error")end;set_value=v end
local function old(param_value)
setter_console_param("g_game_difficulty",param_value)
				_G.Inventory.need_update = true
end
local function new(param_value)
setter_console_param("g_game_difficulty",param_value)
				-- Standalone main menu has no actor inventory yet; its constructor starts dirty.
				if _G.Inventory ~= nil or level.present() then
					_G.Inventory.need_update = true
				end
end
local checked=0
world=false;_G.Inventory=nil;set_calls=0;assert(not pcall(old,"gd_master") and set_calls==1);set_calls=0
assert(pcall(new,"gd_master") and set_calls==1 and set_value=="gd_master" and _G.Inventory==nil);checked=checked+1
world=true;_G.Inventory={need_update=false};set_calls=0;assert(pcall(new,"gd_stalker") and _G.Inventory.need_update==true and set_calls==1);checked=checked+1
world=false;_G.Inventory={need_update=false};set_calls=0;assert(pcall(new,"gd_stalker") and _G.Inventory.need_update==true and set_calls==1);checked=checked+1
world=true;_G.Inventory=nil;set_calls=0;assert(not pcall(new,"gd_stalker") and set_calls==1 and _G.Inventory==nil);checked=checked+1
world=false;_G.Inventory=false;set_calls=0;assert(not pcall(new,"gd_stalker") and set_calls==1 and _G.Inventory==false);checked=checked+1
world=false;_G.Inventory={need_update=false};set_calls=0;fail_set=true;assert(not pcall(new,"gd_stalker") and set_calls==1 and _G.Inventory.need_update==false);checked=checked+1
assert(checked==6);return checked
