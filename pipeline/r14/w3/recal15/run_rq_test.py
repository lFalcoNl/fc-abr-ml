"""Run only the L2 (rq) part of cand15/test_equiv15.py.   python3 -I run_rq_test.py [N_WINDOWS]"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "cand15"))
import run15 as R  # noqa: E402
import test_equiv15 as T  # noqa: E402

n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
R.init()
import ladder14 as L  # noqa: E402
bad = T.rq_tests(R, R.sim14, R.sim15, L.pilot_positions(n))
print("BAD", bad)
sys.exit(1 if bad else 0)
