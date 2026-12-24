import os,pathlib,hashlib,difflib,json,xml.etree.ElementTree as ET,re
S=pathlib.Path(os.environ['SHOTGUN_STAGE']); R=pathlib.Path(r'C:\2. Git\op-2.2_ix-ray\.local\ixray-source'); G=pathlib.Path(os.environ['OP22_G'])
BASE='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
sha=lambda b:hashlib.sha256(b).hexdigest()
expected={'InventoryWeaponSlotLayout.h':'1c70939d2c0db8fcdc7c0d075b87ef783cbec265b9b8e85006cc52cecca396e9','InventoryWeaponSlotLayout.cpp':'15191b3c42e76110aba009556b43cbfa34288d0ba7af09a1f70bee5081a18c06','Inventory.cpp':'93811dcf22bb7d778ebf203f1190566a3f2b41e439f732e7a96978a178cea88f','HudPdaAnimator.cpp':'6d97c304774313c1918006f45ea06d4f99a4ea19e6e471ff9ac6512bd3a9db98','PowerBank.cpp':'ee82004b15d9f9b305d7e3b1917b7cde7893daa574803b1ad39fc9e5e3ee8f72','IPowerManager.cpp':'5907360ee24365c16edaff87fabfbc4d491c1836afc7525e06ee946f95c2584b'}
def replace(b,a,z):
 a=a.encode(); z=z.encode(); n=b'\r\n' if b'\r\n' in b else b'\n'; a=a.replace(b'\n',n); z=z.replace(b'\n',n)
 assert b.count(a)==1,(a,b.count(a)); return b.replace(a,z,1)
def patch_group(group,records,native=False):
 out=b''; files=[]
 for name,b,a in records:
  assert b!=a
  out+=b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(keepends=True),a.splitlines(keepends=True),fromfile=('a/'+name).encode(),tofile=('b/'+name).encode()))
  files.append({'file':name,'before_sha256':sha(b),'after_sha256':sha(a)})
  path=S/'isolated-postimages'/name; path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(a)
 p=S/f'op22-{group}.patch';p.write_bytes(out)
 m={'scope':group,'patch_sha256':sha(out),'files':files}
 if native:m['source_commit']=BASE
 (S/(group.upper().replace('-','_')+'.json')).write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8');print(p.name,m['patch_sha256'],len(files));return m
records=[]
for fn,h in expected.items():
 name='src/xrGame/'+fn; b=(R/name).read_bytes();assert sha(b)==h,(fn,sha(b));a=b
 if fn=='InventoryWeaponSlotLayout.h':
  a=replace(a,'inline constexpr u16 kWeaponCycleNoGameAction = u16(-1);','inline constexpr u16 kWeaponCycleNoGameAction = u16(-1);\n// OP inventory slot 13 uses the shifted IX physical index 14.\ninline constexpr u16 OP22_LEGACY_SHOTGUN_SLOT = POWER_BANK_SLOT;\nbool Op22LegacyWeaponSlotLayout();')
  a=replace(a,'class CInventoryItem;\nbool InventoryAnySidearmCellOccupied','class CInventoryItem;\nbool InventoryOp22SlotAcceptsItem(CInventoryItem* item, u16 slotId);\nbool InventoryAnySidearmCellOccupied')
 elif fn=='InventoryWeaponSlotLayout.cpp':
  a=replace(a,'#include "inventory_item.h"','#include "inventory_item.h"\n#include "Level.h"')
  a=replace(a,'bool InventorySecondarySlotPairingStrict()\n{','''// Do not reinterpret the generic IX-Ray power-bank layout outside OP SP.
bool Op22LegacyWeaponSlotLayout()
{
	return pSettings && g_pGamePersistent && IsGameTypeSingle() &&
		pSettings->section_exist("op22_compatibility") &&
		pSettings->line_exist("op22_compatibility", "legacy_shotgun_slot") &&
		pSettings->r_bool("op22_compatibility", "legacy_shotgun_slot");
}

bool InventoryOp22SlotAcceptsItem(CInventoryItem* item, u16 slotId)
{
	if (!Op22LegacyWeaponSlotLayout() || !item)
		return true;
	const bool isLegacyWeapon = item->BaseSlot() == OP22_LEGACY_SHOTGUN_SLOT;
	if (slotId != OP22_LEGACY_SHOTGUN_SLOT && !isLegacyWeapon)
		return true;
	return slotId == OP22_LEGACY_SHOTGUN_SLOT && isLegacyWeapon && item->cast_weapon();
}

bool InventorySecondarySlotPairingStrict()
{''')
  a=replace(a,'u16 InventoryWeaponHotkeyToInventorySlot(u16 gameActionCmd)\n{','''u16 InventoryWeaponHotkeyToInventorySlot(u16 gameActionCmd)
{
	if (Op22LegacyWeaponSlotLayout())
	{
		switch (gameActionCmd)
		{
		case kWPN_4: return OP22_LEGACY_SHOTGUN_SLOT;
		case kWPN_5: return GRENADE_SLOT;
		case kWPN_6: return BINOCULAR_SLOT;
		case kWPN_7: return BOLT_SLOT;
		}
	}''')
  a=replace(a,'bool g_weaponCycleLoaded = false;\n\nvoid BuildDefaultWeaponCycleSlots()','bool g_weaponCycleLoaded = false;\nbool g_weaponCycleOp22 = false;\n\nvoid BuildDefaultWeaponCycleSlots()')
  a=replace(a,'if (InventoryHolsterPistolSlotActiveInSettings())\n\t{\n\t\tg_weaponCycleSlots.push_back(PISTOL_SLOT_NEW);','if (!g_weaponCycleOp22 && InventoryHolsterPistolSlotActiveInSettings())\n\t{\n\t\tg_weaponCycleSlots.push_back(PISTOL_SLOT_NEW);')
  a=replace(a,'g_weaponCycleSlots.push_back(INV_SLOT_3);\n\tg_weaponCycleSlots.push_back(GRENADE_SLOT);','g_weaponCycleSlots.push_back(INV_SLOT_3);\n\tif (g_weaponCycleOp22)\n\t\tg_weaponCycleSlots.push_back(OP22_LEGACY_SHOTGUN_SLOT);\n\tg_weaponCycleSlots.push_back(GRENADE_SLOT);')
  a=replace(a,'void LoadWeaponCycleSlots()\n{\n\tg_weaponCycleSlots.clear();','void LoadWeaponCycleSlots()\n{\n\tg_weaponCycleSlots.clear();\n\tg_weaponCycleOp22 = Op22LegacyWeaponSlotLayout();')
  a=replace(a,'if (!g_weaponCycleLoaded)\n\t{\n\t\tLoadWeaponCycleSlots();','if (!g_weaponCycleLoaded || g_weaponCycleOp22 != Op22LegacyWeaponSlotLayout())\n\t{\n\t\tLoadWeaponCycleSlots();')
  a=replace(a,'u16 InventoryWeaponSlotToGameAction(u16 slotId)\n{','''u16 InventoryWeaponSlotToGameAction(u16 slotId)
{
	if (Op22LegacyWeaponSlotLayout())
	{
		switch (slotId)
		{
		case OP22_LEGACY_SHOTGUN_SLOT: return kWPN_4;
		case GRENADE_SLOT: return kWPN_5;
		case BINOCULAR_SLOT: return kWPN_6;
		case BOLT_SLOT: return kWPN_7;
		case PISTOL_SLOT_NEW: return kWeaponCycleNoGameAction;
		}
	}''')
 elif fn=='Inventory.cpp':
  a=replace(a,'bool CInventory::Slot(u16 slot_id, PIItem pIItem, bool bNotActivate, bool strict_placement)\n{\n\tVERIFY(pIItem);','bool CInventory::Slot(u16 slot_id, PIItem pIItem, bool bNotActivate, bool strict_placement)\n{\n\tVERIFY(pIItem);\n\tif (m_pOwner && m_pOwner->cast_actor() && !InventoryOp22SlotAcceptsItem(pIItem, slot_id))\n\t\treturn false;')
  a=replace(a,'if (!GetOwner()->CanPutInSlot(pIItem, slot_id))','if (m_pOwner && m_pOwner->cast_actor() && !InventoryOp22SlotAcceptsItem(pIItem, slot_id))\n\t\treturn false;\n\n\tif (!GetOwner()->CanPutInSlot(pIItem, slot_id))')
  a=replace(a,'u16 slot = u16(cmd - kWPN_1 + 1);','const u16 slot = InventoryWeaponHotkeyToInventorySlot(cmd);')
  a=replace(a,'if (GetActiveSlot() == PISTOL_SLOT_NEW && ActiveItem() != nullptr)','if (Op22LegacyWeaponSlotLayout())\n\t\t\t{\n\t\t\t\tActiveWeapon(InventoryWeaponHotkeyToInventorySlot(cmd));\n\t\t\t}\n\t\t\telse if (GetActiveSlot() == PISTOL_SLOT_NEW && ActiveItem() != nullptr)')
  a=replace(a,'if (flags & CMD_START && cmd != kWPN_1 && cmd != kWPN_6 && slotForDevice != NO_ACTIVE_SLOT)','if (flags & CMD_START && slotForDevice != KNIFE_SLOT && slotForDevice != BOLT_SLOT && slotForDevice != NO_ACTIVE_SLOT)')
 elif fn=='HudPdaAnimator.cpp':
  a=replace(a,'case kWPN_6:\n\t\t{\n\t\t\tif (GetState() == eHiding || GetState() == eHidden)','case kWPN_6:\n\t\tcase kWPN_7:\n\t\t{\n\t\t\tif (cmd == kWPN_7 && !Op22LegacyWeaponSlotLayout())\n\t\t\t\treturn false;\n\t\t\tif (GetState() == eHiding || GetState() == eHidden)')
  a=replace(a,'u16 slot = u16(cmd - kWPN_1 + 1);','const u16 slot = InventoryWeaponHotkeyToInventorySlot(cmd);')
 elif fn in ('PowerBank.cpp','IPowerManager.cpp'):
  a=replace(a,'#include "Inventory.h"','#include "Inventory.h"\n#include "InventoryWeaponSlotLayout.h"')
  sig='CInventoryItem* PowerBank::GetEquipedPowerBank()' if fn=='PowerBank.cpp' else 'PowerBank* IPowerManager::GetPowerBank()'
  a=replace(a,sig+'\n{',sig+'\n{\n\tif (Op22LegacyWeaponSlotLayout())\n\t\treturn nullptr;')
 records.append((name,b,a))
patch_group('native-shotgun-slot14',records,True)
name='gamedata/configs/system.ltx'; b=(G/name).read_bytes();assert sha(b)=='520aa45f9d1115f4077950630dc87e2d0fbb98859dfaa3a7aaaa0e2203f76ef6'
a=replace(b,'slot_persistent_14  = false     ;shotgun  13','slot_persistent_14  = false     ;shotgun  13\nslot_active_14      = true      ; OP22 shotgun / SMG physical slot')
a=replace(a,'legacy_food_psy_health = true ; Original OP consumables may restore signed psy-health immediately.','legacy_food_psy_health = true ; Original OP consumables may restore signed psy-health immediately.\nlegacy_shotgun_slot = true ; OP inventory slot 13, physical IX slot 14; original keys 4-7.')
patch_group('gamedata-shotgun-slot14-config',[(name,b,a)])
records=[]
for fname, h, x, w, cw in [('inventory_new_16.xml','e070d64a2971b88698598b1c5f560d807daa0c30e509d812592d291eb62da402',540,234,39),('inventory_new.xml','01f86ee0861dcac8085f7706ccbd36852b6a51cbec3cf07452b400be14bb6ab2',600,282,47)]:
 name='gamedata/configs/ui/'+fname;b=(G/name).read_bytes();assert sha(b)==h; cell=f'\t\t\t<slot_dragdrop x="{x}" y="2" width="{w}" height="76" cell_width="{cw}" cell_height="38" rows_num="2" cols_num="6" custom_placement="0" condition_progress_bar="1"/>'
 if fname.endswith('_16.xml'):
  a=replace(b,'\t\t<slot> <!-- OP22 slot 13 shotgun: pending layout review -->\n\t\t</slot>','\t\t<slot> <!-- OP22 slot 13 shotgun, shifted physical 14; functional interim layout -->\n'+cell+'\n\t\t</slot>')
 else:
  a=replace(b,'\t\t<slot> <!-- Backpack -->\n\t\t</slot>\n\t</inventory_slot_wnd>','\t\t<slot> <!-- Backpack -->\n\t\t</slot>\n\t\t<slot> <!-- OP22 slot 13 shotgun, shifted physical 14; functional interim layout -->\n'+cell+'\n\t\t</slot>\n\t</inventory_slot_wnd>')
 root=ET.fromstring(a); cells=root.find('inventory_slot_wnd').findall('slot'); assert len(cells)>=14; target=cells[13].find('slot_dragdrop'); assert target is not None
 def rect(e): return tuple(int(e.attrib[k]) for k in ('x','y','width','height'))
 def intersect(u,v):return u[0]<v[0]+v[2] and u[0]+u[2]>v[0] and u[1]<v[1]+v[3] and u[1]+u[3]>v[1]
 t=rect(target); assert t[2]==int(target.attrib['cols_num'])*int(target.attrib['cell_width']) and t[3]==int(target.attrib['rows_num'])*int(target.attrib['cell_height'])
 assert 0<=t[0] and t[0]+t[2]<=1024 and 0<=t[1] and t[1]+t[3]<=768
 for i,s in enumerate(cells,1):
  if i==14: continue
  for e in s:
   if all(k in e.attrib for k in ('x','y','width','height')): assert not intersect(t,rect(e)),(fname,i,e.tag)
 # Root-level controls, excluding full-screen main; relative progress/time labels are not attached at their local origin, but also geometrically nonoverlapping.
 for e in root:
  if e.tag!='main' and all(k in e.attrib for k in ('x','y','width','height')): assert not intersect(t,rect(e)),(fname,e.tag)
 records.append((name,b,a));print(fname,'nonoverlap target',t,'slot count',len(cells))
patch_group('gamedata-shotgun-slot14-ui',records)
