"""Read-only, offline X-Ray UI atlas indexer. No third-party dependencies.

Only bounded PNG previews and provenance metadata are written below
<output_dir>/previews/atlas/. Source files are never modified. Explicit
dev_root/original_root are optional. No discovery outside those roots.
"""
from __future__ import annotations
import hashlib, json, re, struct, zlib
from collections import defaultdict
from pathlib import Path, PurePosixPath
from xml.etree import ElementTree as ET

SCHEMA = 1
MAX_XML = 2*1024*1024
MAX_DDS = 96*1024*1024
MAX_PIXELS = 4096*4096
MAX_PREVIEW_SIDE = 1024
MAX_CROP_SIDE = 768
MAX_ATLASES = 3
MAX_CROPS = 100
MAX_PNG_BYTES = 5*1024*1024
MAX_TOTAL_PNG = 24*1024*1024
RECEIPT = "docs/WAVE29_FULL33_V4_UI_NORMAL_A01_QUALIFIED_STAGE_VERIFIED.json"
GRAPH_REPORT = "graphify-out/GRAPH_REPORT.md"
RESOURCE_CHECK = "compatibility-audit/RESOURCE_FORMAT_CHECK.csv"
TARGETS = {
    "ui_menu_ramka": ("Внешняя металлическая рамка", (8,1257,264,420)),
    "ui_menu_move": ("Подвижная рамка выделения пункта меню", (4,1134,277,61)),
}
MENU_LAYOUTS = ["ui_mm_main.xml","ui_mm_main_16.xml","ui_mm_main_21.xml"]
KNOWN_ATLASES = ("ui_mainmenu","ui_inventory2","ui_hud")

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_bounded(path,limit):
    if path.stat().st_size>limit: raise ValueError(f"Файл превышает лимит {limit} байт")
    with path.open("rb") as stream: raw=stream.read(limit+1)
    if len(raw)>limit: raise ValueError("Размер файла изменился во время чтения")
    return raw

def norm_rel(value):
    p=PurePosixPath(str(value).replace("\\","/").strip().rstrip("/"))
    if not p.parts or p.is_absolute() or any(x in (".","..") or ":" in x or "$" in x for x in p.parts):
        return None
    return p.as_posix()

def confined(root,relative):
    rel=norm_rel(relative)
    if not rel: return None
    r=root.resolve()
    p=(r/rel).resolve()
    return p if p.is_relative_to(r) else None

def loc(root,path):
    return path.resolve().relative_to(root.resolve()).as_posix()

def first_file(root,paths):
    for path in paths:
        p=confined(root,path)
        if p and p.is_file(): return p
    return None

def text_xml(raw):
    if raw.startswith((b"\xff\xfe",b"\xfe\xff")): return raw.decode("utf-16")
    if raw.startswith(b"\xef\xbb\xbf"): return raw.decode("utf-8-sig")
    match=re.match(rb"\s*<\?xml[^>]+encoding\s*=\s*['\"]([^'\"]+)['\"]",raw,re.I)
    charset=match[1].decode("ascii","replace").lower() if match else None
    if charset in ("windows-1251","cp1251","utf-8","utf8","utf-16","windows-1252","iso-8859-1"): return raw.decode(charset)
    try: return raw.decode("utf-8")
    except UnicodeDecodeError: return raw.decode("cp1251")

def xml_tree(raw):
    text=text_xml(raw)
    if re.search(r"<!\s*(DOCTYPE|ENTITY)\b",text,re.I): raise ValueError("DTD/entity отклонены")
    text=re.sub(r"^\s*<\?xml[^?]*\?>","",text,count=1)
    text=re.sub(r"(?m)^\s*#include\b[^\r\n]*","",text)
    try: return ET.fromstring(text)
    except ET.ParseError: return ET.fromstring("<atlas_wrapper>"+text+"</atlas_wrapper>")

def attr_int(s):
    if s is None or not re.fullmatch(r"[+-]?\d+(?:\.0+)?",str(s).strip()): raise ValueError("Не целое значение")
    return int(str(s).strip().partition(".")[0])

def tag(el):
    return str(el.tag).rsplit("}",1)[-1].lower()

def parse_descriptors(raw):
    """Return exact XML IDs + atlas relative path + rectangle; legacy and new schema."""
    root=xml_tree(raw)
    rows=[]
    def add(source, name):
        rel=norm_rel(name)
        if not rel: return
        if not rel.lower().endswith(".dds"): rel+=".dds"
        if rel.lower().startswith("textures/"): rel=rel[9:]
        for el in source.iter():
            if tag(el)!="texture" or not el.get("id"): continue
            try: rect=tuple(attr_int(el.get(k)) for k in ("x","y","width","height"))
            except ValueError: continue
            rows.append({"id":el.get("id"),"atlas":rel,"rect":rect})
    for fe in root.iter():
        if tag(fe)=="file" and fe.get("name"):
            add(fe,fe.get("name"))
        elif tag(fe)=="ui_texture":
            # Original OP descriptor: sibling <file_name> and <texture> nodes.
            names=[ch.text.strip() for ch in fe if tag(ch)=="file_name" and ch.text and ch.text.strip()]
            if len(names)==1:
                add(fe,names[0])
    return rows

def rgb565(v):
    r,g,b=(v>>11)&31,(v>>5)&63,v&31
    return ((r<<3)|(r>>2),(g<<2)|(g>>4),(b<<3)|(b>>2),255)

def color_palette(c0,c1,bc1):
    a,b=rgb565(c0),rgb565(c1)
    if bc1 and c0<=c1:
        return [a,b,tuple((a[i]+b[i])//2 for i in range(3))+(255,),(0,0,0,0)]
    return [a,b,tuple((2*a[i]+b[i])//3 for i in range(3))+(255,),
            tuple((a[i]+2*b[i])//3 for i in range(3))+(255,)]

def alpha_bc3(a0,a1):
    if a0>a1: return [a0,a1]+[((7-i)*a0+i*a1)//7 for i in range(1,7)]
    return [a0,a1]+[((5-i)*a0+i*a1)//5 for i in range(1,5)]+[0,255]

def mask_component(v,mask,default=0):
    if not mask: return default
    shift=(mask & -mask).bit_length()-1
    m=mask>>shift
    if m&(m+1): raise ValueError("Неконтинуальная маска DDS")
    return (((v&mask)>>shift)*255+m//2)//m

def decode_dds(raw):
    """Decode base mip of a single 2D DDS, preserving straight RGBA."""
    if len(raw)<128 or raw[:4]!=b"DDS ": raise ValueError("Нет заголовка DDS")
    u=lambda q: struct.unpack_from("<I",raw,q)[0]
    if u(4)!=124 or u(76)!=32: raise ValueError("Некорректный DDS header/pixelformat size")
    h,w,pitch,mip=u(12),u(16),u(20),max(1,u(28))
    if not w or not h or w*h>MAX_PIXELS or w>4096 or h>4096: raise ValueError(f"Размер {w}x{h} превышает безопасный лимит")
    if u(112)&(0xFE00|0x200000): raise ValueError("DDS cubemap/volume не поддерживается")
    pf,four,ofs=u(80),raw[84:88],128
    kind=name=None
    masks=tuple(u(i) for i in (92,96,100,104))
    bpp=u(88)
    if pf&4:
        kinds={b"DXT1":("BC1","DXT1 (BC1)"),b"DXT3":("BC2","DXT3 (BC2)"),b"DXT5":("BC3","DXT5 (BC3)")}
        if four==b"DX10":
            if len(raw)<148: raise ValueError("Нет DDS DX10 header")
            fmt,dim,misc,count,_=struct.unpack_from("<5I",raw,128)
            if dim!=3 or misc&4 or count!=1: raise ValueError("Только одиночная 2D-текстура DX10")
            ofs=148
            dx={71:("BC1","DXGI BC1_UNORM"),72:("BC1","DXGI BC1_UNORM_SRGB"),
                74:("BC2","DXGI BC2_UNORM"),75:("BC2","DXGI BC2_UNORM_SRGB"),
                77:("BC3","DXGI BC3_UNORM"),78:("BC3","DXGI BC3_UNORM_SRGB")}
            if fmt in dx: kind,name=dx[fmt]
            elif fmt in (28,29,87,91):
                kind,name,bpp="RGB",f"DXGI {fmt} (RGBA/BGRA 8bit)",32
                masks=(255,65280,16711680,4278190080) if fmt in (28,29) else (16711680,65280,255,4278190080)
            else: raise ValueError(f"Формат DXGI {fmt} не поддерживается")
        elif four in kinds: kind,name=kinds[four]
        else: raise ValueError(f"Формат FourCC {four!r} не поддерживается")
    elif pf&0x40 and bpp in (24,32): kind,name="RGB",f"RGB(A) {bpp}bit"
    else: raise ValueError("Неподдерживаемый тип DDS pixelformat")

    rgba=bytearray(w*h*4)
    if kind=="RGB":
        px=bpp//8
        stride=max(w*px,pitch) if u(8)&8 else w*px
        if ofs+stride*h>len(raw): raise ValueError("Оборванный RGB mip")
        if any(not m for m in masks[:3]): raise ValueError("RGB masks отсутствуют")
        for y in range(h):
            for x in range(w):
                p=ofs+y*stride+x*px
                v=int.from_bytes(raw[p:p+px],"little")
                k=(y*w+x)*4
                rgba[k:k+4]=bytes(mask_component(v,m,255 if i==3 else 0) for i,m in enumerate(masks))
    else:
        step=8 if kind=="BC1" else 16
        bx,by=(w+3)//4,(h+3)//4
        if ofs+bx*by*step>len(raw): raise ValueError("Оборванный BC mip")
        for yb in range(by):
            for xb in range(bx):
                p=ofs+(yb*bx+xb)*step
                a16=None
                if kind=="BC2":
                    an=int.from_bytes(raw[p:p+8],"little")
                    a16=[(an>>(4*i)&15)*17 for i in range(16)]
                    p+=8
                elif kind=="BC3":
                    pal=alpha_bc3(raw[p],raw[p+1])
                    an=int.from_bytes(raw[p+2:p+8],"little")
                    a16=[pal[an>>(3*i)&7] for i in range(16)]
                    p+=8
                c0,c1,cn=struct.unpack_from("<HHI",raw,p)
                cp=color_palette(c0,c1,kind=="BC1")
                for yy in range(min(4,h-yb*4)):
                    row=bytearray()
                    for xx in range(min(4,w-xb*4)):
                        i=yy*4+xx
                        c=cp[cn>>(2*i)&3]
                        row.extend(c if a16 is None else c[:3]+(a16[i],))
                    out=((yb*4+yy)*w+xb*4)*4
                    rgba[out:out+len(row)]=row
    amin,amax=min(rgba[3::4]),max(rgba[3::4])
    return {"width":w,"height":h,"mips":mip,"format":name,"alpha_min":amin,"alpha_max":amax,"sha256":sha(raw),"rgba":rgba}

def inside_rect(rect,w,h):
    x,y,a,b=rect
    return x>=0 and y>=0 and a>0 and b>0 and x+a<=w and y+b<=h

def crop_image(rgba,w,h,rect):
    if not inside_rect(rect,w,h): raise ValueError("Прямоугольник выходит за границы атласа")
    x,y,cw,ch=rect
    return cw,ch,b"".join(rgba[((y+i)*w+x)*4:((y+i)*w+x+cw)*4] for i in range(ch))

def downsize(w,h,rgba,limit):
    if max(w,h)<=limit: return w,h,rgba
    # Nearest-neighbor avoids blending adjacent atlas sprites and alpha.
    nw,nh=max(1,round(w*limit/max(w,h))),max(1,round(h*limit/max(w,h)))
    out=bytearray(nw*nh*4)
    xs=[xx*w//nw for xx in range(nw)]
    for yy in range(nh):
        y=yy*h//nh
        for xx,x in enumerate(xs):
            p,q=(y*w+x)*4,(yy*nw+xx)*4
            out[q:q+4]=rgba[p:p+4]
    return nw,nh,out

def png_bytes(w,h,rgba):
    def chunk(name,data): return struct.pack(">I",len(data))+name+data+struct.pack(">I",zlib.crc32(name+data)&0xffffffff)
    rows=bytearray()
    for y in range(h):
        row=rgba[y*w*4:(y+1)*w*4]
        rows.append(1)
        rows.extend(row[:4])
        rows.extend((row[i]-row[i-4])&255 for i in range(4,len(row)))
    return (b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",struct.pack(">IIBBBBB",w,h,8,6,0,0,0))
            +chunk(b"IDAT",zlib.compress(rows,6))+chunk(b"IEND",b""))

def idslug(value):
    return re.sub(r"[^a-z0-9]+","-",value.lower()).strip("-") or "atlas"

def asset_writer(output_dir):
    base=output_dir/"previews"/"atlas"
    base.mkdir(parents=True,exist_ok=True)
    total=count=0
    def write(label,w,h,rgba,limit):
        nonlocal total,count
        if count>=MAX_CROPS+MAX_ATLASES: return None
        w,h,rgba=downsize(w,h,rgba,limit)
        data=png_bytes(w,h,rgba)
        if len(data)>MAX_PNG_BYTES:
            w,h,rgba=downsize(w,h,rgba,max(128,max(w,h)//2))
            data=png_bytes(w,h,rgba)
        if len(data)>MAX_PNG_BYTES or total+len(data)>MAX_TOTAL_PNG: return None
        name=idslug(label)[:100]+".png"
        (base/name).write_bytes(data)
        total+=len(data);count+=1
        return {"src":f"previews/atlas/{name}","width":w,"height":h,"sha256":sha(data)}
    return base,write


def entry(id_,title,status,summary,body,**extra):
    result={"id":id_,"title":title,"section":"interface","subsection":("Главное меню" if id_ in ("gallery-mainmenu-atlas","gallery-ui-menu-ramka","gallery-ui-menu-move") else "Галерея текстур"),
            "category":"Текстуры интерфейса","status":status,"priority":"normal","summary":summary,
            "body":body,"tags":["DDS","XML","атлас","UI"]}
    result.update(extra)
    return result

def path_item(label,path,scope):
    return {"label":label,"path":path,"scope":scope}

def refs():
    return [{"label":"Проверка форматов ресурсов","href":"../"+RESOURCE_CHECK},
            {"label":"Граф: ui_mainmenu.xml","href":"../"+GRAPH_REPORT},
            {"label":"Контрольная точка Full33 V4","href":"../"+RECEIPT}]

def pending_entries(reason):
    paths=[path_item("Исходный DDS","gamedata/textures/ui/ui_mainmenu.dds","dev"),
           path_item("XML атласа","gamedata/configs/ui/ui_mainmenu.xml","dev")]
    e=entry("gallery-mainmenu-atlas","Атлас главного меню: ui_mainmenu.dds","pending",
            "DDS и координаты ожидают локальной проверки",
            f"## Статус\n{reason}\n\nПо проверке форматов в репозитории подтверждена сигнатура DDS. "
            "Граф Graphify подтверждает связь ui_menu_ramka с configs/ui/ui_mainmenu.xml. "
            "Габариты 2048×2048 и DXT5 (BC3) заявлены пользователем, но пиксели и заголовок актуального файла пока не сверены. "
            "Образец не заменяется картинкой-заглушкой.",
            links=refs(),paths=paths,related=["gallery-ui-menu-ramka","gallery-ui-menu-move","gallery-ui-workflow"])
    rows=[e]
    for key,(desc,rect) in TARGETS.items():
        x,y,w,h=rect
        rows.append(entry("gallery-"+idslug(key),f"{desc}: {key}","pending",
          "Рамка главного меню — координаты требуют проверки XML",
          f"**Заявленные координаты исходного элемента (пока не подтверждены локальным XML):** x={x}, y={y}, размер {w}×{h}. "
          "Это прямоугольник внутри атласа, не положение на экране. "
          "Фактические размеры, ссылку на XML и настоящие прозрачные PNG генератор заполнит после доступа к исходным DDS/XML.",
          details={"ID":key,"X (ТЗ)":str(x),"Y (ТЗ)":str(y),"Ширина (ТЗ)":str(w),"Высота (ТЗ)":str(h),"Состояние":reason},
          paths=paths+[path_item("Разметка: "+s,"gamedata/configs/ui/"+s,"dev") for s in MENU_LAYOUTS],
          links=refs(),related=["gallery-mainmenu-atlas","gallery-ui-workflow"]))
    return rows

def _receipt(repo_root):
    try: return json.loads(read_bounded(repo_root/RECEIPT,512000).decode("utf-8-sig"))
    except (OSError,ValueError): return {}

def get_sources(dev_root,orig_root,receipt):
    """Select observable source pairs; prefer exact normal alias on DEV."""
    out=[]
    for scope,val in (("dev",dev_root),("original",orig_root)):
        if not val: continue
        root=Path(val).resolve()
        if root.name.lower()=="gamedata": root=root.parent
        if not root.is_dir(): continue
        tex=confined(root,"gamedata/textures")
        if not tex or not tex.is_dir(): continue
        configs=[]
        aliases=receipt.get("aliases",{})
        if scope=="dev" and isinstance(aliases,dict):
            cf=confined(root,aliases.get("config",""))
            fs=confined(root,aliases.get("fsgame",""))
            expected=receipt.get("fsgame")
            if cf and cf.is_dir() and fs and fs.is_file() and isinstance(expected,str):
                try: matched=sha(read_bounded(fs,2**20))==expected
                except (OSError,ValueError): matched=False
                label=("Актуальный config alias Full33 V4: fsgame SHA256 совпал с receipt" if matched else
                       "Config alias Full33 V4 найден, но fsgame SHA256 не подтверждён")
                configs.append((cf,label,matched))
        for rel in ("gamedata/configs","gamedata/config"):
            p=confined(root,rel)
            if p and p.is_dir() and not any(p==c[0] for c in configs):
                configs.append((p,"Распакованный config; не подтверждён как активный config alias",False))
        for cf,label,matched in configs:
            if (cf/"ui").is_dir():
                # Do not follow symlinked UI roots outside the authorized game.
                if (cf/"ui").resolve().is_relative_to(root): out.append((scope,root,tex,cf,label,matched))
    return out

def _scan_xml(ui):
    candidates=[]
    for f in ui.rglob("*.xml"):
        try:
            if f.resolve().is_relative_to(ui.resolve()) and f.is_file() and f.stat().st_size<=MAX_XML:
                candidates.append(f)
        except OSError: pass
    return sorted(candidates,key=lambda f:(0 if f.name.lower() in [n+".xml" for n in KNOWN_ATLASES] else
                                             1 if "textures_descr" in f.parts else 2,f.as_posix().lower()))[:2000]

def _scan_source(scope,root,tex,config,label,matched):
    rows,parsed,errors=[],[],[]
    for p in _scan_xml(config/"ui"):
        try:
            raw=read_bounded(p,MAX_XML)
            if b"<file" in raw and b"<texture" in raw:
                for r in parse_descriptors(raw):
                    r.update(xml=loc(root,p),xml_sha256=sha(raw))
                    rows.append(r)
            if any(k.encode("ascii") in raw for k in TARGETS): parsed.append((p,raw))
        except (OSError,ValueError,ET.ParseError,UnicodeError) as e:
            if p.name.lower()=="ui_mainmenu.xml": errors.append(p.name+": "+str(e))
    return rows,parsed,errors

def _consumers(scope,root,parsed,ids):
    result=defaultdict(list)
    for p,raw in parsed:
        try:
            if b"<file" in raw and b"<texture" in raw and any(parse_descriptors(raw)): continue
            tree=xml_tree(raw)
            parents={child:par for par in tree.iter() for child in par}
            for el in tree.iter():
                refs=set(v.strip() for v in el.attrib.values() if v.strip() in ids)
                if el.text and el.text.strip() in ids: refs.add(el.text.strip())
                if not refs: continue
                element=el
                geometry={}
                for _ in range(4):
                    geometry={k:element.attrib[k] for k in ("x","y","width","height") if k in element.attrib}
                    if geometry or element not in parents: break
                    element=parents[element]
                text=loc(root,p)+" → <"+tag(element)+">"
                if geometry: text+=" ("+", ".join(k+"="+v for k,v in geometry.items())+")"
                for id_ in refs:
                    if text not in result[id_]: result[id_].append(text)
        except (ET.ParseError,ValueError,UnicodeError): continue
    return result

def _cache_read(path,output_dir):
    try:
        cache=json.loads(read_bounded(path,2*1024*1024).decode("utf-8"))
        if cache.get("schema")!=SCHEMA or not isinstance(cache.get("entries"),list): return None
        checked={}
        for e in cache["entries"]:
            for img in e.get("images",[]):
                p=confined(output_dir,img.get("src",""))
                if not p or not p.is_file(): return None
                if p not in checked: checked[p]=sha(read_bounded(p,MAX_PNG_BYTES))
                if checked[p]!=img.get("sha256"): return None
        return cache["entries"]
    except (OSError,ValueError,TypeError): return None

def _cache_write(path,entries):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps({"schema":SCHEMA,"entries":entries},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

def build_gallery(repo_root,output_dir,dev_root=None,original_root=None):
    """Return entries for catalog.js. Safe without a game path and reproducible."""
    repo_root,output_dir=Path(repo_root),Path(output_dir)
    cache_path=output_dir/"previews"/"atlas"/"atlas-catalog.json"
    if not dev_root and not original_root:
        cached=_cache_read(cache_path,output_dir)
        if cached is not None: return cached
        return pending_entries("Пути к перенесённой игре ещё не заданы; требуется исходный DDS и XML из DEV/оригинала.")
    receipt=_receipt(repo_root)
    all_sources=get_sources(dev_root,original_root,receipt)
    chosen=None
    for src in all_sources:
        scope,root,tex,conf,label,matched=src
        descriptors,parsed,errors=_scan_source(*src)
        dds=first_file(tex,["ui/ui_mainmenu.dds"])
        if dds and any(d["id"] in TARGETS and PurePosixPath(d["atlas"]).stem.lower()=="ui_mainmenu" for d in descriptors):
            chosen=src+(descriptors,parsed,errors)
            break
    if chosen is None:
        cached=_cache_read(cache_path,output_dir)
        if cached is not None:
            return cached+[entry("gallery-freshness-warning","Обновление галереи не выполнено","pending",
               "Сохранены предыдущие превью","По указанным путям не найдена новая пара DDS/XML. "
               "Старые наблюдения сохранены с исходными SHA; их соответствие новой сборке не подтверждено.")]
        return pending_entries("По указанным путям не найдена читаемая пара ui_mainmenu.dds и XML с ID рамок.")
    scope,root,tex,conf,label,matched,descriptors,parsed,errors=chosen
    base,write=asset_writer(output_dir)
    consumers=_consumers(scope,root,parsed,set(TARGETS))
    entries=[]
    seen=set()
    missing=set(TARGETS)
    for atlas_name in KNOWN_ATLASES:
        rows=[r for r in descriptors if PurePosixPath(r["atlas"]).stem.lower()==atlas_name]
        if not rows: continue
        # Exact relative path from XML; never choose merely matching filename.
        groups=defaultdict(list)
        for row in rows: groups[row["atlas"].lower()].append(row)
        atlas_rel,rows=next(iter(groups.items()))
        path=first_file(tex,[rows[0]["atlas"]])
        if not path: continue
        try: img=decode_dds(read_bounded(path,MAX_DDS))
        except (OSError,ValueError) as e:
            if atlas_name=="ui_mainmenu": errors.append("ui_mainmenu.dds: "+str(e))
            continue
        w,h,rgba=img["width"],img["height"],img["rgba"]
        atlas_id="gallery-mainmenu-atlas" if atlas_name=="ui_mainmenu" else "gallery-atlas-"+idslug(atlas_name)
        preview=write(scope+"-"+atlas_name+"-full",w,h,rgba,MAX_PREVIEW_SIDE)
        path_rel=loc(root,path)
        uniq=defaultdict(list)
        for r in rows: uniq[r["id"]].append(r)
        keys=sorted(uniq,key=lambda k:(0 if k in TARGETS else 1 if k in ["ui_inv_pzu","ui_inv_pzu_s","ui_inv_exo_power_progress"] else 2,k.lower()))
        elements=[]
        previews=0
        for id_ in keys:
            rr=uniq[id_]
            distinct={r["rect"] for r in rr}
            if len(distinct)!=1:
                elements.append(id_+" — конфликт координат XML, вырезка не выполнена")
                continue
            rect=rr[0]["rect"]
            x,y,cw,ch=rect
            valid=inside_rect(rect,w,h)
            elements.append(f"{id_}: ({x}, {y}) {cw}×{ch}"+("" if valid else " — выход за границы; не вырезан"))
            element_id="gallery-"+idslug(id_) if atlas_name=="ui_mainmenu" else "gallery-"+idslug(atlas_name)+"-"+idslug(id_)
            if element_id in seen: continue
            seen.add(element_id)
            crop=None
            if valid and previews<MAX_CROPS:
                cw0,ch0,cp=crop_image(rgba,w,h,rect)
                crop=write(scope+"-"+atlas_name+"-"+idslug(id_)+"-"+sha(id_.encode("utf-8"))[:6],cw0,ch0,cp,MAX_CROP_SIDE)
                if crop: previews+=1
            if id_ in missing: missing.remove(id_)
            srcs=list(dict.fromkeys(r["xml"] for r in rr))
            reference=TARGETS.get(id_)
            title=(reference[0]+": "+id_) if reference else id_
            if reference:
                declared=reference[1]
                comparison="Совпадает с координатами из ТЗ." if rect==declared else ("Не совпадает с ТЗ: там ("+", ".join(map(str,declared))+"). В карточке наблюдаемые значения XML.")
            else: comparison=""
            use=consumers.get(id_,[])
            use_note="\n".join("- "+u for u in use) if use else "Прямые ссылки в обследованных XML не обнаружены (возможна строковая/скриптовая ссылка или динамическая логика)."
            if id_ not in TARGETS: use_note="XML определяет ID; прямые потребители ещё не индексированы для этого элемента. Найди точный ID глобальным поиском, проверь XML и Lua."
            body=(f"**Источник:** {label}. DDS и XML прочитаны с диска; игра не запускалась.\n\n"
                  f"Прямоугольник атласа: X={x}, Y={y}; размер {cw}×{ch} пикселей. {comparison}\n\n"
                  "## Где используется / положение на экране\n"+use_note+"\n\n"
                  "Координаты виджета в разметке меню независимы от координат внутри DDS. "
                  "Для замены сохрани прозрачность и ID. Общее изменение атласа может затронуть все потребители, "
                  "поэтому при изменении прямоугольника проверь соседние ID и варианты разрешений. "
                  "Смотри инструкцию «Рабочий процесс замены UI».\n\n"
                  +("Вырезка не сделана: исходный прямоугольник выходит за границы, имеет нулевой размер или достигнут лимит превью." if not crop else
                    "PNG вырезан из исходного mip 0; если размер превышает лимит, уменьшен ближайшим соседом."))
            details={"ID":id_,"DDS":path_rel,"X":str(x),"Y":str(y),"Ширина":str(cw),"Высота":str(ch),"XML":"; ".join(srcs),
                     "SHA256 XML":"; ".join(r["xml_sha256"] for r in rr),"SHA256 DDS":img["sha256"],
                     "Источник":label,"Проверка":"Наблюдаемые файлы, не runtime"}
            images=[]
            if crop: images.append(dict(crop,alt=f"Вырезка {id_} из {atlas_name}.dds"))
            if valid and preview:
                images.append(dict(preview,alt=f"Атлас с выделением {id_}",
                                   rect={"x":x,"y":y,"width":cw,"height":ch,"atlasWidth":w,"atlasHeight":h}))
            entry_paths=[path_item("DDS",path_rel,scope)]+[path_item("XML "+Path(s).name,s,scope) for s in srcs]
            if id_ in TARGETS:
                for layout in MENU_LAYOUTS:
                    lp=confined(root,loc(root,conf)+"/ui/"+layout)
                    if lp and lp.is_file(): entry_paths.append(path_item("Разметка: "+layout,loc(root,lp),scope))
                for usage in use:
                    up=usage.partition(" → ")[0]
                    if up and not any(p["path"]==up for p in entry_paths):
                        entry_paths.append(path_item("Потребитель: "+Path(up).name,up,scope))
            e=entry(element_id,title,"verified" if valid and crop else "partial",
                    f"{atlas_name}.dds · ({x}, {y}) · {cw}×{ch}",body,
                    details=details,paths=entry_paths,
                    links=refs() if atlas_name=="ui_mainmenu" else [],related=[atlas_id,"gallery-ui-workflow"])
            if images: e["images"]=images
            entries.append(e)
        details={"DDS":path_rel,"Размер":f"{w}×{h}","Формат":img["format"],"Mipmaps":str(img["mips"]),
                 "Alpha mip 0":f'{img["alpha_min"]}…{img["alpha_max"]}',"SHA256":img["sha256"],"Источник":label,
                 "XML-дескрипторы":str(len(uniq)),"PNG-вырезки":str(previews)}
        body=(f"**Источник:** {label}. Фактический заголовок и базовый mip прочитаны; проверка уровня данных, не запуск игры.\n\n"
              f"Размер {w}×{h}, формат {img['format']}, alpha {img['alpha_min']}…{img['alpha_max']}. "
              "Обзор PNG уменьшен с сохранением пропорций. Прямоугольники привязаны к оригинальным координатам."
              "\n\n## ID и координаты\n"+"\n".join("- "+e for e in elements)+"\n\n"
              "Отдельные карточки содержат исходный XML, вырезку, подсветку на атласе и сведения о потребителях.")
        ar=entry(atlas_id,f"Атлас {atlas_name}.dds","verified" if preview else "partial",
                 f"{w}×{h} · {img['format']} · {len(uniq)} ID",body,details=details,paths=[path_item("DDS",path_rel,scope)],
                 links=refs() if atlas_name=="ui_mainmenu" else [],
                 related=[e["id"] for e in entries if atlas_id in e.get("related",[])]+["gallery-ui-workflow"])
        if preview: ar["images"]=[dict(preview,alt=f"Обзор атласа {atlas_name}.dds")]
        entries.insert(0,ar)
    if not any(e["id"]=="gallery-mainmenu-atlas" for e in entries):
        entries=pending_entries("; ".join(errors) or "Не удалось декодировать фактический DDS.")+entries
    else:
        ids={"gallery-"+idslug(k) for k in missing}
        entries.extend(e for e in pending_entries("XML ID не был найден однозначно; координаты в ТЗ непроверены.")[1:] if e["id"] in ids)
    _cache_write(cache_path,entries)
    return entries

def _selftest():
    # 4x4 synthetic BC3: test decoder only; never export fixture to gallery.
    header=bytearray(128);header[:4]=b"DDS "
    for off,val in ((4,124),(8,0x81007),(12,4),(16,4),(20,16),(28,1),(76,32),(80,4),(108,0x1000)):
        struct.pack_into("<I",header,off,val)
    header[84:88]=b"DXT5"
    ab=bytes([0,255])+sum(a<<(3*i) for i,a in enumerate([0,1,2,7]*4)).to_bytes(6,"little")
    color=struct.pack("<HHI",0xf800,0x001f,0)
    d=decode_dds(bytes(header)+ab+color)
    assert (d["width"],d["height"],d["format"])==(4,4,"DXT5 (BC3)")
    assert list(d["rgba"][3:16:4])==[0,255,51,255]
    assert tuple(d["rgba"][:4])==(255,0,0,0)
    out=crop_image(d["rgba"],4,4,(1,0,2,4))
    assert tuple(out[:2])==(2,4) and out[2][3]==255
    assert png_bytes(*out)[:8]==b"\x89PNG\r\n\x1a\n"
    x=parse_descriptors(b'<w><file name="ui\\ui_mainmenu"><texture id="ui_menu_ramka" x="8" y="1257" width="264" height="420"/></file></w>')
    assert x==[{"id":"ui_menu_ramka","atlas":"ui/ui_mainmenu.dds","rect":(8,1257,264,420)}]
    old=parse_descriptors(br'<ui_texture><file_name>ui\ui_mainmenu</file_name><texture id="ui_menu_move" x="4" y="1134" width="277" height="61"/></ui_texture>')
    assert old==[{"id":"ui_menu_move","atlas":"ui/ui_mainmenu.dds","rect":(4,1134,277,61)}]
    assert not inside_rect((0,0,0,3),4,4)
    print("guide_gallery selftest: PASS")

if __name__=="__main__":
    _selftest()
