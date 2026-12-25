-- Narrow original outfit repair drop, actual native legacy inventory only.
-- No fake owner/list/cell wrappers, no condition setter here. The original
-- routine still owns acceptance, denial messages, sound, and release.
local op22_outfit_repair_pending_actor=nil
local op22_outfit_repair_pending={}
function op22_repair_outfit_drop(kit,target)
    local actor=db.actor
    if not actor or not actor:alive() or not kit or not target or
        kit:section()~="repair_item_outfit" or kit:id()==target:id() or
        target:get_slot()~=op22_compat.slots.OUTFIT then return end
    local actor_id=actor:id()
    if op22_outfit_repair_pending_actor~=actor_id then
        op22_outfit_repair_pending_actor=actor_id
        op22_outfit_repair_pending={}
    end
    local function owned(item)
        local parent=item:parent()
        local server=alife():object(item:id())
        return parent and parent:id()==actor_id and server and server.online==true
            and server.parent_id==actor_id and server:section_name()==item:section()
    end
    if not owned(kit) or not owned(target) then return end
    for id,old in pairs(op22_outfit_repair_pending) do
        local server=alife():object(id)
        if not server or server:section_name()~="repair_item_outfit" or server.parent_id~=actor_id then
            op22_outfit_repair_pending[id]=nil
        end
    end
    local id,name=kit:id(),kit:name()
    if op22_outfit_repair_pending[id]==name then return end
    local condition=target:condition()
    -- Before original execution: duplicate/reentrant native drops must not
    -- repair a second item while the actual original release is in flight.
    op22_outfit_repair_pending[id]=name
    repair_repkit(kit,target)
    if target:condition()==condition then
        -- Original denial leaves kit owned and unchanged, so a later valid
        -- attempt is allowed. A confirmed condition change keeps the claim.
        op22_outfit_repair_pending[id]=nil
    end
end

