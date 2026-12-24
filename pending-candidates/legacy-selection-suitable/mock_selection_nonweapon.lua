-- Actual extracted nonweapon original callback in actual Lua DLL.
-- Model owner is test-only; production candidate passes actual CUIInventoryWnd.
local count=0
local function check(name,ok)assert(ok,name);count=count+1 end
ui_windows_types={WT_INVENTORY=0,WT_TRADE=1,WT_CARBODY=2,WT_UNKNOWN=-1}
iAmOutfit={[10]=true}
iAmKnife={}
iAmWeapon={}
local owner={typ=0,sections={},calls=0,clears=0}
function owner:GetUIWindowType()return self.typ end
function owner:ClearAllSuitables()self.sections={};self.clears=self.clears+1 end
function owner:SetSuitableBySection(x)
 self.calls=self.calls+1
 if type(x)=="table"then for _,s in pairs(x)do if type(s)=="string"then self.sections[s]=true end end
 elseif type(x)=="string"then self.sections[x]=true end
end
local function selected(section,id)
 local game_object={section=function()return section end,clsid=function()return id end}
 return{GetInventoryItem=function()return{GetGameObject=function()return game_object end}end}
end
on_cell_after_select(owner,nil,false)
check("nil_selection_no_policy",owner.calls==0)
owner.typ=1
on_cell_after_select(owner,selected("novice_outfit",10),false)
check("noninventory_no_policy",owner.calls==0)
owner.typ=0
owner.sections.previous_native=true
on_cell_after_select(owner,selected("novice_outfit",10),true)
check("ordinary_outfit_adds_original_repair_section",owner.sections.repair_item_outfit and owner.sections.previous_native and owner.calls==1 and owner.clears==0)
owner.sections={}
on_cell_after_select(owner,selected("exo_mil_exoskeleton",10),false)
check("original_outfit_special_sections_additive",owner.sections.repair_item_outfit and owner.sections.doc_10 and owner.sections.doc_1 and owner.sections.doc_8 and owner.calls==3)
owner.sections={}
on_cell_after_select(owner,selected("doc_10",99),false)
check("original_upgrade_backreferences",owner.sections.exo_mil_exoskeleton and owner.sections.exo_mil_exoskeleton_add and owner.sections.exo_mil_exoskeleton_addr and owner.sections.exo_mil_exoskeleton_addrs and owner.calls==4)
owner.sections={}
on_cell_after_select(owner,selected("bread",99),false)
check("ordinary_unrelated_nonweapon_no_policy",next(owner.sections)==nil and owner.calls==4)
owner:SetSuitableBySection({"first",true,[99]="second"})
check("reference_owner_table_string_values_only",owner.sections.first and owner.sections.second and owner.sections[true]==nil)
owner:ClearAllSuitables()
check("reference_owner_clear",next(owner.sections)==nil and owner.clears==1)
assert(count==8)

