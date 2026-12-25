from pathlib import Path
import sys, hashlib, difflib, json, re, math
R,S,P=map(Path,sys.argv[1:]); N=R/'.local/ixray-source'; SHA=lambda x: hashlib.sha256(x).hexdigest(); COMMIT='ebfe2458295a73b4e3e1c011576a5f621f629ce4'
PRIOR='032be00445169310145ec37c1a44a6b7e742f9dfa8d0c41aac050676e2273a59'
assert SHA((P/'op22-native-legacy-safe-ui-active-bindings.patch').read_bytes())==PRIOR
expected={'src/xrUI/Widgets/UIStatic.h':'5567b2c91b5ce3e353bb15d6346e110a73e7081b8d3303e96b55b55bb39e99bf','src/xrUI/Widgets/UIStatic.cpp':'61288d4cf5b2f07bc8c1e4f683a5402a8232b3eeba9fce92313ae087769196f8','src/xrUI/Widgets/UIStatic_script.cpp':'62fa089a22ccd017d6908e843a653b194487bf9d18bd61d58cbe7f6db96d7101'}
def rep(b,a,z):
 eol=b'\r\n' if b'\r\n' in b else b'\n';a=a.encode().replace(b'\n',eol);z=z.encode().replace(b'\n',eol);assert b.count(a)==1,(a,b.count(a));return b.replace(a,z,1)
rows=[]
for n,h in expected.items():
 b=((P/'isolated-postimages' if n.endswith('_script.cpp') else N)/n).read_bytes();assert SHA(b)==h,(n,SHA(b));a=b
 if n.endswith('UIStatic.h'):
  a=rep(a,'\tCUIVectorBinding _svgBinding;','\tCUIVectorBinding _svgBinding;\n\tbool m_legacyClipper = false;')
  a=rep(a,'\tvirtual void\t\t\tDraw\t\t\t\t\t();','''\tvirtual void\t\t\tDraw\t\t\t\t\t();
    // Legacy OP widget clipping is opt-in per instance, independent of texture UVs.
    void ClipperOn() { m_legacyClipper = true; }
    void ClipperOff() { m_legacyClipper = false; }
    bool GetClipperState() const { return m_legacyClipper; }''')
 elif n.endswith('UIStatic.cpp'):
  a=rep(a,'''void CUIStatic::Draw()
{
\tDrawTexture();
\tinherited::Draw();
\tDrawText();
}''','''void CUIStatic::Draw()
{
    // Legacy OP defaults to own absolute bounds intersected with its immediate
    // parent. Compute during Draw: scripts may enable clipping before AttachChild.
    // The existing UI scissor stack intersects the screen and any outer clip.
    const bool clipActive = m_legacyClipper && UI().m_currentPointType != IUIRender::pttLIT;
    if (clipActive)
    {
        Frect own;
        GetAbsoluteRect(own);
        // Nonfinite own geometry cannot be safely submitted even under a zero clip.
        if (!_valid(own)) return;
        Frect clip = own;
        if (!own.valide())
            clip.null();
        else if (CUIWindow* parent = GetParent())
        {
            Frect parentRect;
            parent->GetAbsoluteRect(parentRect);
            if (!_valid(parentRect) || !parentRect.valide() ||
                !clip.intersection(own, parentRect) || !clip.valide())
                clip.null();
        }
        // An empty clip uses the native zero-area scissor, not an unrestricted draw.
        UI().PushScissor(clip);
    }
    struct ScopedLegacyClip
    {
        bool active;
        ~ScopedLegacyClip() { if (active) UI().PopScissor(); }
    } clipScope{clipActive};
\tDrawTexture();
\tinherited::Draw();
\tDrawText();
}''')
 else:
  a=rep(a,'        .def("GetOriginalRect",\t\t&CUIStatic::GetTextureRect_script)','''        .def("GetOriginalRect",\t\t&CUIStatic::GetTextureRect_script)
        .def("ClipperOn", &CUIStatic::ClipperOn)
        .def("ClipperOff", &CUIStatic::ClipperOff)
        .def("GetClipperState", &CUIStatic::GetClipperState)''')
 assert a!=b
 rows.append((n,b,a))
raw=b''; files=[]; S.mkdir(parents=True,exist_ok=True)
for n,b,a in rows:
 raw+=b''.join(difflib.diff_bytes(difflib.unified_diff,b.splitlines(keepends=True),a.splitlines(keepends=True),fromfile=('a/'+n).encode(),tofile=('b/'+n).encode()));files.append({'file':n,'before_sha256':SHA(b),'after_sha256':SHA(a)});p=S/'isolated-postimages'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(a)
m={'scope':'native legacy CUIStatic per-widget clip flag and actual nested scissor covering texture children text; state exact active UI, no explicit rect API','patch_sha256':SHA(raw),'source_commit':COMMIT,'requires_legacy_safe_ui_active_bindings':PRIOR,'files':files}
(S/'op22-native-legacy-static-clipper.patch').write_bytes(raw);(S/'NATIVE_LEGACY_STATIC_CLIPPER.json').write_text(json.dumps(m,indent=2)+'\n')
sys.path.insert(0,str(R/'tools'));from verify_native_patch_chain import apply_delta
sections={x.splitlines()[0].decode():x for x in re.split(rb'(?m)^--- a/',raw)[1:]}
prior_sections={x.splitlines()[0].decode():x for x in re.split(rb'(?m)^--- a/',(P/'op22-native-legacy-safe-ui-active-bindings.patch').read_bytes())[1:]}
for n,b,a in rows:
 if n in prior_sections:assert apply_delta((N/n).read_bytes(),prior_sections[n])==b
 assert apply_delta(b,sections[n])==a,n
v=(S/'isolated-postimages/src/xrUI/Widgets/UIStatic_script.cpp').read_bytes();assert v.count(b'.def("SetOriginalRect",')==2
s=(N/'src/xrUI/Widgets/UILines.cpp').read_bytes();assert b'm_pFont->OnRender();' in s
s=(N/'src/xrUI/ui_base.cpp').read_bytes();assert b'm_Scissors.push' in s and b'm_Scissors.pop' in s and b'UIRender->SetScissor(&r);' in s
s=(N/'src/xrCore/_rect.h').read_bytes();assert b'lt.x < rb.x && lt.y < rb.y' in s
# Model actual enabled flag, geometric intersections, native outer stack and restore.
zero=(0,0,0,0); screen=(0,0,1024,768)
def valid(a):return all(map(math.isfinite,a)) and a[0]<a[2] and a[1]<a[3]
def intersection(a,b):
 if not valid(a) or not valid(b):return zero
 c=(max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),min(a[3],b[3]));return c if valid(c) else zero
def draw(own,parent,stack,enabled=True,lit=False):
 prev=stack[:]
 if not enabled or lit:return stack[-1] if stack else screen,stack[:]
 if not all(map(math.isfinite,own)):return None,stack[:] # no push or draw
 clip=own if valid(own) else zero
 if parent is not None:clip=intersection(clip,parent)
 stack.append(intersection(clip,stack[-1] if stack else screen));actual=stack[-1]
 stack.pop();assert stack==prev
 return actual,stack[:]
assert draw((10,20,100,100),None,[])[0]==(10,20,100,100)
assert draw((10,20,100,100),(30,0,80,60),[])[0]==(30,20,80,60)
assert draw((10,20,100,100),(30,0,80,60),[(40,40,90,90)])==((40,40,80,60),[(40,40,90,90)])
for a,b in [((0,0,5,5),(5,0,10,5)),((0,0,5,5),(6,0,10,5)),((6,0,5,5),None),((0,0,5,5),(0,0,math.inf,5))]:assert draw(a,b,[])[0]==zero
assert draw((math.nan,0,5,5),None,[(50,50,80,80)])==(None,[(50,50,80,80)])
assert draw((10,20,100,100),None,[(50,50,80,80)],False)==((50,50,80,80),[(50,50,80,80)])
assert draw((10,20,100,100),None,[],True,True)==(screen,[])
print('EXACT_SEQUENTIAL_REPLAY_AND_CLIP_MODEL_PASS',json.dumps(m,indent=2))
