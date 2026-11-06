"""run_screen2.py with released Fugu in X1's mode c (TCP_INFO on sim15's real clock: claude/r14-x1 fedb8648 x1/simtcp_clock.py, blob bff160eb, copied
unchanged to pipeline/r14/x1/), so the Fugu arm takes the same CLI (--fidelity, manifests, inline scoring) as every other arm.
  python3 -I r16/run_fugu_c.py --variants r16/comparators_fugu.json --list ... --out ... [--fidelity F] [--shard K/N] ..."""
import runpy
import sys
from pathlib import Path

W3 = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(W3 / "cand15"), str(W3.parent / "x1")]
import run15 as R  # noqa: E402

R.init()
import simtcp_clock  # noqa: E402

simtcp_clock.install()
simtcp_clock.set_mode("c")
sys.argv[0] = str(W3 / "cand15" / "run_screen2.py")
runpy.run_path(sys.argv[0], run_name="__main__")
