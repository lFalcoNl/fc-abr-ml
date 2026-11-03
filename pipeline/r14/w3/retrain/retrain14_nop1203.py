"""retrain14.py with a stub ``itu_p1203`` (W3, coordinator option (c), 2026-11-03 23:46Z).

P.1203 is not an input to any of the four nets' training data. pipeline/p4.py only checks at import that itu_p1203 is
installed (p4.py:56-58). This wrapper registers a stub module first, so runners without the ITU package can generate
banks and train. The stub's P1203Standalone RAISES if it is ever called, so no P.1203 value can silently enter a bank.
Usage: identical to retrain14.py (python3 retrain14_nop1203.py bank stall --shard K/N ...).
"""
import runpy
import sys
import types
from pathlib import Path


class _NoP1203:
    def __init__(self, *a, **k):
        raise RuntimeError("itu_p1203 stub: P.1203 was requested during retraining (it must not be a training input)")


if "itu_p1203" not in sys.modules:
    try:
        import itu_p1203  # noqa: F401  (the real package, if installed, is used as is)
    except ImportError:
        stub = types.ModuleType("itu_p1203")
        stub.P1203Standalone = _NoP1203
        stub.__stub__ = True
        sys.modules["itu_p1203"] = stub

sys.argv[0] = str(Path(__file__).with_name("retrain14.py"))
runpy.run_path(sys.argv[0], run_name="__main__")
