/* OP-2.2 local user reports. Portable schema; no network or automatic repository writes. */
(function(root){
"use strict";
const SCHEMA="op22-user-report-v1", MiB=1024*1024, MAX_FILES=5, MAX_FILE=5*MiB, MAX_TOTAL=15*MiB, MAX_JSON=23*MiB;
const TYPES={idea:{label:"Идеи",status:"Идея"},planned:{label:"Запланированные",status:"Запланировано"},bug:{label:"Баги",status:"Новый"},incorrect:{label:"Некорректная работа",status:"Новый"}};
const LIMITS={title:180,description:12000,steps:12000,actual:12000,expected:12000,build:250,location:250,repeat:150,save:500,log:2000};
const FIELD_LABELS={description:"Описание",steps:"Как воспроизвести",actual:"Фактический результат",expected:"Ожидаемый результат",build:"Сборка",location:"Локация / место",repeat:"Повторяемость",save:"Сохранение",log:"Лог / подробности ошибки"};
const MIME=new Set(["image/png","image/jpeg","image/webp"]);
const ID=/^UR-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const DB_NAME="op22-user-reports-v1", STORE="reports", LS_KEY="op22.ixray.user-reports.v1";
const fail=message=>{throw new Error(message)};
function text(v,field,required=false){
 if(v==null)v="";
 if(typeof v!=="string")fail("Поле «"+(FIELD_LABELS[field]||"Название")+"» должно быть текстом.");
 v=v.trim();if(required&&!v)fail("Заполни поле «"+(FIELD_LABELS[field]||"Название")+"».");
 if(v.length>LIMITS[field])fail("Слишком длинное поле «"+(FIELD_LABELS[field]||"Название")+"».");
 return v;
}
function date(v,label){
 const m=typeof v==="string"?v.match(/^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})(\.\d{1,6})?(Z|[+-]\d{2}:\d{2})$/):null;
 if(!m||!Number.isFinite(Date.parse(v)))fail("Некорректная дата "+label+".");
 const [year,month,day,hour,minute,second]=m.slice(1,7).map(Number);
 const check=new Date(0);check.setUTCFullYear(year,month-1,day);check.setUTCHours(hour,minute,second,0);
 if(check.getUTCFullYear()!==year||check.getUTCMonth()!==month-1||check.getUTCDate()!==day||check.getUTCHours()!==hour||check.getUTCMinutes()!==minute||check.getUTCSeconds()!==second)fail("Некорректная календарная дата "+label+".");
 return new Date(v).toISOString();
}
function cleanName(v){
 if(typeof v!=="string")fail("У изображения нет имени.");
 const s=v.replace(/\\/g,"/").split("/").pop().replace(/[\u0000-\u001f]/g,"").trim().slice(0,150);
 if(!s||s==="."||s==="..")fail("Некорректное имя изображения.");return s;
}
function validateAttachment(a){
 if(!a||typeof a!=="object"||!MIME.has(a.mime))fail("Допустимы только PNG, JPEG и WebP.");
 if(!Number.isSafeInteger(a.size)||a.size<=0||a.size>MAX_FILE)fail("Одно изображение должно быть не больше 5 МиБ.");
 if(typeof a.dataUrl!=="string"||a.dataUrl.length>Math.ceil(MAX_FILE/3)*4+64)fail("Размер данных изображения превышен.");
 const prefix="data:"+a.mime+";base64,";
 if(!a.dataUrl.startsWith(prefix))fail("Тип данных изображения не совпадает с заявленным MIME.");
 const b64=a.dataUrl.slice(prefix.length);
 if(!b64.length||b64.length%4!==0||!/^[A-Za-z0-9+/]+={0,2}$/.test(b64))fail("Изображение содержит некорректный base64.");
 const bytes=b64.length/4*3-(b64.endsWith("==")?2:b64.endsWith("=")?1:0);
 if(bytes!==a.size)fail("Размер изображения не совпадает с данными.");
 let sig;try{sig=atob(b64.slice(0,16))}catch{fail("Изображение содержит некорректные данные.")}
 const s=i=>sig.charCodeAt(i);
 const good=a.mime==="image/png"?s(0)===137&&sig.slice(1,4)==="PNG"&&s(4)===13&&s(5)===10&&s(6)===26&&s(7)===10:a.mime==="image/jpeg"?s(0)===255&&s(1)===216&&s(2)===255:sig.slice(0,4)==="RIFF"&&sig.slice(8,12)==="WEBP";
 if(!good)fail("Сигнатура изображения не соответствует PNG/JPEG/WebP.");
 return {name:cleanName(a.name),mime:a.mime,size:a.size,dataUrl:a.dataUrl};
}
function validateRecord(input){
 if(!input||typeof input!=="object"||Array.isArray(input)||input.schema!==SCHEMA)fail("Формат JSON не поддерживается (ожидается "+SCHEMA+").");
 if(typeof input.id!=="string"||!ID.test(input.id))fail("Некорректный идентификатор записи.");
 if(!Object.prototype.hasOwnProperty.call(TYPES,input.type))fail("Неизвестный тип доработки.");
 const created_at=date(input.created_at,"создания"),updated_at=date(input.updated_at,"обновления");
 if(updated_at<created_at)fail("Дата обновления раньше даты создания.");
 const r={schema:SCHEMA,id:input.id,created_at,updated_at,type:input.type};
 for(const k of Object.keys(LIMITS))r[k]=text(input[k],k,k==="title"||k==="description");
 if(!Array.isArray(input.attachments)||input.attachments.length>MAX_FILES)fail("Не более 5 изображений в одной записи.");
 r.attachments=input.attachments.map(validateAttachment);
 if(r.attachments.reduce((n,a)=>n+a.size,0)>MAX_TOTAL)fail("Суммарный размер изображений превышает 15 МиБ.");
 return r;
}
function uuid(){
 if(root?.crypto?.randomUUID)return root.crypto.randomUUID();
 if(!root?.crypto?.getRandomValues)fail("Браузер не может создать безопасный идентификатор записи.");
 const a=root.crypto.getRandomValues(new Uint8Array(16));a[6]=(a[6]&15)|64;a[8]=(a[8]&63)|128;
 const h=[...a].map(b=>b.toString(16).padStart(2,"0")).join("");
 return h.slice(0,8)+"-"+h.slice(8,12)+"-"+h.slice(12,16)+"-"+h.slice(16,20)+"-"+h.slice(20);
}
function makeRecord(fields,attachments){const now=new Date().toISOString();return validateRecord({...fields,schema:SCHEMA,id:"UR-"+uuid(),created_at:now,updated_at:now,attachments});}
function toEntry(record,origin){
 const t=TYPES[record.type], details={"ID":record.id,"Создано":record.created_at,"Обновлено":record.updated_at,"Тип":t.label,"Хранение":origin};
 for(const k of ["build","location","repeat","save"])if(record[k])details[FIELD_LABELS[k]]=record[k];
 const body=["Описание\n"+record.description];
 for(const k of ["steps","actual","expected","log"])if(record[k])body.push(FIELD_LABELS[k]+"\n"+record[k]);
 return {id:"user-report-"+record.id,section:"backlog",subsection:t.label,category:t.label,status:t.status,priority:"Не задан",title:record.title,summary:record.description.slice(0,320),body:body.join("\n\n"),details,updated:record.updated_at,tags:["Пользовательская доработка",record.id,t.label],related:[],paths:[],images:record.attachments.map(a=>({src:a.dataUrl,alt:a.name,mime:a.mime,size:a.size,userReportAttachment:true})),userReportId:record.id,reportOrigin:origin};
}
function safeImageData(image){if(!image?.userReportAttachment)return null;try{return validateAttachment({name:image.alt||"Скриншот",mime:image.mime,size:image.size,dataUrl:image.src}).dataUrl}catch{return null}}
const records=new Map();let db=null, dbUnavailable=false;
function wrap(raw,storage){
 try{const r=validateRecord(raw?.record||raw);return {id:r.id,record:r,storage,persisted:true,exportState:["file","download"].includes(raw?.exportState)?raw.exportState:"none",exportedAt:typeof raw?.exportedAt==="string"?raw.exportedAt:""};}catch{return null}
}
function openDB(){return new Promise((resolve,reject)=>{
 if(!root?.indexedDB||dbUnavailable)return reject(new Error("IndexedDB недоступна"));
 let request, settled=false, timer=setTimeout(()=>{if(!settled){settled=true;reject(new Error("IndexedDB не отвечает"));}},3000);
 const done=(fn,v)=>{if(settled)return;settled=true;clearTimeout(timer);fn(v)};
 try{request=root.indexedDB.open(DB_NAME,1)}catch(e){done(reject,e);return}
 request.onupgradeneeded=()=>{const d=request.result;if(!d.objectStoreNames.contains(STORE))d.createObjectStore(STORE,{keyPath:"id"})};
 request.onsuccess=()=>{if(settled){request.result.close();return}done(resolve,request.result)};
 request.onerror=()=>done(reject,request.error||new Error("IndexedDB недоступна"));
 request.onblocked=()=>done(reject,new Error("IndexedDB заблокирована"));
})}
function readDB(){return new Promise((resolve,reject)=>{let tx, req;try{tx=db.transaction(STORE,"readonly");req=tx.objectStore(STORE).getAll()}catch(e){reject(e);return}req.onsuccess=()=>resolve(req.result||[]);req.onerror=()=>reject(req.error);tx.onabort=()=>reject(tx.error)})}
function putDB(w){return new Promise((resolve,reject)=>{let tx;try{tx=db.transaction(STORE,"readwrite");tx.objectStore(STORE).put(w)}catch(e){reject(e);return}tx.oncomplete=()=>resolve();tx.onerror=()=>reject(tx.error||new Error("Ошибка записи"));tx.onabort=()=>reject(tx.error||new Error("Запись прервана"))})}
function readLS(){try{const x=JSON.parse(root.localStorage.getItem(LS_KEY)||"[]");return Array.isArray(x)?x:[]}catch{return[]}}
function putLS(w){const stored=root.localStorage.getItem(LS_KEY),raw=stored?JSON.parse(stored):[];if(!Array.isArray(raw))fail("Локальная резервная база повреждена; существующие данные оставлены без изменений.");const a=raw.filter(x=>x?.id!==w.id&&x?.record?.id!==w.id);a.push(w);root.localStorage.setItem(LS_KEY,JSON.stringify(a));}
function insertLoaded(w){if(!w)return;const old=records.get(w.id);if(!old||old.record.updated_at<w.record.updated_at)records.set(w.id,w)}
async function load(){
 let idb=[],ls=readLS();try{db=await openDB();idb=await readDB()}catch{dbUnavailable=true;db=null}
 // Read both stores; never discard an older record. For duplicated IDs keep the newest dated version.
 idb.forEach(x=>insertLoaded(wrap(x,"IndexedDB")));ls.forEach(x=>insertLoaded(wrap(x,"localStorage")));
 return [...records.values()];
}
async function save(record,options={}){
 const r=validateRecord(record),old=records.get(r.id);
 if(old&&!options.metadataOnly){
  if(JSON.stringify(old.record)!==JSON.stringify(r))return {wrapper:old,conflict:true};
  return {wrapper:old,duplicate:true};
 }
 const w={id:r.id,record:r,persisted:false,storage:"memory",exportState:options.exportState||old?.exportState||"none",exportedAt:options.exportedAt||old?.exportedAt||""};
 let error;
 if(db){try{await putDB({...w,persisted:true,storage:"IndexedDB"});w.persisted=true;w.storage="IndexedDB"}catch(e){error=e}}
 if(!w.persisted){try{putLS({...w,persisted:true,storage:"localStorage"});w.persisted=true;w.storage="localStorage"}catch(e){error=e}}
 const pendingError=w.persisted?null:error||new Error("Постоянное хранилище недоступно");if(options.metadataOnly&&!w.persisted&&old?.persisted){w.persisted=true;w.storage=old.storage}records.set(r.id,w);return {wrapper:w,error:pendingError};
}
const get=id=>records.get(id),all=()=>[...records.values()];
async function noteExport(id,method){const w=get(id);if(w)return save(w.record,{metadataOnly:true,exportState:method,exportedAt:new Date().toISOString()})}
function formatJSON(record){return JSON.stringify(validateRecord(record),null,2)+"\n"}
function downloadJSON(record){const b=new Blob([formatJSON(record)],{type:"application/json;charset=utf-8"}),url=URL.createObjectURL(b),a=document.createElement("a");a.href=url;a.download=record.id+".json";a.style.display="none";document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000)}
async function saveJSON(record){
 if(typeof root.showSaveFilePicker!=="function"){downloadJSON(record);return "download"}
 let handle;
 try{handle=await root.showSaveFilePicker({suggestedName:record.id+".json",types:[{description:"Отчёт ОП-2.2 (JSON)",accept:{"application/json":[".json"]}}]});}
 catch(e){if(e?.name==="AbortError")return "cancel";if(e?.name==="SecurityError"||e?.name==="NotSupportedError"){downloadJSON(record);return "download"}throw e}
 const stream=await handle.createWritable();try{await stream.write(formatJSON(record));await stream.close()}catch(e){try{await stream.abort()}catch{}throw e}return "file";
}
function verifyRaster(attachment){
 const a=validateAttachment(attachment);
 if(typeof root.Image!=="function")return Promise.resolve(a);
 return new Promise((resolve,reject)=>{
  const image=new root.Image();let done=false;
  const finish=(fn,v)=>{if(done)return;done=true;clearTimeout(timer);image.onload=image.onerror=null;fn(v)};
  const timer=setTimeout(()=>finish(reject,new Error("Не удалось декодировать изображение "+a.name+" за отведённое время.")),8000);
  image.onload=()=>{const w=image.naturalWidth,h=image.naturalHeight;if(!w||!h||w>16384||h>16384||w*h>67108864)finish(reject,new Error("Некорректные или слишком большие размеры изображения "+a.name+"."));else finish(resolve,a)};
  image.onerror=()=>finish(reject,new Error("Изображение "+a.name+" повреждено или не поддерживается браузером."));
  image.src=a.dataUrl;
 });
}
function readFileImage(file){return new Promise((resolve,reject)=>{
 if(!file||!MIME.has(file.type))return reject(new Error("Допустимы только PNG, JPEG и WebP."));
 if(file.size<=0||file.size>MAX_FILE)return reject(new Error("Файл «"+file.name+"» больше 5 МиБ или пуст."));
 const reader=new FileReader();reader.onerror=()=>reject(new Error("Не удалось прочитать "+file.name));reader.onload=()=>{try{verifyRaster({name:file.name,mime:file.type,size:file.size,dataUrl:reader.result}).then(resolve,reject)}catch(e){reject(e)}};reader.readAsDataURL(file);
})}
const api={SCHEMA,TYPES,LIMITS,FIELD_LABELS,MAX_FILES,MAX_FILE,MAX_TOTAL,MAX_JSON,validateAttachment,validateRecord,makeRecord,toEntry,safeImageData,load,save,get,all,noteExport,formatJSON,downloadJSON,saveJSON,readFileImage,verifyRaster};
if(typeof module==="object"&&module.exports)module.exports=api;
if(root)root.OP22_USER_REPORTS=api;
})(typeof window!=="undefined"?window:globalThis);
