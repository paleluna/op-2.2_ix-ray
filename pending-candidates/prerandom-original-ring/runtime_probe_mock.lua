-- Standalone mock of the exact native probe with actual LuaJIT/Marshal, NOT game evidence.
local m_data={op22_values={OP2={op22_queues=marshal.decode(RAW_OLD_IX_QUEUES),cycle_task={rqueues=marshal.decode(RAW_OLD_IX_RQUEUES)}}}}
alife_storage_manager={get_state=function()return m_data end}
local counter=0
function generate_uuid()counter=counter+1;return string.format("%08X-0000-0000-0000-%08X",counter,counter+0x10000) end
function SemiLog() end
local ns=setmetatable({},{__index=_G});ns.keyvals=function(name)return ns.open(name) end
local compat=assert(loadstring(CANDIDATE));setfenv(compat,ns);compat();keyvals=ns.keyvals;pr_queues=ns.queues;container=keyvals("OP2")
local function put(p,s)local f=assert(io.open(p,"wb"));f:write(s);f:close()end
local function text(p)local f=assert(io.open(p,"rb"));local s=f:read("*a");f:close();return s end
local app="_appdata_ixray_prerandom_mock01";local prefix=app.."/op22_prerandom_mock01";local token="standalone_mock_only"
local paths={["$fs_root$"]=".",["$app_data_root$"]=app,["$game_saves$"]=app.."/savedgames",["$game_scripts$"]="_op22_prerandom_scripts_mock01",["$game_config$"]="_op22_prerandom_configs_mock01"}
function getFS()return {path_exist=function(_,k)return paths[k]~=nil end,update_path=function(_,k)return paths[k] end}end
function save_extension()return ".scop" end
local a={health=.4,id=function()return 0 end,alive=function()return true end,enemy_see_actor=function()return false end,is_talking=function()return false end,has_info=function()return false end};db={actor=a}
level={present=function()return true end,name=function()return "l01_escape" end,is_ui_shown=function()return true end,main_input_receiver=function()return nil end}
function game_is_running()return true end;function app_ready()return true end
function device()return {precache_frame=0,is_paused=function()return false end}end
game={has_active_tutorial=function()return false end};function has_info(x)return x=="intro_dream_done" end;Timer={has=function()return false end};u3_utils={can_save=function()return true end}
local requested=false;function get_console()return {execute=function(_,s)assert(s=="save op22_prerandom_mock01_out");requested=true end}end
local function phase(mode)
 local header="OP22_PRERANDOM_NATIVE="..token..":"..mode
 put(prefix..".phase",header.."\n")
 local probe=setmetatable({},{__index=_G});local f=assert(loadstring(PROBE));setfenv(f,probe);f();probe.tick(a);assert(not text(prefix.."_"..mode..".observe"):find("PASS"));put(prefix.."_"..mode..".gate",header..":ACTUAL_SYNC\n");probe.tick(a);probe.tick(a);return text(prefix.."_"..mode..".observe")
end
local create=phase("create");assert(not create:find("PARTIAL") and create:find("ACTUAL_QUEUE_CREATE_PASS save_requested=true",1,true) and requested,create)
-- Actual native Marshal in standalone harness; not a native game save.
m_data=marshal.decode(marshal.encode(m_data));container=keyvals("OP2")
local reload=phase("reload");assert(not reload:find("PARTIAL") and reload:find("ACTUAL_QUEUE_RELOAD_PASS",1,true),reload)
print("STANDALONE_PROBE_MOCK_CREATE_GATE_AND_RELOAD_LOGIC_PASS NOT_GAME_RUNTIME")
