
local path=assert(arg[1])
local raw=assert(io.open(path,"rb"));local source=raw:read("*a");raw:close()
source=source:gsub("__OP22_TAG__","logic"):gsub("__OP22_TOKEN__","token"):gsub("__OP22_DELAY__","1000"):gsub("__OP22_HOLD__","2000"):gsub("__OP22_CAPTURE__","false")
local function run(mode)
    local messages,now,window,external={},0,nil,false
    local output={}
    local real_open=io.open
    io.open=function(name,mode)
        assert(name=="_appdata_ixray_/op22_scroll_ui_logic.probe")
        return {
            seek=function()end,read=function()return output[1] end,
            write=function(self,line)output[#output+1]=(line:gsub("\n$",""))end,
            flush=function()end,close=function()end
        }
    end
    local function win()
        local w={shown=false,items={}}
        function w:Init(x,y,ww,hh)self.x=x;self.y=y;self.w=ww;self.h=hh end
        function w:SetWindowName(v)self.name=v end
        function w:Enable(v)self.enabled=v end
        function w:Show(v)self.shown=v end
        function w:IsShown()return self.shown end
        function w:GetWndPos()return {x=self.x,y=self.y} end
        function w:GetWidth()return self.w end
        function w:GetHeight()return self.h end
        function w:SetFont(...)end
        function w:SetText(...)end
        function w:SetTextColor(...)end
        function w:SetAutoDelete(...)end
        function w:AttachChild(...)end
        return w
    end
    local hud={}
    function hud:TopInputReceiver()return external and {} or nil end
    function hud:AddDialogToRender(w)assert(not window);window=w;w:Show(true) end
    function hud:RemoveDialogToRender(w)assert(window==w);w:Show(false);window=nil end
    local view
    local env=setmetatable({
        time_global=function()return now end,
        get_hud=function()return hud end,
        GetFontMedium=function()return {} end,
        CUIWindow=win,CUIStatic=win,
        log=function(s)messages[#messages+1]=s end,
        CScriptXmlInit=function()
            return {
                ParseFile=function(self,p)assert(p=="talk.xml")end,
                NodeExist=function()return true end,
                InitStatic=function(self,p,root)assert(p=="frame_top");local w=win();w:Init(258,42,500,470);return w end,
                InitScrollView=function(self,p,frame)
                    assert(p=="answers_list");view=win();view:Init(17,46,467,mode=="wrong_layout" and 380 or 377)
                    view.pos=0;view.profile="default";view.bar={w=13}
                    function view.bar:IsInitialized()return true end
                    function view.bar:IsShown()return #view.items>0 end
                    function view.bar:GetWidth()return self.w end
                    function view.bar:GetHeight()return 377 end
                    function view:ScrollBar()return self.bar end
                    function view:AddWindow(row,autodelete)assert(not autodelete);table.insert(self.items,row) end
                    function view:HasWindow(row)for _,v in ipairs(self.items)do if v==row then return true end end return false end
                    function view:RemoveWindow(row)for i,v in ipairs(self.items)do if v==row then table.remove(self.items,i);return end end end
                    function view:ScrollToBegin()self.pos=0 end
                    function view:ScrollToEnd()self.pos=mode=="no_move" and 0 or 343 end
                    function view:GetMinScrollPos()return 0 end
                    function view:GetMaxScrollPos()return 720 end
                    function view:GetCurrentScrollPos()return self.pos end
                    function view:GetPadSize()return {y=#self.items*30} end
                    function view:SetScrollBarProfile(name)self.profile=name end
                    function view:ReinitScrollBar()assert(self.profile=="pda");self.bar.w=14;return true end
                    return view
                end
            }
        end
    },{__index=_G})
    local chunk=assert(loadstring(source));setfenv(chunk,env);chunk()
    local actor={alive=function()return true end}
    env.tick(actor)
    if mode=="external_wait" then external=true end
    now=1000;env.tick(actor)
    if mode=="external_mid" then external=true end
    for i=1,20 do now=now+2000;env.tick(actor) end
    io.open=real_open
    local text=table.concat(messages,"\n")
    assert(window==nil,"left a render window")
    if mode=="ok" then assert(text:find("PASS_NATIVE_SCROLL_STATE",1,true));assert(#view.items==0)
    elseif mode=="wrong_layout" then assert(text:find("FAIL INIT",1,true));assert(not text:find("PASS_NATIVE",1,true))
    elseif mode=="no_move" then assert(text:find("FAIL STEP",1,true));assert(#view.items==0)
    elseif mode=="external_mid" or mode=="external_wait" then assert(text:find("PARTIAL",1,true));assert(not text:find("PASS_NATIVE",1,true))
    end
end
for _,mode in ipairs({"ok","wrong_layout","no_move","external_mid","external_wait"}) do run(mode) end
print("PASS: native-state mock sequence, wrong XML geometry, no movement, external menu mid-run/wait, detach own window/rows")
