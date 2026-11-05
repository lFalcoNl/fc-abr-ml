"""run_screen.py (W3, unchanged) with the simulated Fugu's TCP emulation replaced by R1 (LEDGER_X1 amendment 2, adopted).  Use R15_RUNS_TAG=x1r1.
  R15_RUNS_TAG=x1r1 python3 -I run_screen_r1.py --variants released_fugu --list sel --v2 --shard K/N"""
import runpy, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "w3" / "cand15"), str(HERE)]
import run15 as R
R.init()
import simtcp_r1
simtcp_r1.install()
sys.argv[0] = str(HERE.parent / "w3" / "cand15" / "run_screen.py")
runpy.run_path(sys.argv[0], run_name="__main__")
