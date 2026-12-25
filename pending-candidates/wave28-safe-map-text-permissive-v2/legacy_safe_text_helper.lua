-- OP-2.2 legacy xrLua only: preserve the old permissive decoding and raw map-hint bytes.
-- Current strict UTF-8 strings continue through the existing native methods below.
local function legacy_safe_text_enabled()
 local section,key="op22_compatibility","legacy_safe_text_utf8_permissive"
 return config and config:section_exist(section) and config:line_exist(section,key) and config:r_string(section,key)=="true"
end
-- Old xrLua has no mappings for these current-only Unicode fold additions.
local legacy_safe_current_only_fold={
 {0x1c80,0x1c88},
 {0x1c90,0x1cba},
 {0x1cbd,0x1cbf},
 {0x1fd3,0x1fd3},
 {0x1fe3,0x1fe3},
 {0x2c2f,0x2c2f},
 {0xa7ae,0xa7ae},
 {0xa7b8,0xa7b8},
 {0xa7ba,0xa7ba},
 {0xa7bc,0xa7bc},
 {0xa7be,0xa7be},
 {0xa7c0,0xa7c0},
 {0xa7c2,0xa7c2},
 {0xa7c4,0xa7c7},
 {0xa7c9,0xa7c9},
 {0xa7d0,0xa7d0},
 {0xa7d6,0xa7d6},
 {0xa7d8,0xa7d8},
 {0xa7f5,0xa7f5},
 {0xfb05,0xfb05},
 {0x104b0,0x104d3},
 {0x10570,0x1057a},
 {0x1057c,0x1058a},
 {0x1058c,0x10592},
 {0x10594,0x10595},
 {0x16e40,0x16e5f},
 {0x1e900,0x1e921},
}
local function legacy_safe_fold(cp)
 for _,r in ipairs(legacy_safe_current_only_fold) do
  if cp<r[1] then break end
  if cp<=r[2] then return cp end
 end
 return utf8.fold(cp)
end
local function legacy_safe_cont(c)return c and c>=0x80 and c<0xc0 end
local function legacy_safe_decode(s,p)
 local lead=string.byte(s,p)
 if lead<0xc0 then return lead,1 end
 if lead<0xe0 then
  local b=string.byte(s,p+1)
  if legacy_safe_cont(b) then return (lead%32)*64+b%64,2 end
  return lead,1
 end
 if lead<0xf0 then
  local b,c=string.byte(s,p+1),string.byte(s,p+2)
  if legacy_safe_cont(b) and legacy_safe_cont(c) then return ((lead%16)*64+b%64)*64+c%64,3 end
  return lead,1
 end
 -- Original >=F0 path returned the shifted lead on malformed input; bound reads at the Lua string end.
 local acc,count=0,0
 while math.floor(lead/64)%2==1 do
  count=count+1
  local b=string.byte(s,p+count)
  if not legacy_safe_cont(b) then return lead,1 end
  acc=(acc*64+b%64)%4294967296
  lead=(lead*2)%4294967296
 end
 if count>5 then return lead,1 end
 return (lead%128)*2^(count*5)+acc,count+1
end
-- Same positive old sub/len boundaries: compare prefix units, preserve exact raw prefix,
-- skip one original delimiter unit, and return the untouched raw remainder.
local function legacy_safe_strip_prefix(desc,sw)
 local p,q,n=1,1,0
 while q<=#sw do local _,wn=legacy_safe_decode(sw,q);q=q+wn;n=n+1 end
 for i=1,n do
  if p>#desc then break end
  local _,dn=legacy_safe_decode(desc,p);p=p+dn
 end
 local spart=string.sub(desc,1,p-1)
 -- Legacy ncasecmp re-decoded the separately sliced raw prefix, not the full desc.
 local x,y=1,1
 while x<=#spart and y<=#sw do
  local d,dn=legacy_safe_decode(spart,x)
  local w,wn=legacy_safe_decode(sw,y)
  if legacy_safe_fold(d)~=legacy_safe_fold(w) then return nil end
  x=x+dn;y=y+wn
 end
 if x<=#spart or y<=#sw then return nil end
 if p<=#desc then local _,dn=legacy_safe_decode(desc,p);p=p+dn end
 return string.sub(desc,p),spart
end

