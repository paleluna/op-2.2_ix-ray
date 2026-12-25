#!/usr/bin/env python3
"""Synthetic local integration test; no game/repo/Git writes.
Pass reviewed staging tools folder via PYTHONPATH when validator is staged separately.
"""
import base64, gzip, hashlib, http.client, json, os, struct, tempfile, threading, unittest, uuid, zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import guide_report_server as srv


def png():
    def chunk(t,p):return struct.pack('>I',len(p))+t+p+struct.pack('>I',zlib.crc32(t+p)&0xffffffff)
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',1,1,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b'\x00\x80\x00\x00'))+chunk(b'IEND',b'')


def record(title='Проверить синтетическую запись'):
    data=png()
    return {'schema':'op22-user-report-v1','id':'UR-'+str(uuid.uuid4()),'created_at':'2026-12-25T10:00:00Z','updated_at':'2026-12-25T10:00:00Z','type':'bug','title':title,'description':'Только тестовая запись.','attachments':[{'name':'synthetic.png','mime':'image/png','size':len(data),'dataUrl':'data:image/png;base64,'+base64.b64encode(data).decode()}]}


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory(prefix='op22-server-test-')
        root=Path(cls.tmp.name);cls.root=root
        for rel,text in [('guide/index.html','<html>guide</html>'),('guide/assets/app.js','window.test=1;'),('guide/assets/untrusted.js','window.evil=1;'),('guide/private-fixture.json','private'),('guide/data/search-extra.js','window.extra={};'),('docs/linked.md','linked'),('docs/orphan.md','orphan'),('docs/untracked.md','untracked'),('docs/.hidden.md','hidden'),('.git/config','private'),('.local/secret.txt','private'),('graphify-out/graph.html','<script src="https://example.com/a.js"></script>'),('graphify-out/graph-detail.html','<script src="graph-detail-data.js"></script>'),('compatibility-audit/graphify-out/graph-detail.html','<html>graph</html>'),('compatibility-audit/STORY_NAVIGATION/STORY_MAP.html','<html>story</html>'),('graphify-out/graph-detail-data.js','window.graph=1;')]:
            path=root/rel;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text,encoding='utf-8')
        cat={'entries':[{'links':[{'href':'../docs/linked.md'},{'href':'../docs/untracked.md'},{'href':'../docs/.hidden.md'},{'href':'../.git/config'},{'href':'../.local/secret.txt'}],'paths':[{'scope':'repo','path':'docs/linked.md'}]}]}
        (root/'guide/data/catalog.js').write_text('/* Generated */\nwindow.OP22_GUIDE='+json.dumps(cat)+';\n',encoding='utf-8')
        data=(root/'graphify-out/graph-detail-data.js').read_bytes();packed=gzip.compress(data)
        part='packed/graphify-out/graph-detail-data.js.gz.part000';(root/part).parent.mkdir(parents=True,exist_ok=True);(root/part).write_bytes(packed)
        manifest={'files':[{'path':'graphify-out/graph-detail-data.js','size':len(data),'sha256':hashlib.sha256(data).hexdigest(),'parts':[{'file':part,'size':len(packed),'sha256':hashlib.sha256(packed).hexdigest()}]}]}
        (root/'MANIFEST.json').write_text(json.dumps(manifest),encoding='utf-8')
        cls.server=srv.make_server(root,0,tracked_paths=['docs/linked.md','docs/orphan.md','docs/.hidden.md','.git/config','.local/secret.txt','graphify-out/graph.html','graphify-out/graph-detail.html',part,'MANIFEST.json','compatibility-audit/graphify-out/graph-detail.html','compatibility-audit/STORY_NAVIGATION/STORY_MAP.html'])
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
        cls.port=cls.server.server_port;cls.origin=cls.server.origin
        status,headers,body=cls.call('GET','/api/session')
        assert status==200,(status,body)
        cls.token=json.loads(body)['token']
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown();cls.server.server_close();cls.thread.join(3);cls.tmp.cleanup()
    @classmethod
    def call(cls,method,path,body=None,headers=None):
        c=http.client.HTTPConnection('127.0.0.1',cls.port,timeout=10)
        try:
            c.request(method,path,body=body,headers=headers or {});r=c.getresponse();return r.status,{k.lower():v for k,v in r.getheaders()},r.read()
        finally:c.close()
    def post(self,value,**overrides):
        raw=value if isinstance(value,bytes) else json.dumps(value,ensure_ascii=False).encode('utf-8')
        headers={'Origin':self.origin,'X-OP22-Token':self.token,'Content-Type':'application/json'};headers.update(overrides)
        return self.call('POST','/api/user-reports',raw,headers)
    def test_01_health_session_and_static(self):
        status,h,b=self.call('GET','/api/health');self.assertEqual(status,200)
        self.assertEqual(json.loads(b)['repoId'],srv.repo_id(self.root));self.assertEqual(json.loads(b)['serverId'],srv.server_id())
        self.assertEqual(self.server.server_address[0],'127.0.0.1')
        status,h,b=self.call('GET','/guide/index.html');self.assertEqual(status,200);self.assertEqual(h['cross-origin-resource-policy'],'same-origin');self.assertIn("script-src 'self'",h['content-security-policy']);self.assertNotIn('access-control-allow-origin',h)
        self.assertEqual(self.call('GET','/guide/assets/app.js')[1]['content-type'],'text/javascript; charset=utf-8')
        self.assertEqual(self.call('GET','/guide/assets/untrusted.js')[0],404)
        status,h,b=self.call('GET','/graphify-out/graph.html');self.assertEqual(status,200);self.assertIn('sandbox allow-scripts',h['content-security-policy']);self.assertNotIn('allow-same-origin',h['content-security-policy']);self.assertNotIn('https:',h['content-security-policy'])
        self.assertEqual(self.call('GET','/graphify-out/graph-detail-data.js')[0],200)
        graph_data=self.root/'graphify-out/graph-detail-data.js';raw=graph_data.read_bytes();graph_data.write_bytes(raw+b'tamper')
        try:self.assertEqual(self.call('GET','/graphify-out/graph-detail-data.js')[0],404)
        finally:graph_data.write_bytes(raw)
        self.assertEqual(self.call('GET','/guide/private-fixture.json')[0],404)
        for path in ('/compatibility-audit/graphify-out/graph-detail.html','/compatibility-audit/STORY_NAVIGATION/STORY_MAP.html'):
            status,h,b=self.call('GET',path);self.assertEqual(status,200);self.assertIn('sandbox allow-scripts',h['content-security-policy']);self.assertNotIn('allow-same-origin',h['content-security-policy'])
        self.assertEqual(self.call('GET','/docs/linked.md')[2],b'linked')
        self.assertEqual(self.call('HEAD','/docs/linked.md')[2],b'')
        for path in ['/docs/orphan.md','/docs/untracked.md','/.git/config','/.local/secret.txt','/docs/.hidden.md','/guide/','/guide/%2e%2e/docs/linked.md','/guide/%252e%252e/docs/linked.md','/guide/%5c..%5cdocs/linked.md','/guide/index.html:ads','/guide/index.html.','/guide/CON','//docs/linked.md','http://127.0.0.1/docs/linked.md']:
            with self.subTest(path=path):self.assertIn(self.call('GET',path)[0],(400,403,404))
    def test_02_host_origin_token_method(self):
        self.assertEqual(self.call('GET','/api/session',headers={'Host':'evil.example'})[0],403)
        self.assertEqual(self.call('GET','/api/session',headers={'Origin':'http://evil.example'})[0],403)
        self.assertEqual(self.call('GET','/guide/data/catalog.js',headers={'Sec-Fetch-Site':'cross-site'})[0],403)
        self.assertEqual(self.call('GET','/api/user-reports')[0],403)
        self.assertEqual(self.call('GET','/api/user-reports?cursor=../x',headers={'X-OP22-Token':self.token})[0],400)
        self.assertEqual(self.call('OPTIONS','/api/user-reports')[0],405)
        self.assertEqual(self.post(record(),Origin='http://evil.example')[0],403)
        self.assertEqual(self.post(record(),**{'X-OP22-Token':'wrong'})[0],403)
        self.assertEqual(self.call('POST','/api/user-reports',json.dumps(record()),{'X-OP22-Token':self.token,'Content-Type':'application/json'})[0],403)
        self.assertEqual(self.post(record(),**{'Content-Type':'text/plain'})[0],415)
        self.assertEqual(self.call('POST','/api/user-reports',b'',{'Origin':self.origin,'X-OP22-Token':self.token,'Content-Type':'application/json','Content-Length':str(srv.MAX_JSON+1)})[0],413)
        self.assertEqual(self.call('POST','/api/user-reports',b'',{'Origin':self.origin,'X-OP22-Token':self.token,'Content-Type':'application/json','Transfer-Encoding':'chunked'})[0],400)
    def test_03_save_retry_conflict_and_list(self):
        item=record();status,h,b=self.post(item);self.assertEqual(status,201,(status,b));ack=json.loads(b)
        path=self.root/ack['path'];before=path.read_bytes();self.assertEqual(before,srv.json_bytes(item));self.assertEqual(ack['sha256'],hashlib.sha256(before).hexdigest())
        status,h,b=self.post(json.dumps(item,indent=2,ensure_ascii=True).encode());self.assertEqual(status,200);self.assertEqual(json.loads(b),ack)
        other=dict(item,title='different');status,h,b=self.post(other);self.assertEqual(status,409);self.assertEqual(path.read_bytes(),before)
        self.assertEqual(self.call('GET','/'+ack['path'])[2],before)
        status,h,b=self.call('GET','/api/user-reports',headers={'X-OP22-Token':self.token});self.assertEqual(status,200);items=json.loads(b);self.assertTrue(any(x['record']==item and x['sha256']==ack['sha256'] for x in items['reports']))
        self.assertFalse(any(f.name.startswith('.op22-report-') for f in path.parent.iterdir()))
    def test_04_invalid_and_concurrency(self):
        bad=record();bad['id']='../bad';self.assertEqual(self.post(bad)[0],400)
        bad=record();bad['attachments'][0]['size']=1;self.assertEqual(self.post(bad)[0],400)
        bad=record();bad['extra']='bad';self.assertEqual(self.post(bad)[0],400)
        self.assertEqual(self.post(b'{"schema":"duplicate","schema":"other"}')[0],400)
        item=record();other=dict(item,title='other')
        with ThreadPoolExecutor(2) as pool:statuses=list(pool.map(lambda value:self.post(value)[0],(item,other)))
        self.assertEqual(sorted(statuses),[201,409])
    def test_05_pagination(self):
        for _ in range(3):self.assertIn(self.post(record())[0],(200,201))
        old=srv.MAX_PAGE_RECORDS;srv.MAX_PAGE_RECORDS=1
        try:
            seen=[];cursor=''
            while True:
                status,h,b=self.call('GET','/api/user-reports'+('?cursor='+cursor if cursor else ''),headers={'X-OP22-Token':self.token});self.assertEqual(status,200)
                data=json.loads(b);self.assertEqual(len(data['reports']),1);seen.append(data['reports'][0]['record']['id'])
                if not data['truncated']:self.assertIsNone(data['nextCursor']);break
                cursor=data['nextCursor'];self.assertEqual(cursor,seen[-1]);self.assertLess(len(seen),20)
            self.assertEqual(seen,sorted(set(seen)))
        finally:srv.MAX_PAGE_RECORDS=old

if __name__=='__main__':unittest.main(verbosity=2)
