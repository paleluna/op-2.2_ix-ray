"""Synthetic DEV trees only; confirm combined installer prevalidates every target."""
from pathlib import Path
import sys,tempfile,types,contextlib,io
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent;ROOT=Path(tempfile.mkdtemp(prefix="combined-test-",dir=HERE)).resolve();assert ROOT.is_relative_to(HERE)
code=HERE/"actor_events_runtime_installer.py";mod=types.ModuleType("staged_combined");mod.__file__=str(code);exec(compile(code.read_bytes(),str(code),"exec"),mod.__dict__)
def fixture(nl):
 lines=["function actor_binder:reinit()", "\tobject_binder.reinit(self)"]
 for name,(setter,meth,spacing) in mod.NAMES.items():lines.append(f'\tif op22_has_callback("{name}") then self.object:{setter}(callback.{name}, self.{meth}{spacing}) end')
 lines += ["end","function actor_binder:update(delta)", "\tamk.oau_watchdog = 0", '\tamk.oau_reason=""', "end", "function actor_binder:net_destroy()","\tobject_binder.net_destroy(self)","end", ""]
 return nl.join(x.encode() for x in lines)
def make(name,nl=b"\r\n"):
 root=ROOT/name;dev=root/"dummy dev";binder=dev/mod.BINDER_REL;module=dev/mod.MODULE_REL;xml=dev/mod.XML_REL;state=root/"state"
 binder.parent.mkdir(parents=True);binder.write_bytes(fixture(nl));(dev/"_appdata_ixray_").mkdir();xml.parent.mkdir(parents=True);xml.write_bytes(nl.join([b"<game_information_portions>",b"</game_information_portions>",b""]))
 return dev,binder,module,xml,state
def quiet(fn,*args):
 with contextlib.redirect_stdout(io.StringIO()):return fn(*args)
def rejects(fn,*args):
 try:quiet(fn,*args)
 except ValueError:return
 raise AssertionError("expected rejection")
for name,nl in [("crlf",b"\r\n"),("lf",b"\n")]:
 dev,binder,module,xml,state=make(name,nl);before=(binder.read_bytes(),xml.read_bytes());quiet(mod.plan,dev,state,"probe_test");assert not state.exists() and not module.exists() and (binder.read_bytes(),xml.read_bytes())==before
 quiet(mod.apply,dev,state,"probe_test");assert module.is_file() and mod.INFO_ID in xml.read_bytes();quiet(mod.restore,dev,state);assert (binder.read_bytes(),xml.read_bytes())==before and not module.exists();quiet(mod.restore,dev,state);print(name,"PASS exact apply/restore/idempotence")
for target in ["binder","xml","module"]:
 dev,binder,module,xml,state=make("conflict-"+target);quiet(mod.apply,dev,state,"probe_test");p={"binder":binder,"xml":xml,"module":module}[target];p.write_bytes(p.read_bytes()+b"\n-- concurrent edit\n");saved=tuple(t.read_bytes() for t in (binder,xml,module));rejects(mod.restore,dev,state);assert tuple(t.read_bytes() for t in (binder,xml,module))==saved;print(target,"PASS all three targets unchanged on conflict")
dev,binder,module,xml,state=make("existing-fixture");xml.write_bytes(xml.read_bytes()+mod.INFO_ID);saved=(binder.read_bytes(),xml.read_bytes());rejects(mod.apply,dev,state,"probe_test");assert not state.exists() and not module.exists() and (binder.read_bytes(),xml.read_bytes())==saved;print("PASS duplicate fixture rejects before any writes")
dev,binder,module,xml,state=make("tag-collision");evidence=dev/"_appdata_ixray_/op22_actor_events_probe_test.probe";evidence.write_bytes(b"existing evidence");saved=evidence.read_bytes();rejects(mod.apply,dev,state,"probe_test");assert evidence.read_bytes()==saved and not module.exists() and not state.exists();print("PASS evidence tag collision leaves existing file intact")
dev,binder,module,xml,state=make("tag-invalid");rejects(mod.apply,dev,state,"../bad");assert not module.exists() and not state.exists();print("PASS unsafe tag rejected")
print("isolated case trees:",ROOT)
