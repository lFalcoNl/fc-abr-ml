"""W3 run_screen2.py (unchanged: manifests, CLI settings, inline scoring) with the N4 serving hooks (x1/n4feat.py) installed first.
  python3 -I run_screen2_n4.py --list lists/d300.json --variants variants15_k76.json --out d300_n4k76 --plan-k 76 --fc-dir <N4 models> --rq-map <N4 map> [--shard K/N]"""
import runpy, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
C15 = HERE.parents[1] / "w3" / "cand15"
sys.path[:0] = [str(C15), str(HERE.parent)]
import n4feat
import run15 as R
R.init()
n4feat.install_tap()
n4feat.install_forecaster()
sys.argv[0] = str(C15 / "run_screen2.py")
runpy.run_path(sys.argv[0], run_name="__main__")
