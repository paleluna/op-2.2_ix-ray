#!/usr/bin/env python3
"""Physical test against actual OP legacy CUIInventoryWnd, not absent CoP ActorMenu.
Selected-item and properties-box native getters are unavailable for this UI.
Each click is reviewed on actual screenshot; exact unique disposable ID and
CSE/inventory changes are independently verified after ordinary native input.
"""
from pathlib import Path
import importlib.util, json, re
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('diagnostic',ROOT/'exo_wave11_diagnostic_retry.py')
d=importlib.util.module_from_spec(spec);spec.loader.exec_module(d)
v=d.v;h=v.h;require=v.require;sha=v.sha;hashfile=v.hashfile;put_new=v.put_new
d.ALIAS='exop01legacy'

def legacy(raw):
    start=b'local function menu_top(u)\n';end=b'local function begin_native_jump(actor,owned)\n'
    require(raw.count(start)==raw.count(end)==1,'legacy block anchor mismatch')
    a=raw.index(start);b=raw.index(end,a);require(b>a,'legacy block order invalid')
    new=b'''local function menu_top(u)
    local top=level.main_input_receiver()
    if top and top:IsAlive() and top:IsShown() and top:WindowName()==u.name then return top end
    return nil
end
local function ui_capture(u,verb)
    local m=menu_top(u);if not m then return false end
    local r=rect(m);local name="op22_exo_"..TAG.."_"..run.logmode.."_"..u.seq.."_"..verb
    get_console():execute("screenshot "..name)
    log(string.format("UI_CAPTURE prefix=%s actual_receiver=%s root_rect=%.3f,%.3f,%.3f,%.3f",name,u.name,r.x1,r.y1,r.x2,r.y2))
    return true
end
local function ui_outfit(actor) return actor:item_in_slot(op22_compat.slots.OUTFIT) end
local function unique_fixture(actor,id,section)
    local count=0;local found=false
    for k,obj in pairs(inv(actor)) do
        if obj:section()==section then count=count+1;found=found or k==id end
    end
    return count==1 and found
end
local function ui_restore(u)
    local m=u and u.receiver
    if m and m:IsAlive() and m:WindowName()==u.name then m:SetWindowName(u.oldname or "") end
end
local function ui_drive(actor)
    if MODE~="physical" or (run.phase~="await_attach" and run.phase~="await_eject") then return false end
    local s=run.state
    if not run.ui then
        if not normal_state(actor) then return true end
        -- Actual OP uses legacy CUIInventoryWnd (no actor_menu.xml). Do not require
        -- the absent CoP ActorMenu pointer or force that inventory layout.
        if ActorMenu.get_actor_menu() then log("PHYSICAL_UI_INCONCLUSIVE wrong CoP menu layout");run.done=true;return true end
        local current=ui_outfit(actor)
        if run.phase=="await_attach" and current and current:id()~=s.exo then
            log("PHYSICAL_UI_INCONCLUSIVE equipped original outfit not displaced");run.done=true;return true
        end
        if not unique_fixture(actor,s.exo,"exo_military_outfit") or (run.phase=="await_attach" and not unique_fixture(actor,s.battery,"akkumulytor")) then
            log("PHYSICAL_UI_INCONCLUSIVE fixture item section not unique");run.done=true;return true
        end
        local key=bound_key("kINVENTORY");if not key then return true end
        local name="op22_exo_"..TAG.."_"..run.logmode
        run.ui={seq=0,name=name,opening=true,open_tick=run.ticks,closing=false,selected=nil,action_sent=false,key=key}
        if not native_press(key) then log("PHYSICAL_UI_INCONCLUSIVE normal bound inventory input blocked");run.done=true;return true end
        log("NATIVE_LEGACY_OPEN_REQUEST bound_dik="..key.." top_before=nil legacy_layout=true")
    end
    local u=run.ui
    if u.opening then
        local top=level.main_input_receiver()
        if not top then
            if run.ticks-u.open_tick>40 then log("PHYSICAL_UI_INCONCLUSIVE native inventory did not present actual top");run.done=true end
            return true
        end
        local r=rect(top)
        if ActorMenu.get_actor_menu() or not top:IsShown() or not(close(r.x1,0) and close(r.y1,0) and close(r.x2,1024) and close(r.y2,768)) then
            log("PHYSICAL_UI_INCONCLUSIVE unexpected actual top receiver");run.done=true;return true
        end
        u.receiver=top;u.oldname=top:WindowName();top:SetWindowName(u.name);u.opening=false
        log("NATIVE_UI_OPEN actual_inventory_receiver=true bound_dik="..u.key.." legacy_layout=true original_name="..tostring(u.oldname).." selected_id_export_unavailable=true property_rect_export_unavailable=true")
        ui_capture(u,"open");u.capture_next="open_render";return true
    end
    if u.closing and not level.main_input_receiver() then ui_restore(u);run.ui_closed=true;return false end
    if run.ui_closed then return false end
    local m=menu_top(u);if not m then log("PHYSICAL_UI_INCONCLUSIVE actual inventory receiver unavailable");ui_restore(u);run.done=true;return true end
    if u.capture_next then local verb=u.capture_next;u.capture_next=nil;ui_capture(u,verb);return true end
    local path=string.format("%s/op22_exo_%s_%s_step_%03d.txt",APP,TAG,run.logmode,u.seq+1)
    local f=io.open(path,"r");if not f then return true end
    local line=f:read("*l");local extra=f:read("*l");f:close()
    local tag,mode,seq,verb,sx,sy,digest=(line or ""):match("^([a-z0-9_]+) ([a-z]+) (%d+) ([a-z_]+) ([%d.]+) ([%d.]+) ([a-z0-9%-]+)$")
    assert(not extra and tag==TAG and mode==run.logmode and tonumber(seq)==u.seq+1,"invalid physical UI gate")
    u.seq=u.seq+1;local x,y=tonumber(sx),tonumber(sy)
    local function reject(reason)log("UI_STEP_REJECT seq="..u.seq.." action="..tostring(verb).." reason="..reason);u.capture_next="reject";return true end
    if verb=="capture" then u.capture_next="requested";return true end
    if verb=="close" then
        if not u.action_sent then return reject("no reviewed native charge/eject input yet") end
        local key=bound_key("kINVENTORY");if not key or not native_press(key) then return reject("normal inventory close binding unavailable") end
        u.closing=true;log("NATIVE_UI_CLOSE key="..key);return true
    end
    if not digest or #digest~=64 or not digest:match("^[0-9a-f]+$") or not x or not y or x~=x or y~=y or not contains(rect(m),x,y) then return reject("missing reviewed screenshot or invalid point") end
    local expected,section=nil,nil
    if verb=="select_exo" then expected=s.exo;section="exo_military_outfit"
    elseif verb=="select_battery" and run.phase=="await_attach" then
        local eq=ui_outfit(actor);if not eq or eq:id()~=s.exo then return reject("disposable exo not equipped") end
        expected=s.battery;section="akkumulytor"
    end
    if expected then
        if not unique_fixture(actor,expected,section) then return reject("disposable item ID/section no longer unique") end
        SetCursorPosition(vector2():set(x,y));local p=GetCursorPosition()
        if not(close(p.x,x,.1) and close(p.y,y,.1)) then return reject("actual cursor did not move to reviewed point") end
        if not native_press(DIK_keys.MOUSE_2) then return reject("native mouse right input blocked") end
        -- Legacy selected-item getter and property-box rectangle are not exported.
        -- No false selection claim: reviewer next verifies actual visual context label.
        u.selected=expected
        log(string.format("NATIVE_UI_VISUAL_SELECT_EXPECTED action=%s id=%d section=%s native_selected_id_unavailable=true unique_fixture=true screenshot_sha=%s",verb,expected,section,digest))
        u.capture_next=verb;return true
    end
    local required=run.phase=="await_attach" and (verb=="equip" and s.exo or verb=="charge" and s.battery) or (run.phase=="await_eject" and verb=="eject" and s.exo)
    if not required or u.selected~=required or not unique_fixture(actor,required,verb=="charge" and "akkumulytor" or "exo_military_outfit") then return reject("wrong action/expected unique fixture") end
    if verb=="equip" then if ui_outfit(actor) then return reject("no empty outfit slot; original outfit not displaced") end
    elseif verb=="charge" then local eq=ui_outfit(actor);if not eq or eq:id()~=s.exo or u.action_sent then return reject("wrong equipped exo or duplicate charge") end
    elseif verb=="eject" and u.action_sent then return reject("duplicate eject") end
    SetCursorPosition(vector2():set(x,y));local p=GetCursorPosition()
    if not(close(p.x,x,.1) and close(p.y,y,.1)) then return reject("actual cursor not at reviewed legacy context action") end
    if not native_press(DIK_keys.MOUSE_1) then return reject("native mouse left input blocked") end
    if verb=="charge" or verb=="eject" then u.action_sent=true end
    u.selected=nil
    log(string.format("NATIVE_UI_ACTION_CLICK action=%s id=%d expected_unique_fixture=true native_selection_unavailable=true point=%.3f,%.3f screenshot_sha=%s",verb,required,x,y,digest))
    u.capture_next=verb;return true
end
'''
    return raw[:a]+new+raw[b:]

def check_create(x,tag,seal):
    m=v.checked_files(x);app=x['app'];p=app/f'op22_exo_{tag}_create.probe';raw=p.read_bytes();lines=raw.decode('ascii').splitlines()
    marks=['SEED_POSTQUEST_CONFIRMED','NATIVE_OPTION_PAUSE_OFF','INTRO_NORMAL_READY','DISPOSABLE_CREATED','BREAD_MASS_ROUNDTRIP_PASS','PHYSICAL_NATIVE_BATTERY_DEFAULT','SETUP_READY','SETUP_SAVE_PUBLISHED','SETUP_RELOAD_PASS','READY_UI_ATTACH','NATIVE_LEGACY_OPEN_REQUEST','NATIVE_UI_OPEN','NATIVE_UI_ACTION_CLICK action=charge','NATIVE_UI_CLOSE','ATTACH_ACTUAL_PASS','SAME_CALLBACK_SAVE_ENTER','SAVE_PUBLISHED']
    order=[]
    for mark in marks:
        idx=[i for i,line in enumerate(lines) if line==mark or line.startswith(mark+' ')];require(len(idx)==1,'missing/repeated exact line marker '+mark);order.append(idx[0])
    require(order==sorted(order),'legacy actual evidence order invalid')
    log='\n'.join(lines);ids=re.search(r'DISPOSABLE_CREATED bread=(\d+) exo=(\d+) battery=(\d+) exact_actor=(\d+)',log)
    require(ids and len(set(ids.groups()[:3]))==3,'distinct disposable IDs missing');bread,exo,battery,actor=ids.groups()
    require(f'READY_UI_ATTACH exo={exo} battery={battery}' in log and f'ATTACH_ACTUAL_PASS consumed_id={battery} absent_server=true absent_inventory=true' in log,'actual physical IDs not proved')
    require(f'NATIVE_UI_ACTION_CLICK action=charge id={battery} expected_unique_fixture=true native_selection_unavailable=true' in log,'visual-only native selection limitation not recorded')
    require('selected_id_export_unavailable=true' in log,'legacy selection limit not recorded')
    ss=json.loads((app/'op22_exo_setup_seal.json').read_text('ascii'));require(sha(raw[:ss['setup_log_prefix_size']])==ss['setup_log_prefix_sha256'] and hashfile(app/'savedgames'/(x['save']+'_setup.scop'))==ss['setup_save_sha256'],'setup source changed')
    save=app/'savedgames'/(x['save']+'.scop');require(save.is_file() and save.stat().st_size>0,'fresh isolated save missing')
    proof={'tag':tag,'mode':'physical','save_name':x['save'],'save_sha256':hashfile(save),'create_log_sha256':sha(raw),'schema_sha256':m['schema_clone_sha'],'ids':[int(bread),int(exo),int(battery),int(actor)],'map_read_pass':'MAP_PREPLACED_READ_PASS' in log,'seed_source_and_copy_sha256':v.SEED_SHA,'native_pause_on_load':'off (isolated config only)','config_param_before_sha256':m['config_param_before_sha256'],'config_param_after_sha256':m['config_param_after_sha256'],'native_selected_id_export_unavailable':True,'native_property_rect_export_unavailable':True,'actual_unique_item_result_ids_required':True}
    if save.with_suffix('.dds').is_file():proof['preview_sha256']=hashfile(save.with_suffix('.dds'))
    if seal:put_new(app/'op22_exo_sealed.json',json.dumps(proof,indent=2).encode('ascii'))
    print(json.dumps({'status':'PASS legacy physical create native state, actual screenshot review required',**proof},indent=2));return proof

def legacy_ui_step(x,a):
    m=v.checked_files(x);require(m['mode']=='physical','physical only')
    require(a.phase in ('create','reload') and isinstance(a.sequence,int) and 1<=a.sequence<=999,'UI sequence/phase required')
    require(a.verb in ('select_exo','select_battery','equip','charge','eject','capture','close'),'unsupported UI action')
    require(a.verb not in ('charge','select_battery','equip') or a.phase=='create','wrong UI phase')
    require(a.verb!='eject' or a.phase=='reload','wrong ejection phase')
    app=x['app'];log=(app/f'op22_exo_{a.tag}_{a.phase}.probe').read_text('ascii')
    require('NATIVE_UI_OPEN actual_inventory_receiver=true' in log,'no actual opened inventory evidence')
    digest='-';xpos=ypos=0
    if a.verb not in ('capture','close'):
        require(a.x is not None and a.y is not None and 0<=a.x<1024 and 0<=a.y<768,'reviewed native point required')
        require(a.screenshot and re.fullmatch(r'[0-9a-fA-F]{64}',a.screenshot),'reviewed actual native PNG SHA required')
        prefixes=re.findall(r'UI_CAPTURE prefix=([a-zA-Z0-9_]+)',log);require(prefixes,'no actual capture requested')
        require(prefixes[-1].startswith(f'op22_exo_{a.tag}_{a.phase}_{a.sequence-1}_'),'latest request belongs to another step')
        prior=[]
        if a.phase=='reload':prior=re.findall(r'UI_CAPTURE prefix=([a-zA-Z0-9_]+)',(app/f'op22_exo_{a.tag}_create.probe').read_text('ascii'))
        # Actual screenshot command ignores provided prefix in the old SP renderer.
        # This isolated directory has no other screenshot sources. Bind exact latest
        # capture to monotonic native output suffix and complete request count.
        shots=sorted((app/'screenshots').glob('*.png'),key=lambda p:(p.stat().st_mtime_ns,p.name))
        require(len(shots)==len(prior)+len(prefixes),'pending or unrelated actual screenshot count; wait')
        current=shots[len(prior):];nums=[re.search(r'_(\d+)\.png$',p.name,re.I) for p in current]
        require(all(nums) and [int(n[1]) for n in nums]==list(range(int(nums[0][1]),int(nums[0][1])+len(nums))),'nonsequential native PNGs')
        shot=current[-1];require(shot.resolve().is_relative_to((app/'screenshots').resolve()) and shot.read_bytes()[:8]==b'\x89PNG\r\n\x1a\n','invalid native PNG')
        digest=hashfile(shot);require(digest==a.screenshot.lower(),'reviewed hash not exact newest native PNG')
        xpos=a.x;ypos=a.y
    gate=app/f'op22_exo_{a.tag}_{a.phase}_step_{a.sequence:03d}.txt';data=f'{a.tag} {a.phase} {a.sequence} {a.verb} {xpos:.3f} {ypos:.3f} {digest}\n'.encode('ascii')
    put_new(gate,data);print(json.dumps({'status':'one reviewed actual native PNG input gate written','gate':str(gate),'sha256':sha(data),'screenshot_sha256':digest},indent=2))

d.diagnostic=legacy;v.check_create=check_create;v.ui_step=legacy_ui_step
if __name__=='__main__':d.main()
