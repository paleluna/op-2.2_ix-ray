#!/usr/bin/env python3
"""Read-only exact original three charger atlas regions and backing DDS provenance replay."""
from pathlib import Path
import argparse,hashlib,json,struct,zlib,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--game-root',type=Path,required=True);p.add_argument('--original-root',type=Path,required=True);a=p.parse_args();dev=a.game_root.resolve(strict=True);orig=a.original_root.resolve(strict=True);assert dev.name.lower().endswith(' dev') and orig.name=='OP-2.2' and orig!=dev
 manifest=(ROOT/'CHARGER_ATLAS.json').read_bytes();assert sha(manifest)=='01c0db003342443e0a4c752b00c6328396f618709877a339149f5cc412c44a27';m=json.loads(manifest)
 def read(rec):
  assert rec['bytes']==rec['packed_bytes']
  with (orig/rec['archive']).open('rb') as f:f.seek(rec['offset']);b=f.read(rec['bytes'])
  assert len(b)==rec['bytes'] and sha(b)==rec['sha256'] and f'{zlib.crc32(b):08x}'==rec['crc32'];return b
 b=read(m['source_xml']);dds=read(m['source_dds']);assert (dev/'gamedata/textures/ui/ui_inventory2.dds').read_bytes()==dds and struct.unpack_from('<II',dds,12)==(1024,2048)
 x=ET.fromstring(b.decode('cp1251'));atlas=x.findtext('file_name').strip();assert atlas==r'ui\ui_inventory2';selected=[]
 for rec in m['descriptor']:
  nodes=x.findall(f'texture[@id="{rec["id"]}"]');assert len(nodes)==1 and nodes[0].attrib==rec;selected.append(rec)
 payload=(ROOT/'op22_charger_atlas.xml').read_bytes();assert sha(payload)==m['after_sha256'];x=ET.fromstring(payload);assert x.find('file').attrib=={'name':atlas} and [n.attrib for n in x.findall('file/texture')]==selected
 print('PASS exact original archived three XML rects and raw DDS CRC/hash, same current DEV backing DDS, exact descriptor payload; no live writes.')
if __name__=='__main__':main()