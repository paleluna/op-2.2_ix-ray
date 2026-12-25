local function a56_raw(label,x)
 local t=type(x);if t~="string" then return label.."_type="..t end
 local n=#x;local cap=math.min(n,256);local parts={}
 for i=1,cap do parts[#parts+1]=string.format("%02x",string.byte(x,i))end
 return label.."_type=string "..label.."_len="..n.." "..label.."_hex="..table.concat(parts).." "..label.."_truncated="..tostring(n>cap)
end
local cp=string.char(0xdd,0xed,0xe5,0xf0,0xe3,0xe5,0xf2)
assert(a56_raw("desc",cp)=="desc_type=string desc_len=7 desc_hex=ddede5f0e3e5f2 desc_truncated=false")
assert(a56_raw("sw",string.char(0xef,0xe0,0xf2,0xf0,0xee,0xed,0xfb))=="sw_type=string sw_len=7 sw_hex=efe0f2f0eeedfb sw_truncated=false")
assert(a56_raw("spart",nil)=="spart_type=nil")
assert(a56_raw("x",string.rep("a",257))=="x_type=string x_len=257 x_hex="..string.rep("61",256).." x_truncated=true")
assert(a56_raw("z",string.char(0xd0,0xad))=="z_type=string z_len=2 z_hex=d0ad z_truncated=false")
