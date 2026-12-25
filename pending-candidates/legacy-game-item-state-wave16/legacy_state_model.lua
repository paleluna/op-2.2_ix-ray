EWeaponStates={eIdle=0,eFire=1,eFire2=2,eReload=3,eShowing=4,eHiding=5,eHidden=6,eMisfire=7,eMagEmpty=8,eSwitch=9,eDetachScope=10,eAttachScope=11,eDetachGL=12,eAttachGL=13,eProcessScope=16,eProcessGL=17}
local EWeaponStates_str={
	[EWeaponStates.eIdle]="eIdle",
	[EWeaponStates.eFire]="eFire",
	[EWeaponStates.eFire2]="eFire2",
	[EWeaponStates.eReload]="eReload",
	[EWeaponStates.eShowing]="eShowing",
	[EWeaponStates.eHiding]="eHiding",
	[EWeaponStates.eHidden]="eHidden",
	[EWeaponStates.eMisfire]="eMisfire",
	[EWeaponStates.eMagEmpty]="eMagEmpty",
	[EWeaponStates.eSwitch]="eSwitch",
	[EWeaponStates.eDetachScope]="eDetachScope",
	[EWeaponStates.eAttachScope]="eAttachScope",
	[EWeaponStates.eDetachGL]="eDetachGL",
	[EWeaponStates.eAttachGL]="eAttachGL",
	[EWeaponStates.eProcessScope]="eProcessScope",
	[EWeaponStates.eProcessGL]="eProcessGL"
}
local map={[0]=0,[10]=1,[11]=2,[12]=3,[1]=4,[2]=5,[3]=6,[13]=7,[14]=9}
local function query(s) return map[s] or 255 end
local known=0; for raw=0,255 do local v=query(raw); assert((v==EWeaponStates.eFire)==(raw==10)); if map[raw]~=nil then known=known+1; assert(EWeaponStates_str[v]~=nil) else assert(v==255) end end
assert(known==9); local count=0; for k,v in pairs(EWeaponStates_str) do count=count+1 end; assert(count==16); assert(EWeaponStates_str[1]=="eFire" and EWeaponStates_str[4]=="eShowing" and EWeaponStates_str[6]=="eHidden")
