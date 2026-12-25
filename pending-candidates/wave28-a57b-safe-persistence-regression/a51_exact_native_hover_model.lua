local S={};local logs={};local emit=function(t)logs[#logs+1]=t end;local f=1;local cursor={x=0,y=0};local presses=0;DIK_keys={MOUSE_1=1};local native=function(k)assert(k==1);presses=presses+1 end;local device=function()return {frame=f}end;local vector2=function()return {set=function(_,x,y)return {x=x,y=y}end}end;local SetCursorPosition=function(p)cursor=p end;local GetCursorPosition=function()return cursor end
local function obj(r,hover)return {IsAlive=function()return true end,IsShown=function()return true end,IsEnabled=function()return true end,IsCursorOverWindow=function(w)return w.hover end,r=r,hover=hover}end;local rect=function(w)return w.r end;local v=obj({x1=0,y1=0,x2=1024,y2=768},true);local top_view=function()return v end;local row=obj({x1=20,y1=30,x2=100,y2=50},false);local clip=obj({x1=10,y1=10,x2=200,y2=200},false)
local function click_geometry(v,w,clip)
 assert(top_view()==v and w:IsAlive() and w:IsShown() and w:IsEnabled() and clip:IsAlive() and clip:IsShown() and clip:IsEnabled(),"real native UI element or clip not ready")
 local r=rect(w);local x=(r.x1+r.x2)/2;local y=(r.y1+r.y2)/2;local a=rect(clip)
 assert(x>a.x1 and x<a.x2 and y>a.y1 and y<a.y2 and x>=0 and x<1024 and y>=0 and y<768,"native row not visible in list")
 return x,y,r,a
end
local function prepare_click(v,w,clip,label)
 clip=clip or v;local x,y,r,a=click_geometry(v,w,clip)
 SetCursorPosition(vector2():set(x,y));local p=GetCursorPosition();assert(math.abs(p.x-x)<.1 and math.abs(p.y-y)<.1,"actual cursor not at selected row")
 S.pending_click={widget=w,clip=clip,label=label,x=x,y=y,frame=device().frame}
 emit(string.format("A51_CURSOR_POSITION_ONLY label=%s frame=%d cursor=%.3f,%.3f row=%.3f,%.3f,%.3f,%.3f clip=%.3f,%.3f,%.3f,%.3f hover_at_set=%s",label,device().frame,p.x,p.y,r.x1,r.y1,r.x2,r.y2,a.x1,a.y1,a.x2,a.y2,tostring(w:IsCursorOverWindow())))
end
local function hover_ready(v,w,clip,label)
 clip=clip or v;local c=S.pending_click;assert(c and c.widget==w and c.clip==clip and c.label==label,"actual prepared widget/clip changed")
 local x,y=click_geometry(v,w,clip);assert(math.abs(x-c.x)<.1 and math.abs(y-c.y)<.1,"actual prepared widget moved")
 local p=GetCursorPosition();assert(math.abs(p.x-c.x)<.1 and math.abs(p.y-c.y)<.1,"cursor moved after prepared native position")
 if device().frame==c.frame or not w:IsCursorOverWindow() or not clip:IsCursorOverWindow() then return false end
 if not c.hover_logged then c.hover_logged=true;emit(string.format("A51_NATIVE_HOVER_READY label=%s prepared_frame=%d hover_frame=%d cursor=%.3f,%.3f row_hover=true clip_hover=true",label,c.frame,device().frame,p.x,p.y)) end
 return true
end
local function click_hovered(v,w,clip,label)
 assert(hover_ready(v,w,clip,label),"actual native hover unavailable at click")
 native(DIK_keys.MOUSE_1)
 emit(string.format("A51_NATIVE_CLICK_DISPATCH label=%s frame=%d",label,device().frame))
end
prepare_click(v,row,clip,"deposit_row");assert(presses==0);assert(not hover_ready(v,row,clip,"deposit_row"));row.hover=true;clip.hover=true;assert(not hover_ready(v,row,clip,"deposit_row"));f=2;row.hover=false;assert(not hover_ready(v,row,clip,"deposit_row"));row.hover=true;clip.hover=false;assert(not hover_ready(v,row,clip,"deposit_row"));clip.hover=true;assert(hover_ready(v,row,clip,"deposit_row"));assert(presses==0);f=3;click_hovered(v,row,clip,"deposit_row");assert(presses==1);f=4;click_hovered(v,row,clip,"deposit_row");assert(presses==2);cursor={x=0,y=0};assert(not pcall(hover_ready,v,row,clip,"deposit_row"));prepare_click(v,row,clip,"deposit_row");f=5;assert(not pcall(hover_ready,v,obj(row.r,true),clip,"deposit_row"));row.r={x1=22,y1=30,x2=102,y2=50};assert(not pcall(hover_ready,v,row,clip,"deposit_row"));assert(presses==2)
