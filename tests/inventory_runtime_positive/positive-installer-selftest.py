"""Synthetic staging-only installer proof: exact restore all three targets."""
from pathlib import Path
import sys,tempfile,types,contextlib,io
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent;ROOT=Path(tempfile.mkdtemp(prefix="positive-install-test-",dir=HERE)).resolve();assert ROOT.is_relative_to(HERE)
code=HERE/"inventory_positive_installer.py";mod=types.ModuleType("staged_inv_positive");mod.__file__=str(code);exec(compile(code.read_bytes(),str(code),"exec"),mod.__dict__)
def make(name,nl=b"\r\n"):
 dev=ROOT/name/"dummy dev";binder=dev/mod.BINDER_REL;module=dev/mod.MODULE_REL;state=ROOT/name/"state";binder.parent.mkdir(parents=True);(dev/"_appdata_ixray_").mkdir();(dev/"gamedata/configs").mkdir()
 binder.write_bytes(nl.join([b"function actor_binder:update(delta)",b"\tamk.oau_watchdog = 0",b'\tamk.oau_reason=""',b"end",b"function actor_binder:net_destroy()",b"end",b""]));override=mod.override_path(dev,"test");return dev,binder,module,override,state
def quiet(fn,*args):
 with contextlib.redirect_stdout(io.StringIO()):return fn(*args)
def rejects(fn,*args):
 try:quiet(fn,*args)
 except ValueError:return
 raise AssertionError("expected failure")
for name,nl in [("crlf",b"\r\n"),("lf",b"\n")]:
 dev,binder,module,override,state=make(name,nl);before=binder.read_bytes();quiet(mod.plan,dev,state,"test");assert binder.read_bytes()==before and not module.exists() and not override.exists() and not state.exists();quiet(mod.apply,dev,state,"test");assert override.read_bytes()==b"![af_medusa]\r\ndefault_to_ruck = false\r\n";quiet(mod.restore,dev,state);assert binder.read_bytes()==before and not module.exists() and not override.exists();quiet(mod.restore,dev,state);print(name,"PASS exact apply/restore/idempotence")
for name in ["binder","module","override"]:
 dev,binder,module,override,state=make(name);quiet(mod.apply,dev,state,"test");target={"binder":binder,"module":module,"override":override}[name];target.write_bytes(target.read_bytes()+b"\n-- concurrent edit\n");saved=tuple(t.read_bytes() for t in (binder,module,override));rejects(mod.restore,dev,state,"test") if False else rejects(mod.restore,dev,state);assert tuple(t.read_bytes() for t in (binder,module,override))==saved;print(name,"PASS all three targets unchanged on conflict")
dev,binder,module,override,state=make("collision");p=dev/"_appdata_ixray_/op22_inventory_06_08_test.probe";p.write_bytes(b"existing");rejects(mod.apply,dev,state,"test");assert p.read_bytes()==b"existing" and not module.exists() and not override.exists() and not state.exists();print("PASS evidence collision")
dev,binder,module,override,state=make("override-collision");override.write_bytes(b"existing");rejects(mod.apply,dev,state,"test");assert override.read_bytes()==b"existing" and not module.exists() and not state.exists();print("PASS override collision")
print("isolated case trees:",ROOT)
