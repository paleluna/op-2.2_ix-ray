const assert=require('node:assert/strict');
const api=require('../guide/assets/user-reports.js');
const loc=(protocol='http:',hostname='127.0.0.1',port='8765')=>Object.defineProperty(globalThis,'location',{value:{protocol,hostname,port},writable:true,configurable:true});
const token='12345678901234567890123456789012';
const r={schema:api.SCHEMA,id:'UR-01234567-89ab-4cde-8f01-234567890abc',created_at:'2026-12-25T10:00:00.000Z',updated_at:'2026-12-25T10:00:00.000Z',type:'idea',title:'Тест',description:'Содержимое',steps:'',actual:'',expected:'',build:'',location:'',repeat:'',save:'',log:'',attachments:[]};
const r2={...r,id:'UR-11234567-89ab-4cde-8f01-234567890abc',description:''};delete r2.attachments;
const receipt=x=>({ok:true,id:x.id,path:`guide/user-reports/${x.id}.json`,sha256:'f'.repeat(64)});
const item=x=>({record:x,path:`guide/user-reports/${x.id}.json`,sha256:'f'.repeat(64)});
const response=(body,status=200)=>({ok:status>=200&&status<300,status,json:async()=>body});
(async()=>{
 let calls=[];loc('file:','','');globalThis.fetch=async(...a)=>{calls.push(a);throw new Error('must not fetch')};
 assert.equal(api.projectMode(),false);await assert.rejects(api.saveProject(r),e=>e.code==='offline');assert.equal(calls.length,0);
 loc('https:','example.com','443');assert.equal(api.projectMode(),false);await assert.rejects(api.saveProject(r),e=>e.code==='offline');assert.equal(calls.length,0);
 loc();assert.equal(api.projectMode(),true);
 let scenario='success';let page=0,stale=true;
 globalThis.fetch=async(url,opt)=>{
  calls.push([url,opt]);assert.ok(url.startsWith('/api/'));assert.equal(opt.redirect,'error');assert.equal(opt.credentials,'same-origin');assert.equal(opt.cache,'no-store');
  if(url==='/api/session')return response({ok:true,token,repoRoot:'C:\\Test Repo'});
  assert.equal(opt.headers['X-OP22-Token'],token);
  if(opt.method==='POST'){
   assert.equal(opt.headers['Content-Type'],'application/json');assert.deepEqual(JSON.parse(opt.body),r);
   if(scenario==='conflict')return response({ok:false,error:'conflict',message:'different record'},409);
   if(scenario==='bad_path')return response({...receipt(r),path:'../../x.json'});
   if(scenario==='bad_sha')return response({...receipt(r),sha256:'abc'});
   if(scenario==='bad_id')return response({...receipt(r),id:r2.id});
   if(scenario==='network')throw new Error('down');
   if(scenario==='stale'&&stale){stale=false;return response({ok:false,error:'token'},403)}
   return response(receipt(r),201);
  }
  if(scenario==='pagination'){page++;if(page===1){assert.equal(url,'/api/user-reports');return response({ok:true,reports:[item(r)],truncated:true,nextCursor:r.id})}assert.equal(url,'/api/user-reports?cursor='+r.id);return response({ok:true,reports:[item(r2)],truncated:false,nextCursor:null})}
  if(scenario==='repeat')return response({ok:true,reports:[item(r)],truncated:true,nextCursor:r.id});
  if(scenario==='malformed')return response({ok:true,reports:[{...item(r),path:'x'}],truncated:false});
  throw new Error('unexpected');
 };
 assert.deepEqual(await api.saveProject(r),{id:r.id,path:receipt(r).path,sha256:receipt(r).sha256,record:r});
 assert.equal(api.projectRoot(),'C:\\Test Repo');assert.equal(calls.filter(x=>x[0]==='/api/session').length,1);assert.equal(calls.filter(x=>x[1].method==='POST').length,1);
 scenario='conflict';await assert.rejects(api.saveProject(r),e=>e.status===409);assert.equal(calls.filter(x=>x[1].method==='POST').length,2);
 for(const c of ['bad_path','bad_sha','bad_id']){scenario=c;await assert.rejects(api.saveProject(r),e=>e.code==='invalid_receipt')}
 scenario='network';await assert.rejects(api.saveProject(r),e=>e.code==='network');
 scenario='stale';assert.equal((await api.saveProject(r)).id,r.id);assert.equal(calls.filter(x=>x[0]==='/api/session').length,2);
 const rs=[];scenario='pagination';assert.deepEqual(await api.listProject(xs=>rs.push(...xs)),{count:2});assert.equal(rs[1].record.description,'');assert.deepEqual(rs[1].record.attachments,[]);assert.equal(rs[1].id,r2.id);
 scenario='repeat';await assert.rejects(api.listProject(()=>{}),e=>e.code==='invalid_list');
 scenario='malformed';await assert.rejects(api.listProject(()=>{}),e=>e.code==='invalid_receipt');
 await assert.rejects(api.saveProject({...r,id:r.id.toUpperCase()}),e=>e.code==='invalid_id');
 const stored={};globalThis.localStorage={getItem:k=>stored[k]||null,setItem:(k,v)=>stored[k]=v};delete globalThis.indexedDB;
 await api.load();const saved=await api.save(r);assert.equal(saved.wrapper.persisted,true);assert.equal(saved.wrapper.storage,'localStorage');scenario='conflict';await assert.rejects(api.saveProject(r),e=>e.status===409);assert.deepEqual(api.get(r.id).record,r);assert.ok(Object.values(stored)[0].includes(r.id));
 assert.equal((await api.save({...r,title:'other'})).conflict,true);

 // Backend optional fields and Python-compatible Unicode/date validation.
 const minimal={schema:api.SCHEMA,id:r.id,type:'bug',title:'x',created_at:'2026-12-25T10:00:00+03',updated_at:'2026-12-25T07:00:00.000001Z'};
 const mn=api.validateRecord(minimal);assert.deepEqual(mn.attachments,[]);assert.equal(mn.description,'');assert.equal(mn.created_at,'2026-12-25T10:00:00+03');
 assert.throws(()=>api.validateRecord({...minimal,attachments:null}));
 assert.equal([...api.validateRecord({...minimal,title:'🚀'.repeat(180)}).title].length,180);
 assert.throws(()=>api.validateRecord({...minimal,title:'🚀'.repeat(181)}));
 assert.equal([...api.validateRecord({...minimal,description:'🚀'.repeat(16000)}).description].length,16000);
 assert.throws(()=>api.validateRecord({...minimal,title:'a'+String.fromCharCode(0xd800)}));
 assert.throws(()=>api.validateRecord({...minimal,title:'a'+String.fromCharCode(0x7f)}));
 for(const iso of ['2026-12-25T10:00:00+0300','2026-12-25T10:00:00+03:00','2026-12-25T10:00:00+030015','2026-12-25T10:00:00+03:00:15.123456','2026-12-25T10:00:00,1234567Z','2026-12-25T10:00:00+03.5','2026-12-25T10:00:00+0300.5'])assert.equal(api.validateRecord({...minimal,created_at:iso,updated_at:iso}).created_at,iso);
 for(const iso of ['2026-02-29T10:00:00Z','0000-01-01T10:00:00Z','2026-12-25T24:00:00Z','2026-12-25T10:00:60Z','2026-12-25T10:00:00','2026-12-25T10:00:00+24:00','2026-12-25T10:00:00+0300:15'])assert.throws(()=>api.validateRecord({...minimal,created_at:iso,updated_at:iso}));
 assert.throws(()=>api.validateRecord({...minimal,created_at:'2026-12-25T10:00:00.000002+03:00',updated_at:'2026-12-25T07:00:00.000001Z'}));
 assert.doesNotThrow(()=>api.validateRecord({...minimal,created_at:'2026-12-25T10:00:00.000001+03:00',updated_at:'2026-12-25T07:00:00.000002Z'}));
 console.log('PASS: omitted attachments and text; 180 astral codepoints; 16k astral description; invalid surrogate/control; compact/extended offset, fractional ISO, microseconds ordering, invalid calendar/offset rejection.');
 console.log('PASS: offline no requests; same-origin session and POST; receipt ID/path/SHA; conflict; network/timeout semantics; stale token; paging; duplicate detection; empty description; local retention and no overwrite.');
})().catch(err=>{console.error(err);process.exit(1)});
