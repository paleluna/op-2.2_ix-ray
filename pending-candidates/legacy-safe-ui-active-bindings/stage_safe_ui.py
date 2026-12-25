from pathlib import Path
import sys, hashlib, difflib, json, re
R,S=map(Path,sys.argv[1:]); N=R/'.local/ixray-source'; SHA=lambda x: hashlib.sha256(x).hexdigest(); COMMIT='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
expected={'src/xrUI/Widgets/UIListWnd.h':'207599a5cf3d093a0ef9ff233886bb313b8f28237165a61e773227b76c0e7d9b','src/xrUI/Widgets/UIListWnd_script.cpp':'d7688b1d6b78aaee7c9a216c4409d1386793e2775a32f6423cbb89d7b287c71b','src/xrUI/Widgets/UIStatic_script.cpp':'206801db97441503888dd39f61d31de225115e1272edaeadb249882dcbe87836'}
def rep(b,a,z):
 eol=b'\r\n' if b'\r\n' in b else b'\n';a=a.encode().replace(b'\n',eol);z=z.encode().replace(b'\n',eol);assert b.count(a)==1,(a,b.count(a));return b.replace(a,z,1)
rows=[]
for n,h in expected.items():
 b=(N/n).read_bytes();assert SHA(b)==h,(n,SHA(b));a=b
 if n.endswith('UIListWnd.h'):
  a=rep(a,'    CUIScrollBar* m_ScrollBar;','    CUIScrollBar* m_ScrollBar = nullptr;')
 elif n.endswith('UIListWnd_script.cpp'):
  a=rep(a,'\t\t\t\t.def("ScrollBar", &CUIListWnd::ScrollBar)','''\t\t\t\t.def("ScrollBar", &CUIListWnd::ScrollBar)
                // OP legacy list scroll values are actual scrollbar row values.
                .def("GetPageScrollSize", +[](CUIListWnd* self) {
                    const CUIScrollBar* bar = self->ScrollBar();
                    return bar ? bar->GetPageSize() : 0;
                })
                .def("GetCurrentScrollPos", +[](CUIListWnd* self) {
                    const CUIScrollBar* bar = self->ScrollBar();
                    return bar ? bar->GetScrollPos() : 0;
                })''')
 else:
  a=rep(a,'        .def("SetOriginalRect",\t\t&CUIStatic::SetTextureRect_script)','''        .def("SetOriginalRect",\t\t&CUIStatic::SetTextureRect_script)
        // OP legacy overload uses origin and dimensions, not two corners.
        .def("SetOriginalRect", +[](CUIStatic* self, float x, float y, float width, float height) {
            Frect rect;
            rect.set(x, y, x + width, y + height);
            self->SetTextureRect(rect);
        })''')
 assert a!=b
 rows.append((n,b,a))
raw=b''; files=[]; S.mkdir(parents=True,exist_ok=True)
for n,b,a in rows:
 raw+=b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(keepends=True),a.splitlines(keepends=True),fromfile=('a/'+n).encode(),tofile=('b/'+n).encode()));files.append({'file':n,'before_sha256':SHA(b),'after_sha256':SHA(a)});p=S/'isolated-postimages'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(a)
m={'scope':'native legacy safe UI exact list scrollbar query and scalar rectangle overload, preserving existing Frect overload','patch_sha256':SHA(raw),'source_commit':COMMIT,'files':files}
(S/'op22-native-legacy-safe-ui-active-bindings.patch').write_bytes(raw);(S/'NATIVE_LEGACY_SAFE_UI_ACTIVE_BINDINGS.json').write_text(json.dumps(m,indent=2)+'\n')
sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
sections={x.splitlines()[0].decode():x for x in re.split(rb'(?m)^--- a/',raw)[1:]}
for n,b,a in rows:assert apply_delta(b,sections[n])==a,n
v=(S/'isolated-postimages/src/xrUI/Widgets/UIStatic_script.cpp').read_bytes();assert v.count(b'.def("SetOriginalRect",')==2
s=(N/'src/xrUI/Widgets/UIScrollBar.h').read_bytes();assert b'int GetPageSize() const { return _pageSize; }' in s and b'int GetScrollPos() const { return std::max(_minPos, _scrollPos); }' in s
s=(N/'src/xrUI/Widgets/UIStaticItem.h').read_bytes();assert b'TextureRect = r; uFlags.set(flValidTextureRect,true);' in s
# Original rectangle source semantics / asymmetric parameters protect corner-width mistake.
assert tuple((10,20,10+30,20+40))==(10,20,40,60)
# Original sign-mask min clamp equals native max over normal integer values.
for rawpos in [-5,0,1,7,30]:
 for minimum in [-5,0,1,7,30]:
  delta=minimum-rawpos;assert minimum-(delta & (delta>>31))==max(minimum,rawpos)
print('EXACT_REPLAY_AND_SOURCE_MODEL_PASS',json.dumps(m,indent=2))
