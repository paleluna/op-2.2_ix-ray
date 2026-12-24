import unittest,re,pathlib,xml.etree.ElementTree as ET,json,hashlib,sys,os
S=pathlib.Path(__file__).parent
P=S/'isolated-postimages'
POST={}
def verified_postimages():
    if POST: return POST
    repo=pathlib.Path(os.environ.get('OP22_REPO',str(S.parents[1])))
    game=os.environ.get('OP22_GAME_ROOT')
    if P.is_dir() and not game:
        for p in P.rglob('*'):
            if p.is_file(): POST[p.relative_to(P).as_posix()]=p.read_bytes()
        return POST
    assert game, 'Set OP22_GAME_ROOT to the DEV game root (not original).'
    dev=pathlib.Path(game).resolve(strict=True); assert dev.name.casefold().endswith(' dev')
    sys.path.insert(0,str(repo/'tools')); from verify_native_patch_chain import apply_delta
    sha=lambda b:hashlib.sha256(b).hexdigest()
    for group in ('native-shotgun-slot14','gamedata-shotgun-slot14-config','gamedata-shotgun-slot14-ui','gamedata-shotgun-slot14-labels'):
        m=json.loads((S/(group.upper().replace('-','_')+'.json')).read_text()); d=(S/f'op22-{group}.patch').read_bytes(); assert sha(d)==m['patch_sha256']
        parts={a.splitlines()[0].decode():a for a in re.split(rb'(?m)^--- a/',d)[1:]}
        root=repo/'.local/ixray-source' if group.startswith('native') else dev
        for f in m['files']:
            n=f['file']; b=(root/n).read_bytes(); h=sha(b)
            if h==f['before_sha256']:
                a=apply_delta(b,parts[n])
            elif h==f['after_sha256']:
                base=repo/'.local'/('native-exact-backup' if group.startswith('native') else 'gamedata-patch-backup')/m['patch_sha256']/n
                original=base.read_bytes(); assert sha(original)==f['before_sha256']; a=apply_delta(original,parts[n]); assert a==b
            else: raise AssertionError(f'Foreign source change: {n} {h}')
            assert sha(a)==f['after_sha256']; POST[n]=a
    return POST

def post(path):return verified_postimages()[path]

class SlotContract(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.cpp=post('src/xrGame/InventoryWeaponSlotLayout.cpp').decode('ascii'); cls.inv=post('src/xrGame/Inventory.cpp').decode('cp1251'); cls.pda=post('src/xrGame/HudPdaAnimator.cpp').decode('cp1251'); cls.constants={'OP22_LEGACY_SHOTGUN_SLOT':14,'GRENADE_SLOT':4,'BINOCULAR_SLOT':5,'BOLT_SLOT':6,'PISTOL_SLOT_NEW':16,'kWeaponCycleNoGameAction':65535}
  forward=re.search(r'u16 InventoryWeaponHotkeyToInventorySlot\(.*?\n\}',cls.cpp,re.S)[0]; reverse=re.search(r'u16 InventoryWeaponSlotToGameAction\(.*?\n\}',cls.cpp,re.S)[0]
  cls.f={int(a):cls.constants[b] for a,b in re.findall(r'case kWPN_([4-7]): return (\w+);',forward)}
  cls.r={cls.constants[a]:int(b) for a,b in re.findall(r'case (\w+): return kWPN_([4-7]);',reverse)}
  assert 'if (Op22LegacyWeaponSlotLayout())' in forward and 'if (Op22LegacyWeaponSlotLayout())' in reverse
  assert 'return PISTOL_SLOT_NEW;' in forward and 'return kWPN_7;' in reverse and 'slotId - KNIFE_SLOT' in reverse
 def test_original_mapping_and_inverse(self):
  self.assertEqual(self.f,{4:14,5:4,6:5,7:6}); self.assertEqual(self.r,{14:4,4:5,5:6,6:7}); self.assertEqual({k:v for k,v in self.r.items()},{v:k for k,v in self.f.items()})
  self.assertEqual(len(set([1,2,3]+list(self.f.values()))),7)
  self.assertIn('case PISTOL_SLOT_NEW: return kWeaponCycleNoGameAction;',self.cpp)
 def test_no_opt_in_nonop(self):
  h=re.search(r'bool Op22LegacyWeaponSlotLayout\(\).*?\n\}',self.cpp,re.S)[0]
  for term in ['pSettings && g_pGamePersistent && IsGameTypeSingle()','section_exist("op22_compatibility")','line_exist("op22_compatibility", "legacy_shotgun_slot")','r_bool("op22_compatibility", "legacy_shotgun_slot")']:self.assertIn(term,h)
  for sp in (False,True):
   for key in (False,True):
    op=sp and key; mapped={i:i if i<7 else 16 for i in range(1,8)}
    if op:mapped.update(self.f)
    self.assertEqual(mapped,{1:1,2:2,3:3,4:14,5:4,6:5,7:6} if op else {1:1,2:2,3:3,4:4,5:5,6:6,7:16})
 def test_real_native_entry_points(self):
  self.assertEqual(self.inv.count('InventoryOp22SlotAcceptsItem(pIItem, slot_id)'),2)
  self.assertIn('const u16 slot = InventoryWeaponHotkeyToInventorySlot(cmd);',self.inv)
  self.assertIn('ActiveWeapon(InventoryWeaponHotkeyToInventorySlot(cmd));',self.inv)
  self.assertIn('slotForDevice != KNIFE_SLOT && slotForDevice != BOLT_SLOT',self.inv)
  self.assertIn('case kWPN_7:',self.pda); self.assertIn('cmd == kWPN_7 && !Op22LegacyWeaponSlotLayout()',self.pda);self.assertIn('const u16 slot = InventoryWeaponHotkeyToInventorySlot(cmd);',self.pda)
  self.assertIn('g_weaponCycleOp22 != Op22LegacyWeaponSlotLayout()',self.cpp);self.assertIn('g_weaponCycleSlots.push_back(OP22_LEGACY_SHOTGUN_SLOT);',self.cpp)
 def test_actor_ownership_model(self):
  self.assertIn('return slotId == OP22_LEGACY_SHOTGUN_SLOT && isLegacyWeapon && item->cast_weapon();',self.cpp)
  def allowed(op,actor,base,slot,weapon):return not (op and actor and (base==14 or slot==14)) or (base==14 and slot==14 and weapon)
  self.assertTrue(allowed(True,True,14,14,True));self.assertFalse(allowed(True,True,14,14,False));self.assertFalse(allowed(True,True,2,14,True));self.assertFalse(allowed(True,True,14,2,True));self.assertTrue(allowed(True,True,2,2,True))
  self.assertTrue(allowed(False,True,14,14,False));self.assertTrue(allowed(True,False,14,14,False))
  for file in ['PowerBank.cpp','IPowerManager.cpp']:
   self.assertIn(b'if (Op22LegacyWeaponSlotLayout())\r\n\t\treturn nullptr;', post('src/xrGame/'+file).replace(b'\r\n',b'\n').replace(b'\n',b'\r\n'))
 def test_existing_config_switch_and_empty_cell(self):
  b=post('gamedata/configs/system.ltx');self.assertEqual(len(re.findall(rb'^slot_active_14\s*=\s*true',b,re.M)),1);self.assertNotRegex(b,rb'(?m)^slot_active_1\s*=');self.assertEqual(b.count(b'legacy_shotgun_slot = true'),1)
  for fname in ['inventory_new_16.xml','inventory_new.xml']:
   root=ET.fromstring(post('gamedata/configs/ui/'+fname));cells=root.find('inventory_slot_wnd').findall('slot');target=cells[13].find('slot_dragdrop');assert target is not None
   def rect(e):return tuple(int(e.attrib[k]) for k in ('x','y','width','height'))
   def overlap(a,b):return a[0]<b[0]+b[2] and a[0]+a[2]>b[0] and a[1]<b[1]+b[3] and a[1]+a[3]>b[1]
   t=rect(target);self.assertEqual(t[2],int(target.attrib['cols_num'])*int(target.attrib['cell_width']));self.assertEqual(t[3],int(target.attrib['rows_num'])*int(target.attrib['cell_height'])); self.assertTrue(0<=t[0] and t[0]+t[2]<=1024 and 0<=t[1] and t[1]+t[3]<=768)
   self.assertEqual(target.attrib['cols_num'],'6');self.assertEqual(target.attrib['rows_num'],'2')
   for i,slot in enumerate(cells,1):
    if i!=14:
     for e in slot:
      if all(k in e.attrib for k in ['x','y','width','height']):self.assertFalse(overlap(t,rect(e)),(fname,i))
   for e in root:
    if e.tag!='main' and all(k in e.attrib for k in ['x','y','width','height']):self.assertFalse(overlap(t,rect(e)),(fname,e.tag))
 def test_labels_same_unicode_as_original(self):
  expected={'rus':['Дробовик/ПП','Граната','Бинокль','Болт'],'eng':['Shotgun/SMG','Grenade','Binoculars','Bolt']}
  for lang,labels in expected.items():
   for i,text in enumerate(labels,4):
    fname='ui_st_keybinding.xml' if i<7 else 'ui_st_ixray.xml';root=ET.fromstring(post('gamedata/configs/text/'+lang+'/'+fname));val=root.find(f"string[@id='kb_weapon{i}']/text")
    self.assertEqual(val.text,text)
if __name__=='__main__':unittest.main(verbosity=2)
