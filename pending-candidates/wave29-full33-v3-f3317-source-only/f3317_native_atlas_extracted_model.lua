local S={phase='test'}
local function frame()return 1 end
local function emit(s)end
local function finite(x)return type(x)=='number' and x==x and math.abs(x)<100000000 end
local function norm(s)return type(s)=='string' and s or '' end
local CASE_ID="F33-17"
local BASE_H,BASE_I,TARGET_H,TARGET_I="default_hud","default_medium","cop","project_x_medium"
local ROSTER_H,ROSTER_I={"advancer","asket","asket_v2","cop","cop_v2","cop_v3","default_hud","heroin_zero","heroin_zero_v2","modern","neoclassic","oracle_new","overhaul","overhaul_2","overhaul_light","pda","serafim","stalker_shoc"},{"alter_dark","alter_light","alter_medium","classic_fly_dark","classic_fly_light","classic_fly_medium","default","default_light","default_medium","homyak_dark","homyak_light","homyak_medium","project_x_dark","project_x_light","project_x_medium"}
local HUD_ATLAS,HUD_COUNT,HUD_PATH={["cop"]={["ui_hud_button_voting_01_d"]={65.0,504.0,102.0,529.0},["ui_hud_button_voting_01_e"]={65.0,429.0,102.0,454.0},["ui_hud_button_voting_01_h"]={65.0,454.0,102.0,479.0},["ui_hud_button_voting_01_t"]={65.0,479.0,102.0,504.0},["ui_hud_button_voting_02_d"]={65.0,604.0,102.0,629.0},["ui_hud_button_voting_02_e"]={65.0,529.0,102.0,554.0},["ui_hud_button_voting_02_h"]={65.0,554.0,102.0,579.0},["ui_hud_button_voting_02_t"]={65.0,579.0,102.0,604.0},["ui_hud_button_voting_03_d"]={65.0,704.0,102.0,729.0},["ui_hud_button_voting_03_e"]={65.0,629.0,102.0,654.0},["ui_hud_button_voting_03_h"]={65.0,654.0,102.0,679.0},["ui_hud_button_voting_03_t"]={65.0,679.0,102.0,704.0},["ui_hud_frag"]={509.0,0.0,745.0,40.0},["ui_hud_fragBig"]={745.0,0.0,981.0,40.0},["ui_hud_frame_clock"]={196.0,137.0,342.0,201.0},["ui_hud_frame_money"]={409.0,0.0,509.0,65.0},["ui_hud_frame_moneyNumber"]={905.0,746.0,1024.0,792.0},["ui_hud_frame_patron"]={128.0,0.0,340.0,130.0},["ui_hud_frame_rank"]={349.0,0.0,409.0,65.0},["ui_hud_frame_stamina"]={0.0,226.0,97.0,353.0},["ui_hud_frame_voting"]={424.0,375.0,1024.0,746.0},["ui_hud_frame_voting_dop"]={451.0,306.0,1024.0,375.0},["ui_hud_frame_voting_dop2"]={451.0,336.0,1024.0,375.0},["ui_hud_grenadetarget_d"]={0.0,927.0,91.0,1019.0},["ui_hud_grenadetarget_e"]={91.0,927.0,182.0,1019.0},["ui_hud_icon_PDA"]={55.0,820.0,79.0,844.0},["ui_hud_icon_armour"]={228.0,204.0,247.0,222.0},["ui_hud_icon_artefact"]={289.0,226.0,353.0,290.0},["ui_hud_icon_car"]={190.0,204.0,209.0,222.0},["ui_hud_icon_drop"]={225.0,290.0,289.0,354.0},["ui_hud_icon_eat"]={161.0,226.0,225.0,290.0},["ui_hud_icon_exo_charge"]={355.0,226.0,419.0,290.0},["ui_hud_icon_goodmode"]={161.0,290.0,225.0,354.0},["ui_hud_icon_health"]={209.0,204.0,228.0,222.0},["ui_hud_icon_hercules"]={289.0,358.0,353.0,422.0},["ui_hud_icon_psycho"]={225.0,226.0,289.0,290.0},["ui_hud_icon_radiation"]={97.0,290.0,161.0,354.0},["ui_hud_icon_sleep"]={97.0,226.0,161.0,290.0},["ui_hud_icon_sleepless"]={355.0,358.0,419.0,422.0},["ui_hud_icon_weapon"]={289.0,290.0,353.0,354.0},["ui_hud_icon_weight"]={355.0,290.0,419.0,354.0},["ui_hud_map"]={118.0,426.0,418.0,726.0},["ui_hud_map_counter"]={0.0,194.0,35.0,226.0},["ui_hud_shk_armour"]={440.0,805.0,630.0,823.0},["ui_hud_shk_armour_21"]={662.0,805.0,852.0,823.0},["ui_hud_shk_car"]={440.0,780.0,630.0,800.0},["ui_hud_shk_car_21"]={662.0,780.0,852.0,800.0},["ui_hud_shk_health"]={440.0,759.0,630.0,777.0},["ui_hud_shk_health_21"]={662.0,759.0,852.0,777.0},["ui_hud_shk_light"]={474.0,70.0,484.0,178.0},["ui_hud_shk_light_21"]={474.0,141.0,479.0,191.0},["ui_hud_shk_noise"]={484.0,70.0,494.0,178.0},["ui_hud_shk_noise_21"]={480.0,141.0,485.0,191.0},["ui_hud_shk_rad"]={230.0,930.0,350.0,939.0},["ui_hud_shk_stamina"]={440.0,849.0,630.0,869.0},["ui_hud_shkala_armor"]={185.0,0.0,349.0,38.0},["ui_hud_shkala_car"]={0.0,151.0,187.0,179.0},["ui_hud_shkala_health"]={128.0,0.0,340.0,55.0},["ui_hud_shkala_rad"]={210.0,930.0,305.0,937.0},["ui_hud_soldier_climb"]={0.0,578.0,64.0,653.0},["ui_hud_soldier_creep"]={0.0,353.0,64.0,428.0},["ui_hud_soldier_crouch"]={65.0,354.0,129.0,429.0},["ui_hud_soldier_normal"]={0.0,428.0,64.0,503.0},["ui_hud_soldier_run"]={0.0,653.0,64.0,728.0},["ui_hud_soldier_sprint"]={0.0,503.0,64.0,578.0},["ui_hud_stamina"]={347.0,190.0,403.0,197.0},["ui_hud_stamina_full"]={0.0,0.0,120.0,116.0},["ui_hud_status_blue_01"]={0.0,728.0,46.0,775.0},["ui_hud_status_blue_02"]={0.0,775.0,46.0,822.0},["ui_hud_status_blue_03"]={0.0,822.0,46.0,869.0},["ui_hud_status_blue_04"]={0.0,869.0,46.0,916.0},["ui_hud_status_blue_05"]={667.0,40.0,713.0,87.0},["ui_hud_status_green_01"]={713.0,40.0,759.0,87.0},["ui_hud_status_green_02"]={759.0,40.0,805.0,87.0},["ui_hud_status_green_03"]={805.0,40.0,851.0,87.0},["ui_hud_status_green_04"]={851.0,40.0,897.0,87.0},["ui_hud_status_green_05"]={897.0,40.0,943.0,87.0},["ui_hud_teamF_counter"]={981.0,0.0,1017.0,70.0},["ui_hud_teamF_counterC"]={572.0,65.0,605.0,98.0},["ui_hud_teamF_leftS"]={494.0,65.0,533.0,108.0},["ui_hud_teamF_line"]={0.0,1020.0,404.0,1024.0},["ui_hud_teamF_rightS"]={533.0,65.0,572.0,108.0},["ui_mg_progress_efficiency_empty"]={161.0,363.0,281.0,380.0},["ui_mg_progress_efficiency_full"]={161.0,381.0,281.0,398.0},["ui_patch_back"]={421.0,239.0,1024.0,290.0},["ui_patch_progress"]={621.0,227.0,1024.0,237.0}},["default_hud"]={["ui_hud_button_voting_01_d"]={65.0,504.0,102.0,529.0},["ui_hud_button_voting_01_e"]={65.0,429.0,102.0,454.0},["ui_hud_button_voting_01_h"]={65.0,454.0,102.0,479.0},["ui_hud_button_voting_01_t"]={65.0,479.0,102.0,504.0},["ui_hud_button_voting_02_d"]={65.0,604.0,102.0,629.0},["ui_hud_button_voting_02_e"]={65.0,529.0,102.0,554.0},["ui_hud_button_voting_02_h"]={65.0,554.0,102.0,579.0},["ui_hud_button_voting_02_t"]={65.0,579.0,102.0,604.0},["ui_hud_button_voting_03_d"]={65.0,704.0,102.0,729.0},["ui_hud_button_voting_03_e"]={65.0,629.0,102.0,654.0},["ui_hud_button_voting_03_h"]={65.0,654.0,102.0,679.0},["ui_hud_button_voting_03_t"]={65.0,679.0,102.0,704.0},["ui_hud_frag"]={509.0,0.0,745.0,40.0},["ui_hud_fragBig"]={745.0,0.0,981.0,40.0},["ui_hud_frame_clock"]={196.0,137.0,342.0,201.0},["ui_hud_frame_money"]={409.0,0.0,509.0,65.0},["ui_hud_frame_moneyNumber"]={905.0,746.0,1024.0,792.0},["ui_hud_frame_patron"]={192.0,72.0,349.0,137.0},["ui_hud_frame_rank"]={349.0,0.0,409.0,65.0},["ui_hud_frame_stamina"]={0.0,226.0,97.0,353.0},["ui_hud_frame_voting"]={424.0,375.0,1024.0,746.0},["ui_hud_frame_voting_dop"]={451.0,306.0,1024.0,375.0},["ui_hud_frame_voting_dop2"]={451.0,336.0,1024.0,375.0},["ui_hud_grenadetarget_d"]={450.0,925.0,630.0,1015.0},["ui_hud_grenadetarget_e"]={630.0,928.0,810.0,1018.0},["ui_hud_icon_PDA"]={1070.0,241.0,1094.0,265.0},["ui_hud_icon_armour"]={1423.0,32.0,1444.0,48.0},["ui_hud_icon_artefact"]={289.0,226.0,353.0,290.0},["ui_hud_icon_car"]={190.0,204.0,209.0,222.0},["ui_hud_icon_drop"]={225.0,290.0,289.0,354.0},["ui_hud_icon_eat"]={161.0,226.0,225.0,290.0},["ui_hud_icon_exo_charge"]={355.0,226.0,419.0,290.0},["ui_hud_icon_goodmode"]={161.0,290.0,225.0,354.0},["ui_hud_icon_health"]={1548.0,0.0,1569.0,32.0},["ui_hud_icon_hercules"]={289.0,358.0,353.0,422.0},["ui_hud_icon_psycho"]={225.0,226.0,289.0,290.0},["ui_hud_icon_radiation"]={97.0,290.0,161.0,354.0},["ui_hud_icon_sleep"]={97.0,226.0,161.0,290.0},["ui_hud_icon_sleepless"]={355.0,358.0,419.0,422.0},["ui_hud_icon_weapon"]={289.0,290.0,353.0,354.0},["ui_hud_icon_weight"]={355.0,290.0,419.0,354.0},["ui_hud_map"]={1024.0,0.0,1373.0,241.0},["ui_hud_map_counter"]={1024.0,241.0,1068.0,266.0},["ui_hud_s12"]={1034.0,378.0,1238.0,476.0},["ui_hud_s12_21"]={1110.0,614.0,1326.0,710.0},["ui_hud_s12l"]={1030.0,510.0,1562.0,951.0},["ui_hud_shk_armour"]={1373.0,40.0,1473.0,45.0},["ui_hud_shk_car"]={1600.0,40.0,1800.0,55.0},["ui_hud_shk_health"]={1373.0,30.0,1473.0,35.0},["ui_hud_shk_light"]={1378.0,50.0,1383.0,120.0},["ui_hud_shk_noise"]={1373.0,50.0,1378.0,120.0},["ui_hud_shk_rad"]={1376.0,17.0,1480.0,25.0},["ui_hud_shk_stamina"]={1373.0,35.0,1473.0,40.0},["ui_hud_shkala_armor"]={1373.0,0.0,1483.0,9.0},["ui_hud_shkala_car"]={1600.0,0.0,1775.0,26.0},["ui_hud_shkala_health"]={1373.0,0.0,1483.0,24.0},["ui_hud_shkala_rad"]={1376.0,0.0,1496.0,9.0},["ui_hud_soldier_climb"]={0.0,578.0,65.0,653.0},["ui_hud_soldier_creep"]={0.0,353.0,65.0,428.0},["ui_hud_soldier_crouch"]={65.0,354.0,130.0,429.0},["ui_hud_soldier_normal"]={0.0,428.0,65.0,503.0},["ui_hud_soldier_run"]={0.0,653.0,65.0,728.0},["ui_hud_soldier_sprint"]={0.0,503.0,65.0,578.0},["ui_hud_stamina"]={347.0,190.0,403.0,197.0},["ui_hud_stamina_full"]={1383.0,50.0,1392.0,199.0},["ui_hud_status_blue_01"]={0.0,728.0,46.0,775.0},["ui_hud_status_blue_02"]={0.0,775.0,46.0,822.0},["ui_hud_status_blue_03"]={0.0,822.0,46.0,869.0},["ui_hud_status_blue_04"]={0.0,869.0,46.0,916.0},["ui_hud_status_blue_05"]={667.0,40.0,713.0,87.0},["ui_hud_status_green_01"]={713.0,40.0,759.0,87.0},["ui_hud_status_green_02"]={759.0,40.0,805.0,87.0},["ui_hud_status_green_03"]={805.0,40.0,851.0,87.0},["ui_hud_status_green_04"]={851.0,40.0,897.0,87.0},["ui_hud_status_green_05"]={897.0,40.0,943.0,87.0},["ui_hud_teamF_counter"]={981.0,0.0,1017.0,70.0},["ui_hud_teamF_counterC"]={572.0,65.0,605.0,98.0},["ui_hud_teamF_leftS"]={494.0,65.0,533.0,108.0},["ui_hud_teamF_line"]={0.0,1020.0,404.0,1024.0},["ui_hud_teamF_rightS"]={533.0,65.0,572.0,108.0},["ui_mg_progress_efficiency_empty"]={161.0,363.0,281.0,380.0},["ui_mg_progress_efficiency_full"]={161.0,381.0,281.0,398.0},["ui_patch_back"]={421.0,239.0,1024.0,290.0},["ui_patch_progress"]={621.0,227.0,1024.0,237.0}}},{["cop"]=86,["default_hud"]=84},{["cop"]="op22_skin/huds/cop/textures/ui/ui_hud",["default_hud"]="op22_skin/huds/default_hud/textures/ui/ui_hud"}
local INV_BAG,INV_BACK,PREVIEW_PATH={["default_medium"]={0.0,355.0,1024.0,767.0},["project_x_medium"]={523.0,8.0,1013.0,768.0}},{["default_medium"]={0.0,234.0,1024.0,1024.0},["project_x_medium"]={0.0,234.0,1024.0,1024.0}},{["cop"]="op22_skin/huds/cop/cop",["default_hud"]="op22_skin/huds/default_hud/default",["default_medium"]="op22_skin/inventory/default_medium/preview",["project_x_medium"]="op22_skin/inventory/project_x_medium/preview"}
local function exact_set(actual,expected)

 local n=0;for _ in pairs(actual)do n=n+1 end

 assert(n==#expected,"actual roster count mismatch")

 for _,name in ipairs(expected)do assert(actual[name]==true,"missing actual profile "..name)end

 return n

end

local function matchrect(r,e,tol)

 return r and e and finite(r.x1) and finite(r.y1) and finite(r.x2) and finite(r.y2) and math.abs(r.x1-e[1])<tol and math.abs(r.y1-e[2])<tol and math.abs(r.x2-e[3])<tol and math.abs(r.y2-e[4])<tol

end

local function info(id,def)

 local x=GetTextureInfo(id,def);assert(x,"native texture info missing "..id)

 local path=norm(x:get_file_name());local r=x:get_rect()

 assert(path~="" and r,"native texture registry entry absent "..id)

 return path,r

end

local function atlas(expected)

 local ids=assert(HUD_ATLAS[expected],"unexpected applied HUD");local want=assert(HUD_PATH[expected]);local m=assert(ids.ui_hud_map);local f=assert(ids.ui_hud_fragBig)

 assert(not(m[1]==f[1] and m[2]==f[2] and m[3]==f[3] and m[4]==f[4]),"native fallback ids not distinguishable")

 local mp,mr=info("ui_hud_map","ui_hud_fragBig");local fp,fr=info("ui_hud_fragBig","ui_hud_map")

 assert(mp==want and fp==want and matchrect(mr,m,.01) and matchrect(fr,f,.01),"native exact atlas fallback anchors invalid")

 local names={};for id in pairs(ids)do names[#names+1]=id end;table.sort(names)

 assert(#names==HUD_COUNT[expected],"wrong immutable expected atlas count")

 local rows={}

 for _,id in ipairs(names)do

  local p1,r1=info(id,"ui_hud_map");local p2,r2=info(id,"ui_hud_fragBig");local e=ids[id]

  assert(p1==want and p2==want and matchrect(r1,e,.01) and matchrect(r2,e,.01),"native atlas missing/redirected/rect mismatch "..expected.." "..id)

  rows[#rows+1]=string.format("%s:%.1f,%.1f,%.1f,%.1f",id,r1.x1,r1.y1,r1.x2,r1.y2)

 end

 -- Direct map getter is legal only after exact registry existence has independently passed.

 local r=GetTextureRect("ui_hud_map");local t=norm(GetTextureName("ui_hud_map"))

 assert(t==want and matchrect(r,m,.01),"actual direct applied map atlas mismatch")

 emit(string.format("P0_NATIVE_APPLIED_ATLAS profile=%s path=%s rect=%.1f,%.1f,%.1f,%.1f",expected,t,r.x1,r.y1,r.x2,r.y2))

 emit("F33_ATLAS_REGISTRY case="..CASE_ID.." phase="..S.phase.." frame="..frame().." profile="..expected.." path="..want.." count="..#rows.." rows="..table.concat(rows,";"))

end



local actual={};for k,v in pairs(HUD_ATLAS[TARGET_H])do actual[k]={p=HUD_PATH[TARGET_H],r={x1=v[1],y1=v[2],x2=v[3],y2=v[4]}}end

local function fake(id,def)local x=actual[id] or actual[def];if not x then return nil end;return {get_file_name=function()return x.p end,get_rect=function()return x.r end}end

GetTextureInfo=fake

GetTextureRect=function(id)return actual[id].r end

GetTextureName=function(id)return actual[id].p end

local function reject(fn)local ok=pcall(fn);assert(not ok,"invalid model accepted")end

atlas(TARGET_H)

local sets={};for _,n in ipairs(ROSTER_H)do sets[n]=true end;assert(exact_set(sets,ROSTER_H)==18)

sets[ROSTER_H[1]]=nil;sets.invalid=true;reject(function()exact_set(sets,ROSTER_H)end)

local victim="ui_hud_icon_PDA";local old=actual[victim];assert(old)

actual[victim]=nil;reject(function()atlas(TARGET_H)end);actual[victim]=old

old.p="base_wrong";reject(function()atlas(TARGET_H)end);old.p=HUD_PATH[TARGET_H]

local x=old.r.x1;old.r.x1=x+1;reject(function()atlas(TARGET_H)end);old.r.x1=x

local saved=actual.ui_hud_map;actual.ui_hud_map=nil;reject(function()atlas(TARGET_H)end);actual.ui_hud_map=saved

atlas(TARGET_H)

