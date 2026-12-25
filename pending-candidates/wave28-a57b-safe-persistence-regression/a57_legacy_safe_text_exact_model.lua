local native_fold_ranges={
 {0x41,0x5a,1,32},
 {0xb5,0xb5,1,775},
 {0xc0,0xd6,1,32},
 {0xd8,0xde,1,32},
 {0x100,0x12e,2,1},
 {0x132,0x136,2,1},
 {0x139,0x147,2,1},
 {0x14a,0x176,2,1},
 {0x178,0x178,1,-121},
 {0x179,0x17d,2,1},
 {0x17f,0x17f,1,-268},
 {0x181,0x181,1,210},
 {0x182,0x184,2,1},
 {0x186,0x186,1,206},
 {0x187,0x187,1,1},
 {0x189,0x18a,1,205},
 {0x18b,0x18b,1,1},
 {0x18e,0x18e,1,79},
 {0x18f,0x18f,1,202},
 {0x190,0x190,1,203},
 {0x191,0x191,1,1},
 {0x193,0x193,1,205},
 {0x194,0x194,1,207},
 {0x196,0x196,1,211},
 {0x197,0x197,1,209},
 {0x198,0x198,1,1},
 {0x19c,0x19c,1,211},
 {0x19d,0x19d,1,213},
 {0x19f,0x19f,1,214},
 {0x1a0,0x1a4,2,1},
 {0x1a6,0x1a6,1,218},
 {0x1a7,0x1a7,1,1},
 {0x1a9,0x1a9,1,218},
 {0x1ac,0x1ac,1,1},
 {0x1ae,0x1ae,1,218},
 {0x1af,0x1af,1,1},
 {0x1b1,0x1b2,1,217},
 {0x1b3,0x1b5,2,1},
 {0x1b7,0x1b7,1,219},
 {0x1b8,0x1bc,4,1},
 {0x1c4,0x1c4,1,2},
 {0x1c5,0x1c5,1,1},
 {0x1c7,0x1c7,1,2},
 {0x1c8,0x1c8,1,1},
 {0x1ca,0x1ca,1,2},
 {0x1cb,0x1db,2,1},
 {0x1de,0x1ee,2,1},
 {0x1f1,0x1f1,1,2},
 {0x1f2,0x1f4,2,1},
 {0x1f6,0x1f6,1,-97},
 {0x1f7,0x1f7,1,-56},
 {0x1f8,0x21e,2,1},
 {0x220,0x220,1,-130},
 {0x222,0x232,2,1},
 {0x23a,0x23a,1,10795},
 {0x23b,0x23b,1,1},
 {0x23d,0x23d,1,-163},
 {0x23e,0x23e,1,10792},
 {0x241,0x241,1,1},
 {0x243,0x243,1,-195},
 {0x244,0x244,1,69},
 {0x245,0x245,1,71},
 {0x246,0x24e,2,1},
 {0x345,0x345,1,116},
 {0x370,0x372,2,1},
 {0x376,0x376,1,1},
 {0x37f,0x37f,1,116},
 {0x386,0x386,1,38},
 {0x388,0x38a,1,37},
 {0x38c,0x38c,1,64},
 {0x38e,0x38f,1,63},
 {0x391,0x3a1,1,32},
 {0x3a3,0x3ab,1,32},
 {0x3c2,0x3c2,1,1},
 {0x3cf,0x3cf,1,8},
 {0x3d0,0x3d0,1,-30},
 {0x3d1,0x3d1,1,-25},
 {0x3d5,0x3d5,1,-15},
 {0x3d6,0x3d6,1,-22},
 {0x3d8,0x3ee,2,1},
 {0x3f0,0x3f0,1,-54},
 {0x3f1,0x3f1,1,-48},
 {0x3f4,0x3f4,1,-60},
 {0x3f5,0x3f5,1,-64},
 {0x3f7,0x3f7,1,1},
 {0x3f9,0x3f9,1,-7},
 {0x3fa,0x3fa,1,1},
 {0x3fd,0x3ff,1,-130},
 {0x400,0x40f,1,80},
 {0x410,0x42f,1,32},
 {0x460,0x480,2,1},
 {0x48a,0x4be,2,1},
 {0x4c0,0x4c0,1,15},
 {0x4c1,0x4cd,2,1},
 {0x4d0,0x52e,2,1},
 {0x531,0x556,1,48},
 {0x10a0,0x10c5,1,7264},
 {0x10c7,0x10cd,6,7264},
 {0x13f8,0x13fd,1,-8},
 {0x1c80,0x1c80,1,-6222},
 {0x1c81,0x1c81,1,-6221},
 {0x1c82,0x1c82,1,-6212},
 {0x1c83,0x1c84,1,-6210},
 {0x1c85,0x1c85,1,-6211},
 {0x1c86,0x1c86,1,-6204},
 {0x1c87,0x1c87,1,-6180},
 {0x1c88,0x1c88,1,35267},
 {0x1c90,0x1cba,1,-3008},
 {0x1cbd,0x1cbf,1,-3008},
 {0x1e00,0x1e94,2,1},
 {0x1e9b,0x1e9b,1,-58},
 {0x1e9e,0x1e9e,1,-7615},
 {0x1ea0,0x1efe,2,1},
 {0x1f08,0x1f0f,1,-8},
 {0x1f18,0x1f1d,1,-8},
 {0x1f28,0x1f2f,1,-8},
 {0x1f38,0x1f3f,1,-8},
 {0x1f48,0x1f4d,1,-8},
 {0x1f59,0x1f5f,2,-8},
 {0x1f68,0x1f6f,1,-8},
 {0x1f88,0x1f8f,1,-8},
 {0x1f98,0x1f9f,1,-8},
 {0x1fa8,0x1faf,1,-8},
 {0x1fb8,0x1fb9,1,-8},
 {0x1fba,0x1fbb,1,-74},
 {0x1fbc,0x1fbc,1,-9},
 {0x1fbe,0x1fbe,1,-7173},
 {0x1fc8,0x1fcb,1,-86},
 {0x1fcc,0x1fcc,1,-9},
 {0x1fd3,0x1fd3,1,-7235},
 {0x1fd8,0x1fd9,1,-8},
 {0x1fda,0x1fdb,1,-100},
 {0x1fe3,0x1fe3,1,-7219},
 {0x1fe8,0x1fe9,1,-8},
 {0x1fea,0x1feb,1,-112},
 {0x1fec,0x1fec,1,-7},
 {0x1ff8,0x1ff9,1,-128},
 {0x1ffa,0x1ffb,1,-126},
 {0x1ffc,0x1ffc,1,-9},
 {0x2126,0x2126,1,-7517},
 {0x212a,0x212a,1,-8383},
 {0x212b,0x212b,1,-8262},
 {0x2132,0x2132,1,28},
 {0x2160,0x216f,1,16},
 {0x2183,0x2183,1,1},
 {0x24b6,0x24cf,1,26},
 {0x2c00,0x2c2f,1,48},
 {0x2c60,0x2c60,1,1},
 {0x2c62,0x2c62,1,-10743},
 {0x2c63,0x2c63,1,-3814},
 {0x2c64,0x2c64,1,-10727},
 {0x2c67,0x2c6b,2,1},
 {0x2c6d,0x2c6d,1,-10780},
 {0x2c6e,0x2c6e,1,-10749},
 {0x2c6f,0x2c6f,1,-10783},
 {0x2c70,0x2c70,1,-10782},
 {0x2c72,0x2c75,3,1},
 {0x2c7e,0x2c7f,1,-10815},
 {0x2c80,0x2ce2,2,1},
 {0x2ceb,0x2ced,2,1},
 {0x2cf2,0xa640,31054,1},
 {0xa642,0xa66c,2,1},
 {0xa680,0xa69a,2,1},
 {0xa722,0xa72e,2,1},
 {0xa732,0xa76e,2,1},
 {0xa779,0xa77b,2,1},
 {0xa77d,0xa77d,1,-35332},
 {0xa77e,0xa786,2,1},
 {0xa78b,0xa78b,1,1},
 {0xa78d,0xa78d,1,-42280},
 {0xa790,0xa792,2,1},
 {0xa796,0xa7a8,2,1},
 {0xa7aa,0xa7aa,1,-42308},
 {0xa7ab,0xa7ab,1,-42319},
 {0xa7ac,0xa7ac,1,-42315},
 {0xa7ad,0xa7ad,1,-42305},
 {0xa7ae,0xa7ae,1,-42308},
 {0xa7b0,0xa7b0,1,-42258},
 {0xa7b1,0xa7b1,1,-42282},
 {0xa7b2,0xa7b2,1,-42261},
 {0xa7b3,0xa7b3,1,928},
 {0xa7b4,0xa7c2,2,1},
 {0xa7c4,0xa7c4,1,-48},
 {0xa7c5,0xa7c5,1,-42307},
 {0xa7c6,0xa7c6,1,-35384},
 {0xa7c7,0xa7c9,2,1},
 {0xa7d0,0xa7d6,6,1},
 {0xa7d8,0xa7f5,29,1},
 {0xab70,0xabbf,1,-38864},
 {0xfb05,0xfb05,1,1},
 {0xff21,0xff3a,1,32},
 {0x10400,0x10427,1,40},
 {0x104b0,0x104d3,1,40},
 {0x10570,0x1057a,1,39},
 {0x1057c,0x1058a,1,39},
 {0x1058c,0x10592,1,39},
 {0x10594,0x10595,1,39},
 {0x10c80,0x10cb2,1,64},
 {0x118a0,0x118bf,1,32},
 {0x16e40,0x16e5f,1,32},
 {0x1e900,0x1e921,1,34},
}
utf8={fold=function(cp) for _,r in ipairs(native_fold_ranges) do if cp<r[1] then break end; if cp<=r[2] and (cp-r[1])%r[3]==0 then return cp+r[4] end end return cp end}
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

local function bytes(t)local b={};for x in t:gmatch("..")do b[#b+1]=string.char(tonumber(x,16))end;return table.concat(b)end
local function decode(hex,cp,n)local c,k=legacy_safe_decode(bytes(hex),1);assert(c==cp and k==n,hex..":"..tostring(c)..":"..tostring(k))end
local function strip(d,w,remaining,part)local a,b=legacy_safe_strip_prefix(d,w);assert(a==remaining and b==part)end
for i=0,0xbf do decode(string.format("%02x",i),i,1)end
decode("c080",0,2);decode("dfa0",0x7e0,2);decode("c041",0xc0,1);decode("e08080",0,3);decode("eda080",0xd800,3);decode("e08041",0xe0,1);decode("f08041",0x1e0,1);decode("f080",0x1e0,1);decode("f041",0xf0,1);decode("f0908080",0x10000,4);decode("f888808080",0x200000,5);decode("fc8480808080",0x4000000,6);decode("fe808080808080",0x3f80,1);decode("ff80808080808080",0x7f80,1)
local energy=bytes("ddede5f0e3e5f2e8f7e5f1eae8e920ede0efe8f2eeea20224e6f6e2053746f7022")
for _,w in ipairs({"efe0f2f0eeedfb","c3f0e0ede0f2e0","e3ebf3f8e8f2e5ebfc","eff0e8f6e5eb","caeef0eee120f120efe0f2f0eeede0ece8"}) do strip(energy,bytes(w),nil,nil)end
local low=bytes("efe0f2f0eeedfb");local upper=bytes("cfe0f2f0eeedfb");strip(upper.." item",low,"item",upper);strip(bytes("a8").." x",bytes("b8"),nil,nil);strip(bytes("d09fd0b0d182d180d0bed0bdd18b").." item",bytes("d0bfd0b0d182d180d0bed0bdd18b"),"item",bytes("d09fd0b0d182d180d0bed0bdd18b"));strip(bytes("f08041"),bytes("c7a0"),nil,nil);strip(bytes("f08041"),bytes("f0"),"A",bytes("f0"));strip(bytes("f08041"),bytes("f08041"),"",bytes("f08041"));strip("ABC item","abc","item","ABC");strip("abc","ABC","","abc");strip("a","ab",nil,nil);strip("abc","","bc","");strip("","","","");strip("  item"," ","item"," ");strip(" "," x",nil,nil)
for _,r in ipairs(legacy_safe_current_only_fold)do for cp=r[1],r[2] do assert(legacy_safe_fold(cp)==cp and utf8.fold(cp)~=cp)end end
assert(legacy_safe_fold(0xb5)==0x3bc and legacy_safe_fold(0xa8)~=legacy_safe_fold(0xb8))
config=nil;assert(not legacy_safe_text_enabled());config={section_exist=function()return true end,line_exist=function()return false end,r_string=function()error('must not read absent')end};assert(not legacy_safe_text_enabled());config.line_exist=function()return true end;config.r_string=function()return 'false'end;assert(not legacy_safe_text_enabled());config.r_string=function()return 'true'end;assert(legacy_safe_text_enabled())

local actual_energy=bytes("ddede5f0e3e5f2e8f7e5f1eae8e920ede0efe8f2eeea20224e6f6e2053746f7022")
local function prefix(d,w)local p,q=1,1;while q<=#w and p<=#d do local _,a=legacy_safe_decode(d,p);local _,b=legacy_safe_decode(w,q);p=p+a;q=q+b end;return string.sub(d,1,p-1)end
do local w=bytes("efe0f2f0eeedfb");assert(prefix(actual_energy,w)==bytes("ddede5f0e3e5f2"));strip(actual_energy,w,nil,nil);strip(w.." ABC",w,"ABC",w)end
do local w=bytes("c3f0e0ede0f2e0");assert(prefix(actual_energy,w)==bytes("ddede5f0e3e5f2"));strip(actual_energy,w,nil,nil);strip(w.." ABC",w,"ABC",w)end
do local w=bytes("e3ebf3f8e8f2e5ebfc");assert(prefix(actual_energy,w)==bytes("ddede5f0e3e5f2e8f7"));strip(actual_energy,w,nil,nil);strip(w.." ABC",w,"ABC",w)end
do local w=bytes("eff0e8f6e5eb");assert(prefix(actual_energy,w)==bytes("ddede5f0e3e5"));strip(actual_energy,w,nil,nil);strip(w.." ABC",w,"ABC",w)end
do local w=bytes("caeef0eee120f120efe0f2f0eeede0ece8");assert(prefix(actual_energy,w)==bytes("ddede5f0e3e5f2e8f7e5f1eae8e920ede0"));strip(actual_energy,w,nil,nil);strip(w.." ABC",w,"ABC",w)end
assert(legacy_safe_fold(7296)==7296 and utf8.fold(7296)==1074)
assert(legacy_safe_fold(7297)==7297 and utf8.fold(7297)==1076)
assert(legacy_safe_fold(7298)==7298 and utf8.fold(7298)==1086)
assert(legacy_safe_fold(7299)==7299 and utf8.fold(7299)==1089)
assert(legacy_safe_fold(7300)==7300 and utf8.fold(7300)==1090)
assert(legacy_safe_fold(7301)==7301 and utf8.fold(7301)==1090)
assert(legacy_safe_fold(7302)==7302 and utf8.fold(7302)==1098)
assert(legacy_safe_fold(7303)==7303 and utf8.fold(7303)==1123)
assert(legacy_safe_fold(7304)==7304 and utf8.fold(7304)==42571)
assert(legacy_safe_fold(7312)==7312 and utf8.fold(7312)==4304)
assert(legacy_safe_fold(7313)==7313 and utf8.fold(7313)==4305)
assert(legacy_safe_fold(7314)==7314 and utf8.fold(7314)==4306)
assert(legacy_safe_fold(7315)==7315 and utf8.fold(7315)==4307)
assert(legacy_safe_fold(7316)==7316 and utf8.fold(7316)==4308)
assert(legacy_safe_fold(7317)==7317 and utf8.fold(7317)==4309)
assert(legacy_safe_fold(7318)==7318 and utf8.fold(7318)==4310)
assert(legacy_safe_fold(7319)==7319 and utf8.fold(7319)==4311)
assert(legacy_safe_fold(7320)==7320 and utf8.fold(7320)==4312)
assert(legacy_safe_fold(7321)==7321 and utf8.fold(7321)==4313)
assert(legacy_safe_fold(7322)==7322 and utf8.fold(7322)==4314)
assert(legacy_safe_fold(7323)==7323 and utf8.fold(7323)==4315)
assert(legacy_safe_fold(7324)==7324 and utf8.fold(7324)==4316)
assert(legacy_safe_fold(7325)==7325 and utf8.fold(7325)==4317)
assert(legacy_safe_fold(7326)==7326 and utf8.fold(7326)==4318)
assert(legacy_safe_fold(7327)==7327 and utf8.fold(7327)==4319)
assert(legacy_safe_fold(7328)==7328 and utf8.fold(7328)==4320)
assert(legacy_safe_fold(7329)==7329 and utf8.fold(7329)==4321)
assert(legacy_safe_fold(7330)==7330 and utf8.fold(7330)==4322)
assert(legacy_safe_fold(7331)==7331 and utf8.fold(7331)==4323)
assert(legacy_safe_fold(7332)==7332 and utf8.fold(7332)==4324)
assert(legacy_safe_fold(7333)==7333 and utf8.fold(7333)==4325)
assert(legacy_safe_fold(7334)==7334 and utf8.fold(7334)==4326)
assert(legacy_safe_fold(7335)==7335 and utf8.fold(7335)==4327)
assert(legacy_safe_fold(7336)==7336 and utf8.fold(7336)==4328)
assert(legacy_safe_fold(7337)==7337 and utf8.fold(7337)==4329)
assert(legacy_safe_fold(7338)==7338 and utf8.fold(7338)==4330)
assert(legacy_safe_fold(7339)==7339 and utf8.fold(7339)==4331)
assert(legacy_safe_fold(7340)==7340 and utf8.fold(7340)==4332)
assert(legacy_safe_fold(7341)==7341 and utf8.fold(7341)==4333)
assert(legacy_safe_fold(7342)==7342 and utf8.fold(7342)==4334)
assert(legacy_safe_fold(7343)==7343 and utf8.fold(7343)==4335)
assert(legacy_safe_fold(7344)==7344 and utf8.fold(7344)==4336)
assert(legacy_safe_fold(7345)==7345 and utf8.fold(7345)==4337)
assert(legacy_safe_fold(7346)==7346 and utf8.fold(7346)==4338)
assert(legacy_safe_fold(7347)==7347 and utf8.fold(7347)==4339)
assert(legacy_safe_fold(7348)==7348 and utf8.fold(7348)==4340)
assert(legacy_safe_fold(7349)==7349 and utf8.fold(7349)==4341)
assert(legacy_safe_fold(7350)==7350 and utf8.fold(7350)==4342)
assert(legacy_safe_fold(7351)==7351 and utf8.fold(7351)==4343)
assert(legacy_safe_fold(7352)==7352 and utf8.fold(7352)==4344)
assert(legacy_safe_fold(7353)==7353 and utf8.fold(7353)==4345)
assert(legacy_safe_fold(7354)==7354 and utf8.fold(7354)==4346)
assert(legacy_safe_fold(7357)==7357 and utf8.fold(7357)==4349)
assert(legacy_safe_fold(7358)==7358 and utf8.fold(7358)==4350)
assert(legacy_safe_fold(7359)==7359 and utf8.fold(7359)==4351)
assert(legacy_safe_fold(8147)==8147 and utf8.fold(8147)==912)
assert(legacy_safe_fold(8163)==8163 and utf8.fold(8163)==944)
assert(legacy_safe_fold(11311)==11311 and utf8.fold(11311)==11359)
assert(legacy_safe_fold(42926)==42926 and utf8.fold(42926)==618)
assert(legacy_safe_fold(42936)==42936 and utf8.fold(42936)==42937)
assert(legacy_safe_fold(42938)==42938 and utf8.fold(42938)==42939)
assert(legacy_safe_fold(42940)==42940 and utf8.fold(42940)==42941)
assert(legacy_safe_fold(42942)==42942 and utf8.fold(42942)==42943)
assert(legacy_safe_fold(42944)==42944 and utf8.fold(42944)==42945)
assert(legacy_safe_fold(42946)==42946 and utf8.fold(42946)==42947)
assert(legacy_safe_fold(42948)==42948 and utf8.fold(42948)==42900)
assert(legacy_safe_fold(42949)==42949 and utf8.fold(42949)==642)
assert(legacy_safe_fold(42950)==42950 and utf8.fold(42950)==7566)
assert(legacy_safe_fold(42951)==42951 and utf8.fold(42951)==42952)
assert(legacy_safe_fold(42953)==42953 and utf8.fold(42953)==42954)
assert(legacy_safe_fold(42960)==42960 and utf8.fold(42960)==42961)
assert(legacy_safe_fold(42966)==42966 and utf8.fold(42966)==42967)
assert(legacy_safe_fold(42968)==42968 and utf8.fold(42968)==42969)
assert(legacy_safe_fold(42997)==42997 and utf8.fold(42997)==42998)
assert(legacy_safe_fold(64261)==64261 and utf8.fold(64261)==64262)
assert(legacy_safe_fold(66736)==66736 and utf8.fold(66736)==66776)
assert(legacy_safe_fold(66737)==66737 and utf8.fold(66737)==66777)
assert(legacy_safe_fold(66738)==66738 and utf8.fold(66738)==66778)
assert(legacy_safe_fold(66739)==66739 and utf8.fold(66739)==66779)
assert(legacy_safe_fold(66740)==66740 and utf8.fold(66740)==66780)
assert(legacy_safe_fold(66741)==66741 and utf8.fold(66741)==66781)
assert(legacy_safe_fold(66742)==66742 and utf8.fold(66742)==66782)
assert(legacy_safe_fold(66743)==66743 and utf8.fold(66743)==66783)
assert(legacy_safe_fold(66744)==66744 and utf8.fold(66744)==66784)
assert(legacy_safe_fold(66745)==66745 and utf8.fold(66745)==66785)
assert(legacy_safe_fold(66746)==66746 and utf8.fold(66746)==66786)
assert(legacy_safe_fold(66747)==66747 and utf8.fold(66747)==66787)
assert(legacy_safe_fold(66748)==66748 and utf8.fold(66748)==66788)
assert(legacy_safe_fold(66749)==66749 and utf8.fold(66749)==66789)
assert(legacy_safe_fold(66750)==66750 and utf8.fold(66750)==66790)
assert(legacy_safe_fold(66751)==66751 and utf8.fold(66751)==66791)
assert(legacy_safe_fold(66752)==66752 and utf8.fold(66752)==66792)
assert(legacy_safe_fold(66753)==66753 and utf8.fold(66753)==66793)
assert(legacy_safe_fold(66754)==66754 and utf8.fold(66754)==66794)
assert(legacy_safe_fold(66755)==66755 and utf8.fold(66755)==66795)
assert(legacy_safe_fold(66756)==66756 and utf8.fold(66756)==66796)
assert(legacy_safe_fold(66757)==66757 and utf8.fold(66757)==66797)
assert(legacy_safe_fold(66758)==66758 and utf8.fold(66758)==66798)
assert(legacy_safe_fold(66759)==66759 and utf8.fold(66759)==66799)
assert(legacy_safe_fold(66760)==66760 and utf8.fold(66760)==66800)
assert(legacy_safe_fold(66761)==66761 and utf8.fold(66761)==66801)
assert(legacy_safe_fold(66762)==66762 and utf8.fold(66762)==66802)
assert(legacy_safe_fold(66763)==66763 and utf8.fold(66763)==66803)
assert(legacy_safe_fold(66764)==66764 and utf8.fold(66764)==66804)
assert(legacy_safe_fold(66765)==66765 and utf8.fold(66765)==66805)
assert(legacy_safe_fold(66766)==66766 and utf8.fold(66766)==66806)
assert(legacy_safe_fold(66767)==66767 and utf8.fold(66767)==66807)
assert(legacy_safe_fold(66768)==66768 and utf8.fold(66768)==66808)
assert(legacy_safe_fold(66769)==66769 and utf8.fold(66769)==66809)
assert(legacy_safe_fold(66770)==66770 and utf8.fold(66770)==66810)
assert(legacy_safe_fold(66771)==66771 and utf8.fold(66771)==66811)
assert(legacy_safe_fold(66928)==66928 and utf8.fold(66928)==66967)
assert(legacy_safe_fold(66929)==66929 and utf8.fold(66929)==66968)
assert(legacy_safe_fold(66930)==66930 and utf8.fold(66930)==66969)
assert(legacy_safe_fold(66931)==66931 and utf8.fold(66931)==66970)
assert(legacy_safe_fold(66932)==66932 and utf8.fold(66932)==66971)
assert(legacy_safe_fold(66933)==66933 and utf8.fold(66933)==66972)
assert(legacy_safe_fold(66934)==66934 and utf8.fold(66934)==66973)
assert(legacy_safe_fold(66935)==66935 and utf8.fold(66935)==66974)
assert(legacy_safe_fold(66936)==66936 and utf8.fold(66936)==66975)
assert(legacy_safe_fold(66937)==66937 and utf8.fold(66937)==66976)
assert(legacy_safe_fold(66938)==66938 and utf8.fold(66938)==66977)
assert(legacy_safe_fold(66940)==66940 and utf8.fold(66940)==66979)
assert(legacy_safe_fold(66941)==66941 and utf8.fold(66941)==66980)
assert(legacy_safe_fold(66942)==66942 and utf8.fold(66942)==66981)
assert(legacy_safe_fold(66943)==66943 and utf8.fold(66943)==66982)
assert(legacy_safe_fold(66944)==66944 and utf8.fold(66944)==66983)
assert(legacy_safe_fold(66945)==66945 and utf8.fold(66945)==66984)
assert(legacy_safe_fold(66946)==66946 and utf8.fold(66946)==66985)
assert(legacy_safe_fold(66947)==66947 and utf8.fold(66947)==66986)
assert(legacy_safe_fold(66948)==66948 and utf8.fold(66948)==66987)
assert(legacy_safe_fold(66949)==66949 and utf8.fold(66949)==66988)
assert(legacy_safe_fold(66950)==66950 and utf8.fold(66950)==66989)
assert(legacy_safe_fold(66951)==66951 and utf8.fold(66951)==66990)
assert(legacy_safe_fold(66952)==66952 and utf8.fold(66952)==66991)
assert(legacy_safe_fold(66953)==66953 and utf8.fold(66953)==66992)
assert(legacy_safe_fold(66954)==66954 and utf8.fold(66954)==66993)
assert(legacy_safe_fold(66956)==66956 and utf8.fold(66956)==66995)
assert(legacy_safe_fold(66957)==66957 and utf8.fold(66957)==66996)
assert(legacy_safe_fold(66958)==66958 and utf8.fold(66958)==66997)
assert(legacy_safe_fold(66959)==66959 and utf8.fold(66959)==66998)
assert(legacy_safe_fold(66960)==66960 and utf8.fold(66960)==66999)
assert(legacy_safe_fold(66961)==66961 and utf8.fold(66961)==67000)
assert(legacy_safe_fold(66962)==66962 and utf8.fold(66962)==67001)
assert(legacy_safe_fold(66964)==66964 and utf8.fold(66964)==67003)
assert(legacy_safe_fold(66965)==66965 and utf8.fold(66965)==67004)
assert(legacy_safe_fold(93760)==93760 and utf8.fold(93760)==93792)
assert(legacy_safe_fold(93761)==93761 and utf8.fold(93761)==93793)
assert(legacy_safe_fold(93762)==93762 and utf8.fold(93762)==93794)
assert(legacy_safe_fold(93763)==93763 and utf8.fold(93763)==93795)
assert(legacy_safe_fold(93764)==93764 and utf8.fold(93764)==93796)
assert(legacy_safe_fold(93765)==93765 and utf8.fold(93765)==93797)
assert(legacy_safe_fold(93766)==93766 and utf8.fold(93766)==93798)
assert(legacy_safe_fold(93767)==93767 and utf8.fold(93767)==93799)
assert(legacy_safe_fold(93768)==93768 and utf8.fold(93768)==93800)
assert(legacy_safe_fold(93769)==93769 and utf8.fold(93769)==93801)
assert(legacy_safe_fold(93770)==93770 and utf8.fold(93770)==93802)
assert(legacy_safe_fold(93771)==93771 and utf8.fold(93771)==93803)
assert(legacy_safe_fold(93772)==93772 and utf8.fold(93772)==93804)
assert(legacy_safe_fold(93773)==93773 and utf8.fold(93773)==93805)
assert(legacy_safe_fold(93774)==93774 and utf8.fold(93774)==93806)
assert(legacy_safe_fold(93775)==93775 and utf8.fold(93775)==93807)
assert(legacy_safe_fold(93776)==93776 and utf8.fold(93776)==93808)
assert(legacy_safe_fold(93777)==93777 and utf8.fold(93777)==93809)
assert(legacy_safe_fold(93778)==93778 and utf8.fold(93778)==93810)
assert(legacy_safe_fold(93779)==93779 and utf8.fold(93779)==93811)
assert(legacy_safe_fold(93780)==93780 and utf8.fold(93780)==93812)
assert(legacy_safe_fold(93781)==93781 and utf8.fold(93781)==93813)
assert(legacy_safe_fold(93782)==93782 and utf8.fold(93782)==93814)
assert(legacy_safe_fold(93783)==93783 and utf8.fold(93783)==93815)
assert(legacy_safe_fold(93784)==93784 and utf8.fold(93784)==93816)
assert(legacy_safe_fold(93785)==93785 and utf8.fold(93785)==93817)
assert(legacy_safe_fold(93786)==93786 and utf8.fold(93786)==93818)
assert(legacy_safe_fold(93787)==93787 and utf8.fold(93787)==93819)
assert(legacy_safe_fold(93788)==93788 and utf8.fold(93788)==93820)
assert(legacy_safe_fold(93789)==93789 and utf8.fold(93789)==93821)
assert(legacy_safe_fold(93790)==93790 and utf8.fold(93790)==93822)
assert(legacy_safe_fold(93791)==93791 and utf8.fold(93791)==93823)
assert(legacy_safe_fold(125184)==125184 and utf8.fold(125184)==125218)
assert(legacy_safe_fold(125185)==125185 and utf8.fold(125185)==125219)
assert(legacy_safe_fold(125186)==125186 and utf8.fold(125186)==125220)
assert(legacy_safe_fold(125187)==125187 and utf8.fold(125187)==125221)
assert(legacy_safe_fold(125188)==125188 and utf8.fold(125188)==125222)
assert(legacy_safe_fold(125189)==125189 and utf8.fold(125189)==125223)
assert(legacy_safe_fold(125190)==125190 and utf8.fold(125190)==125224)
assert(legacy_safe_fold(125191)==125191 and utf8.fold(125191)==125225)
assert(legacy_safe_fold(125192)==125192 and utf8.fold(125192)==125226)
assert(legacy_safe_fold(125193)==125193 and utf8.fold(125193)==125227)
assert(legacy_safe_fold(125194)==125194 and utf8.fold(125194)==125228)
assert(legacy_safe_fold(125195)==125195 and utf8.fold(125195)==125229)
assert(legacy_safe_fold(125196)==125196 and utf8.fold(125196)==125230)
assert(legacy_safe_fold(125197)==125197 and utf8.fold(125197)==125231)
assert(legacy_safe_fold(125198)==125198 and utf8.fold(125198)==125232)
assert(legacy_safe_fold(125199)==125199 and utf8.fold(125199)==125233)
assert(legacy_safe_fold(125200)==125200 and utf8.fold(125200)==125234)
assert(legacy_safe_fold(125201)==125201 and utf8.fold(125201)==125235)
assert(legacy_safe_fold(125202)==125202 and utf8.fold(125202)==125236)
assert(legacy_safe_fold(125203)==125203 and utf8.fold(125203)==125237)
assert(legacy_safe_fold(125204)==125204 and utf8.fold(125204)==125238)
assert(legacy_safe_fold(125205)==125205 and utf8.fold(125205)==125239)
assert(legacy_safe_fold(125206)==125206 and utf8.fold(125206)==125240)
assert(legacy_safe_fold(125207)==125207 and utf8.fold(125207)==125241)
assert(legacy_safe_fold(125208)==125208 and utf8.fold(125208)==125242)
assert(legacy_safe_fold(125209)==125209 and utf8.fold(125209)==125243)
assert(legacy_safe_fold(125210)==125210 and utf8.fold(125210)==125244)
assert(legacy_safe_fold(125211)==125211 and utf8.fold(125211)==125245)
assert(legacy_safe_fold(125212)==125212 and utf8.fold(125212)==125246)
assert(legacy_safe_fold(125213)==125213 and utf8.fold(125213)==125247)
assert(legacy_safe_fold(125214)==125214 and utf8.fold(125214)==125248)
assert(legacy_safe_fold(125215)==125215 and utf8.fold(125215)==125249)
assert(legacy_safe_fold(125216)==125216 and utf8.fold(125216)==125250)
assert(legacy_safe_fold(125217)==125217 and utf8.fold(125217)==125251)
