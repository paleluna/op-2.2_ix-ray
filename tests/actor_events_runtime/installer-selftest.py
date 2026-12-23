"""Run installer only in staging-generated synthetic dev trees, retaining evidence."""
from pathlib import Path
import sys,tempfile,types,contextlib,io
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
ROOT=Path(tempfile.mkdtemp(prefix="runtime-installer-test-",dir=HERE)).resolve()
assert ROOT.is_relative_to(HERE)
code=HERE/"actor_events_runtime_installer.py"; mod=types.ModuleType("staged_actor_installer");mod.__file__=str(code);exec(compile(code.read_bytes(),str(code),"exec"),mod.__dict__)


def fixture(nl=b"\r\n"):
    lines=["function actor_binder:reinit()", "\tobject_binder.reinit(self)"]
    for name,(setter,meth,spacing) in mod.NAMES.items(): lines.append(f'\tif op22_has_callback("{name}") then self.object:{setter}(callback.{name}, self.{meth}{spacing}) end')
    lines += ["end","function actor_binder:update(delta)", "\tamk.oau_watchdog = 0", '\tamk.oau_reason=""', "end", "function actor_binder:net_destroy()","\tobject_binder.net_destroy(self)","end", ""]
    return nl.join(x.encode() for x in lines)


def make(name, content=None):
    root=ROOT/name;dev=root/"dummy dev";binder=dev/mod.BINDER_REL;module=dev/mod.MODULE_REL;state=root/"state"
    binder.parent.mkdir(parents=True);binder.write_bytes(content if content is not None else fixture())
    return dev,binder,module,state


def quiet(fn,*args):
    with contextlib.redirect_stdout(io.StringIO()):return fn(*args)


def rejects(fn,*args):
    try: quiet(fn,*args)
    except (ValueError,FileNotFoundError):return
    raise AssertionError("expected failure")


def roundtrip(nl,name):
    dev,binder,module,state=make(name,fixture(nl));before=binder.read_bytes()
    plan=quiet(mod.plan,dev,state)
    assert not state.exists() and not module.exists() and binder.read_bytes()==before
    quiet(mod.apply,dev,state);after=binder.read_bytes();assert module.is_file() and after!=before
    for name,(setter,meth,spacing) in mod.NAMES.items():
        call=f'self.object:{setter}(callback.{name}, self.{meth}{spacing})'.encode()
        assert after.count(call)==1 and (f'.registered(self.object, "{name}", self.{meth})'.encode() in after)
    assert after.count(b".startup_begin(self.object)")==1 and after.count(b".startup_done(self.object)")==1
    assert after.count(b".tick(self.object)")==1 and after.count(b'.stop("actor_net_destroy")')==1
    quiet(mod.restore,dev,state);assert binder.read_bytes()==before and not module.exists()
    quiet(mod.restore,dev,state);assert binder.read_bytes()==before and not module.exists()
    print("PASS dry plan + exact apply/restore + repeated restore",repr(nl))


def reject_foreign():
    for name,extra in [("foreign",b"-- __op22_p_count=1\r\n"),("duplicate",b'function actor_binder:reinit()\r\nend\r\n')]:
        dev,binder,module,state=make(name,extra+fixture());before=binder.read_bytes()
        rejects(mod.apply,dev,state);assert binder.read_bytes()==before and not module.exists() and not state.exists()
    print("PASS foreign probe/ambiguous reinit rejected with no writes")


def restore_conflicts():
    for name,target in [("binder-conflict","binder"),("module-conflict","module")]:
        dev,binder,module,state=make(name);quiet(mod.apply,dev,state)
        p=binder if target=="binder" else module;p.write_bytes(p.read_bytes()+b"\n-- concurrent edit\n")
        saved=(binder.read_bytes(),module.read_bytes());rejects(mod.restore,dev,state)
        assert (binder.read_bytes(),module.read_bytes())==saved
    print("PASS restore prevalidates both target hashes without partial restore")


def wrong_root():
    dev,binder,module,state=make("source-root");quiet(mod.apply,dev,state)
    other,otherbinder,othermod,otherstate=make("wrong-root")
    saved=otherbinder.read_bytes();rejects(mod.restore,other,state);assert otherbinder.read_bytes()==saved and not othermod.exists()
    print("PASS manifest rejects different DEV root")


if __name__=="__main__":
    roundtrip(b"\r\n","crlf");roundtrip(b"\n","lf");reject_foreign();restore_conflicts();wrong_root();print("isolated case trees:",ROOT)
