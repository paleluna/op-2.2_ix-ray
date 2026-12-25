"""Passive, local IX-Ray process/log monitor. No game launch, injection, state writes or upload."""
from __future__ import annotations

import argparse
import base64
import csv
import ctypes as C
from ctypes import wintypes as W
from collections import Counter, deque
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import time
import uuid

UTC = timezone.utc
FILETIME_EPOCH = 116444736000000000
READ_BUDGET = 512 * 1024
MAX_LINE = 64 * 1024
LOG_RE = re.compile(r"^ixray-\d{4}\.\d{2}\.\d{2}-\d{2}\.\d{2}\.\d{2}-.+\.log$", re.I)
DUMP_RE = re.compile(r"^(ixray|xray)[_-].+\.(?:mdmp|dmp|txt)$", re.I)
PATTERNS = [
    ("authored_abort", re.compile(r"^\s*!\s*Unknown command:\s*crash\s*$", re.I)),
    ("fixture_probe", re.compile(r"\bOP22\b.*\b(?:INCONCLUSIVE|PARTIAL|BLOCKED|FIXTURE_ERROR|DIAG_ERROR)\b",re.I)),
    ("fatal", re.compile(r"FATAL ERROR|unhandled (?:exception|signal)|access violation|assertion failed|exception code|Crash window suppressed", re.I)),
    ("lua", re.compile(r"(?:\[LUA\]\s*Error:|\b(?:LUA error|script runtime error|Lua runtime error|Lua stack trace|script error|attempt to (?:call|index|perform arithmetic on|concatenate).{0,180}(?:nil|value)|invalid UTF-8 code|bad argument #\d+|stack overflow)\b)", re.I)),
    ("stack", re.compile(r"\bstack traceback:|\bstack trace:|^\s*(?:\[error\]\s*)?(?:Expression\s*:|Function\s*:|File\s*:|Line\s*:|Description\s*:|Arguments\s*:)|\b(?:xrGame|xrEngine|xrCore|xrUI|xrRender_[A-Z0-9]+)\.dll[!+]", re.I)),
    ("resource", re.compile(r"\b(?:out of memory|bad_alloc|D3DERR(?:_[A-Z0-9_]+)?|DXGI_ERROR(?:_[A-Z0-9_]+)?|E_OUTOFMEMORY|allocation fail(?:ed|ure)?|(?:cannot|can.t|failed to|unable to)\s+(?:allocate|load|open|create).{0,100}(?:texture|shader|sound|mesh|resource|memory|buffer)|(?:texture|shader|resource|buffer).{0,80}(?:failed|not found|overflow|error)|device (?:removed|lost))\b", re.I)),
    ("error", re.compile(r"(?:^\s*(?:!|\[error\])\s*(?:ERROR\b|[\w ]{0,45}error:)|\bMiniDump.*failed\b|\[error\]|^\s*!.*\b(?:error|failed|cannot|can.t)\b)", re.I)),
    ("save_load", re.compile(r"\b(?:objects are successfully (?:saved|loaded)|Game .+ is successfully saved to file|Loading saved game|Loading game|Saving game|saved game version mismatch|game loaded)\b", re.I)),
    ("level", re.compile(r"\b(?:net_start_client3: level_id|level_name\[|Loading level|Level .+ loaded|loading time|level transition|level change)\b", re.I)),
    ("native_stats", re.compile(r"RM_Dump:|\b(?:memory usage|texture memory|allocated memory|memory economy|economy: strings|resources memory|render resources|[A-Za-z]+_memory_stats|OP22.*(?:memory|resource|object_count))\b", re.I)),
]
FIELDS = ["utc","local","elapsed_s","pid","private_bytes","working_set_bytes","peak_working_set_bytes",
          "pagefile_usage_bytes","handles","threads","page_fault_count","cpu_time_s",
          "cpu_percent_one_core","cpu_percent_machine","private_delta_bytes","working_set_delta_bytes","authored_abort_count","authored_abort_since_last_sample","latest_log","latest_log_offset"]

def utc_now(): return datetime.now(UTC)
def iso(t=None): return (t or utc_now()).isoformat(timespec="milliseconds")
def sha(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""): h.update(chunk)
    return h.hexdigest()
def same_path(a,b): return os.path.normcase(os.path.realpath(a)) == os.path.normcase(os.path.realpath(b))
def write_json(path, obj):
    tmp = path.with_name(path.name+".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    os.replace(tmp,path)
def birth(st): return getattr(st,"st_birthtime",st.st_ctime)
def decode_line(b):
    try: return b.decode("utf-8"),"utf-8"
    except UnicodeDecodeError: return b.decode("cp1251",errors="backslashreplace"),"cp1251-fallback"

def parse_fsgame(engine: Path, fs: Path):
    engine=engine.resolve(strict=True); fs=fs.resolve(strict=True)
    if engine.name.lower()!="xrengine.exe" or not same_path(engine.parent.parent,fs.parent):
        raise ValueError("engine must be exact xrEngine.exe in DEV bin; fsgame must be in same DEV root")
    if not engine.parent.name.lower().startswith("bin_ixray_"):
        raise ValueError("require isolated DEV bin_ixray_*; original/reference game is excluded")
    text=fs.read_text(encoding="utf-8-sig",errors="strict")
    def columns(name):
        hits=[]
        for line in text.splitlines():
            if "=" not in line or line.lstrip().startswith(";"): continue
            key,tail=line.split("=",1)
            if key.strip().lower()==name: hits.append([x.strip() for x in tail.split("|")])
        if len(hits)!=1: raise ValueError("missing/ambiguous fsgame mapping "+name)
        return hits[0]
    app=columns("$app_data_root$")
    if len(app)<3: raise ValueError("invalid app_data_root mapping")
    alias=app[2].rstrip("\\/")
    if not re.fullmatch(r"_appdata_ixray_[A-Za-z0-9_.-]+",alias) or len(app)>3 and app[3]:
        raise ValueError("only a direct isolated _appdata_ixray_* alias is supported")
    logs=columns("$logs$")
    if len(logs)<4 or logs[2].lower()!="$app_data_root$" or logs[3].rstrip("\\/").lower()!="logs":
        raise ValueError("only exact $logs$ = $app_data_root$ | logs mapping supported")
    appdir=(fs.parent/alias).resolve(); logsdir=(appdir/"logs").resolve()
    if not same_path(appdir.parent,fs.parent) or not same_path(logsdir.parent,appdir):
        raise ValueError("appdata/logs resolved outside exact DEV profile")
    return engine,fs,appdir,logsdir

class PROCESS_MEMORY_COUNTERS_EX(C.Structure):
    _fields_=[("cb",W.DWORD),("PageFaultCount",W.DWORD)]+[(s,C.c_size_t) for s in (
        "PeakWorkingSetSize","WorkingSetSize","QuotaPeakPagedPoolUsage","QuotaPagedPoolUsage",
        "QuotaPeakNonPagedPoolUsage","QuotaNonPagedPoolUsage","PagefileUsage","PeakPagefileUsage","PrivateUsage")]
class THREADENTRY32(C.Structure):
    _fields_=[("dwSize",W.DWORD),("cntUsage",W.DWORD),("th32ThreadID",W.DWORD),("th32OwnerProcessID",W.DWORD),
              ("tpBasePri",W.LONG),("tpDeltaPri",W.LONG),("dwFlags",W.DWORD)]

class PROCESSENTRY32W(C.Structure):
    _fields_=[("dwSize",W.DWORD),("cntUsage",W.DWORD),("th32ProcessID",W.DWORD),
              ("th32DefaultHeapID",C.c_size_t),("th32ModuleID",W.DWORD),("cntThreads",W.DWORD),
              ("th32ParentProcessID",W.DWORD),("pcPriClassBase",W.LONG),("dwFlags",W.DWORD),("szExeFile",W.WCHAR*260)]
class UNICODE_STRING(C.Structure):
    _fields_=[("Length",W.USHORT),("MaximumLength",W.USHORT),("Buffer",C.c_void_p)]

def win_error(): return C.WinError(C.get_last_error())
def ft_value(t): return (int(t.dwHighDateTime)<<32)|int(t.dwLowDateTime)
class WinProcess:
    def __init__(self,pid):
        if os.name!="nt": raise RuntimeError("Windows only")
        self.pid=pid; self.k=C.WinDLL("kernel32",use_last_error=True); self.p=C.WinDLL("psapi",use_last_error=True)
        def bind(lib,n,restype,*args):
            f=getattr(lib,n); f.restype=restype; f.argtypes=list(args); return f
        self.open=bind(self.k,"OpenProcess",W.HANDLE,W.DWORD,W.BOOL,W.DWORD)
        self.close_handle=bind(self.k,"CloseHandle",W.BOOL,W.HANDLE)
        self.query=bind(self.k,"QueryFullProcessImageNameW",W.BOOL,W.HANDLE,W.DWORD,W.LPWSTR,C.POINTER(W.DWORD))
        self.wait=bind(self.k,"WaitForSingleObject",W.DWORD,W.HANDLE,W.DWORD)
        self.times=bind(self.k,"GetProcessTimes",W.BOOL,W.HANDLE,*([C.POINTER(W.FILETIME)]*4))
        self.mem=bind(self.p,"GetProcessMemoryInfo",W.BOOL,W.HANDLE,C.POINTER(PROCESS_MEMORY_COUNTERS_EX),W.DWORD)
        self.handles=bind(self.k,"GetProcessHandleCount",W.BOOL,W.HANDLE,C.POINTER(W.DWORD))
        self.exit_code=bind(self.k,"GetExitCodeProcess",W.BOOL,W.HANDLE,C.POINTER(W.DWORD))
        self.snapshot=bind(self.k,"CreateToolhelp32Snapshot",W.HANDLE,W.DWORD,W.DWORD)
        self.first=bind(self.k,"Thread32First",W.BOOL,W.HANDLE,C.POINTER(THREADENTRY32))
        self.next=bind(self.k,"Thread32Next",W.BOOL,W.HANDLE,C.POINTER(THREADENTRY32))
        self.process_first=bind(self.k,"Process32FirstW",W.BOOL,W.HANDLE,C.POINTER(PROCESSENTRY32W))
        self.process_next=bind(self.k,"Process32NextW",W.BOOL,W.HANDLE,C.POINTER(PROCESSENTRY32W))
        self.nt=C.WinDLL("ntdll",use_last_error=True)
        self.nt_query=bind(self.nt,"NtQueryInformationProcess",W.LONG,W.HANDLE,W.DWORD,W.LPVOID,W.ULONG,C.POINTER(W.ULONG))
        # Query-limited + synchronize, never VM write/read, debug access or termination.
        self.h=self.open(0x1000|0x00100000,False,pid)
        if not self.h: raise win_error()
        try:
            b=C.create_unicode_buffer(32768); n=W.DWORD(len(b))
            if not self.query(self.h,0,b,C.byref(n)): raise win_error()
            self.path=Path(b.value)
            self.created,self.cpu=self.process_times()
        except BaseException: self.close(); raise
    def close(self):
        if self.h: self.close_handle(self.h); self.h=None
    def alive(self):
        state=self.wait(self.h,0)
        if state==0: return False
        if state==258: return True
        raise win_error()
    def process_times(self):
        vals=[W.FILETIME() for _ in range(4)]
        if not self.times(self.h,*[C.byref(v) for v in vals]): raise win_error()
        return (ft_value(vals[0])-FILETIME_EPOCH)/10000000,(ft_value(vals[2])+ft_value(vals[3]))/10000000
    def thread_count(self):
        snap=self.snapshot(0x4,0)
        if snap in (None,C.c_void_p(-1).value): raise win_error()
        try:
            e=THREADENTRY32(); e.dwSize=C.sizeof(e)
            if not self.first(snap,C.byref(e)): raise win_error()
            n=0
            while True:
                if e.th32OwnerProcessID==self.pid: n+=1
                e.dwSize=C.sizeof(e)
                if not self.next(snap,C.byref(e)):
                    if C.get_last_error()!=18: raise win_error()
                    break
            return n
        finally: self.close_handle(snap)
    def game_pids(self):
        snap=self.snapshot(0x2,0)
        if snap in (None,C.c_void_p(-1).value): raise win_error()
        try:
            e=PROCESSENTRY32W();e.dwSize=C.sizeof(e)
            if not self.process_first(snap,C.byref(e)): raise win_error()
            ids=[]
            while True:
                if e.szExeFile.lower()=="xrengine.exe": ids.append(int(e.th32ProcessID))
                e.dwSize=C.sizeof(e)
                if not self.process_next(snap,C.byref(e)):
                    if C.get_last_error()!=18: raise win_error()
                    break
            return sorted(ids)
        finally: self.close_handle(snap)
    def command_line(self):
        # Windows native ProcessCommandLineInformation (60), query-only same held PID handle.
        # API can be unavailable on another Windows build. Fail closed, never use VM_READ.
        needed=W.ULONG()
        status=self.nt_query(self.h,60,None,0,C.byref(needed))
        if (status&0xffffffff) not in (0xC0000004,0xC0000023,0x80000005) or not C.sizeof(UNICODE_STRING)<=needed.value<=1024*1024:
            raise OSError(f"native command-line size query refused 0x{status&0xffffffff:08x}, bytes={needed.value}")
        raw=C.create_string_buffer(needed.value)
        status=self.nt_query(self.h,60,raw,len(raw),C.byref(needed))
        if status!=0: raise OSError(f"native command-line query refused 0x{status&0xffffffff:08x}")
        v=UNICODE_STRING.from_buffer_copy(raw)
        lo=C.addressof(raw); hi=lo+len(raw)
        if not v.Buffer or v.Length%2 or not (lo+C.sizeof(UNICODE_STRING)<=v.Buffer<=hi and 0<v.Length<=v.MaximumLength and v.Buffer+v.MaximumLength<=hi):
            raise ValueError("invalid native command-line bounds")
        line=C.wstring_at(v.Buffer,v.Length//2)
        if "\x00" in line: raise ValueError("embedded NUL in native command line")
        return line
    def sample(self):
        m=PROCESS_MEMORY_COUNTERS_EX(); m.cb=C.sizeof(m); h=W.DWORD()
        if not self.mem(self.h,C.byref(m),m.cb): raise win_error()
        if not self.handles(self.h,C.byref(h)): raise win_error()
        _,cpu=self.process_times()
        # Thread count snapshot can briefly fail; other counters remain valid.
        try: threads=self.thread_count()
        except OSError: threads=None
        return dict(private_bytes=m.PrivateUsage,working_set_bytes=m.WorkingSetSize,
                    peak_working_set_bytes=m.PeakWorkingSetSize,pagefile_usage_bytes=m.PagefileUsage,
                    handles=h.value,threads=threads,page_fault_count=m.PageFaultCount,cpu_time_s=round(cpu,6))
    def code(self):
        n=W.DWORD()
        if not self.exit_code(self.h,C.byref(n)): return None
        return n.value

def native_argv(line):
    shell=C.WinDLL("shell32",use_last_error=True); k=C.WinDLL("kernel32",use_last_error=True)
    shell.CommandLineToArgvW.argtypes=[W.LPCWSTR,C.POINTER(C.c_int)]; shell.CommandLineToArgvW.restype=C.POINTER(W.LPWSTR)
    k.LocalFree.argtypes=[W.HLOCAL]; k.LocalFree.restype=W.HLOCAL
    n=C.c_int(); argv=shell.CommandLineToArgvW(line,C.byref(n))
    if not argv: raise win_error()
    try: return [argv[i] for i in range(n.value)]
    finally: k.LocalFree(C.cast(argv,W.HLOCAL))

def parse_fsltx_arg(values):
    if any(v.lower() in ("-overlaypath","-nolog") for v in values):
        raise ValueError("actual -overlaypath/-nolog prevents exact isolated log binding")
    inds=[i for i,v in enumerate(values) if v.lower()=="-fsltx"]
    if len(inds)!=1 or inds[0]+1>=len(values): raise ValueError("require exactly one explicit -fsltx in actual game command")
    return Path(values[inds[0]+1])
def query_commandline(proc,fs):
    if proc.game_pids()!=[proc.pid]: raise ValueError("exactly one xrEngine process required to avoid log ambiguity")
    arg=parse_fsltx_arg(native_argv(proc.command_line()))
    if not (same_path(arg,fs) if arg.is_absolute() else arg.name.lower()==fs.name.lower() and arg.parent==Path(".")):
        raise ValueError("actual process -fsltx differs from requested exact fsgame")
    # Keep only verified config argument; avoid persisting unrelated command-line text.
    return str(arg)

class EventLog:
    def __init__(self,out):
        self.out=out; self.f=(out/"events.jsonl").open("x",encoding="utf-8",newline="\n"); self.count=Counter();self.authored_first=None;self.authored_last=None
    def event(self,kind,**values):
        self.count[kind]+=1;stamp=iso()
        if kind=="authored_abort":
            observed={"utc_observed":stamp,"path":values.get("path"),"byte_offset":values.get("byte_offset"),"line":values.get("line")}
            if self.authored_first is None:self.authored_first=observed
            self.authored_last=observed
        self.f.write(json.dumps({"utc":stamp,"category":kind,**values},ensure_ascii=False)+"\n"); self.f.flush()
    def close(self): self.f.close()

class LogTail:
    def __init__(self,path,events):
        self.path=path; self.events=events; self.offset=0; self.pending=b""; self.identity=None
        self.context=deque(maxlen=3); self.after=0
    def consume_line(self,line,offset):
        text,enc=decode_line(line.rstrip(b"\r")); kinds=[k for k,p in PATTERNS if p.search(text)]
        payload={"path":str(self.path),"byte_offset":offset,"line":text,"encoding":enc}
        if kinds:
            if any(k in {"fatal","lua","stack","resource","error","authored_abort","fixture_probe"} for k in kinds):
                payload["raw_base64"]=base64.b64encode(line).decode("ascii"); payload["preceding"]=list(self.context); self.after=max(self.after,12)
            self.events.event(kinds[0],tags=kinds,**payload)
        elif self.after>0:
            self.events.event("error_context",**payload); self.after-=1
        self.context.append({"byte_offset":offset,"line":text})
    def read(self,budget):
        try:
            st=self.path.stat(); ident=(st.st_dev,st.st_ino,birth(st))
            if self.identity!=ident or st.st_size<self.offset:
                if self.identity is not None: self.events.event("log_replaced_or_truncated",path=str(self.path),old_offset=self.offset)
                self.offset=0; self.pending=b""; self.context.clear(); self.after=0; self.identity=ident
            with self.path.open("rb") as f: f.seek(self.offset); chunk=f.read(max(0,budget))
            origin=self.offset-len(self.pending); self.offset+=len(chunk)
            data=self.pending+chunk; self.pending=b""
            lines=data.split(b"\n")
            for line in lines[:-1]:
                if len(line)>MAX_LINE:
                    self.events.event("long_line_truncated",path=str(self.path),byte_offset=origin,bytes=len(line))
                    self.consume_line(line[:MAX_LINE],origin)
                else: self.consume_line(line,origin)
                origin+=len(line)+1
            self.pending=lines[-1]
            if len(self.pending)>MAX_LINE:
                self.events.event("overlong_partial_line_truncated",path=str(self.path),byte_offset=origin,bytes=len(self.pending))
                self.consume_line(self.pending[:MAX_LINE],origin); self.pending=b""
            return len(chunk)
        except (OSError,ValueError) as e:
            self.events.event("log_read_error",path=str(self.path),message=str(e)); return 0
    def finish(self):
        if self.pending:
            self.consume_line(self.pending,self.offset-len(self.pending)); self.pending=b""

def new_files(dir,regex,created):
    try:
        # Never recurse through other profiles or game assets.
        paths=list(dir.iterdir())
    except FileNotFoundError: return []
    found=[]
    for p in paths:
        if not regex.fullmatch(p.name) or p.is_symlink(): continue
        try:
            s=p.stat()
            if p.is_file() and birth(s)>=created-3: found.append((p,s))
        except OSError: continue
    return sorted(found,key=lambda v:(birth(v[1]),v[0].name))

def do_watch(args):
    engine,fs,app,logs=parse_fsgame(args.engine,args.fsgame)
    proc=WinProcess(args.pid)
    if not same_path(proc.path,engine):
        proc.close(); raise ValueError(f"PID image mismatch: {proc.path}")
    try:
        fsarg=query_commandline(proc,fs)
        if not proc.alive(): raise RuntimeError("game already exited before attachment")
        outroot=args.out_root.resolve()
        project=fs.parent.parent.resolve()
        if same_path(outroot,project) or project in outroot.parents:
            raise ValueError("monitor output must be outside entire C:\\project/game tree, including original reference")
        outroot.mkdir(parents=True,exist_ok=True)
        out=outroot/("ixray-monitor-"+utc_now().strftime("%Y%m%dT%H%M%SZ")+f"-pid{args.pid}-{uuid.uuid4().hex[:8]}")
        out.mkdir(exist_ok=False); (out/"markers").mkdir()
        meta=dict(pid=args.pid,engine=str(engine),engine_sha256=sha(engine),fsgame=str(fs),fsgame_sha256=sha(fs),
                  actual_fsltx_arg=fsarg,appdata=str(app),logs=str(logs),process_created_utc=iso(datetime.fromtimestamp(proc.created,UTC)),
                  monitored_from_utc=iso(),interval_seconds=args.interval,policy="passive exact PID/path; no game writes, injection, kill, upload or process launch",
                  cpu_definition="one core 100%; machine divided by os.cpu_count",log_history="current process only by creation time; 3s allowance; read observed new bytes; no old log edits")
        write_json(out/"session.json",meta)
        print(f"LOCAL MONITOR SESSION: {out}",flush=True)
        events=EventLog(out); start=time.monotonic(); tails={}; dumped={}; markers=set(); last=None; sample_count=0; final=None;last_abort=0
        events.event("monitor_started",pid=args.pid)
        def poll_logs(budget):
            for p,s in new_files(logs,LOG_RE,proc.created):
                if p not in tails:
                    tails[p]=LogTail(p,events); events.event("log_found",path=str(p),created_utc=iso(datetime.fromtimestamp(birth(s),UTC)))
                if budget>0: budget-=tails[p].read(budget)
            # Source fallback writes ixray_* dump in DEV working root only.
            for d in (logs,fs.parent):
                for p,s in new_files(d,DUMP_RE,proc.created):
                    val=(s.st_size,s.st_mtime_ns)
                    if dumped.get(p)!=val:
                        dumped[p]=val; events.event("crash_report_seen" if p.suffix.lower()==".txt" else "dump_seen",path=str(p),bytes=s.st_size,modified_utc=iso(datetime.fromtimestamp(s.st_mtime,UTC)))
            for p in sorted((out/"markers").glob("*.json")):
                if p in markers: continue
                try: u=json.loads(p.read_text(encoding="utf-8")); label=u["label"]; t=u["utc"]
                except (OSError,ValueError,KeyError): continue
                markers.add(p); events.event("manual_checkpoint",label=label,checkpoint_utc=t)
        def latest():
            if not tails: return "",0
            t=list(tails.values())[-1]; return str(t.path),t.offset
        def summary(status):
            ln,off=latest()
            unread={}
            for path,tail in tails.items():
                try: unread[str(path)]=max(0,path.stat().st_size-tail.offset)
                except OSError: unread[str(path)]=None
            write_json(out/"summary.json",dict(status=status,updated_utc=iso(),samples=sample_count,final_sample=final,
                        event_counts=dict(events.count),latest_log=ln,latest_log_offset=off,unread_bytes=unread,
                        authored_abort=dict(count=events.count["authored_abort"],first=events.authored_first,last=events.authored_last,
                            observed_rate_per_min=round(60*events.count["authored_abort"]/max(.001,time.monotonic()-start),3),
                            interpretation="Critical authored crash-command indication, not native FATAL/crash proof. UTC is monitor observation time; source lines have no event clock. Startup/backfill inflates rate; use live per-sample deltas for comparable windows."),
                        dumps=[dict(path=str(p),bytes=v[0]) for p,v in dumped.items()],
                        exit_code=proc.code() if not proc.alive() else None,
                        interpretation="private/working-set/handles/thread growth are trends, not proof of leak; compare repeated same checkpoints and use heap/dump analysis"))
        status="running"
        try:
            with (out/"samples.csv").open("x",encoding="utf-8-sig",newline="") as f:
                cw=csv.DictWriter(f,fieldnames=FIELDS);cw.writeheader();f.flush()
                while proc.alive():
                    if args.max_minutes and time.monotonic()-start>=args.max_minutes*60: status="monitor_time_limit";break
                    clock=time.monotonic()
                    try: q=proc.sample()
                    except OSError as e:
                        if not proc.alive(): status="process_exited"; break
                        events.event("counter_read_error",message=str(e)); status="counter_read_error";break
                    poll_logs(READ_BUDGET)
                    now=utc_now(); ln,off=latest(); delta=(clock-last[0]) if last else 0
                    d=dict(utc=iso(now),local=now.astimezone().isoformat(timespec="milliseconds"),elapsed_s=round(clock-start,3),pid=args.pid,**q,
                           cpu_percent_one_core=round(100*(q["cpu_time_s"]-last[1]["cpu_time_s"])/delta,3) if last and delta>0 else None,
                           cpu_percent_machine=round(100*(q["cpu_time_s"]-last[1]["cpu_time_s"])/delta/max(1,os.cpu_count() or 1),3) if last and delta>0 else None,
                           private_delta_bytes=q["private_bytes"]-last[1]["private_bytes"] if last else None,
                           working_set_delta_bytes=q["working_set_bytes"]-last[1]["working_set_bytes"] if last else None,
                           authored_abort_count=events.count["authored_abort"],
                           authored_abort_since_last_sample=events.count["authored_abort"]-last_abort,
                           latest_log=ln,latest_log_offset=off)
                    last_abort=events.count["authored_abort"]
                    cw.writerow(d); f.flush();sample_count+=1; final=d; last=(clock,q);summary(status)
                    time.sleep(max(.1,args.interval-(time.monotonic()-clock)))
                if not proc.alive(): status="process_exited"
        except KeyboardInterrupt: status="monitor_stopped_by_user"
        except Exception as e:
            status="monitor_error";events.event("monitor_error",message=str(e));raise
        finally:
            # Final flush only reads: fetch up to 2 MiB tail budget after exit, never delete files.
            poll_logs(2*1024*1024)
            for t in tails.values(): t.finish()
            events.event("monitor_stopped",status=status)
            summary(status); events.close()
        print(f"MONITOR CLOSED ({status}): {out}",flush=True)
    finally: proc.close()

def do_mark(args):
    session=args.session.resolve(strict=True)
    if not session.name.startswith("ixray-monitor-") or not (session/"session.json").is_file() or not (session/"markers").is_dir() or (session/"markers").is_symlink():
        raise ValueError("not a monitor session directory")
    label=args.label.strip()
    if not label or len(label)>500: raise ValueError("checkpoint label 1–500 chars")
    f=session/"markers"/(utc_now().strftime("%Y%m%dT%H%M%S")+"-"+uuid.uuid4().hex+".json")
    write_json(f,dict(utc=iso(),label=label))
    print(f"CHECKPOINT SAVED: {f}",flush=True)

def self_test():
    assert any(k=="fatal" and r.search("FATAL ERROR") for k,r in PATTERNS)
    assert any(k=="authored_abort" and r.search("! Unknown command: crash") for k,r in PATTERNS)
    assert not any(k=="fatal" and r.search("! Unknown command: crash") for k,r in PATTERNS)
    assert any(k=="fixture_probe" and r.search("OP22 A62B ADDON INCONCLUSIVE ...") for k,r in PATTERNS)
    assert any(k=="lua" and r.search("LUA error: invalid UTF-8 code") for k,r in PATTERNS)
    assert any(k=="save_load" and r.search("* 33266 objects are successfully saved") for k,r in PATTERNS)
    assert any(k=="level" and r.search("--- net_start_client3: level_id [1], level_name[peshera]") for k,r in PATTERNS)
    assert any(k=="resource" and r.search("D3DERR_OUTOFVIDEOMEMORY") for k,r in PATTERNS)
    assert any(k=="resource" and r.search("out of memory creating texture") for k,r in PATTERNS)
    assert any(k=="lua" and r.search("[LUA] Error: source:171 invalid string") for k,r in PATTERNS)
    assert any(k=="native_stats" and r.search("* RM_Dump: textures  : 1234") for k,r in PATTERNS)
    with tempfile.TemporaryDirectory(prefix="ixray-monitor-test-") as d:
        root=Path(d); events=EventLog(root); p=root/"ixray-2026.12.24-22.59.00-test.log"; p.write_bytes(b"old context\nLUA err")
        tail=LogTail(p,events); tail.read(4096); assert events.count["lua"]==0 and tail.pending==b"LUA err"
        with p.open("ab") as f: f.write(b"or: invalid UTF-8 code\nstack trace:\n"+bytes.fromhex("cff3f1f2eee9")+b"\n")
        tail.read(4096); assert events.count["lua"]==1 and events.count["stack"]==1 and events.count["error_context"]==1
        old=tail.offset; tail.read(4096); assert tail.offset==old and events.count["lua"]==1
        p.write_bytes(b"FATAL ERROR\n"); tail.read(4096); assert events.count["log_replaced_or_truncated"]==1 and events.count["fatal"]==1
        with p.open("ab") as f:f.write(b"! Unknown command: crash\nordinary\n! Unknown command: crash\n")
        tail.read(4096);assert events.count["authored_abort"]==2 and events.authored_first["byte_offset"]<events.authored_last["byte_offset"]
        events.close()
        rows=[json.loads(s) for s in (root/"events.jsonl").read_text(encoding="utf-8").splitlines()]
        assert rows[0]["preceding"][0]["line"]=="old context"
        assert rows[2]["encoding"]=="cp1251-fallback"
        game=root/"game"; game.mkdir(); b=game/"bin_ixray_test"; b.mkdir(); ex=b/"xrEngine.exe"; ex.touch(); fs=game/"fsgame_test.ltx"
        fs.write_text("$app_data_root$ = true|false|_appdata_ixray_test\\\n$logs$ = true|false|$app_data_root$|logs\\\n",encoding="utf-8")
        assert parse_fsgame(ex,fs)[3]==game/"_appdata_ixray_test"/"logs"
        session=root/"ixray-monitor-test";session.mkdir();(session/"markers").mkdir();(session/"session.json").write_text("{}")
        do_mark(argparse.Namespace(session=session,label="Cave checkpoint"))
        marks=list((session/"markers").glob("*.json"));assert len(marks)==1 and json.loads(marks[0].read_text())["label"]=="Cave checkpoint"
    p=WinProcess(os.getpid())
    try:
        assert same_path(p.path,sys.executable) and p.alive()
        line=p.command_line(); argv=native_argv(line); assert same_path(Path(argv[0]),sys.executable)
        assert p.pid not in p.game_pids()
        assert parse_fsltx_arg(native_argv('"C:\\project\\bin_ixray_test\\xrEngine.exe" -fsltx fsgame_test.ltx -r2'))==Path("fsgame_test.ltx")
        for bad in (["game","-fsltx","one","-fsltx","two"],["game","-overlaypath","other","-fsltx","one"],["game","-nolog","-fsltx","one"]):
            try: parse_fsltx_arg(bad)
            except ValueError: pass
            else: raise AssertionError("ambiguous or redirected profile accepted")
        print("PASS actual own-PID native commandline, Toolhelp process snapshot and Windows argv exact/invalid alias models")
        q=p.sample()
        assert q["private_bytes"]>0 and q["working_set_bytes"]>0 and q["handles"]>0 and q["threads"]>0 and q["cpu_time_s"]>=0
        print("PASS actual Windows self process counters:",json.dumps(q))
    finally: p.close()
    print("PASS mock incremental/truncated CP1251 logs, error/stack context, no repeated lines, markers and Windows process access")

def cli():
    p=argparse.ArgumentParser(description=__doc__); sp=p.add_subparsers(dest="action",required=True)
    w=sp.add_parser("watch");w.add_argument("--pid",type=int,required=True);w.add_argument("--engine",type=Path,required=True)
    w.add_argument("--fsgame",type=Path,required=True);w.add_argument("--out-root",type=Path,required=True)
    w.add_argument("--interval",type=float,default=5,choices=(5,6,7,8,9,10));w.add_argument("--max-minutes",type=float,default=0)
    m=sp.add_parser("mark");m.add_argument("--session",type=Path,required=True);m.add_argument("label")
    sp.add_parser("self-test")
    a=p.parse_args()
    if a.action=="watch":
        if a.pid<=0 or a.max_minutes<0: p.error("invalid PID or time limit")
        do_watch(a)
    elif a.action=="mark": do_mark(a)
    else: self_test()
if __name__=="__main__":
    try: cli()
    except Exception as e:
        print(f"MONITOR REFUSED/FAILED: {e}",file=sys.stderr);sys.exit(2)
