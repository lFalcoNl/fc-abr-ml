"""run_screen.py (W3, unchanged) with the N4 serving hooks (x1/n4feat.py: sim15 request tap + 36-input forecasters get the inputs in front).
  R15_FC_DIR=.../x1/n4/models/r150n4 R15_RQ_MAP=.../rq_map.json R15_RUNS_TAG=n4 python3 -I run_screen_n4.py <run_screen args>"""
import runpy, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
C15 = HERE.parents[1] / "w3" / "cand15"
sys.path[:0] = [str(C15), str(HERE.parent)]
import run15 as R
R.init()
import n4feat
n4feat.install_tap()
n4feat.install_forecaster()
sys.argv[0] = str(C15 / "run_screen.py")
runpy.run_path(sys.argv[0], run_name="__main__")
