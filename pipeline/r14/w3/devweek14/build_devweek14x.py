"""W3: build the R14 dev-holdout week's window cache (2024-05-01..07, drawn by W4b: seed d65d623, draw 7629790 on
claude/r14-w4, pipeline/r14/w4/devweek/draw_devweek14.json; DECISIONS 02:40Z). Traces only; no arm is played here.
First 40000 windows (superset of dev14 first 6000) in hash order, PREREG4 trace rule via puffer6 (as gate_r13._week_windows). Writes
datasets/puffer/windows6_dev14x.npz in the main worktree. Resumable: rerun."""
import datetime as dt
import os
import sys
from pathlib import Path

MAIN = Path(os.environ.get("FCABR_MAIN", "/home/user/fc-abr"))
sys.path.insert(0, str(MAIN / "pipeline"))
import puffer6  # noqa: E402
from puffer4 import CACHE  # noqa: E402

puffer6.FIRST_DAY["dev14x"], puffer6.KEEP6["dev14x"] = dt.date(2024, 5, 1), 40000
puffer6.SEALED_OK = True
if not (CACHE / "windows6_dev14x.npz").exists():
    puffer6.build("dev14x")
print("ok", CACHE / "windows6_dev14x.npz")
