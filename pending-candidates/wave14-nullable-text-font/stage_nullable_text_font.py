"""Stage original nullable UI InitText fallback as an optional future patch. No source writes/build."""
from pathlib import Path
import argparse,hashlib,json,difflib,re,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--out',required=True,type=Path);a=p.parse_args();repo=a.repo.resolve(strict=True);src=repo/'.local/ixray-source';out=a.out.resolve();assert not out.is_relative_to(src.resolve());sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta,BASE
sha=lambda x:hashlib.sha256(x).hexdigest();assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()==BASE
rel='src/xrUI/UIXmlInit.cpp';path=src/rel;before=path.read_bytes();assert sha(before)=='7c31189d8510ce27e8dd0e9d0cb0719af8e7e0832326b9e2d06cf32c54ebd360'
nl=b'\r\n' if b'\r\n' in before else b'\n'
old=b'\tR_ASSERT4\t\t\t\t(pTmpFont, "Cannot initialize text without font", xml_doc.m_xml_file_name, path);'+nl+b'\tpLines->SetFont\t\t\t(pTmpFont);\t'+nl
new=b'\t// OP-2.2 permits absent font attributes; retain the existing/lazy CUILines font.'+nl+b'\tif (pTmpFont)'+nl+b'\t\tpLines->SetFont(pTmpFont);'+nl
assert before.count(old)==1
start=before.index(b'bool CUIXmlInit::InitText(CUIXml& xml_doc, const char* path, int index, CUILines* pLines)');end=before.index(b'bool CUIXmlInit::InitButton(',start);assert start<before.index(old)<end
after=before.replace(old,new,1);assert after.replace(new,old,1)==before
patch=b''.join(difflib.diff_bytes(difflib.unified_diff,before.splitlines(keepends=True),after.splitlines(keepends=True),('a/'+rel).encode(),('b/'+rel).encode(),lineterm=b'\n'))
assert apply_delta(before,re.split(rb'(?m)^--- a/',patch)[1])==after
m={'patch_sha256':sha(patch),'files':[{'file':rel,'before_sha256':sha(before),'after_sha256':sha(after)}],'scope':'Optional future Wave14 only. Restore original nullable CUIXmlInit::InitText(CUILines*) font semantics: retain existing font if nil, allow existing CUILines::SetText lazy letterica16 as needed. Explicit valid font still assigned. Existing color/alignment/text/gradient/shadow/XML handling unchanged; no sibling font lookup, no generic substitution. Current Wave13 proven narrow charger XML remains.', 'status':'REVIEW_ONLY_NOT_RUNTIME_VERIFIED','source_commit':BASE,'original_evidence':'compatibility-audit/CHARGER_ORIGINAL_FONT_REGISTRY_EVIDENCE.md'}
out.mkdir(parents=True,exist_ok=True)
for name,v in [('op22-native-nullable-text-font.patch',patch),('NATIVE_NULLABLE_TEXT_FONT.json',json.dumps(m,indent=2).encode()+b'\n')]:
 f=out/name
 if f.exists():assert f.read_bytes()==v
 else:f.write_bytes(v)
assert path.read_bytes()==before;print(json.dumps(m,indent=2));print('STAGED review only; exact replay PASS; live source unchanged')
