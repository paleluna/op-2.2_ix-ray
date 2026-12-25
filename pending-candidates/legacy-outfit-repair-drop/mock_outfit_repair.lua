-- Actual extracted original outfit logic + actual new bridge; isolated fake game objects.
local total=0
local function check(name,v) assert(v,name);total=total+1 end
local actors={}
local actor={aid=1,enemy=false,living=true}
function actor:id()return self.aid end
function actor:alive()return self.living end
function actor:enemy_see_actor()return self.enemy end
db={actor=actor}
op22_compat={slots={OUTFIT=6}}
local difficulty=0
level={get_game_difficulty=function()return difficulty end}
local servers={}
function alife()return {object=function(self,id)return servers[id]end}end
local notifications,sounds,releases={},0,{}
function sms(t)table.insert(notifications,t)end
function translate(s)return s end
zvuki={use_snd=function(o)sounds=sounds+1 end}
function release(o)releases[#releases+1]=o:id()end -- real online release queued, model deliberately retains CSE
function abort(...) error("unexpected original abort")end
local function item(id,section,slot,condition,owner)
 local o={i=id,s=section,slot=slot,c=condition or 1,p=owner or actor,n=section.."_"..id}
 function o:id()return self.i end
 function o:section()return self.s end
 function o:get_slot()return self.slot end
 function o:condition()return self.c end
 function o:set_condition(v)self.c=v end
 function o:parent()return self.p end
 function o:name()return self.n end
 local serv={parent_id=o.p:id(),online=true,section_name=function()return section end}
 servers[id]=serv;return o
end
local kit=item(10,"repair_item_outfit",0,1)
local target=item(11,"outfit_benign",6,.80)
op22_repair_outfit_drop(kit,target)
check("original_success_condition_and_release",math.abs(target.c-.90)<.00001 and #releases==1 and releases[1]==10 and sounds==1)
op22_repair_outfit_drop(kit,target)
check("queued_release_duplicate_no_repair",math.abs(target.c-.90)<.00001 and #releases==1 and sounds==1)
local other=item(12,"outfit_other",6,.80)
op22_repair_outfit_drop(kit,other)
check("queued_duplicate_different_target_denied",other.c==.80 and #releases==1)
servers[10]=nil
op22_repair_outfit_drop(kit,other)
check("missing_authoritative_cse_no_repair",other.c==.80 and #releases==1)
local kit2=item(13,"repair_item_outfit",0,1)
actor.enemy=true
op22_repair_outfit_drop(kit2,other)
check("enemy_denial_original_notification",other.c==.80 and notifications[#notifications]=="no_repair_enemies_nearby"and #releases==1)
actor.enemy=false
op22_repair_outfit_drop(kit2,other)
check("denial_releases_claim_for_valid_retry",math.abs(other.c-.90)<.00001 and #releases==2 and releases[2]==13)
local kit3=item(14,"repair_item_outfit",0,1)
local poor=item(15,"outfit_poor",6,.5)
op22_repair_outfit_drop(kit3,poor)
check("too_damaged_original_denial",poor.c==.5 and notifications[#notifications]=="repair_repkit_1"and #releases==2)
poor.c=.81;difficulty=3
op22_repair_outfit_drop(kit3,poor)
check("original_difficulty_condition_gain",math.abs(poor.c-.86)<.00001 and #releases==3)
local kit4=item(16,"repair_item_outfit",0,1)
local full=item(17,"outfit_full",6,1)
op22_repair_outfit_drop(kit4,full)
check("already_repaired_original_denial",full.c==1 and notifications[#notifications]=="repair_repkit_0"and #releases==3)
local wrong=item(18,"benign_other",0,.80)
op22_repair_outfit_drop(kit4,wrong)
check("wrong_target_slot_not_routed",wrong.c==.80 and #releases==3)
local wrongkit=item(19,"benign_other",0,1)
op22_repair_outfit_drop(wrongkit,other)
check("unrelated_drag_not_routed",other.c<.91 and #releases==3)
servers[16].online=false
op22_repair_outfit_drop(kit4,other)
check("offline_kit_rejected",other.c<.91 and #releases==3)
servers[16].online=true;servers[12].parent_id=99
op22_repair_outfit_drop(kit4,other)
check("foreign_server_owner_rejected",other.c<.91 and #releases==3)
servers[12].parent_id=1;actor.living=false
op22_repair_outfit_drop(kit4,other)
check("dead_actor_rejected",other.c<.91 and #releases==3)
actor.living=true
op22_repair_outfit_drop(kit4,other)
check("valid_retry_after_nonownership_rejection",math.abs(other.c-.95)<.00001 and #releases==4 and releases[4]==16)
assert(total==15)


