/* Local project guide: offline except explicit loopback report helper, no eval. */
(() => {
"use strict";
const $=id=>document.getElementById(id);
const el=(tag,cls,content)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(content!=null)n.textContent=String(content);return n};
const arr=x=>Array.isArray(x)?x:[];
const kv=x=>x&&typeof x==="object"?Object.entries(x):[];
const val=x=>x==null?"":typeof x==="object"?(Array.isArray(x)?x.map(val).join(", "):kv(x).map(([k,v])=>k+": "+val(v)).join("; ")):String(x);
const norm=x=>val(x).toLocaleLowerCase("ru").replace(/ё/g,"е").replace(/\\/g,"/").replace(/\s+/g," ").trim();
const count=x=>new Intl.NumberFormat("ru").format(x);
const collator=new Intl.Collator("ru",{numeric:true,sensitivity:"base"});
const view=$("view"), qInput=$("global-search"), nav=$("primary-nav"), guide=window.OP22_GUIDE;
if(!guide||!Array.isArray(guide.entries)||!Array.isArray(guide.sections)){
 const p=el("div","empty");p.append(el("h1",null,"Путеводитель не собран"),el("p",null,"Файл guide/data/catalog.js отсутствует или повреждён. Запусти python tools/build_guide.py из корня проекта."));
 view.replaceChildren(p);nav.replaceChildren(el("p","boot-message","Каталог недоступен"));$("content").setAttribute("aria-busy","false");return;
}
const meta=guide.meta||{},entries=guide.entries.filter(e=>e&&e.id!=null&&e.title), sections=guide.sections.filter(s=>s&&s.id!=null&&s.title);
const em=new Map(entries.map(e=>[String(e.id),e])),sm=new Map(sections.map(s=>[String(s.id),s])),bySection=new Map();
const reports=window.OP22_USER_REPORTS, reportPrefix="user-report-UR-", projectReportIds=new Set(entries.filter(e=>String(e.id).startsWith(reportPrefix)).map(e=>String(e.id)));
const diskReports=new Map(), reportOperation=new Map(), projectMode=!!reports?.projectMode();
const backlog=sm.get("backlog");if(backlog&&reports){backlog.subsections=arr(backlog.subsections);for(const t of Object.values(reports.TYPES))if(!backlog.subsections.some(x=>x.id===t.label||x.title===t.label))backlog.subsections.push({id:t.label,title:t.label});}
for(const e of entries){const k=String(e.section||"");if(!bySection.has(k))bySection.set(k,[]);bySection.get(k).push(e)}
const sectionOf=e=>sm.get(String(e?.section));
const subOf=(s,sub)=>arr(s?.subsections).find(x=>String(x.id)===String(sub)||String(x.title)===String(sub));
const isSub=(e,sub)=>{const d=subOf(sectionOf(e),sub);return !sub||String(e.subsection||"")===String(sub)||!!d&&[String(d.id),String(d.title)].includes(String(e.subsection))};
const sectionCount=(s,sub)=>(bySection.get(String(s.id))||[]).filter(e=>isSub(e,sub)).length;
const ppath=e=>{const s=typeof e.source==="string"?e.source:e.source?.path;if(s&&!/^[a-z]:|^[/\\]|^https?:/i.test(s))return s;return arr(e.paths).find(p=>p?.path&&(!p.scope||p.scope==="repo"))?.path||e.path||""};
const repoMap=new Map();entries.forEach(e=>{const p=ppath(e);if(p)repoMap.set(norm(p).replace(/^\.\.\//,"").replace(/^\.\//,""),e)});
const STORAGE="op22.ixray.guide.v1";
let storageOK=true,state={favorites:[],visits:[],expanded:[],paths:{},layout:"cards",route:"home",filters:{}};
try{const x=JSON.parse(localStorage.getItem(STORAGE)||"null");if(x&&typeof x==="object"){state={...state,...x};state.favorites=arr(x.favorites).map(String).filter(id=>em.has(id)||id.startsWith(reportPrefix));state.visits=arr(x.visits).map(String).filter(id=>em.has(id)||id.startsWith(reportPrefix)).slice(0,40);state.expanded=arr(x.expanded).map(String);state.paths=x.paths&&typeof x.paths==="object"?x.paths:{};state.filters=x.filters&&typeof x.filters==="object"?x.filters:{};if(!["cards","table","tree"].includes(state.layout))state.layout="cards"}}catch{storageOK=false}
const persist=()=>{try{localStorage.setItem(STORAGE,JSON.stringify(state));storageOK=true}catch{storageOK=false}};
const enc=x=>encodeURIComponent(String(x)),dec=x=>{try{return decodeURIComponent(x)}catch{return x}};
const hash=r=>r.type==="entry"?"#"+enc(r.id):r.type==="section"?"#s="+enc(r.id)+(r.sub?"&sub="+enc(r.sub):""):r.type==="search"?"#q="+enc(r.query||""):"#"+r.type;
const parse=h=>{const s=String(h||"").replace(/^#/,"");if(!s||s==="home"||s==="content")return{type:"home"};if(["favorites","recent","files"].includes(s))return{type:s};if(s.startsWith("q="))return{type:"search",query:dec(s.slice(2))};if(s.startsWith("s=")){const[a,b]=s.slice(2).split("&sub="),id=dec(a);return sm.has(id)?{type:"section",id,sub:b?dec(b):""}:{type:"home"}}const id=dec(s.replace(/^entry=/,"").replace(/^entry\//,""));return em.has(id)||id.startsWith(reportPrefix)?{type:"entry",id}:sm.has(id)?{type:"section",id,sub:""}:{type:"missing",id}};
let route=parse(location.hash||"#"+state.route),last="",shown=48,results=[],timer,toastTimer,index=null,extraState="idle";
if(route.type==="missing"&&!location.hash)route={type:"home"};
const goto=(r,replace=false)=>{const h=hash(r);if(location.hash===h){render();return}if(replace){try{history.replaceState(null,"",h);render();return}catch{}}location.hash=h.slice(1)};
const anchor=(label,href,cls)=>{const a=el("a",cls,label);a.href=href;return a};
const btn=(label,cls,fn,attrs={})=>{const b=el("button",cls||"button",label);b.type="button";for(const[k,v]of Object.entries(attrs))if(v!=null)b.setAttribute(k,String(v));if(fn)b.addEventListener("click",fn);return b};
function safeHref(raw,base=location.href,external=true){if(typeof raw!=="string")return null;const s=raw.trim().replace(/\\/g,"/");if(!s||/[\u0000-\u001f]/.test(s)||s.startsWith("//"))return null;if(s.startsWith("#"))return s;if(/^[a-z][a-z0-9+.-]*:/i.test(s)){if(!external||!/^https?:\/\//i.test(s))return null;try{const u=new URL(s);return /^https?:$/.test(u.protocol)?u.href:null}catch{return null}}try{const u=new URL(s,base),r=new URL("../",location.href);return u.protocol===r.protocol&&u.host===r.host&&dec(u.pathname).toLowerCase().startsWith(dec(r.pathname).toLowerCase())?u.href:null}catch{return null}}
const safeAnchor=(label,href,cls,base)=>{const u=safeHref(href,base);if(!u)return el("span","muted",label+" (ссылка недоступна)");const a=anchor(label,u,cls);if(/^https?:\/\//i.test(u)){a.target="_blank";a.rel="noopener noreferrer"}return a};
const repoRoot=()=>{try{const u=new URL("../",location.href);if(u.protocol!=="file:")return reports?.projectRoot?.()||"";let p=dec(u.pathname).replace(/\/$/,"");if(/^\/[a-z]:\//i.test(p))p=p.slice(1).replace(/\//g,"\\");if(u.hostname)p="\\\\"+u.hostname+p.replace(/\//g,"\\");return p}catch{return""}};
const rootFor=s=>val(state.paths[s]).trim()||(s==="repo"?repoRoot():"");
const fullPath=p=>{const raw=val(p?.path||p);if(!raw||/^[a-z]:[\\/]|^\\\\|^\//i.test(raw))return raw;const root=rootFor(p?.scope||"repo");if(!root)return raw;const sep=/^[a-z]:|\\/i.test(root)?"\\":"/";return root.replace(/[\\/]+$/,"")+sep+raw.replace(/^[\\/]+/,"").replace(/[\\/]/g,sep)};
function toast(msg,error=false){const t=$("toast");t.textContent=msg;t.classList.toggle("error",error);t.hidden=false;clearTimeout(toastTimer);toastTimer=setTimeout(()=>t.hidden=true,3200)}
async function copyText(str,msg="Скопировано"){if(!str){toast("Нечего копировать",true);return false}try{if(navigator.clipboard?.writeText){await navigator.clipboard.writeText(str);toast(msg);return true}}catch{}const a=el("textarea");a.value=str;a.readOnly=true;a.style.cssText="position:fixed;left:2px;top:2px;width:1px;height:1px;opacity:.01;z-index:1000";document.body.append(a);a.select();a.setSelectionRange(0,a.value.length);let ok=false;try{ok=document.execCommand("copy")}catch{}a.remove();if(ok){toast(msg);return true}window.prompt("Автокопирование недоступно. Скопируй текст вручную:",str);return false}
const status=e=>val(e.status)||"Не указан";
function statusClass(s){const n=norm(s);if(/частич|partial|limited/.test(n))return"partial";if(/не подтверж|не провер|ожида|требу|новый|pending|hold|подготов|planned|план|candidate|кандидат|идея|source.only/.test(n))return"pending";if(/failed|fatal|ошиб|неудач|блокир|провал/.test(n))return"failed";if(/отлож|deferred|архив|сведени|истор/.test(n))return"deferred";if(/в работе|в разраб|working|progress/.test(n))return"working";if(/провер|реализ|исправ|готов|pass|verified|done|fixed/.test(n))return"verified";return""}
const badge=e=>el("span","status "+statusClass(status(e)),status(e));
const priority=e=>{const p=val(e.priority)||"Не задан";return el("span","priority "+(/^p0|крит/i.test(p)?"urgent":/^p1|высок/i.test(p)?"high":""),p)};
const fav=id=>state.favorites.includes(String(id));
function utility(){document.querySelector('[data-count="favorites"]').textContent=String(state.favorites.filter(id=>em.has(id)).length);document.querySelector('[data-count="recent"]').textContent=String(state.visits.filter(id=>em.has(id)).length);document.querySelectorAll("[data-utility]").forEach(a=>a.classList.toggle("active",a.dataset.utility===route.type))}
function toggleFav(id){id=String(id);const was=fav(id);state.favorites=was?state.favorites.filter(x=>x!==id):[id,...state.favorites];persist();utility();document.querySelectorAll("[data-favorite]").forEach(b=>{if(b.dataset.favorite!==id)return;const on=!was;b.setAttribute("aria-pressed",on);b.title=on?"Убрать из избранного":"Добавить в избранное";b.setAttribute("aria-label",b.title);b.textContent=b.classList.contains("favorite-btn")?(on?"★":"☆"):(on?"★ Избранное":"☆ В избранное")});if(route.type==="favorites")renderList();toast(was?"Убрано из избранного":"Добавлено в избранное")}
function favorite(e,small=false){const on=fav(e.id),b=btn(small?(on?"★":"☆"):(on?"★ Избранное":"☆ В избранное"),small?"icon-button favorite-btn":"button",ev=>{ev.preventDefault();ev.stopPropagation();toggleFav(e.id)},{"aria-pressed":on,"aria-label":on?"Убрать из избранного":"Добавить в избранное"});b.dataset.favorite=String(e.id);b.title=b.getAttribute("aria-label");return b}
function renderNav(){
 const f=document.createDocumentFragment(), current=route.type==="section"?route.id:route.type==="entry"?String(em.get(route.id)?.section||""):"";
 const home=el("div","nav-item"+(route.type==="home"?" active":"")),row=el("div","nav-row"),a=anchor("","#home","nav-link");a.append(el("span","nav-icon","⌂"),el("span","nav-title","Главная"));if(route.type==="home")a.setAttribute("aria-current","page");row.append(a);home.append(row);f.append(home);
 sections.forEach(s=>{
  const id=String(s.id);if(id==="home"||norm(s.title)==="главная")return;
  const active=current===id||route.type==="files"&&id==="structure",subs=arr(s.subsections),open=state.expanded.includes(id)||active;
  const item=el("div","nav-item"+(active?" active":"")+(open&&subs.length?" open":"")),r=el("div","nav-row"),link=anchor("",hash({type:"section",id,sub:""}),"nav-link");link.append(el("span","nav-icon",val(s.icon)||"◈"),el("span","nav-title",s.title),el("span","nav-count",count(sectionCount(s))));r.append(link);
  if(active&&route.type==="section"&&!route.sub)link.setAttribute("aria-current","page");
  if(subs.length){const t=btn("›","icon-button nav-toggle",()=>{const was=item.classList.contains("open");state.expanded=was?state.expanded.filter(x=>x!==id):[...new Set([...state.expanded,id])];item.classList.toggle("open",!was);item.querySelector(".subnav").hidden=was;t.setAttribute("aria-expanded",!was);persist()},{"aria-expanded":open,"aria-label":s.title+": раскрыть или свернуть"});r.append(t)}
  item.append(r);
  if(subs.length){const list=el("div","subnav");list.hidden=!open;subs.forEach(sub=>{const sid=String(sub.id||sub.title),e=route.type==="entry"?em.get(route.id):null,on=active&&(route.type==="section"&&[sid,String(sub.title)].includes(route.sub)||e&&isSub(e,sid));const child=anchor("",hash({type:"section",id,sub:sid}),on?"active":"");child.append(el("span",null,sub.title),el("span","nav-count",count(sectionCount(s,sid))));if(on)child.setAttribute("aria-current","page");list.append(child)});if(id==="structure")list.append(anchor("Всё дерево репозитория","#files",route.type==="files"?"active":""));item.append(list)}
  f.append(item);
 });nav.replaceChildren(f);utility();
}
function closeNav(){$("sidebar").classList.remove("is-visible");$("nav-overlay").hidden=true;$("toggle-nav").setAttribute("aria-expanded","false")}
$("toggle-nav").onclick=()=>{if($("sidebar").classList.contains("is-visible"))closeNav();else{$("sidebar").classList.add("is-visible");$("nav-overlay").hidden=false;$("toggle-nav").setAttribute("aria-expanded","true")}};
$("close-nav").onclick=closeNav;$("nav-overlay").onclick=closeNav;$("sidebar").addEventListener("click",ev=>{if(ev.target.closest("a"))closeNav()});
function crumbs(){const p=[["Путеводитель","#home"]];if(route.type==="home")p.push(["Главная",null]);else if(route.type==="section"){const s=sm.get(route.id),sub=subOf(s,route.sub);p.push([s?.title||route.id,sub?hash({type:"section",id:route.id,sub:""}):null]);if(route.sub)p.push([sub?.title||route.sub,null])}else if(route.type==="entry"){const e=em.get(route.id)||{id:route.id,title:"Пользовательская запись",section:"backlog"},s=sectionOf(e),sub=subOf(s,e.subsection);if(s)p.push([s.title,hash({type:"section",id:s.id,sub:""})]);if(e.subsection)p.push([sub?.title||e.subsection,hash({type:"section",id:e.section,sub:sub?.id||e.subsection})]);p.push([e.title,null])}else p.push([{search:"Поиск",favorites:"Избранное",recent:"Недавно просмотренные",files:"Дерево репозитория",missing:"Страница не найдена"}[route.type],null]);$("breadcrumbs").replaceChildren();p.forEach(([label,href],i)=>{if(i)$("breadcrumbs").append(el("span","separator","›"));const n=href?anchor(label,href):el("span",null,label);if(!href)n.setAttribute("aria-current","page");$("breadcrumbs").append(n)})}
const heading=(eyebrow,title,side)=>{const h=el("div","section-heading"),l=el("div");l.append(el("span","eyebrow",eyebrow),el("h2",null,title));h.append(l);if(side)h.append(el("small",null,side));return h};
const intro=(eyebrow,title,desc)=>{const h=el("div","page-intro"),l=el("div");l.append(el("span","eyebrow",eyebrow),el("h1",null,title));if(desc)l.append(el("p",null,desc));h.append(l);view.append(h);return h};
const empty=(title,desc)=>{const e=el("div","empty");e.append(el("h2",null,title),el("p",null,desc));return e};
function compact(es,msg){const l=el("div","list-compact");if(!es.length)l.append(el("p","muted",msg));else es.forEach(e=>{const a=anchor("",hash({type:"entry",id:e.id})),t=el("div","compact-text");t.append(el("strong",null,e.title),el("small",null,val(e.summary||e.category||e.subsection).slice(0,190)));a.append(t,badge(e));l.append(a)});return l}
function quickCard(title,description,icon,href){const a=anchor("",href,"quick-card"),info=el("div");info.append(el("h3",null,title),el("p",null,description));a.append(el("span","quick-icon",icon),info,el("span","quick-arrow","›"));return a}
function home(){
 view.replaceChildren();const hero=el("div","hero"),inner=el("div","hero-content"),h=el("h1");h.append(document.createTextNode("Архив Зоны "),el("span","accent","// ОП-2.2"));inner.append(el("span","eyebrow","ЛОКАЛЬНЫЙ ИНТЕРАКТИВНЫЙ ПУТЕВОДИТЕЛЬ"),h,el("p",null,"Всё о переносе ОП-2.2 на IX-Ray: устройство проекта, игровые механики, доказательства тестов, ресурсы интерфейса и история разработки."));
 const build=el("div","hero-build");if(meta.build){const v=el("span","version");v.append(el("i"),document.createTextNode("АКТУАЛЬНАЯ СБОРКА · "+val(meta.build)));build.append(v)}if(meta.commit)build.append(el("span","meta-note","Git "+val(meta.commit)));if(meta.updated)build.append(el("span","meta-note","Обновлено: "+val(meta.updated)));inner.append(build);hero.append(inner);view.append(hero);
 if(meta.notice)view.append(el("div","notice",val(meta.notice)));const homeEntries=bySection.get("home")||[];if(homeEntries.length){const b=el("section","section-block");b.append(heading("КОНТРОЛЬНАЯ ТОЧКА","Состояние и план проекта"),compact(homeEntries,""));view.append(b)}
 const stats=arr(meta.stats).length?arr(meta.stats):kv(meta.stats).map(([label,v])=>({label,value:v}));if(stats.length){const b=el("section","section-block"),g=el("div","metrics");b.append(heading("ДАННЫЕ ПРОЕКТА","Факты и показатели","Без выдуманных процентов"));stats.forEach(s=>{if(!s?.label||s.value==null)return;const m=el("div","metric");m.append(el("small",null,s.label),el("strong",null,typeof s.value==="number"?count(s.value):val(s.value)));g.append(m)});b.append(g);view.append(b)}
 const b=el("section","section-block"),g=el("div","quick-grid");b.append(heading("КАТАЛОГ","Разделы путеводителя",count(entries.length)+" записей"));
 sections.filter(s=>String(s.id)!=="home"&&norm(s.title)!=="главная").forEach(s=>g.append(quickCard(s.title,val(s.description)||count(sectionCount(s))+" записей",val(s.icon)||"◈",hash({type:"section",id:s.id,sub:""}))));b.append(g);view.append(b);
 if(arr(meta.next).length){const n=el("section","section-block"),list=el("div","detail-grid");n.append(heading("РАБОЧАЯ ОЧЕРЕДЬ","Ближайшие задачи"));arr(meta.next).forEach((v,i)=>{const d=el("dl","detail-cell");d.append(el("dt",null,v?.label||"Задача "+(i+1)),el("dd",null,val(v?.value||v?.title||v?.text||v)));list.append(d)});n.append(list);view.append(n)}
 const columns=el("div","dashboard-columns"),evidence=el("section","section-block"),recent=el("section","section-block");
 let latest=arr(meta.latest).map(x=>em.get(String(typeof x==="object"?x.id:x))).filter(Boolean),dated=!!latest.length;if(!latest.length){const ok=entries.filter(e=>statusClass(status(e))==="verified"),dates=ok.filter(e=>Date.parse(e.updated||e.date||""));dated=!!dates.length;latest=(dates.length?dates.sort((a,b)=>Date.parse(b.updated||b.date)-Date.parse(a.updated||a.date)):ok).slice(0,6)}
 evidence.append(heading("ПОДТВЕРЖДЕНИЯ",dated?"Последние изменения":"Подтверждённые записи"),compact(latest.slice(0,6),"Подтверждённых записей пока нет."));recent.append(heading("ТВОЙ КПК","Недавно просмотренные"),compact(state.visits.map(id=>em.get(id)).filter(Boolean).slice(0,6),"Открывай записи, чтобы возвращаться к ним отсюда."));columns.append(evidence,recent);view.append(columns);
}
function getIndex(){if(index)return index;const extra=window.OP22_GUIDE_SEARCH||{};index=entries.map(e=>{const title=norm(e.title),paths=norm(arr(e.paths).map(p=>val(p.path||p)).join(" ")),meta=norm([sectionOf(e)?.title,e.subsection,e.category,status(e),e.priority]);return{e,title,paths,meta,all:norm([e.title,e.id,e.summary,e.body,e.searchText,extra[e.id],e.tags,e.details,paths,meta,e.source,e.links,e.commands])}});return index}
function loadExtra(){if(extraState!=="idle"||!meta.searchExtra)return;const src=safeHref(val(meta.searchExtra),location.href,false);if(!src){extraState="failed";return}extraState="loading";const script=el("script");script.src=src;script.async=true;script.onload=()=>{extraState=window.OP22_GUIDE_SEARCH?"loaded":"failed";index=null;if(route.type==="search")renderList()};script.onerror=()=>{extraState="failed";if(route.type==="search")renderList()};document.head.append(script)}
function search(query){const q=norm(query),tokens=q.split(" ").filter(Boolean);if(!tokens.length)return entries;loadExtra();const out=[];for(const x of getIndex()){if(!tokens.every(t=>x.all.includes(t)))continue;let rank=x.title===q?150:x.title.includes(q)?75:x.paths.includes(q)?42:0;for(const t of tokens)rank+=x.title.includes(t)?13:x.paths.includes(t)?7:x.meta.includes(t)?4:1;out.push({e:x.e,rank})}return out.sort((a,b)=>b.rank-a.rank||collator.compare(a.e.title,b.e.title)).map(x=>x.e)}
const key=()=>route.type==="section"?"s:"+route.id+":"+route.sub:route.type;
const filters=()=>state.filters[key()]||{};
const selectVal=(e,k)=>k==="status"?status(e):k==="priority"?val(e.priority)||"Не задан":k==="category"?val(e.category)||"Не указана":k==="section"?val(sectionOf(e)?.title)||"Не указан":"";
function filterField(base,k,label){const d=el("div","filter-field"),l=el("label",null,label),select=el("select");select.id="filter-"+k;l.htmlFor=select.id;select.setAttribute("aria-label",label);const all=el("option",null,"Все");all.value="";select.append(all);const vals=[...new Set(base.map(e=>selectVal(e,k)).filter(Boolean))].sort(collator.compare);vals.forEach(v=>{const o=el("option",null,v);o.value=v;select.append(o)});select.value=vals.includes(filters()[k])?filters()[k]:"";if(filters()[k]&&!select.value){delete state.filters[key()][k];persist()}select.onchange=()=>{state.filters[key()]={...filters(),[k]:select.value};shown=48;persist();renderList()};d.append(l,select);return d}
function card(e){const c=el("article","result-card"),t=el("div","card-top"),h=el("h3"),b=el("div","card-bottom");t.append(el("span","card-category",val(e.subsection||e.category||sectionOf(e)?.title)||"Материал проекта"),badge(e));h.append(anchor(e.title,hash({type:"entry",id:e.id})));b.append(priority(e),favorite(e,true));c.append(t,h,el("p",null,val(e.summary||e.body).replace(/\s+/g," ").slice(0,240)||"Открыть запись и источники."));if(isReportEntry(e))c.append(el("small","report-origin-label",reportOrigin(e)));c.append(b);return c}
function table(es){const w=el("div","table-wrap"),t=el("table","data-table"),thead=el("thead"),tr=el("tr");["Название","Категория","Статус","Приоритет","☆"].forEach(x=>tr.append(el("th",null,x)));thead.append(tr);t.append(thead);const body=el("tbody");es.forEach(e=>{const r=el("tr"),title=el("td"),s=el("td"),p=el("td"),f=el("td");title.append(anchor(e.title,hash({type:"entry",id:e.id})));if(e.summary)title.append(el("small",null,val(e.summary).replace(/\s+/g," ").slice(0,180)));if(isReportEntry(e))title.append(el("small","report-origin-label",reportOrigin(e)));s.append(badge(e));p.append(priority(e));f.append(favorite(e,true));r.append(title,el("td",null,val(e.category||e.subsection||sectionOf(e)?.title)||"—"),s,p,f);body.append(r)});t.append(body);w.append(t);return w}
function tree(es){
 const make=(name="")=>({name,folders:new Map(),files:[],count:0}),root=make();let missing=0;const without=[];
 for(const e of es){const p=ppath(e);if(!p||/^[a-z]:|^[/\\]|^https?:/i.test(p)){missing++;without.push(e);continue}const parts=String(p).replace(/\\/g,"/").replace(/^\.\.\//,"").split("/").filter(Boolean);if(!parts.length)continue;let n=root;n.count++;for(const x of parts.slice(0,-1)){if(!n.folders.has(x))n.folders.set(x,make(x));n=n.folders.get(x);n.count++}n.files.push({name:parts.at(-1),e})}
 const c=el("div","directory-tree");
 function renderNode(n,p){[...n.folders.values()].sort((a,b)=>collator.compare(a.name,b.name)).forEach(d=>{const det=el("details","tree-folder"),s=el("summary");s.append(el("span","tree-folder-icon","▸"),el("strong",null,d.name),el("span","nav-count",count(d.count)));det.append(s);let done=false;det.ontoggle=()=>{if(det.open&&!done){done=true;const x=el("div","tree-children");renderNode(d,x);det.append(x)}};p.append(det)});const fs=el("div","tree-files"),files=n.files.sort((a,b)=>collator.compare(a.name,b.name));let i=0;function add(){fs.querySelector(".tree-more")?.remove();const b=files.slice(i,i+100);i+=b.length;b.forEach(f=>{const a=anchor("",hash({type:"entry",id:f.e.id}),"tree-file");a.append(el("span",null,"◇"),el("span",null,f.name));a.title=f.e.title;fs.append(a)});if(i<files.length)fs.append(btn("Ещё "+count(files.length-i)+" файлов","button subtle tree-more",add))}add();p.append(fs)}
 renderNode(root,c);if(missing){const d=el("details","tree-folder"),h=el("summary",null,"Записи без пути к файлу · "+count(missing));d.append(h);let done=false;d.ontoggle=()=>{if(d.open&&!done){done=true;const n=make("Записи без пути");n.files=without.map(e=>({name:e.title,e}));const l=el("div","tree-children");renderNode(n,l);d.append(l)}};c.append(d)}return c;
}
function renderList(){
 view.replaceChildren();let base,title,desc="",eyebrow="КАТАЛОГ";
 if(route.type==="files"){const es=entries.filter(e=>String(e.id).startsWith("file-"));intro("УСТРОЙСТВО ПРОЕКТА","Полное дерево репозитория","Все учтённые в каталоге файлы. Папки раскрываются по запросу; ссылка открывает карточку файла.").append(el("span","page-total",count(es.length)+" файлов"));view.append(tree(es));return}
 if(route.type==="search"){base=search(route.query||"");title=route.query?"Поиск: "+route.query:"Глобальный поиск";desc=extraState==="loading"?"Подгружается индекс полного текста…":extraState==="failed"?"Индекс полного текста недоступен. Поиск по карточкам работает.":"Поиск по названиям, путям, ключевым словам и содержимому записей.";if(meta.searchScope?.note)desc+=" "+val(meta.searchScope.note);eyebrow="ПОИСК ПО ПРОЕКТУ"}
 else if(route.type==="favorites"){base=state.favorites.map(id=>em.get(id)).filter(Boolean);title="Избранное";desc="Отмеченные записи сохраняются на этом компьютере.";eyebrow="ТВОЙ КПК"}
 else if(route.type==="recent"){base=state.visits.map(id=>em.get(id)).filter(Boolean);title="Недавно просмотренные";desc="История открытых записей.";eyebrow="ТВОЙ КПК"}
 else{const s=sm.get(route.id),sub=subOf(s,route.sub);base=(bySection.get(route.id)||[]).filter(e=>isSub(e,route.sub));title=sub?.title||route.sub||s?.title||route.id;desc=val(sub?.description||s?.description);eyebrow=s?.title||"КАТАЛОГ"}
 intro(eyebrow,title,desc).append(el("span","page-total",count(base.length)+" записей"));
 if(route.type==="section"&&route.id==="backlog")view.append(reportControls());
 if(route.type==="section"&&route.id==="structure"){const b=el("div","link-list");b.append(anchor("⌘ Всё дерево репозитория","#files"));view.append(b)}if(route.type==="section"&&!route.sub){const s=sm.get(route.id),subs=arr(s?.subsections);if(subs.length){const g=el("div","quick-grid");subs.forEach(sub=>g.append(quickCard(sub.title,count(sectionCount(s,sub.id||sub.title))+" записей","›",hash({type:"section",id:route.id,sub:sub.id||sub.title}))));view.append(g)}}
 if(!base.length){view.append(empty(route.type==="favorites"?"Нет избранных записей":route.type==="recent"?"История пуста":"Записи не найдены",route.type==="search"?"Попробуй другой запрос или меньше ключевых слов.":"Открой другие разделы путеводителя."));return}
 const bar=el("div","filter-bar"),tools=el("div","filter-tools");
 if(route.type!=="section")bar.append(filterField(base,"section","Раздел"));bar.append(filterField(base,"category","Категория"),filterField(base,"status","Статус"),filterField(base,"priority","Приоритет"));
 [["cards","▦ Карточки"],["table","≡ Таблица"],["tree","⌘ Дерево"]].forEach(([mode,label])=>tools.append(btn(label,"button",()=>{state.layout=mode;shown=48;persist();renderList()},{"aria-pressed":state.layout===mode,"data-testid":"layout-"+mode})));tools.append(btn("Сброс","button subtle",()=>{delete state.filters[key()];shown=48;persist();renderList()},{"aria-label":"Сбросить фильтры"}));bar.append(tools);view.append(bar);
 const f=filters();results=base.filter(e=>["section","category","status","priority"].every(k=>!f[k]||selectVal(e,k)===f[k]));const info=el("div","result-meta");info.append(el("span",null,"Найдено: "+count(results.length)+" из "+count(base.length)),el("span",null,state.layout==="tree"?"Раскрой нужную папку":"Показано "+count(Math.min(shown,results.length))));view.append(info);
 const list=el("div"),more=el("div","more-area");list.id="results";more.id="more-area";view.append(list,more);renderItems();
}
function renderItems(){const d=$("results"),m=$("more-area");d.replaceChildren();m.replaceChildren();if(!results.length){d.append(empty("Ничего не найдено","Измени или сбрось фильтры."));return}if(state.layout==="tree"){d.append(tree(results));return}const es=results.slice(0,shown);if(state.layout==="table")d.append(table(es));else{const g=el("div","result-grid");es.forEach(e=>g.append(card(e)));d.append(g)}if(es.length<results.length)m.append(btn("Показать ещё "+count(Math.min(48,results.length-es.length))+" · осталось "+count(results.length-es.length),"button",()=>{shown+=48;renderItems();const t=view.querySelector(".result-meta span:last-child");if(t)t.textContent="Показано "+count(Math.min(shown,results.length))},{id:"load-more"}))}
const markdownBase=e=>{const p=ppath(e);try{if(p&&!/^[a-z]:|^[/\\]|^https?:/i.test(p))return new URL("../"+String(p).replace(/\\/g,"/"),location.href).href}catch{}return location.href};
const slug=s=>norm(s).replace(/[^\p{L}\p{N}\s_-]/gu,"").replace(/\s+/g,"-");
function mdLink(label,url,e){const href=url.trim().replace(/^<|>$/g,"");if(href.startsWith("#")){const id=dec(href.slice(1));if(em.has(id))return anchor(label,href);const a=anchor(label,href);a.onclick=ev=>{ev.preventDefault();const n=$("md-"+id)||$("md-"+slug(id));if(n)n.scrollIntoView({block:"start"});else toast("Этот заголовок не найден",true)};return a}const u=safeHref(href,markdownBase(e));if(!u)return el("span","muted",label);try{const x=new URL(u),r=new URL("../",location.href);if(x.protocol===r.protocol&&x.pathname.toLowerCase().startsWith(r.pathname.toLowerCase())){const entry=repoMap.get(norm(dec(x.pathname.slice(r.pathname.length))));if(entry)return anchor(label,hash({type:"entry",id:entry.id}))}}catch{}return safeAnchor(label,href,"",markdownBase(e))}
function inline(p,raw,e){const s=val(raw),rx=/(`[^`\n]+`|!\[[^\]\n]*\]\([^\n)]+\)|\[[^\]\n]+\]\([^\n)]+\)|\*\*[^*\n]+\*\*|__[^_\n]+__|\*[^*\n]+\*)/g;let cursor=0,m;while((m=rx.exec(s))){if(m.index>cursor)p.append(document.createTextNode(s.slice(cursor,m.index)));const t=m[0];if(t.startsWith("`"))p.append(el("code",null,t.slice(1,-1)));else if(t.startsWith("![")){const mm=t.match(/^!\[([^\]]*)\]\((.+)\)$/),src=safeHref(mm?.[2]||"",markdownBase(e),false);if(src){const im=el("img");im.src=src;im.alt=mm[1];im.loading="lazy";im.onerror=()=>im.replaceWith(el("span","muted","Превью недоступно: "+mm[1]));p.append(im)}else p.append(el("span","muted",mm?.[1]||t))}else if(t.startsWith("[")){const mm=t.match(/^\[([^\]]+)\]\((.+)\)$/);p.append(mm?mdLink(mm[1],mm[2],e):document.createTextNode(t))}else if(t.startsWith("**")||t.startsWith("__"))p.append(el("strong",null,t.slice(2,-2)));else p.append(el("em",null,t.slice(1,-1)));cursor=rx.lastIndex}if(cursor<s.length)p.append(document.createTextNode(s.slice(cursor)));return p}
function codeBlock(text,lang="КОД"){const b=el("div","code-block"),h=el("div","code-head"),pre=el("pre");h.append(el("span",null,lang),btn("Копировать","button small subtle",()=>copyText(text,"Команда или код скопированы")));pre.append(el("code",null,text));b.append(h,pre);return b}
function markdown(raw,e){
 const out=el("div","prose"),lines=val(raw).replace(/\r\n?/g,"\n").split("\n"),fence=l=>/^\s*`{3,}/.test(l),list=l=>/^\s*(?:[-*+] |\d+\. )/.test(l),head=l=>/^\s*#{1,6}\s+/.test(l),rule=l=>/^\s*(?:---+|___+|\*\*\*+)\s*$/.test(l),cells=l=>l.trim().replace(/^\||\|$/g,"").split(/(?<!\\)\|/).map(x=>x.trim().replace(/\\\|/g,"|")),isTable=i=>lines[i]?.includes("|")&&/^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?\s*$/.test(lines[i+1]||"");
 for(let i=0;i<lines.length;){const l=lines[i];if(!l.trim()){i++;continue}
  if(fence(l)){const lang=l.trim().replace(/^`+/,"").trim()||"КОД",body=[];i++;while(i<lines.length&&!fence(lines[i]))body.push(lines[i++]);if(i<lines.length)i++;out.append(codeBlock(body.join("\n"),lang));continue}
  const hd=l.match(/^\s*(#{1,6})\s+(.+?)\s*#*\s*$/);if(hd){const h=inline(el("h"+hd[1].length),hd[2],e);h.id="md-"+slug(hd[2]);out.append(h);i++;continue}
  if(rule(l)){out.append(el("hr"));i++;continue}
  if(isTable(i)){const w=el("div","table-wrap"),t=el("table","data-table"),thead=el("thead"),r=el("tr");cells(l).forEach(c=>r.append(inline(el("th"),c,e)));thead.append(r);t.append(thead);i+=2;const tb=el("tbody");while(i<lines.length&&lines[i].trim()&&lines[i].includes("|")){const r=el("tr");cells(lines[i++]).forEach(c=>r.append(inline(el("td"),c,e)));tb.append(r)}t.append(tb);w.append(t);out.append(w);continue}
  if(list(l)){const ordered=/^\s*\d+\. /.test(l),ul=el(ordered?"ol":"ul");while(i<lines.length&&list(lines[i])&&(/^\s*\d+\. /.test(lines[i])===ordered)){const item=lines[i++].replace(/^\s*(?:[-*+] |\d+\. )/,"");ul.append(inline(el("li"),item,e))}out.append(ul);continue}
  if(/^\s*>/.test(l)){const a=[];while(i<lines.length&&/^\s*>/.test(lines[i]))a.push(lines[i++].replace(/^\s*>\s?/,""));out.append(inline(el("blockquote"),a.join("\n"),e));continue}
  const p=[l];i++;while(i<lines.length&&lines[i].trim()&&!fence(lines[i])&&!head(lines[i])&&!list(lines[i])&&!rule(lines[i])&&!isTable(i)&&!/^\s*>/.test(lines[i]))p.push(lines[i++]);out.append(inline(el("p"),p.join("\n"),e));
 }return out;
}
const panel=(title,eyebrow)=>{const p=el("section","article-panel");if(eyebrow)p.append(el("span","eyebrow",eyebrow));p.append(el("h2",null,title));return p};
function rectMarker(rect){const x=Number(rect?.x),y=Number(rect?.y),w=Number(rect?.width),h=Number(rect?.height),aw=Number(rect?.atlasWidth),ah=Number(rect?.atlasHeight);if(![x,y,w,h,aw,ah].every(Number.isFinite)||aw<=0||ah<=0||w<=0||h<=0||x<0||y<0||x+w>aw||y+h>ah)return null;const r=el("span","atlas-marker");r.style.left=(x/aw*100)+"%";r.style.top=(y/ah*100)+"%";r.style.width=(w/aw*100)+"%";r.style.height=(h/ah*100)+"%";r.setAttribute("aria-hidden","true");return r}
function stage(image,onLoad){const s=el("span","image-stage"),src=reports?.safeImageData(image)||safeHref(val(image.src),location.href,false);if(!src){s.append(el("span","image-broken","Изображение недоступно"));return s}const im=el("img");im.alt=val(image.alt||image.title||"Ресурс проекта");im.loading=onLoad?"eager":"lazy";const rect=rectMarker(image.rect);im.onerror=()=>{im.replaceWith(el("span","image-broken","Файл превью не найден"));rect?.remove()};if(onLoad)im.addEventListener("load",()=>onLoad(im),{once:true});s.append(im);if(rect)s.append(rect);im.src=src;return s}
const show=d=>{if(typeof d.showModal==="function"){if(!d.open)d.showModal()}else d.setAttribute("open","")};
const close=d=>{if(typeof d.close==="function"&&d.open)d.close();else d.removeAttribute("open")};
document.querySelectorAll("[data-close-dialog]").forEach(b=>b.onclick=()=>close(b.closest("dialog")));document.querySelectorAll("dialog").forEach(d=>d.addEventListener("click",ev=>{if(ev.target===d)close(d)}));
let zoomFactor=1,zoomWidth=0,zoomImg=null;
function zoomApply(){if(!zoomImg||!zoomWidth)return;zoomImg.style.width=Math.round(zoomWidth*zoomFactor)+"px";$("zoom-value").value=Math.round(zoomFactor*100)+"%";$("zoom-value").textContent=Math.round(zoomFactor*100)+"%"}
function openImage(image){$("image-title").textContent=val(image.alt||image.title||"Ресурс проекта");zoomFactor=1;zoomWidth=0;zoomImg=null;const d=$("image-dialog"),v=$("image-viewport");const setup=im=>{zoomImg=im;zoomWidth=Math.min(im.naturalWidth,Math.max(100,v.clientWidth-32));zoomApply()};v.replaceChildren(stage(image,setup));$("zoom-value").textContent="100%";show(d);const im=v.querySelector("img");if(im?.complete&&im.naturalWidth)setup(im)}
$("zoom-in").onclick=()=>{zoomFactor=Math.min(5,zoomFactor+.25);zoomApply()};$("zoom-out").onclick=()=>{zoomFactor=Math.max(.5,zoomFactor-.25);zoomApply()};$("zoom-reset").onclick=()=>{zoomFactor=1;zoomApply()};
function gallery(images){const g=el("div","gallery-grid");images.forEach(raw=>{const im=typeof raw==="string"?{src:raw,alt:raw}:raw;if(!im?.src)return;const f=el("figure","gallery-card"),b=btn("","gallery-trigger",()=>openImage(im),{"aria-label":"Увеличить "+val(im.alt||im.title||"изображение")});b.append(stage(im));const c=el("figcaption",null,val(im.alt||im.title||im.src));if(im.rect)c.append(el("small",null,"X "+im.rect.x+" · Y "+im.rect.y+" · "+im.rect.width+" × "+im.rect.height));f.append(b,c);g.append(f)});return g}
function article(e){
 view.replaceChildren();const h=el("div","article-header");h.append(el("span","eyebrow",val(e.category||e.subsection||sectionOf(e)?.title)||"ЗАПИСЬ ПРОЕКТА"),el("h1",null,e.title));if(e.summary)h.append(el("p","lead",val(e.summary)));const m=el("div","article-meta"),a=el("div","article-actions");m.append(badge(e),priority(e));if(e.updated||e.date)m.append(el("span","muted",val(e.updated||e.date)));a.append(favorite(e),btn("↗ Копировать ссылку","button",()=>copyText(location.href,"Прямая ссылка скопирована")));m.append(a);h.append(m);if(arr(e.tags).length){const t=el("div","tag-list");arr(e.tags).forEach(x=>t.append(el("span","tag",val(x))));h.append(t)}view.append(h);
 if(isReportEntry(e))view.append(reportBanner(e));
 const body=el("article","article-main");
 if(kv(e.details).length){const p=panel("Сведения","ПАСПОРТ ЗАПИСИ"),g=el("div","detail-grid");kv(e.details).forEach(([l,v])=>{if(v==null||v==="")return;const c=el("dl","detail-cell");c.append(el("dt",null,l),el("dd",null,val(v)));g.append(c)});p.append(g);body.append(p)}
 if(arr(e.images).length){const p=panel("Превью и атласы","ВИЗУАЛЬНЫЕ МАТЕРИАЛЫ");p.append(gallery(arr(e.images)));body.append(p)}
 if(e.body){const p=panel("Описание",isReportEntry(e)?"ПОЛЬЗОВАТЕЛЬСКАЯ ЗАПИСЬ":"ДОКУМЕНТАЦИЯ");if(isReportEntry(e))p.append(plainReport(e));else p.append(markdown(e.body,e));body.append(p)}
 if(arr(e.paths).length){const p=panel("Файлы и каталоги","РАСПОЛОЖЕНИЕ"),l=el("div","path-list");if(projectMode&&e.paths.some(x=>/graph(?:ify)?[^/\\]*.*\.html$/i.test(val(x?.path||x))))p.append(el("p","muted","Если интерактивный граф зависит от внешних ресурсов и не открывается в локальном помощнике, скопируй путь и открой этот HTML-файл вручную. Настройки безопасности помощника не изменяются."));arr(e.paths).forEach(raw=>{const path=typeof raw==="string"?{path:raw,scope:"repo"}:raw;if(!path?.path)return;const row=el("div","path-line"),info=el("div"),full=fullPath(path),rel=!rootFor(path.scope||"repo")&&!/^[a-z]:[\\/]|^\\\\|^\//i.test(full);info.append(el("strong",null,val(path.label)||"Файл"),el("code",null,full));if(rel)info.append(el("small",null,"Относительный путь • укажи каталог в «Пути»"));row.append(info,btn("Копировать","button small",()=>copyText(fullPath(path),rel?"Относительный путь скопирован":"Полный путь скопирован")));if((path.scope||"repo")==="repo"&&safeHref("../"+String(path.path).replace(/\\/g,"/")))row.append(safeAnchor("Открыть","../"+String(path.path).replace(/\\/g,"/"),"button small subtle"));l.append(row)});p.append(l);body.append(p)}
 if(arr(e.commands).length){const p=panel("Команды и примеры","ПРАКТИКА");arr(e.commands).forEach(c=>{const s=typeof c==="string"?c:val(c.text||c.code);if(s)p.append(codeBlock(s,val(c.label)||"КОМАНДА"))});body.append(p)}
 if(arr(e.links).length){const p=panel("Документы и источники","ПЕРЕКРЁСТНЫЕ ССЫЛКИ"),l=el("div","link-list");arr(e.links).forEach(x=>{const href=typeof x==="string"?x:x.href;if(href)l.append(safeAnchor(val(x.label||href)+" ↗",href))});p.append(l);body.append(p)}
 const rs=arr(e.related).map(r=>em.get(String(typeof r==="object"?r.id:r))).filter(Boolean);if(rs.length){const p=panel("Связанные записи","СМ. ТАКЖЕ"),g=el("div","related-grid");rs.forEach(r=>g.append(anchor(r.title+" ›",hash({type:"entry",id:r.id}))));p.append(g);body.append(p)}
 if(!body.childElementCount)body.append(empty("Дополнительные сведения отсутствуют","Материал можно найти по его названию в исходной документации."));view.append(body)
}
/* User report integration: dynamic records share the same catalog routing/search as project entries. */
let reportLoaded=false, reportMessage="",reportMessageError=false, reportReady=null, reportAttachments=[],reportEpoch=0,reportReading=false,reportSaving=false;
const isReportEntry=e=>String(e?.id||"").startsWith(reportPrefix);
const reportId=e=>String(e?.id||"").replace(/^user-report-/,"");
function inProject(id){return projectReportIds.has(String(id))||diskReports.has(String(id).replace(/^user-report-/,""))}
function reportConflict(id){const d=diskReports.get(id),w=reports?.get(id);return !!(d&&w&&JSON.stringify(d.record)!==JSON.stringify(w.record));}
function reportOrigin(e){
 const id=reportId(e),w=reports?.get(id),d=diskReports.get(id);
 if(d)return reportConflict(id)?"Сохранено в проекте · другая локальная копия":"Сохранено в проекте";
 if(projectReportIds.has(String(e?.id)))return w?"В каталоге проекта · локальная копия":"В каталоге проекта";
 if(!w)return "Локальная запись";
 if(!w.persisted)return "Только в текущей вкладке · не сохранено";
 if(w.exportState==="file")return "В браузере · JSON записан в выбранный файл";
 if(w.exportState==="download")return "В браузере · скачивание JSON запрошено";
 return "Только в браузере · "+w.storage;
}
function upsertReport(fresh){
 const old=em.get(fresh.id);
 if(old){Object.assign(old,fresh);}
 else{entries.unshift(fresh);em.set(fresh.id,fresh);if(!bySection.has("backlog"))bySection.set("backlog",[]);bySection.get("backlog").unshift(fresh);}
 index=null;
 const f=$("footer-data");if(f)f.textContent=count(entries.length)+" записей · "+(projectMode?"Локальный помощник":"Автономный режим")+(storageOK?"":" · сохранение ограничено браузером");
}
function mergeReport(w){
 if(!w?.record||!reports)return;
 const id="user-report-"+w.record.id;
 if(inProject(id))return; // preserve the project record, never duplicate
 upsertReport(reports.toEntry(w.record,reportOrigin({id})));
}
function mergeDiskReport(item){
 if(!item?.record||!reports)return;
 diskReports.set(item.id,item);const id="user-report-"+item.id;
 const fresh=reports.toEntry(item.record,reportOrigin({id}));
 fresh.details["Файл в проекте"]=item.path;fresh.details["SHA256 JSON"]=item.sha256;
 fresh.paths=[{label:"JSON пользовательской записи",path:item.path,scope:"repo"}];
 upsertReport(fresh);
}
function noteOperation(id,text,error=false,pending=false){
 reportOperation.set(id,{text,error,pending});setReportMessage(text,error);
 const entryId="user-report-"+id;if(route.type==="entry"&&route.id===entryId&&em.has(entryId))article(em.get(entryId));
 else if(route.type==="section"&&route.id==="backlog"){renderNav();renderList();}
}
async function saveToProject(id){
 if(reportOperation.get(id)?.pending)return;
 const w=reports?.get(id);if(!w)return;
 noteOperation(id,"Сохраняем JSON в папку проекта…",false,true);
 try{
  const receipt=await reports.saveProject(w.record);mergeDiskReport(receipt);
  noteOperation(id,"Сохранено в проекте: "+receipt.path);toast("Сохранено в проекте");
 }catch(e){const msg="Не сохранено в проекте: "+(e?.message||"неизвестная ошибка")+(w.persisted?" Локальная копия сохранена.":" Запись только в текущей вкладке — скачай JSON.");noteOperation(id,msg,true);toast(msg,true);}
}
function setReportMessage(text,error=false){
 reportMessage=text;reportMessageError=error;
 const n=$("report-control-status");if(n){n.textContent=text;n.classList.toggle("error",error);}
}
function reportControls(){
 const box=el("div","report-controls"),t=el("div","report-controls-text"),actions=el("div","report-control-buttons");
 t.append(el("strong",null,"Пользовательский журнал"),el("p",null,projectMode?"Добавляй идеи, планы и замечания. Кнопка «Сохранить» сразу записывает JSON в guide/user-reports/ без выбора папки. Для переноса достаточно добавить этот файл в твой Git; путеводитель не делает коммит или push.":"Автономный режим: записи сохраняются в браузере. Чтобы передать их в проект, сохрани отдельный JSON или открой КПК через OPEN_GUIDE.cmd."));
 if(projectMode)t.append(el("p","muted","Старые записи из file:// находятся в отдельном хранилище браузера. Открой старый index.html, скачай JSON каждой локальной записи, импортируй их здесь и нажми «Сохранить в проект»."));
 const ids=new Set([...projectReportIds,...[...diskReports.keys()].map(id=>"user-report-"+id)]);
 const pending=reports?.all().filter(w=>!inProject("user-report-"+w.id)||reportConflict(w.id)).length||0;
 const unsaved=reports?.all().filter(w=>!w.persisted&&!diskReports.has(w.id)).length||0;
 let message=reportMessage||(!reportLoaded?"Загрузка пользовательских записей…":count(ids.size)+" в проекте/каталоге · "+count(pending)+" только локально или отличаются"+(unsaved?" · "+count(unsaved)+" без постоянного сохранения":""));
 const n=el("p","report-status-note"+((reportMessageError||unsaved)?" error":""),message);n.id="report-control-status";n.setAttribute("role","status");t.append(n);
 actions.append(btn("Добавить доработку","button primary",openReportForm,{id:"add-user-report"}),btn("Импорт JSON","button",()=>{$("report-import-files").click()},{id:"import-user-report"}));
 if(!reports){actions.querySelectorAll("button").forEach(b=>b.disabled=true);n.textContent="Модуль локальных записей недоступен. Проверь guide/assets/user-reports.js.";n.classList.add("error");}
 box.append(t,actions);return box;
}
function reportBanner(e){
 const id=reportId(e),w=reports?.get(id),d=diskReports.get(id),catalog=projectReportIds.has(String(e.id)),conflict=reportConflict(id),op=reportOperation.get(id),hasDisk=!!d,box=el("div","report-banner"+((op?.error||w&&!w.persisted&&!hasDisk||conflict)?" warning":"")),t=el("div","report-banner-text");
 t.append(el("strong",null,reportOrigin(e)));
 if(d){t.append(el("div",null,"JSON подтверждён локальным помощником: "+d.path),el("div","muted","Файл уже находится в проекте. Коммит и push выполняешь ты."));}
 else if(catalog)t.append(el("div",null,"Запись обнаружена в сгенерированном каталоге проекта. Исходный JSON доступен в документах записи."));
 else if(w&&!w.persisted)t.append(el("div",null,"ВНИМАНИЕ: постоянное хранилище недоступно. Запись исчезнет при закрытии вкладки. Сохрани JSON прямо сейчас."));
 else t.append(el("div",null,projectMode?"Запись пока только в браузере. Нажми «Сохранить в проект», чтобы напрямую записать JSON.":"Запись пока не входит в общий каталог. Открой OPEN_GUIDE.cmd или сохрани JSON в guide/user-reports/ и пересобери путеводитель."));
 if(conflict)t.append(el("div","report-warning","Локальная копия отличается от файла проекта. Ни одна версия не заменена. Скачай локальную копию отдельно."+(w&&!w.persisted?" Локальная копия есть только в этой вкладке.":"")));
 if(op){const n=el("div",op.error?"report-warning":"muted",op.text);n.id="report-project-status";n.setAttribute("role",op.error?"alert":"status");t.append(n);}
 if(w?.exportState==="file"&&!d)t.append(el("div","muted","JSON записан в выбранный пользователем файл. Папка и наличие файла в репозитории автоматически не проверяются."));
 if(w?.exportState==="download"&&!d)t.append(el("div","muted","Скачивание JSON запрошено. Перемести файл в guide/user-reports/ вручную или импортируй его через OPEN_GUIDE.cmd."));
 box.append(t);
 const actions=el("div","report-control-buttons");
 if(d){actions.append(btn("Копировать путь","button",()=>copyText(d.path,"Путь к JSON скопирован"),{id:"copy-project-report-path"}),safeAnchor("Открыть JSON","../"+d.path,"button subtle"),btn("Скачать JSON","button",()=>reports.downloadJSON(d.record),{id:"download-report-json"}));}
 if(w&&projectMode&&(!d||conflict)){const b=btn(op?.pending?"Сохраняем…":op?.error?"Повторить сохранение в проект":"Сохранить в проект","button primary",()=>saveToProject(id),{id:"save-report-json"});b.disabled=!!op?.pending;actions.append(b);}
 if(w&&!projectMode&&!catalog)actions.append(btn("Сохранить JSON в проект","button primary",ev=>exportReport(w.id,"file",ev.currentTarget),{id:"save-report-json"}));
 if(w&&(!d||conflict))actions.append(btn(catalog||conflict?"Скачать локальную копию JSON":"Скачать JSON","button",ev=>exportReport(w.id,"download",ev.currentTarget),{id:d?"download-local-report-json":"download-report-json"}));
 box.append(actions);return box;
}
function plainReport(e){
 const wrapper=reports?.get(reportId(e)),r=diskReports.get(reportId(e))?.record||(!projectReportIds.has(String(e.id))?wrapper?.record:null),container=el("div");
 if(!r){container.append(el("pre","report-plain",val(e.body)));return container}
 const fields=["description","steps","actual","expected","log"];
 for(const k of fields){if(!r[k])continue;const block=el("div","report-plain-block");block.append(el("h3",null,reports.FIELD_LABELS[k]),el("p","report-plain",r[k]));container.append(block);}
 return container;
}
async function exportReport(id,method,b){
 const w=reports?.get(id);if(!w){toast("Исходный JSON недоступен",true);return}
 b.disabled=true;
 try{
  let result;
  if(method==="download"){reports.downloadJSON(w.record);result="download"}
  else result=await reports.saveJSON(w.record);
  if(result==="cancel")return;
  const next=await reports.noteExport(id,result);if(next?.wrapper)mergeReport(next.wrapper);
  const msg=result==="file"?"JSON записан в выбранный файл. Проверь папку guide/user-reports/.":"Скачивание JSON запрошено. Перемести файл в guide/user-reports/ и пересобери каталог.";
  setReportMessage(msg,false);if(route.type==="entry"&&em.has(route.id))article(em.get(route.id));toast(msg);
 }catch(e){toast("Не удалось сохранить JSON: "+(e?.message||"ошибка"),true)}
 finally{b.disabled=false}
}
function reportError(message){const n=$("report-form-error");n.textContent=message||"";n.hidden=!message}
function updateReportAttachments(){
 const box=$("report-attachments");box.replaceChildren();
 reportAttachments.forEach((v,i)=>{
  const fig=el("figure","report-attachment"),image=el("img");image.src=v.dataUrl;image.alt=v.name;
  const cap=el("figcaption"),info=el("span",null,v.name+" · "+Math.ceil(v.size/1024)+" КиБ");
  cap.append(info,btn("×","button small subtle",()=>{reportAttachments.splice(i,1);reportError("");updateReportAttachments()},{"aria-label":"Убрать "+v.name}));
  fig.append(image,cap);box.append(fig);
 });
 $("submit-user-report").disabled=reportReading||reportSaving;
}
function openReportForm(){
 if(!reports){toast("Модуль пользовательских записей недоступен",true);return}
 const form=$("user-report-form");form.reset();reportEpoch++;reportAttachments=[];reportReading=false;reportSaving=false;reportError("");updateReportAttachments();
 const t=Object.entries(reports.TYPES).find(([,x])=>x.label===route.sub)?.[0]||"idea";
 $("report-type").value=t;$("report-build").value=Array.from(val(meta.build)).slice(0,reports.LIMITS.build).join("");
 $("submit-user-report").textContent=projectMode?"Сохранить":"Добавить доработку";
 $("report-form-note").textContent=projectMode?"Сохрани одним нажатием: запись появится в КПК и отдельный JSON будет записан в папку проекта. При ошибке останется локальная копия; повторное сохранение не заменяет отличающийся файл.":"Запись сразу появится в путеводителе и сохранится в браузере. Для проекта сохрани отдельный JSON после создания карточки или открой КПК через OPEN_GUIDE.cmd.";
 show($("user-report-dialog"));$("report-title").focus();
}
async function addReportFiles(files){
 if(!reports||!files.length)return;
 if(reportReading){reportError("Дождись чтения уже выбранных изображений.");return}
 const epoch=reportEpoch;reportReading=true;reportError("");updateReportAttachments();
 const errors=[];
 try{
  for(const file of files){
   if(epoch!==reportEpoch)break;
   if(reportAttachments.length>=reports.MAX_FILES){errors.push("Не более 5 изображений в одной записи.");break}
   try{
    if(file.size+reportAttachments.reduce((n,a)=>n+a.size,0)>reports.MAX_TOTAL)throw new Error("Суммарный размер изображений превышает 15 МиБ.");
    const a=await reports.readFileImage(file);if(epoch!==reportEpoch)break;reportAttachments.push(a);
   }catch(e){errors.push((e?.message||"Не удалось прочитать изображение"))}
  }
 }finally{if(epoch===reportEpoch){reportReading=false;reportError([...new Set(errors)].join("\n"));updateReportAttachments()}}
}
async function submitReport(ev){
 ev.preventDefault();if(!reports||reportReading||reportSaving)return;
 const epoch=reportEpoch;reportSaving=true;reportError("");updateReportAttachments();
 try{
  const form=$("user-report-form"),data=new FormData(form),fields={type:String(data.get("type")||"")};
  for(const k of Object.keys(reports.LIMITS))fields[k]=String(data.get(k)||"");
  const record=reports.makeRecord(fields,reportAttachments);
  await reportReady;
  const result=await reports.save(record);if(result.conflict)throw new Error("Такой идентификатор уже существует.");
  mergeReport(result.wrapper);
  const saved=result.wrapper.persisted;
  setReportMessage(saved?"Доработка сохранена в браузере ("+result.wrapper.storage+").":"ВНИМАНИЕ: запись не сохранена постоянно. Сохрани JSON сейчас.",!saved);
  if(epoch===reportEpoch){close($("user-report-dialog"));reportAttachments=[];reportError("");}
  // A direct route immediately shows the created card regardless of old list filters.
  goto({type:"entry",id:"user-report-"+record.id});
  if(projectMode)await saveToProject(record.id);else toast(reportMessage,!saved);
 }catch(e){if(epoch===reportEpoch)reportError(e?.message||"Не удалось создать доработку.")}
 finally{if(epoch===reportEpoch){reportSaving=false;updateReportAttachments()}}
}
async function importReports(files){
 if(!reports||!files.length)return;
 await reportReady;
 let added=0,duplicates=0,conflicts=0,unsaved=0,lastId="",errors=[];
 for(const file of files.slice(0,10)){
  try{
   if(file.size>reports.MAX_JSON)throw new Error("JSON больше 22 МиБ.");
   let raw=JSON.parse(await file.text()),items=Array.isArray(raw)?raw:[raw];
   if(items.length>100)throw new Error("Слишком много записей в одном JSON.");
   for(const item of items){
    try{
     const r=reports.validateRecord(item);for(const a of r.attachments)await reports.verifyRaster(a);const result=await reports.save(r);
     if(result.conflict){conflicts++;continue}if(result.duplicate){duplicates++;mergeReport(result.wrapper);continue}
     if(reportConflict(r.id))conflicts++;
     mergeReport(result.wrapper);added++;if(!result.wrapper.persisted)unsaved++;lastId="user-report-"+r.id;
    }catch(e){errors.push(file.name+": "+(e?.message||"Неизвестный формат."))}
   }
  }catch(e){errors.push(file.name+": "+(e?.message||"Некорректный JSON."))}
 }
 if(files.length>10)errors.push("За один раз импортируются первые 10 файлов.");
 let msg="Импорт: добавлено "+added+", дубликатов "+duplicates+", конфликтов "+conflicts+".";
 if(conflicts)msg+=" Существующие записи не заменены.";
 if(projectMode&&added)msg+=" Чтобы перенести импортированную локальную запись на диск проекта, открой карточку и нажми «Сохранить в проект».";
 if(unsaved)msg+=" ВНИМАНИЕ: "+unsaved+" записей только в текущей вкладке, сохрани JSON.";
 if(errors.length)msg+=" Ошибки: "+errors.slice(0,3).join("; ")+(errors.length>3?" …":"");
 setReportMessage(msg,!!(unsaved||conflicts||errors.length));toast(msg,reportMessageError);
 if(added===1&&lastId)goto({type:"entry",id:lastId});
 else if(route.type==="section"&&route.id==="backlog"){renderNav();renderList();}
 else if(added)goto({type:"section",id:"backlog",sub:""});
}
function render(){
 route=parse(location.hash|| (last?"#"+last:hash(route)));const k=hash(route).slice(1);if(last!==k){shown=48;window.scrollTo(0,0)}last=k;state.route=k;if(route.type==="entry"){const id=String(route.id);state.visits=[id,...state.visits.filter(x=>x!==id)].slice(0,40)}persist();
 if(route.type==="search"){if(qInput.value!==route.query)qInput.value=route.query}else if(qInput.value)qInput.value="";$("clear-search").hidden=!qInput.value;document.querySelector(".search-key").hidden=!!qInput.value;
 renderNav();crumbs();
 if(route.type==="home")home();else if(route.type==="entry"){const e=em.get(route.id);if(e)article(e);else view.replaceChildren(empty(reportLoaded?"Запись недоступна на этом компьютере":"Загрузка пользовательских записей",reportLoaded?"Импортируй её JSON из раздела «Пользовательские доработки».":"Читаем локальное хранилище браузера."),anchor("Пользовательские доработки","#s=backlog","button primary"))}else if(route.type==="missing"){view.replaceChildren(empty("Запись не найдена","Ссылка устарела или запись отсутствует в текущем каталоге."),anchor("Главная","#home","button primary"))}else renderList();
 document.title=(view.querySelector("h1")?.textContent||"Архив Зоны")+" | ОП-2.2 → IX-Ray";$("content").setAttribute("aria-busy","false");
}
qInput.addEventListener("input",()=>{const q=qInput.value;clearTimeout(timer);$("clear-search").hidden=!q;document.querySelector(".search-key").hidden=!!q;timer=setTimeout(()=>goto(q?{type:"search",query:q}:{type:"home"},route.type==="search"),180)});
qInput.addEventListener("keydown",ev=>{if(ev.key==="Enter"){ev.preventDefault();clearTimeout(timer);goto({type:"search",query:qInput.value},route.type==="search");qInput.blur()}});
$("clear-search").onclick=()=>{clearTimeout(timer);qInput.value="";goto({type:"home"},route.type==="search");qInput.focus()};
document.addEventListener("keydown",ev=>{if((ev.ctrlKey||ev.metaKey)&&ev.key.toLowerCase()==="k"){ev.preventDefault();qInput.focus();qInput.select()}else if(ev.key==="/"&&!ev.ctrlKey&&!ev.metaKey&&!/input|textarea|select/i.test(ev.target?.tagName||"")&&!document.querySelector("dialog[open]")){ev.preventDefault();qInput.focus()}else if(ev.key==="Escape"&&$("sidebar").classList.contains("is-visible"))closeNav()});
$("open-settings").onclick=()=>{$("path-repo").value=rootFor("repo");$("path-dev").value=rootFor("dev");$("path-original").value=rootFor("original");show($("settings-dialog"))};
$("settings-form").onsubmit=ev=>{ev.preventDefault();state.paths={repo:$("path-repo").value.trim(),dev:$("path-dev").value.trim(),original:$("path-original").value.trim()};persist();close($("settings-dialog"));if(route.type==="entry"&&em.has(route.id))article(em.get(route.id));toast(storageOK?"Пути сохранены":"Пути изменены, но браузер не разрешил постоянное сохранение",!storageOK)};
$("reset-paths").onclick=()=>{$("path-repo").value=repoRoot();$("path-dev").value="";$("path-original").value=""};
$("sidebar-build").textContent=meta.build?val(meta.build):"СБОРКА · не указана";$("sidebar-commit").textContent=meta.commit?"Git "+val(meta.commit):"ЛОКАЛЬНЫЕ ДАННЫЕ";$("footer-data").textContent=count(entries.length)+" записей · Автономный режим"+(storageOK?"":" · сохранение ограничено браузером");
window.addEventListener("hashchange",()=>{clearTimeout(timer);render()});
if(reports){
 $("user-report-form").addEventListener("submit",submitReport);$("pick-report-files").onclick=()=>$("report-files").click();
 $("report-files").addEventListener("change",ev=>{const files=Array.from(ev.target.files||[]);ev.target.value="";addReportFiles(files)});
 $("report-import-files").addEventListener("change",ev=>{const files=Array.from(ev.target.files||[]);ev.target.value="";importReports(files).catch(e=>{setReportMessage(e?.message||"Ошибка импорта",true);toast(reportMessage,true)})});
 const zone=$("report-dropzone");
 zone.addEventListener("dragover",ev=>{ev.preventDefault();zone.classList.add("drag-over")});
 zone.addEventListener("dragleave",()=>zone.classList.remove("drag-over"));
 zone.addEventListener("drop",ev=>{ev.preventDefault();zone.classList.remove("drag-over");addReportFiles(Array.from(ev.dataTransfer?.files||[]))});
 $("user-report-dialog").addEventListener("paste",ev=>{
  let files=Array.from(ev.clipboardData?.files||[]).filter(f=>f.type?.startsWith("image/"));
  if(!files.length)files=Array.from(ev.clipboardData?.items||[]).filter(i=>i.kind==="file"&&i.type?.startsWith("image/")).map(i=>i.getAsFile()).filter(Boolean);
  if(files.length){ev.preventDefault();addReportFiles(files)}
 });
 reportReady=(async()=>{
  try{const ws=await reports.load();ws.forEach(mergeReport);}catch(e){setReportMessage("Локальная база недоступна: "+(e?.message||"ошибка"),true);}
  reportLoaded=true;render();
 })();
 if(projectMode)reportReady.then(()=>reports.listProject(page=>{page.forEach(mergeDiskReport);render();})).catch(e=>{setReportMessage("Не удалось прочитать все записи проекта: "+(e?.message||"ошибка")+". Локальные записи не удалены.",true);render();});
}else{reportLoaded=true;reportReady=Promise.resolve()}
if(!location.hash&&route.type!=="home"){try{history.replaceState(null,"",hash(route))}catch{location.hash=hash(route).slice(1)}}render();
})();
