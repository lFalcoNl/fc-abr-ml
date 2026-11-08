"""Run settings of the experimental stack (PIPELINE_SPEED A7, coordinator 20:17Z).  The adapter run_screen2.py sets CFG from its command line (and refuses to
start when a behaviour-changing R15_* environment variable is set, fcabr.pipeline.manifest.refuse_stray_env); the legacy run_screen.py / runners leave CFG empty
and the same names are read from the environment as before.  Keys: R15_PLAN_K, R15_FC_DIR, R15_RQ_MAP."""
import os

CFG: dict = {}


def get(k: str, default=None):
    return CFG[k] if k in CFG else os.environ.get(k, default)
