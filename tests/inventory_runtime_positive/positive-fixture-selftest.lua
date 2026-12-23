-- Synthetic isolated verification. Never creates real game objects or launches engine.
local source=assert(arg[1]);local f=assert(io.open(source,"rb"));local template=f:read("*a");f:close()
local function trial(case_name)
    local code=template:gsub("__OP22_TAG__","synthetic"):gsub("__OP22_TOKEN__","tok")
    local now,evidence,active,count,spawned,moves=0,"",4,0,0,0
    local fake_io={}
    function fake_io.open(path,mode)assert(mode=="a+");local f={};function f:seek()return 0 end;function f:read()return evidence:match("^([^\n]*)\n")end;function f:write(s)evidence=evidence..s;return self end;function f:flush()return true end;function f:close()return true end;return f end
    local actor={};function actor:id()return 1 end;function actor:active_slot()return active end;function actor:clear_blocked_slots()count=count+1 end;function actor:item_in_slot()return nil end
    local function artefact(id,cond,section)
        local obj={};function obj:id()return id end;function obj:section()return section end;function obj:condition()return cond end;function obj:parent()return actor end;function obj:is_artefact()return true end;return obj
    end
    local existing=artefact(8,.73,case_name=="existing_medusa" and "af_medusa" or "different_item");local newly=artefact(7,.42,"af_medusa")
    local belt={};local ruck={existing};local all={existing}
    if case_name=="belt_not_empty" then belt={existing};ruck={} end
    local function iterate(list,fn)local copy={};for _,x in ipairs(list)do copy[#copy+1]=x end;for _,x in ipairs(copy)do fn(x)end end
    function actor:iterate_belt(fn)iterate(belt,fn)end;function actor:iterate_ruck(fn)iterate(ruck,fn)end;function actor:iterate_inventory(fn,dummy)iterate(all,function(x)fn(dummy,x)end)end
    function actor:inventory_move_item(item,dest,force)
        if dest~=16 then return false end
        for i,x in ipairs(belt)do if x==item then assert(item:id()==7,"existing item was moved");table.remove(belt,i);ruck[#ruck+1]=item;moves=moves+1;return true end end
        return false
    end
    local ini={};function ini:line_exist(sec,key)return key=="default_to_ruck" or key=="belt" end;function ini:r_bool(sec,key)return key=="belt" or case_name=="bad_override" end
    local env={io=fake_io,log=nil,time_global=function()return now end,inventory_slots={RUCK=16},protected_items={actor_items_keep=function()return case_name=="protected" end},op22_compat={slot_count=function()return 2 end},system_ini=function()return ini end}
    env.amk={spawn_item_in_inv=function(section,who)
        assert(section=="af_medusa" and who==actor);spawned=spawned+1
        if case_name~="not_appeared" then all[#all+1]=newly end
        if case_name=="pickup_ruck" then ruck[#ruck+1]=newly
        elseif case_name~="not_appeared" then belt[#belt+1]=newly end
        if case_name=="unrelated_change" then table.remove(ruck,1) end
        return {id=7}
    end}
    setmetatable(env,{__index=_G});local chunk=assert(loadstring(code));setfenv(chunk,env);chunk();env.tick(actor);now=16000;env.tick(actor)
    assert(evidence:find("STARTUP=PASS",1,true),evidence)
    if case_name=="success" then
        assert(spawned==1 and moves==1 and #belt==0 and #ruck==2 and ruck[1]==existing and ruck[2]==newly and newly:condition()==.42,evidence)
        assert(evidence:find("MOVE=PASS actual_disposable_id=7 original_items_unchanged=true",1,true),evidence)
    else
        assert(moves==0 and evidence:find("MOVE=PARTIAL",1,true),evidence)
        if case_name=="belt_not_empty" or case_name=="existing_medusa" or case_name=="bad_override" or case_name=="protected" then assert(spawned==0,evidence) else assert(spawned==1,evidence) end
    end
    print(case_name.." PASS expected evidence/no existing item moved")
end
for _,case in ipairs({"success","belt_not_empty","existing_medusa","bad_override","protected","pickup_ruck","not_appeared","unrelated_change"})do trial(case)end
