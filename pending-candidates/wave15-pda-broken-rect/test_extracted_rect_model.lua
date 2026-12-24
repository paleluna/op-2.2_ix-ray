local failures,passes=0,0
local function Frect()
 local r={is_rect=true};function r:set(a,b,c,d)self.x1=a;self.y1=b;self.x2=c;self.y2=d;return self end;return r
end
local function CUIStatic()
 local w={};function w:Init(...)end;function w:SetAutoDelete(...)end;function w:InitTexture(...)end;function w:SetStretchTexture(...)end
 function w:SetOriginalRect(...)
  assert(select('#',...)==1,"native API requires exactly one Frect argument")
  local r=...;assert(type(r)=="table" and r.is_rect);self.rect=r
 end;return w
end
local function old(screen,self)
local k=(1024/768)/(screen.width/screen.height)
		local w=1920
		local h=(w*696/974)*k
		self.bsod=CUIStatic()
		self.bsod:Init(25,32,974,696)
		self.bsod:SetAutoDelete(true)
		self.bsod:InitTexture("ui\\ui_bsod")
		self.bsod:SetOriginalRect(0,0,w,h)
		self.bsod:SetStretchTexture(true)
end
local function new(screen,self)
local k=(1024/768)/(screen.width/screen.height)
		local w=1920
		local h=(w*696/974)*k
		self.bsod=CUIStatic()
		self.bsod:Init(25,32,974,696)
		self.bsod:SetAutoDelete(true)
		self.bsod:InitTexture("ui\\ui_bsod")
		local original_rect=Frect()
		original_rect:set(0,0,w,h)
		self.bsod:SetOriginalRect(original_rect)
		self.bsod:SetStretchTexture(true)
end
for _,dims in ipairs({{1920,1200},{1920,1080},{1600,1200},{3440,1440}}) do
 local screen={width=dims[1],height=dims[2]};local a,b={},{}
 assert(not pcall(old,screen,a));failures=failures+1
 assert(pcall(new,screen,b));local r=b.bsod.rect
 local expected=(1920*696/974)*((1024/768)/(screen.width/screen.height))
 assert(r.x1==0 and r.y1==0 and r.x2==1920 and math.abs(r.y2-expected)<1e-10);passes=passes+1
end
assert(failures==4 and passes==4)
return failures,passes
