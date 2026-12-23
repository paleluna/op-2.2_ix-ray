"""Read-only source extraction and control model; no native compilation/runtime claims."""
from pathlib import Path
import argparse,hashlib,json,re,sys
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--decomp',type=Path);a=p.parse_args();repo=a.repo.resolve(strict=True);src=repo/'.local/ixray-source';here=Path(__file__).resolve().parent;sys.path.insert(0,str(repo/'tools'));from verify_native_patch_chain import apply_delta
sha=lambda x:hashlib.sha256(x).hexdigest();m=json.loads((here/'NATIVE_NULLABLE_TEXT_FONT.json').read_bytes());patch=(here/'op22-native-nullable-text-font.patch').read_bytes();assert sha(patch)==m['patch_sha256'];f=m['files'][0];b=(src/f['file']).read_bytes();assert sha(b)==f['before_sha256'];v=apply_delta(b,re.split(rb'(?m)^--- a/',patch)[1]);assert sha(v)==f['after_sha256'];normalized=lambda q:q.replace(b'\r\n',b'\n')
# Actual patched body, compared to exact unchanged suffix/prefix and actual current lazy font implementation.
def body(q,anchor):
 q=normalized(q);start=q.index(anchor);start=q.index(b'{',start);pos=start+1;depth=1
 while depth:
  c=q[pos:pos+1];depth+=int(c==b'{')-int(c==b'}');pos+=1
 return q[start:pos]
anchor=b'bool CUIXmlInit::InitText(CUIXml& xml_doc, const char* path, int index, CUILines* pLines)';pre=body(b,anchor);post=body(v,anchor)
assert pre.split(b'\n\t// Load font alignment')[1]==post.split(b'\n\t// Load font alignment')[1]
assert post.split(b'\n\t// OP-2.2 permits')[0]==pre.split(b'\n\tR_ASSERT4')[0]
gate=post.split(b'\n\t// OP-2.2 permits')[1].split(b'\n\t// Load font alignment')[0];assert re.search(rb'\n\tif \(pTmpFont\)\n\t\tpLines->SetFont\(pTmpFont\);\n',gate)
assert b'pLines->SetFont' not in post.split(b'\n\t// Load font alignment')[1]
assert b'if(!xml_doc.NavigateToNode(path,index))\n\t\treturn false;' in post
assert b'pLines->SetTextColor\t(color);' in post
assert b'if (text.size())' in post and b'pLines->SetText(g_pStringTable->translate(text).c_str());' in post
uil=(src/'src/xrUI/Widgets/UILines.cpp').read_bytes();lazy=body(uil,b'void CUILines::SetText(const char* text)');assert b'if (!m_pFont)\n\t{\n\t\tm_pFont = UI().Font().GetFont(LETTERICA16_FONT_NAME);\n\t}' in lazy
setfont=body(uil,b'void CUILines::SetFont(CGameFont* pFont)');assert b'm_pFont = pFont;' in setfont;gradient=body(uil,b'void CUILines::SetTextGradient(bool val)');assert b'if (!m_pFont)\n\t\treturn;' in gradient
# Remaining modern UI calls do not dereference absent font before lazy SetText.
assert b'm_pFont' not in body(uil,b'void CUILines::SetTextComplexMode(bool mode)');assert b'm_pFont' not in body(uil,b'void CUILines::SetTextGradientColor(u32 color)');assert b'm_pFont' not in body(uil,b'void CUILines::SetTextShadow(const SUIOutlineParams& params)');hdr=normalized((src/'src/xrUI/Widgets/UILines.h').read_bytes());assert re.search(rb'SetTextGradientMode\(CGameFont::EGradientMode gm\)\s*\{m_eTextGradientMode = gm;\}',hdr)
findfont=body(v,b'CGameFont* CUIXmlInit::FindFont(const char* font_name)');assert b'if (!font_name || !font_name[0])' in findfont and b'return nullptr;' in findfont and b'return fontManager.GetFont(shared_str(font_name));' in findfont
initfont=body(v,b'bool CUIXmlInit::InitFont(');assert b'GetColor\t(xml_doc, path, index, 0xFFFFFFFF)' in initfont and b'pFnt = FindFont(font_name);' in initfont
assert b'm_Letterica16FontName = "ui_font_letterica16_russian"' in v and b'm_Graffiti19RussiaFontName = "ui_font_graffiti19_russian"' in v
# A bounded control model only of extracted conditional assignments and unchanged lazy SetText.
# Named invalid font errors happen in untouched FindFont/GetFont before this conditional; never mask.
def run(present,existing,explicit,hastext,late,invalid=False,color=0xffffffff):
 state={'font':existing,'color':None,'writes':0,'lazy':0}
 if not present:return state|{'return':False}
 if invalid:return state|{'exception':'existing FontManager validation untouched'}
 state['color']=color
 if explicit is not None:state['font']=explicit;state['writes']+=1
 for should_set_text in (hastext,late):
  if should_set_text and state['font'] is None:state['font']='letterica16';state['lazy']+=1
 return state|{'return':True}
cs=[('node_absent',False,'old','graffiti',True,False,False,0xffffffff,{'font':'old','color':None,'writes':0,'lazy':0,'return':False}),('explicit_new',True,None,'graffiti',True,False,False,0xfff0d9b6,{'font':'graffiti','color':0xfff0d9b6,'writes':1,'lazy':0,'return':True}),('explicit_replaces_existing',True,'old','graffiti',True,False,False,0xffffffff,{'font':'graffiti','color':0xffffffff,'writes':1,'lazy':0,'return':True}),('explicit_empty_text',True,None,'graffiti',False,False,False,0xffffffff,{'font':'graffiti','color':0xffffffff,'writes':1,'lazy':0,'return':True}),('missing_retains_existing',True,'prior',None,True,False,False,0xffffffff,{'font':'prior','color':0xffffffff,'writes':0,'lazy':0,'return':True}),('missing_without_prior_lazy',True,None,None,True,False,False,0xffffffff,{'font':'letterica16','color':0xffffffff,'writes':0,'lazy':1,'return':True}),('empty_text_remains_null',True,None,None,False,False,False,0xffffffff,{'font':None,'color':0xffffffff,'writes':0,'lazy':0,'return':True}),('empty_text_later_lazy',True,None,None,False,True,False,0xffffffff,{'font':'letterica16','color':0xffffffff,'writes':0,'lazy':1,'return':True}),('existing_empty_later',True,'prior',None,False,True,False,0xff123456,{'font':'prior','color':0xff123456,'writes':0,'lazy':0,'return':True}),('invalid_named_not_hidden',True,'prior',None,True,False,True,0xffffffff,{'font':'prior','color':None,'writes':0,'lazy':0,'exception':'existing FontManager validation untouched'})]
for label,*args,expected in cs:assert run(*args)==expected,label
original={}
if a.decomp:
 decomp=a.decomp.read_bytes().decode('utf-8',errors='replace')
 def fun(name):
  start=decomp.index('/* FUNCTION '+name+' @');end=decomp.index('/* FUNCTION ',start+1);return decomp[start:end]
 orig_text=fun('FUN_180b042e0');orig_font=fun('FUN_180b04cf0');orig_static=fun('FUN_180b04670');orig_lazy=fun('FUN_180b40570');assert 'if (local_90 != 0)' in orig_text and 'FUN_180b04cf0' in orig_text and 'param_4,local_90' in orig_text;assert 'FUN_180b04b10(param_1,param_2,param_3,0xff)' in orig_font and '"font",(char *)0x0' in orig_font and '*param_5 = 0;' in orig_font;assert 'FUN_180b042e0' in orig_static and '"vert_align"' in orig_static and '":font"' not in orig_static;assert '*(longlong *)(param_1 + 0x90) == 0' in orig_lazy and '"ui_font_letterica16_russian"' in orig_lazy
 original={ 'decomp_file_sha256':sha(a.decomp.read_bytes()),'source_functions':['FUN_180b042e0','FUN_180b04cf0','FUN_180b04670','FUN_180b40570'],'original_contract_static_verified':True }
assert sha((src/f['file']).read_bytes())==f['before_sha256']
print(json.dumps({'status':'PASS exact native source replay + original contract + source-extracted control model; NOT compiled/runtime verified','source_sha':f['before_sha256'],'candidate_sha':f['after_sha256'],'patch_sha':m['patch_sha256'],'uilines_sha':sha(uil),'checks':[x[0] for x in cs],'original':original,'live_source_unchanged':True},indent=2))
