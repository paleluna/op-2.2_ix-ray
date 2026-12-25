import pathlib,os,re,hashlib,difflib,json,xml.etree.ElementTree as ET,sys
S=pathlib.Path(os.environ['SHOTGUN_STAGE']); G=pathlib.Path(os.environ['OP22_G']); O=pathlib.Path.home()/pathlib.Path(r'op22-original-shotgun-audit\gamedata.dbz_patch_config_text_ui.xml'); sha=lambda b:hashlib.sha256(b).hexdigest()
b=O.read_bytes();print('original text',sha(b)); orig={}
for i in range(4,8):
 m=re.search(rb'<string\s+id="kb_weapon'+str(i).encode()+rb'"\s*>.*?</string>',b,re.S);assert m
 for lang in ('rus','eng'):
  x=re.search(rb'<'+lang.encode()+rb'>([^<]+)</'+lang.encode()+rb'>',m[0]);assert x;orig[lang,i]=x[1].decode('utf-8').encode('cp1251')
expected={('rus','ui_st_keybinding.xml'):'0596b3dc7b2397a58409c048cdade7d7cddcafb4234db7575ffa62dcf73c83b3',('rus','ui_st_ixray.xml'):'42b0d8816f89ac9bf6f83a543ec5f4d68be9b67c6882fd61e41e1b0218d4b04f',('eng','ui_st_keybinding.xml'):'6ccb49dcbdce70e05bd9dea7147e3b43aac72f9cb9724cef14c34ab6faeec06b',('eng','ui_st_ixray.xml'):'17738f150e967bb6434bd2c1768f37563242e44a8d993964d223023a263f5cbf'}
files=[];out=b''
for (lang,f), h in expected.items():
 name=f'gamedata/configs/text/{lang}/{f}'; p=G/name;b=p.read_bytes();assert sha(b)==h; a=b
 # Archive payload is UTF-8; encode original Unicode text to native windows-1251.
 assert b'windows-1251' in b[:100].lower(),b[:100]
 for i in ((4,5,6) if f=='ui_st_keybinding.xml' else (7,)):
  patt=rb'(<string\s+id="kb_weapon'+str(i).encode()+rb'"\s*>\s*<text>)([^<]+)(</text>\s*</string>)'
  m=list(re.finditer(patt,a));assert len(m)==1;m=m[0];print(lang,i,repr(m[2]),'->',repr(orig[lang,i]));assert m[2]!=orig[lang,i]
  a=a[:m.start(2)]+orig[lang,i]+a[m.end(2):]
 # Verify only expected text fields changed and exact native XML is structurally valid.
 oldroot=ET.fromstring(b); newroot=ET.fromstring(a); assert len(oldroot)==len(newroot)
 for o,n in zip(oldroot,newroot):
  assert o.tag==n.tag and o.attrib==n.attrib
  i=o.attrib.get('id'); selected={f'kb_weapon{k}' for k in ((4,5,6) if f=='ui_st_keybinding.xml' else (7,))}
  if i not in selected: assert ET.tostring(o)==ET.tostring(n),(lang,f,i)
  else: assert n.find('text').text==orig[lang,int(i[-1])].decode('cp1251'),(lang,f,i)
 files.append({'file':name,'before_sha256':sha(b),'after_sha256':sha(a)})
 out+=b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(keepends=True),a.splitlines(keepends=True),fromfile=('a/'+name).encode(),tofile=('b/'+name).encode()))
 p=S/'isolated-postimages'/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(a)
patch=S/'op22-gamedata-shotgun-slot14-labels.patch';patch.write_bytes(out);m={'scope':'exact original RU/EN native per-language kb_weapon4..7 text only','original_crc32':'15b566e4','original_sha256':sha(O.read_bytes()),'patch_sha256':sha(out),'files':files};(S/'GAMEDATA_SHOTGUN_SLOT14_LABELS.json').write_text(json.dumps(m,indent=2)+'\n',encoding='utf-8');print(patch.name,sha(out))
sys.path.insert(0,r'C:\2. Git\op-2.2_ix-ray\tools');from verify_native_patch_chain import apply_delta
parts={p.splitlines()[0].decode():p for p in re.split(rb'(?m)^--- a/',out)[1:]}
for f in files:
 p=f['file'];assert sha(apply_delta((G/p).read_bytes(),parts[p]))==f['after_sha256']
print('LABEL_EXACT_REPLAY_PASS')
