-- OP22 money-pack context actions: use existing native dynamic property-box tags.
-- No property-box/item userdata retained across callbacks. The original routines own
-- money, sound, achievement and release semantics; this bridge validates dispatch only.
local money_pack_sections={money_loot=true,money_euro=true,money_usa=true}
local money_pending_actor=nil
local money_pending={}

local function money_identity(item,mode)
	if mode~=1 or not item or not db.actor then return nil end
	local ok,r=pcall(function()
		if not db.actor:alive() then return nil end
		local section=item:section()
		if not money_pack_sections[section] then return nil end
		return {actor_id=db.actor:id(),id=item:id(),section=section,name=item:name()}
	end)
	return ok and r or nil
end

local function money_box_tags(box)
	local ok,r=pcall(function()
		if not box or not box:IsAlive() then return nil end
		local tags,counts={},{}
		for i=0,box:GetItemsCount()-1 do
			local tag=box:GetItemTagByIdx(i)
			if type(tag)~="number" then return nil end
			tags[#tags+1]=tostring(tag)
			counts[tag]=(counts[tag] or 0)+1
		end
		return {signature=table.concat(tags,","),counts=counts}
	end)
	return ok and r or nil
end

-- All matching packs used by the original unpack-all must be actual online
-- actor-owned client inventory items and matching authoritative CSE records.
local function money_snapshot(wanted)
	local ok,result=pcall(function()
		local actor=db.actor
		if not actor or not actor:alive() or actor:id()~=wanted.actor_id then return nil end
		local inventory,valid={},true
		op22_compat.each_item(actor,function(item)
			if not item or not money_pack_sections[item:section()] then return end
			local id,section,name=item:id(),item:section(),item:name()
			local parent=item:parent();local server=alife():object(id)
			if inventory[id] or not parent or parent:id()~=wanted.actor_id or not server or server.online~=true or server.parent_id~=wanted.actor_id or server:section_name()~=section then
				valid=false;return
			end
			inventory[id]={item=item,id=id,section=section,name=name}
		end)
		if not valid then return nil end
		if money_pending_actor~=wanted.actor_id then money_pending_actor=wanted.actor_id;money_pending={} end
		-- A queued online release is not a second opportunity to unpack the same ID.
		-- Prune only after an authoritative snapshot no longer contains that identity.
		for id,old in pairs(money_pending) do
			local now=inventory[id]
			if not now or now.section~=old.section or now.name~=old.name then money_pending[id]=nil end
		end
		local selected=inventory[wanted.id]
		if not selected or selected.section~=wanted.section or selected.name~=wanted.name then return nil end
		local matching,any_pending={},false
		for id,item in pairs(inventory) do
			if item.section==wanted.section then
				matching[#matching+1]=item
				if money_pending[id] then any_pending=true end
			end
		end
		return {selected=selected,matching=matching,any_pending=any_pending}
	end)
	return ok and result or nil
end

local function money_add_unique(box,label,position,before)
	local tag=box:AddItem(translate(label),position)
	local after=money_box_tags(box)
	if type(tag)~="number" or tag<=0 or not after or before.counts[tag] or after.counts[tag]~=1 then return nil,after end
	return tag,after
end

local function money_fill(box,wanted,epoch)
	if not wanted or money_box_epoch~=epoch then return end
	local snap=money_snapshot(wanted);local tags=money_box_tags(box)
	if not snap or not tags then return end
	if money_pending[wanted.id] then
		-- Native use must not duplicate a context action whose release is queued.
		box:RemoveItem(ui_events.INVENTORY_EAT_ACTION);return
	end
	local single,after=money_add_unique(box,"ui_unpack_single_money",0,tags)
	-- Preserve the usable stock row if native script-tag insertion failed.
	if not single then return end
	local actions={[single]="single"}
	if #snap.matching>=2 and not snap.any_pending then
		local all=money_add_unique(box,"ui_unpack_all_money",1,after)
		if all then actions[all]="all" end
	end
	box:RemoveItem(ui_events.INVENTORY_EAT_ACTION)
	local final=money_box_tags(box)
	if not final then return end
	for tag in pairs(actions) do if final.counts[tag]~=1 then return end end
	money_box_context={epoch=epoch,identity=wanted,actions=actions,signature=final.signature}
end

local function money_dispatch(box,wanted,tag,context,epoch)
	if not wanted or not context or context.epoch~=epoch or money_box_epoch~=epoch then return end
	local old=context.identity
	if old.actor_id~=wanted.actor_id or old.id~=wanted.id or old.section~=wanted.section or old.name~=wanted.name then return end
	local action=context.actions[tag]
	if not action then return end
	-- Native box tags are assigned per fill; re-read actual list and selection after
	-- existing signal subscribers have run. Never invoke a stale or changed menu.
	local tags=money_box_tags(box)
	if not tags or tags.signature~=context.signature or tags.counts[tag]~=1 then return end
	local selected=box:GetSelectedItem()
	if not selected or selected:GetTAG()~=tag then return end
	local snap=money_snapshot(wanted)
	if not snap or money_pending[wanted.id] then return end
	if action=="all" and (#snap.matching<2 or snap.any_pending) then return end
	local targets=action=="all" and snap.matching or {snap.selected}
	for _,v in ipairs(targets) do money_pending[v.id]={section=v.section,name=v.name} end
	-- Original callbacks ignore ownerWnd; never fabricate the legacy owner API.
	-- Do not swallow original failures or retry after a currency mutation.
	if action=="single" then callback_ui.unpack_single_money(nil,snap.selected.item)
	else callback_ui.unpack_all_money(nil,snap.selected.item) end
end