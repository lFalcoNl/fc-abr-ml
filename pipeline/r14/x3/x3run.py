"""Run a W3 script with an X3 variant forecaster behind W3's R15_FC_DIR hook (candidate15.Candidate15: capacity6.load(R15_FC_DIR/rc8_lc_s{k}.pt) +
as_forecaster).  When abr.training.capacity6 is imported, load/as_forecaster are wrapped: a path R15_FC_DIR/rc8_lc_s{k}.pt yields the X3 variant net of
seed k % NSEEDS (x3common.load_forecaster: same transform as training); every other path is untouched.  No W3 file is edited.
  python3 -I x3run.py VARIANT NSEEDS SCRIPT [ARGS...]      (sets R15_FC_DIR=$X3_OUT/models/VARIANT; R15_RQ_MAP is the caller's)"""
import importlib.abc
import importlib.util
import os
import re
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import x3common as X  # noqa: E402

V, NS, SCRIPT = sys.argv[1], int(sys.argv[2]), sys.argv[3]
assert V in X.VARIANTS or V == "REF"                           # REF: plain capacity6 nets in $R15_FC_DIR (no hook), only the loader patch below
FC_DIR = Path(os.environ["R15_FC_DIR"]).resolve() if V == "REF" else (X.OUT / "models" / V).resolve()
os.environ["R15_FC_DIR"] = str(FC_DIR)


def _patch_screen_loader():
    """N6: cand15/screen.loader asserts exactly 30000 train6 windows; the R15 extended file (train6 + train15x, W3's own R15-0 input) has 135000.
    Load screen.py with that one assert relaxed to >= 30000 (nothing else changed) and register it as module 'screen' before the script imports it."""
    import types
    src_p = HERE.parent / "w3" / "cand15" / "screen.py"
    src = src_p.read_text()
    old = 'assert len(z["train6"]["names"]) == 30000'
    assert src.count(old) == 1
    m = types.ModuleType("screen")
    m.__file__ = str(src_p)
    sys.path.insert(0, str(src_p.parent))
    exec(compile(src.replace(old, 'assert len(z["train6"]["names"]) >= 30000'), str(src_p), "exec"), m.__dict__)
    sys.modules["screen"] = m


if os.environ.get("R15_TRAIN6"):
    _patch_screen_loader()


class _Net:
    def __init__(self, k: int) -> None:
        self.k, self.fc = k, X.load_forecaster(V, k)
        self.grid = X.GRID.copy()


def _wrap(mod):
    load0, asf0 = mod.load, mod.as_forecaster

    def load(path, *a, **k):
        p = Path(path)
        m = re.fullmatch(r"rc8_lc_s(\d+)\.pt", p.name)
        if m and p.parent.resolve() == FC_DIR:
            return _Net(int(m.group(1)) % NS), {"x3_variant": V}
        return load0(path, *a, **k)

    def as_forecaster(net):
        return net.fc if isinstance(net, _Net) else asf0(net)
    mod.load, mod.as_forecaster = load, as_forecaster


class _Hook(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path, target=None):
        if name != "abr.training.capacity6":
            return None
        sys.meta_path.remove(self)
        spec = importlib.util.find_spec(name)
        sys.meta_path.insert(0, self)
        ex0 = spec.loader.exec_module

        def exec_module(module):
            ex0(module)
            _wrap(module)
        spec.loader.exec_module = exec_module
        return spec


if V != "REF":
    sys.meta_path.insert(0, _Hook())
sys.argv = [SCRIPT] + sys.argv[4:]
runpy.run_path(SCRIPT, run_name="__main__")
