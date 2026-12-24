net_cse_alife_inventory_item={}
function can_ver(ver) return true end
this={_w_f32=function(pk,v) assert(type(v)=='number'); pk[#pk+1]=v end,
_w_l32szv=function(pk,v) assert(type(v)=='table');pk[#pk+1]=#v end,
_w_b8=function(pk,v) assert(type(v)=='boolean');pk[#pk+1]=v and 1 or 0 end}
local self={}
	self.st_props = {
		{ name = 'condition', type = 'f32', default = 1.0 },
		{ name = 'upgrades', type = 'l32szv', default = {} },
		-- IX current native v136 CSE_ALifeItem state (actual persisted mass).
		{ name = 'weight_override', type = 'b8', default = false },
		{ name = 'weight', type = 'f32', default = 0 }
	}
function net_cse_alife_inventory_item:_write_st_props(data,pk)
	-- Preserve explicit false on the actual native mass override flag.
	-- Do not coerce it to numeric zero via the generic truthy fallback.
	for _,prop in ipairs(self.st_props) do
		if can_ver(prop.ver) then
			local value = data[prop.name]
			if value == nil then value = prop.default end
			if value == nil then value = 0 end
			this["_w_"..prop.type](pk, value)
		end
	end
end

for _,val in ipairs({false,true}) do
 local pk={};net_cse_alife_inventory_item._write_st_props(self,{condition=0.42,upgrades={"x"},weight_override=val,weight=19.25},pk)
 assert(#pk==4 and pk[1]==0.42 and pk[2]==1 and pk[3]==(val and 1 or 0) and pk[4]==19.25)
end
local pk={};net_cse_alife_inventory_item._write_st_props(self,{weight=0},pk)
assert(#pk==4 and pk[3]==0 and pk[4]==0)
print('M_NETPK_MASS_STATE_LOGIC PASS: false/true/nil intentionally mapped to raw 0/1/0 with strict bool type; condition/upgrades/weight order intact')
