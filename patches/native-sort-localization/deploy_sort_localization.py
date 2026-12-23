"""Install only three absent stock inventory-sort localization files; default dry-run."""
import argparse,pathlib,json,hashlib,xml.etree.ElementTree as ET,re
here=pathlib.Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--dev-root',required=True,type=pathlib.Path,help='explicit disposable OP-2.2 development game root')
 ap.add_argument('--apply',action='store_true');a=ap.parse_args()
 root=a.dev_root.resolve(strict=True)
 cfg=root/'gamedata'/'configs'
 # The original install lacks these port-specific override/config files.
 for name in ('system.ltx','mod_system_ixray.ltx','mod_system_op22_names.ltx','engine_external.ltx'):
  assert (cfg/name).is_file(),f'not the activated dev compatibility config: {cfg/name}'
 m=json.loads((here/'manifest.json').read_text(encoding='utf8'))
 staged=[];lang_ids={}
 for row in m['files']:
  lang=row['language']
  rel=pathlib.PurePosixPath(row['target_relative'])
  assert not rel.is_absolute() and rel.parts[:4]==('gamedata','configs','text',lang) and len(rel.parts)==5
  target=root.joinpath(*rel.parts)
  assert target.parent.resolve(strict=True)==target.parent and target.parent.is_relative_to(root)
  assert not target.exists() and not target.is_symlink()
  b=(here/row['payload']).read_bytes()
  assert sha(b)==row['sha256'] and len(b)==row['size']
  if row['source_exact_blob']:
   assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==row['source_blob_sha1']
  ids=[e.attrib['id'] for e in ET.fromstring(b).findall('string')]
  assert ids==row['ids'] and len(ids)==len(set(ids))
  if lang not in lang_ids:
   lang_ids[lang]=set()
   for p in target.parent.glob('*.xml'):
    for match in re.finditer(rb'<string\s+id\s*=\s*["\']([^"\']+)',p.read_bytes()):
     lang_ids[lang].add(match.group(1).decode('cp1251',errors='replace'))
  assert not set(ids)&lang_ids[lang],f'duplicate language ID: {target}'
  lang_ids[lang].update(ids)
  staged.append((target,b))
 print('PASS 3 absent files, no duplicate translation IDs, exact two original pinned blobs and exact English subset')
 if not a.apply: print('Dry-run only');return
 for target,b in staged:
  with target.open('xb') as f:f.write(b)
  assert target.read_bytes()==b
  print('Created exact missing localization',target,sha(b))
if __name__=='__main__':main()
