-- Exact A34 disposable cold-load UI probe; only real original receiver dispatch.
local APP="_appdata_ixray_wave27_safestorage_a56b"
local SCRIPTS="_op22_wave27_safestorage_scripts_a56b"
local CONFIG="_op22_wave27_safestorage_configs_a56b"
local S={phase="waiting",last_frame=-1,ready=false,failed=false}
local function norm(p)
    if type(p)~="string" then return "" end
    p=p:gsub("\\","/"):lower():gsub("/+$","")
    while p:sub(1,2)=="./" do p=p:sub(3) end
    return p
end
function guard()
    local fs=getFS(); local root=norm(fs:update_path("$fs_root$",""))
    local function exact(n,rel)
        if not fs:path_exist(n) then return false end
        local p=norm(fs:update_path(n,""))
        return p==rel or (root~="" and p==root.."/"..rel)
    end
    return exact("$app_data_root$",APP) and exact("$game_saves$",APP.."/savedgames") and
        exact("$screenshots$",APP.."/screenshots") and exact("$game_scripts$",SCRIPTS) and
        exact("$game_config$",CONFIG) and save_extension()==".scop"
end
local paths={['$fs_root$']='C:/fixture', ['$app_data_root$']=APP,['$game_saves$']=APP..'/savedgames',['$screenshots$']=APP..'/screenshots',['$game_scripts$']=SCRIPTS,['$game_config$']=CONFIG}
function getFS()return {path_exist=function(_,n)return paths[n]~=nil end,update_path=function(_,n,_)return paths[n] end}end
function save_extension()return '.scop'end
assert(guard());paths['$game_scripts$']='_op22_wave26_safestorage_scripts_a54';assert(not guard());paths['$game_scripts$']='C:/fixture/'..SCRIPTS;assert(guard());paths['$game_config$']='_op22_wave26_safestorage_configs_a54';assert(not guard());paths['$game_config$']=CONFIG;assert(guard());paths['$app_data_root$']=nil;assert(not guard());paths['$app_data_root$']=APP;paths['$screenshots$']=APP..'/wrong';assert(not guard());paths['$screenshots$']=APP..'/screenshots';assert(guard())
