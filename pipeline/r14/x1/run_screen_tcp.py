"""run_screen.py (W3, unchanged) with the simulated Fugu's TCP_INFO emulation chosen by X1_TCP_MODE (audit R3 C1; LEDGER_X1):
  orig = fugu13.SimTCP (rebuilt clock);  r1 = simtcp_r1 (rebuilt clock);  c = ORIG semantics on sim15's real clock;  r1c = R1 semantics on the real clock.
Fugu's released code/model and sim15 are unchanged (read-only taps, simtcp_clock.py).  Rows go to runs/<list>_v2[_<R15_RUNS_TAG>][k<R15_PLAN_K>].
  X1_TCP_MODE=c R15_RUNS_TAG=x1c R15_PLAN_K=76 python3 -I run_screen_tcp.py --variants released_fugu --list sel --v2 --shard K/N"""
import os, runpy, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "w3" / "cand15"), str(HERE)]
import run15 as R
R.init()
import simtcp_clock
simtcp_clock.install()
simtcp_clock.set_mode(os.environ["X1_TCP_MODE"])
sys.argv[0] = str(HERE.parent / "w3" / "cand15" / "run_screen.py")
runpy.run_path(sys.argv[0], run_name="__main__")
