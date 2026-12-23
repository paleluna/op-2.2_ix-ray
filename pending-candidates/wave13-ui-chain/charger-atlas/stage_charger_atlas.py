#!/usr/bin/env python3
"""Verify/reproduce exact three original OP charger texture rectangles in IX textures_descr."""
from pathlib import Path
import argparse,ctypes,hashlib,importlib.util,json,struct,zlib,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
REL='gamedata/configs/ui/textures_descr/op22_charger_atlas.xml';IDS=['ui_inv_exo_power_progress','ui_inv_pzu','ui_inv_pzu_s'];XML_SHA='1c4676af561c23ede07dee57bfa6ae56dbf3f5ac72ded3780564a77abadfe774';DDS_SHA='c624d7d724359cfd78839ce08161f6ae355538b5216568091906d61604fa7fab'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);p.add_argument('--game-root',type=Path,required=True);p.add_argument('--original-root',type=Path,required=True);p.add_argument('--prepare',action='store_true');a=p.parse_args();r=a.repo.resolve(strict=True);dev=a.game_root.resolve(strict=True);orig=a.original_root.resolve(strict=True);assert ROOT.is_relative_to(r/'pending-candidates') and dev.name.lower().endswith(' dev') and orig.name=='OP-2.2' and orig!=dev
 ip=r/'.local/agent-staging/detail-resource/archive_index_probe.py';s=importlib.util.spec_from_file_location('archive_index',ip);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);lzo=ctypes.CDLL(str(dev/'bin_ixray_wave13/lzo2.dll')).lzo1x_decompress_safe;lzo.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.POINTER(ctypes.c_size_t),ctypes.c_void_p];lzo.restype=ctypes.c_int
 def read(archive,record,expected_sha,expected_size,expected_crc,expected_offset):
  fn=orig/archive;_,rec=m.index(fn);size,packed,crc,offset=rec[record];assert (size,crc,offset)==(expected_size,expected_crc,expected_offset)
  with fn.open('rb') as f:f.seek(offset);b=f.read(packed)
  if packed!=size:
   buf=ctypes.create_string_buffer(size);out=ctypes.c_size_t(size);ret=lzo(b,packed,buf,ctypes.byref(out),None);assert ret==0 and out.value==size;b=buf.raw
  assert len(b)==size and zlib.crc32(b)==crc and sha(b)==expected_sha;return b,{'archive':archive,'record':record,'offset':offset,'bytes':size,'packed_bytes':packed,'crc32':f'{crc:08x}','sha256':sha(b)}
 xml,xproof=read('gamedata.db_bdata_0','config/ui/ui_inventory2.xml',XML_SHA,9791,0x27816d42,47672665);dds,dproof=read('gamedata.db_textures_6','textures/ui/ui_inventory2.dds',DDS_SHA,2097280,959978911,1191362437);assert (dev/'gamedata/textures/ui/ui_inventory2.dds').read_bytes()==dds and dds[:4]==b'DDS ';height,width=struct.unpack_from('<II',dds,12);assert (width,height)==(2048,1024)
 # Original XML uses cp1251 comments but the selected IDs, coordinates and file path are ASCII.
 x=ET.fromstring(xml.decode('cp1251'));atlas=x.findtext('file_name').strip();assert atlas==r'ui\ui_inventory2';selected=[];expected=[(1500,750,160,16),(1288,976,111,18),(1288,1002,80,18)]
 for id,rect in zip(IDS,expected):
  matches=x.findall(f'texture[@id="{id}"]');assert len(matches)==1;node=matches[0];coords=tuple(int(node.attrib[k]) for k in ('x','y','width','height'));assert coords==rect and rect[0]+rect[2]<=width and rect[1]+rect[3]<=height;selected.append(dict(node.attrib))
 dest=(dev/REL).resolve();assert dest.is_relative_to(dev) and not dest.exists(),'new descriptor must be absent in active DEV before isolated test'
 # IX CUITextureMaster::ParseShTexInfo uses file/name, file default scale 1, texture attrs.
 desc=dev/'gamedata/configs/ui/textures_descr';seen=[]
 for f in desc.glob('*.xml'):
  # Regex exact active id string conservative; also catches duplicates in comments.
  b=f.read_bytes();assert not any((f'id="{id}"'.encode() in b or f"id='{id}'".encode() in b) for id in IDS),f
 rows=[f'<w>\n    <file name="{atlas}">']+[f'        <texture id="{i["id"]}" x="{i["x"]}" y="{i["y"]}" width="{i["width"]}" height="{i["height"]}" />' for i in selected]+['    </file>','</w>',''];payload='\n'.join(rows).encode('ascii');parsed=ET.fromstring(payload);assert parsed.find('file').attrib=={'name':atlas} and [n.attrib for n in parsed.findall('file/texture')]==selected
 configs=dev/'gamedata/configs/ui';consumers={i:[] for i in IDS}
 for f in configs.glob('*.xml'):
  b=f.read_bytes()
  for id in IDS:
   if ('<texture>'+id+'</texture>').encode() in b:consumers[id].append(f.name)
 assert all(consumers.values()) and all(x in consumers['ui_inv_pzu'] for x in ('charger_viewer_16.xml','charger_viewer_21.xml')) and 'charger_viewer.xml' in consumers['ui_inv_pzu_s']
 manifest={'file':REL,'before_sha256':None,'after_sha256':sha(payload),'source_xml':xproof,'source_dds':dproof,'dev_dds_exact_sha256':sha(dds),'atlas_size':[width,height],'descriptor':selected,'consumers':consumers,'native_loader':'CUITextureMaster::ParseShTexInfo reads configs/ui/textures_descr/*.xml, file/name, default scale=1, unique texture IDs; no conflicting active entries.','scope':'Original archive text regions on exact already present DEV original backing DDS; no asset copy, no replacement of stock/legacy atlas, no broad texture registration.'}
 if a.prepare:(ROOT/'op22_charger_atlas.xml').write_bytes(payload);(ROOT/'CHARGER_ATLAS.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
 else:assert (ROOT/'op22_charger_atlas.xml').read_bytes()==payload and json.loads((ROOT/'CHARGER_ATLAS.json').read_text(encoding='utf-8'))==manifest
 print(json.dumps(manifest,indent=2));print('PASS original archive CRC/hash; exact existing DEV DDS bytes; three original texture rects; unique registry IDs; actual consumers. No live edits.')
if __name__=='__main__':main()