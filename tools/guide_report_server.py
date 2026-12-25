#!/usr/bin/env python3
"""Local-only OP-2.2 guide server. Only user-reports JSON can be created.
Run from the installed tools folder via OPEN_GUIDE.cmd; no external connections.
"""
from __future__ import annotations

import argparse
import hashlib
import gzip
import hmac
import json
import os
from pathlib import Path, PurePosixPath
import re
import secrets
import shutil
import socket
import stat
import subprocess
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl, quote, unquote_to_bytes, urlsplit

from guide_user_reports import MAX_JSON, UR_ID, ReportError, parse_report_bytes

SERVICE = 'op22-guide-report-server-v1'
MAX_CATALOG = 64 * 1024 * 1024
MAX_PAGE_BYTES = 25 * 1024 * 1024
MAX_PAGE_RECORDS = 50
READ_TIMEOUT = 20
GUIDE_EXECUTABLE = {
    'guide/index.html', 'guide/assets/app.js', 'guide/assets/user-reports.js',
    'guide/data/catalog.js', 'guide/data/search-extra.js',
}
GRAPH_EXECUTABLE = {
    'graphify-out/graph.html', 'graphify-out/graph-detail.html',
    'graphify-out/graph-detail-data.js',
    'bin_decompiled/binary_graph/graph.html',
    'bin_decompiled/binary_graph/graph-detail.html',
    'bin_decompiled/binary_graph/graph-detail-data.js',
    'compatibility-audit/graphify-out/graph.html',
    'compatibility-audit/graphify-out/graph-detail.html',
    'compatibility-audit/graphify-out/graph-detail-data.js',
    'compatibility-audit/STORY_NAVIGATION/STORY_MAP.html',
}
GRAPH_PREFIXES = ('graphify-out/', 'bin_decompiled/', 'compatibility-audit/graphify-out/')
RESTORED_GRAPH_ASSET = 'graphify-out/graph-detail-data.js'
RESTORED_GRAPH_HTML = 'graphify-out/graph-detail.html'
GUIDE_PUBLIC = GUIDE_EXECUTABLE | {
    'guide/MAINTENANCE_RU.md', 'guide/assets/style.css', 'guide/assets/zone.svg',
    'guide/content/project.json', 'guide/content/gallery_reference.json',
    'guide/previews/README.md', 'guide/user-reports/README.md', 'guide/LOCAL_REPORTS_RU.md',
    'guide/data/quest-givers.json', 'guide/data/quest-dynamic-locations.json',
    'guide/data/quest-dynamic-vendors.json', 'guide/previews/atlas-provenance.json',
    'guide/previews/atlas/atlas-catalog.json',
}
IMAGE_TYPES = {'.png':'image/png','.jpg':'image/jpeg','.jpeg':'image/jpeg',
               '.webp':'image/webp','.gif':'image/gif','.ico':'image/x-icon'}
TEXT_SUFFIXES = {'.md','.txt','.csv','.json','.jsonl','.xml','.script','.lua','.ltx',
                 '.cpp','.c','.h','.hpp','.py','.ps1','.patch','.diff','.postimage',
                 '.seed','.expect','.inc','.fragment','.yml','.yaml','.ini','.cfg','.js'}
RESERVED = re.compile(r'(?i)^(?:CON|PRN|AUX|NUL|COM[1-9\xb9\xb2\xb3]|LPT[1-9\xb9\xb2\xb3])(?:\.|$)')
INVALID_ESCAPE = re.compile(r'%(?![0-9A-Fa-f]{2})')
CONTROL = re.compile(r'[\x00-\x1f\x7f]')
GUIDE_CSP = ("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
             "img-src 'self' data: blob:; connect-src 'self'; font-src 'self'; object-src 'none'; "
             "base-uri 'none'; frame-ancestors 'none'; form-action 'self'")
# Graph pages must not gain the report API's same-origin privileges. Their inline
# data and existing local scripts can run in an opaque sandbox; no external CDN.
GRAPH_CSP = ("sandbox allow-scripts allow-downloads; default-src 'self'; script-src 'self' 'unsafe-inline'; "
             "style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'none'; object-src 'none'; "
             "base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
STATIC_CSP = "default-src 'none'; sandbox; base-uri 'none'; frame-ancestors 'none'; form-action 'none'"


class ApiError(Exception):
    def __init__(self,status,code,message):
        super().__init__(message)
        self.status=status;self.code=code;self.message=message


def digest(raw):return hashlib.sha256(raw).hexdigest()


def repo_id(root):
    return digest(os.path.normcase(str(Path(root).resolve(strict=True))).encode('utf-8'))


def server_id():return digest(Path(__file__).read_bytes())


def json_bytes(obj):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('utf-8')


def valid_parts(rel):
    if not isinstance(rel,str) or not rel or '\\' in rel or ':' in rel or '%' in rel or CONTROL.search(rel):
        return None
    parts=rel.split('/')
    for part in parts:
        if (not part or part.startswith('.') or part.endswith((' ',' .','.')) or RESERVED.match(part)
                or any(c in part for c in '<>"|?*')):
            return None
    if str(PurePosixPath(rel))!=rel:
        return None
    return tuple(parts)


def safe_component(path,*,allow_missing=False,hidden=False,directory=None):
    try: st=path.lstat()
    except FileNotFoundError:
        if allow_missing:return False
        raise ApiError(404,'not_found','Файл не найден.')
    except OSError as exc:raise ApiError(403,'unsafe_path','Недоступный локальный путь.') from exc
    attrs=getattr(st,'st_file_attributes',0)
    if stat.S_ISLNK(st.st_mode) or attrs & 0x400 or (not hidden and attrs & 0x2):
        raise ApiError(403,'unsafe_path','Скрытые файлы, ссылки и junction недоступны.')
    if directory is True and not stat.S_ISDIR(st.st_mode):raise ApiError(403,'unsafe_path','Ожидался каталог.')
    if directory is False and not stat.S_ISREG(st.st_mode):raise ApiError(403,'unsafe_path','Ожидался обычный файл.')
    return True


def check_root(root):
    # Reject reparse points along the complete supplied path, before resolving it.
    raw=Path(os.path.abspath(root))
    for ancestor in [*reversed(raw.parents),raw]:safe_component(ancestor,hidden=True,directory=True)
    return raw.resolve(strict=True)


def safe_path(root,rel,*,allow_missing_leaf=False,directory=False):
    parts=valid_parts(rel)
    if not parts:raise ApiError(403,'unsafe_path','Недопустимый путь.')
    safe_component(root,hidden=True,directory=True)
    path=root
    for part in parts[:-1]:
        path=path/part;safe_component(path,directory=True)
    path=path/parts[-1]
    exists=safe_component(path,allow_missing=allow_missing_leaf,directory=directory)
    if not path.resolve(strict=exists).is_relative_to(root):raise ApiError(403,'unsafe_path','Путь выходит за пределы проекта.')
    return path,exists


def decode_url_path(raw):
    if not raw.startswith('/') or raw.startswith('//') or INVALID_ESCAPE.search(raw):
        raise ApiError(400,'bad_path','Недопустимый URL.')
    try: decoded=unquote_to_bytes(raw).decode('utf-8','strict')
    except UnicodeError as exc:raise ApiError(400,'bad_path','Недопустимый URL.') from exc
    rel=decoded[1:]
    if not valid_parts(rel):raise ApiError(403,'unsafe_path','Недопустимый путь.')
    return rel


def safe_source_link(href):
    if not isinstance(href,str) or not href.startswith('../') or len(href)>10000:return None
    try:
        url=urlsplit(href)
        if url.scheme or url.netloc or url.query or INVALID_ESCAPE.search(url.path):return None
        rel=unquote_to_bytes(url.path[3:]).decode('utf-8','strict')
    except (ValueError,UnicodeError):return None
    return rel if valid_parts(rel) else None


def safe_guide_link(href):
    if not isinstance(href,str) or not href or href.startswith(('../','/','#')) or len(href)>10000:return None
    try:
        url=urlsplit(href)
        if url.scheme or url.netloc or url.query or INVALID_ESCAPE.search(url.path):return None
        rel=unquote_to_bytes(url.path).decode('utf-8','strict')
    except (ValueError,UnicodeError):return None
    return 'guide/'+rel if valid_parts(rel) else None


def catalog_links(root):
    path,_=safe_path(root,'guide/data/catalog.js')
    if path.stat().st_size>MAX_CATALOG:raise ApiError(500,'catalog_invalid','Каталог путеводителя слишком велик.')
    raw=path.read_bytes()
    if len(raw)>MAX_CATALOG:raise ApiError(500,'catalog_invalid','Каталог путеводителя слишком велик.')
    # Never evaluate generated JavaScript; only parse its single JSON assignment.
    try:
        text=raw.decode('utf-8-sig'); match=re.fullmatch(r'\s*(?:/\*[^*]*\*/\s*)?window\.OP22_GUIDE\s*=\s*(\{.*\})\s*;\s*',text,re.S)
        if not match:raise ValueError('catalog shape')
        data=json.loads(match[1]); entries=data['entries']
        if not isinstance(entries,list):raise ValueError('entries shape')
    except (UnicodeError,ValueError,KeyError,TypeError,RecursionError) as exc:
        raise ApiError(500,'catalog_invalid','Не удалось прочитать каталог путеводителя.') from exc
    links=set()
    for entry in entries:
        if not isinstance(entry,dict):continue
        for row in entry.get('links',[]):
            if isinstance(row,dict):
                rel=safe_source_link(row.get('href')) or safe_guide_link(row.get('href'))
                if rel:links.add(rel)
        for row in entry.get('paths',[]):
            if isinstance(row,dict) and row.get('scope')=='repo' and valid_parts(row.get('path')):links.add(row['path'])
        for row in entry.get('images',[]):
            if not isinstance(row,dict) or not isinstance(row.get('src'),str):continue
            try:
                url=urlsplit(row['src'])
                if url.scheme or url.netloc or url.query or url.fragment or INVALID_ESCAPE.search(url.path):continue
                rel=unquote_to_bytes(url.path).decode('utf-8','strict')
            except (ValueError,UnicodeError):continue
            if rel.startswith('previews/') and valid_parts(rel) and PurePosixPath(rel).suffix.lower() in IMAGE_TYPES:
                links.add('guide/'+rel)
    return links


def tracked_sources(root):
    try:
        raw=subprocess.check_output(['git','--no-optional-locks','-C',str(root),'ls-files','-z','--cached'],stderr=subprocess.DEVNULL,timeout=20)
        return raw.decode('utf-8','strict').split('\0')
    except (OSError,subprocess.SubprocessError,UnicodeError) as exc:
        raise ApiError(500,'git_unavailable','Не удалось получить список файлов репозитория.') from exc


def canonical_record(raw,filename=None):
    if not isinstance(raw,bytes) or not raw or len(raw)>MAX_JSON:
        raise ReportError('JSON отсутствует или превышает максимальный размер')
    parsed=parse_report_bytes(raw,filename)
    # Shared strict validator already rejected duplicate fields, nonfinite
    # values, deep invalid input and malformed attachments. Preserve original
    # authored strings/attachment Data URL, canonicalize only JSON formatting.
    try:
        record=json.loads(raw.decode('utf-8-sig')); canonical=json_bytes(record)
    except (UnicodeError,ValueError,TypeError,RecursionError) as exc:
        raise ReportError('Не удалось канонизировать JSON') from exc
    ident=parsed['id']
    if record.get('id')!=ident or not UR_ID.fullmatch(ident) or len(canonical)>MAX_JSON:
        raise ReportError('Неканонический ID или размер JSON')
    return ident,record,canonical


def bounded_read(path):
    if path.stat().st_size>MAX_JSON:raise ReportError('JSON превышает максимальный размер')
    with path.open('rb') as f:raw=f.read(MAX_JSON+1)
    if len(raw)>MAX_JSON:raise ReportError('JSON превышает максимальный размер')
    return raw


class RepoState:
    def __init__(self,root,*,tracked_paths=None):
        self.root=check_root(root)
        safe_path(self.root,'guide/index.html')
        self.repo_id=repo_id(self.root);self.server_id=server_id()
        self.token=secrets.token_urlsafe(32);self.write_lock=threading.Lock()
        self._fixture_tracked=None if tracked_paths is None else tuple(tracked_paths)
        self._source_lock=threading.Lock()
        self._catalog_fingerprint=None;self._catalog_allowed=set()
        self.refresh_catalog()
        # Fail before listening if the real checkout is not a readable Git repo.
        if self._fixture_tracked is None:tracked_sources(self.root)

    def refresh_catalog(self):
        path,_=safe_path(self.root,'guide/data/catalog.js');st=path.stat()
        stamp=(st.st_mtime_ns,st.st_size)
        if stamp!=self._catalog_fingerprint:
            links=catalog_links(self.root)
            self._catalog_allowed={p.casefold() for p in links}
            self._catalog_fingerprint=stamp

    def source_path(self,rel):
        # The helper can outlive a branch checkout or guide rebuild. Re-read
        # the current Git index (no optional locks) for each source navigation;
        # refresh the catalog whenever its file fingerprint changes.
        with self._source_lock:
            self.refresh_catalog()
            tracked=tracked_sources(self.root) if self._fixture_tracked is None else self._fixture_tracked
            key=rel.casefold(); matches={p for p in tracked if valid_parts(p) and p.casefold()==key}
            if len(matches)==1:
                actual=next(iter(matches))
                if key in self._catalog_allowed or actual.startswith(GRAPH_PREFIXES) or actual in GRAPH_EXECUTABLE:return actual
                return None
            # Only one documented restored, untracked data shard is accepted.
            # Its tracked MANIFEST and packed part(s) must match disk SHA/size.
            if not matches and rel==RESTORED_GRAPH_ASSET and self.verify_restored_graph(set(tracked)):
                return RESTORED_GRAPH_ASSET
            return None

    def verify_restored_graph(self,tracked):
        if 'MANIFEST.json' not in tracked or RESTORED_GRAPH_HTML not in tracked:return False
        def matches_file(rel,size,expected,max_size):
            if type(size) is not int or not 0<size<=max_size or not isinstance(expected,str) or not re.fullmatch(r'[0-9a-f]{64}',expected):return False
            path,_=safe_path(self.root,rel)
            if path.stat().st_size!=size:return False
            h=hashlib.sha256();count=0
            with path.open('rb') as f:
                while True:
                    block=f.read(1024*1024)
                    if not block:break
                    count+=len(block)
                    if count>size:return False
                    h.update(block)
            return count==size and h.hexdigest()==expected
        try:
            manifest,_=safe_path(self.root,'MANIFEST.json')
            if manifest.stat().st_size>4*1024*1024:return False
            obj=json.loads(manifest.read_text('utf-8-sig'))
            rows=[row for row in obj['files'] if isinstance(row,dict) and row.get('path')==RESTORED_GRAPH_ASSET]
            if len(rows)!=1:return False
            row=rows[0];parts=row.get('parts')
            # This exact documented archive has one tracked gzip part. Prove
            # not only both hashes, but decompressed bytes equal the manifest.
            if not isinstance(parts,list) or len(parts)!=1:return False
            part=parts[0];path=part['file']
            if path!='packed/graphify-out/graph-detail-data.js.gz.part000' or path not in tracked:return False
            if not matches_file(path,part['size'],part['sha256'],128*1024*1024):return False
            if not matches_file(RESTORED_GRAPH_ASSET,row['size'],row['sha256'],256*1024*1024):return False
            packed,_=safe_path(self.root,path);h=hashlib.sha256();count=0
            with gzip.open(packed,'rb') as f:
                while True:
                    block=f.read(1024*1024)
                    if not block:break
                    count+=len(block)
                    if count>row['size']:return False
                    h.update(block)
            return count==row['size'] and h.hexdigest()==row['sha256']
        except (ApiError,OSError,EOFError,ValueError,KeyError,TypeError,RecursionError):return False

    def health(self):return {'ok':True,'service':SERVICE,'repoId':self.repo_id,'serverId':self.server_id}

    def report_dir(self,create=False):
        path,exists=safe_path(self.root,'guide/user-reports',allow_missing_leaf=True,directory=True)
        if not exists and create:
            try:path.mkdir()
            except FileExistsError:pass
            path,exists=safe_path(self.root,'guide/user-reports',directory=True)
        return path if exists else None

    def report_path(self,ident,*,allow_missing=False):
        if not isinstance(ident,str) or not UR_ID.fullmatch(ident):raise ApiError(400,'invalid_id','Некорректный ID отчёта.')
        return safe_path(self.root,'guide/user-reports/'+ident+'.json',allow_missing_leaf=allow_missing)

    def existing(self,ident,canonical):
        path,_=self.report_path(ident)
        try:
            raw=bounded_read(path);_,_,previous=canonical_record(raw,path.name)
        except (OSError,ReportError,ApiError) as exc:
            raise ApiError(409,'report_conflict','Такой ID уже существует, запись не перезаписана.') from exc
        if previous!=canonical:
            raise ApiError(409,'report_conflict','Такой ID уже существует с другим содержимым. Запись не перезаписана.')
        return 200,self.ack(ident,raw)

    @staticmethod
    def ack(ident,raw):
        return {'ok':True,'id':ident,'path':'guide/user-reports/'+ident+'.json','sha256':digest(raw)}

    def save(self,raw):
        try:ident,_,canonical=canonical_record(raw)
        except ReportError as exc:raise ApiError(400,'invalid_report','Некорректная запись: '+str(exc)[:240]) from exc
        with self.write_lock:
            directory=self.report_dir(create=True)
            target,exists=self.report_path(ident,allow_missing=True)
            if exists:return self.existing(ident,canonical)
            # Temp in same safe filesystem directory, fsync before atomic
            # no-clobber publication. Never use replace() on a user report.
            fd,temp_name=tempfile.mkstemp(prefix='.op22-report-',suffix='.tmp',dir=directory)
            temp=Path(temp_name)
            try:
                with os.fdopen(fd,'wb') as f:
                    f.write(canonical);f.flush();os.fsync(f.fileno())
                if temp.read_bytes()!=canonical:raise ApiError(500,'write_failed','Не удалось проверить временную запись.')
                target,exists=self.report_path(ident,allow_missing=True)
                if exists:return self.existing(ident,canonical)
                try:
                    if os.name=='nt':os.rename(temp,target) # Windows fails if destination exists
                    else:os.link(temp,target) # POSIX rename could overwrite, link cannot
                except FileExistsError:return self.existing(ident,canonical)
                target,_=self.report_path(ident)
                actual=bounded_read(target)
                if actual!=canonical:raise ApiError(500,'write_failed','Запись появилась, но её содержимое изменилось. Ничего не перезаписано.')
                return 201,self.ack(ident,actual)
            except OSError as exc:
                raise ApiError(500,'write_failed','Не удалось сохранить файл проекта. Проверьте права доступа.') from exc
            finally:
                # This exact temporary filename was created by this request.
                try:temp.unlink(missing_ok=True)
                except OSError:pass

    def list_reports(self,cursor):
        with self.write_lock:
            directory=self.report_dir(create=False)
            if directory is None:return json_bytes({'ok':True,'reports':[],'truncated':False,'nextCursor':None,'warningCount':0})
            files=sorted(p.name[:-5] for p in directory.iterdir() if p.name.endswith('.json') and UR_ID.fullmatch(p.name[:-5]) and p.name[:-5]>(cursor or ''))
            rows=[];total=512;last=cursor;warnings=0;truncated=False
            for i,ident in enumerate(files):
                if len(rows)>=MAX_PAGE_RECORDS:
                    truncated=True;break
                try:
                    path,_=self.report_path(ident);raw=bounded_read(path);actual,record,_=canonical_record(raw,path.name)
                    if actual!=ident:raise ReportError('ID mismatch')
                    row=json_bytes({'record':record,'sha256':digest(raw),'path':'guide/user-reports/'+ident+'.json'}).rstrip(b'\n')
                except (OSError,ReportError,ApiError):
                    warnings+=1;continue
                if total+len(row)+1>MAX_PAGE_BYTES:
                    if not rows:raise ApiError(500,'page_limit','Запись не помещается в лимит ответа.')
                    truncated=True;break
                rows.append(row);total+=len(row)+1;last=ident
            tail=json_bytes({'truncated':truncated,'nextCursor':last if truncated else None,'warningCount':warnings})
            response=b'{"ok":true,"reports":['+b','.join(rows)+b'],'+tail[1:]
            if len(response)>MAX_PAGE_BYTES:raise ApiError(500,'page_limit','Превышен лимит ответа.')
            return response

    def get_static(self,rel):
        if rel.startswith('guide/'):
            suffix=PurePosixPath(rel).suffix.lower()
            permitted=rel in GUIDE_PUBLIC
            if not permitted and rel.startswith('guide/user-reports/'):
                name=rel.rsplit('/',1)[1]
                permitted=rel.count('/')==2 and name.endswith('.json') and bool(UR_ID.fullmatch(name[:-5]))
            elif not permitted and suffix in (TEXT_SUFFIXES | set(IMAGE_TYPES)):
                with self._source_lock:
                    self.refresh_catalog();permitted=rel.casefold() in self._catalog_allowed
            if not permitted:raise ApiError(404,'not_found','Файл недоступен.')
        else:
            actual=self.source_path(rel)
            if not actual:raise ApiError(404,'not_found','Файл не входит в разрешённые ссылки проекта.')
            rel=actual
        path,_=safe_path(self.root,rel)
        return path,rel


class GuideServer(ThreadingHTTPServer):
    daemon_threads=True
    allow_reuse_address=False
    def __init__(self,port,state):
        self.state=state;self.last_activity=time.monotonic()
        super().__init__(('127.0.0.1',port),GuideHandler)
        self.timeout=.5
        self.expected_host='127.0.0.1:'+str(self.server_port)
        self.origin='http://'+self.expected_host
    def process_request(self,request,client_address):
        self.last_activity=time.monotonic()
        super().process_request(request,client_address)
    def get_request(self):
        request,addr=super().get_request();request.settimeout(READ_TIMEOUT);return request,addr


class GuideHandler(BaseHTTPRequestHandler):
    protocol_version='HTTP/1.0'
    server_version='OP22Guide/1'
    sys_version=''
    def log_message(self,*args):pass

    def one_header(self,name):
        values=self.headers.get_all(name,[])
        if len(values)>1:raise ApiError(400,'duplicate_header','Повторяющийся заголовок запроса.')
        return values[0] if values else None

    def guard(self,*,post=False,token=False):
        if self.client_address[0]!='127.0.0.1' or self.one_header('Host')!=self.server.expected_host:
            raise ApiError(403,'host_denied','Запрос должен быть адресован локальному путеводителю.')
        origin=self.one_header('Origin')
        if (post and origin!=self.server.origin) or (origin is not None and origin!=self.server.origin):
            raise ApiError(403,'origin_denied','Источник запроса не совпадает с путеводителем.')
        site=self.one_header('Sec-Fetch-Site')
        if site not in (None,'same-origin','none'):
            raise ApiError(403,'origin_denied','Запрос открыт не из локального путеводителя.')
        if token:
            key=self.one_header('X-OP22-Token')
            if key is None or len(key)>128 or not hmac.compare_digest(key.encode('utf-8'),self.server.state.token.encode('ascii')):
                raise ApiError(403,'token_denied','Сеанс сохранения истёк. Обновите страницу.')

    def target(self):
        # BaseHTTPRequestHandler normalizes // prefix in some Python versions;
        # check the original request target as well, so network-path form fails.
        bits=self.requestline.split()
        if len(bits)<2 or not bits[1].startswith('/') or bits[1].startswith('//'):
            raise ApiError(400,'bad_path','Недопустимый URL.')
        try:url=urlsplit(bits[1])
        except ValueError as exc:raise ApiError(400,'bad_path','Недопустимый URL.') from exc
        if url.scheme or url.netloc or url.fragment:raise ApiError(400,'bad_path','Недопустимый URL.')
        return url

    def send_common(self,status,mime,length,*,csp=STATIC_CSP,extra=None):
        self.send_response(status)
        self.send_header('Content-Type',mime);self.send_header('Content-Length',str(length))
        self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff')
        self.send_header('Referrer-Policy','no-referrer');self.send_header('X-Frame-Options','DENY')
        self.send_header('Cross-Origin-Resource-Policy','same-origin')
        self.send_header('Content-Security-Policy',csp);self.send_header('Connection','close')
        if extra:
            for k,v in extra.items():self.send_header(k,v)
        self.end_headers();self.close_connection=True

    def send_json(self,status,payload,head=False):
        data=payload if isinstance(payload,bytes) else json_bytes(payload)
        self.send_common(status,'application/json; charset=utf-8',len(data))
        if not head:self.wfile.write(data)

    def fail(self,exc,head=False):
        try:self.send_json(exc.status,{'ok':False,'error':exc.code,'message':exc.message},head)
        except (OSError,ConnectionError):pass

    def handle_get(self,head=False):
        self.guard();url=self.target(); path=url.path;state=self.server.state
        if path=='/api/session':
            if url.query or head:raise ApiError(400,'bad_request','Недопустимый запрос сеанса.')
            self.send_json(200,{'ok':True,'token':state.token,'repoRoot':str(state.root)});return
        if path=='/api/health':
            if url.query:raise ApiError(400,'bad_request','Недопустимый запрос.')
            self.send_json(200,state.health(),head);return
        if path=='/api/user-reports':
            self.guard(token=True)
            if head:raise ApiError(405,'method_denied','Недопустимый метод.')
            if len(url.query)>128:raise ApiError(400,'bad_cursor','Некорректный курсор.')
            try:pairs=parse_qsl(url.query,keep_blank_values=True,strict_parsing=True,max_num_fields=1) if url.query else []
            except ValueError as exc:raise ApiError(400,'bad_cursor','Некорректный курсор.') from exc
            if pairs and (pairs[0][0]!='cursor' or not UR_ID.fullmatch(pairs[0][1])):raise ApiError(400,'bad_cursor','Некорректный курсор.')
            self.send_json(200,state.list_reports(pairs[0][1] if pairs else None));return
        if path=='/':
            if url.query:raise ApiError(400,'bad_request','Недопустимый запрос.')
            self.send_common(302,'text/plain; charset=utf-8',0,extra={'Location':'/guide/index.html'});return
        if path.startswith('/api/'):raise ApiError(404,'not_found','Неизвестный endpoint.')
        # Query strings only permitted for conventional static cache busters;
        # they never choose a path or change response content.
        rel=decode_url_path(path);file,rel=state.get_static(rel);self.serve_file(file,rel,head)

    def serve_file(self,file,rel,head):
        suffix=file.suffix.lower();extra={};csp=STATIC_CSP
        if rel=='guide/index.html':mime='text/html; charset=utf-8';csp=GUIDE_CSP
        elif rel in GUIDE_EXECUTABLE and suffix=='.js':mime='text/javascript; charset=utf-8'
        elif rel in GRAPH_EXECUTABLE and suffix=='.html':mime='text/html; charset=utf-8';csp=GRAPH_CSP
        elif rel in GRAPH_EXECUTABLE and suffix=='.js':mime='text/javascript; charset=utf-8'
        elif rel.startswith('guide/') and suffix=='.css':mime='text/css; charset=utf-8'
        elif rel.startswith('guide/') and suffix=='.svg':mime='image/svg+xml'
        elif suffix in IMAGE_TYPES:mime=IMAGE_TYPES[suffix]
        elif suffix=='.json':mime='application/json; charset=utf-8'
        elif suffix in TEXT_SUFFIXES or suffix in ('.html','.htm','.css','.svg'):mime='text/plain; charset=utf-8'
        elif suffix in ('.woff','.woff2') and rel.startswith('guide/'):mime='font/'+suffix[1:]
        else:
            mime='application/octet-stream';extra['Content-Disposition']="attachment; filename*=UTF-8''"+quote(file.name,safe='')
        # No directory listing; every path is an already validated regular file.
        try:
            with file.open('rb') as f:
                size=os.fstat(f.fileno()).st_size
                self.send_common(200,mime,size,csp=csp,extra=extra)
                if not head:shutil.copyfileobj(f,self.wfile,length=128*1024)
        except (BrokenPipeError,ConnectionResetError,socket.timeout):pass

    def get_or_head(self,head=False):
        try:self.handle_get(head)
        except ApiError as exc:self.fail(exc,head)
        except (BrokenPipeError,ConnectionResetError,socket.timeout):pass
        except (OSError,ValueError,TypeError,RecursionError):self.fail(ApiError(500,'read_failed','Не удалось прочитать локальный файл.'),head)
        finally:self.server.last_activity=time.monotonic()
    def do_GET(self):self.get_or_head()
    def do_HEAD(self):self.get_or_head(True)

    def do_POST(self):
        try:
            self.guard(post=True,token=True);url=self.target()
            if url.path!='/api/user-reports' or url.query:raise ApiError(404,'not_found','Неизвестный endpoint.')
            if self.one_header('Transfer-Encoding') is not None or self.one_header('Expect') is not None:
                raise ApiError(400,'bad_framing','Неподдерживаемый способ передачи запроса.')
            ctype=self.one_header('Content-Type') or ''
            if not re.fullmatch(r'application/json(?:\s*;\s*charset\s*=\s*(?:utf-8|"utf-8"))?',ctype,re.I):
                raise ApiError(415,'bad_type','Ожидается UTF-8 application/json.')
            length=self.one_header('Content-Length')
            if length is None or not re.fullmatch(r'[0-9]{1,10}',length):raise ApiError(411,'bad_length','Нужно указать размер JSON.')
            length=int(length)
            if not 0<length<=MAX_JSON:raise ApiError(413,'too_large','JSON превышает предел размера.')
            # Bound whole body time, not just individual socket reads.
            deadline=time.monotonic()+READ_TIMEOUT
            pieces=[];remaining=length
            while remaining:
                left=deadline-time.monotonic()
                if left<=0:raise ApiError(408,'timeout','Передача JSON заняла слишком много времени.')
                self.connection.settimeout(left)
                piece=self.rfile.read1(min(128*1024,remaining))
                if not piece:raise ApiError(400,'short_body','Запрос оборвался до полного получения JSON.')
                pieces.append(piece);remaining-=len(piece)
            self.connection.settimeout(READ_TIMEOUT)
            data=b''.join(pieces)
            status,payload=self.server.state.save(data);self.send_json(status,payload)
        except ApiError as exc:self.fail(exc)
        except (socket.timeout,TimeoutError):self.fail(ApiError(408,'timeout','Передача JSON заняла слишком много времени.'))
        except (BrokenPipeError,ConnectionResetError):pass
        except (OSError,ValueError,TypeError,RecursionError):self.fail(ApiError(500,'write_failed','Не удалось сохранить запись проекта.'))
        finally:self.server.last_activity=time.monotonic()

    def deny(self):
        try:self.guard();raise ApiError(405,'method_denied','Метод не поддерживается.')
        except ApiError as exc:self.fail(exc)
    do_OPTIONS=do_PUT=do_PATCH=do_DELETE=do_TRACE=do_CONNECT=deny


def make_server(root,port=0,*,tracked_paths=None):
    if not isinstance(port,int) or not 0<=port<=65535:raise ValueError('Invalid port')
    return GuideServer(port,RepoState(root,tracked_paths=tracked_paths))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo-root',required=True,type=Path)
    p.add_argument('--port',required=True,type=int,help='launcher-selected loopback port (0 selects free port)')
    p.add_argument('--idle-seconds',type=int,default=1800,help='stop after idle time; minimum 1s')
    args=p.parse_args()
    if args.idle_seconds<1:p.error('--idle-seconds must be positive')
    try:
        with make_server(args.repo_root,args.port) as server:
            print('OP-2.2 guide: '+server.origin+'/guide/index.html',flush=True)
            while time.monotonic()-server.last_activity<args.idle_seconds:
                server.handle_request()
    except KeyboardInterrupt:pass
    except (ApiError,OSError,ValueError) as exc:p.exit(1,'Guide server: '+str(exc)+'\n')


if __name__=='__main__':main()
