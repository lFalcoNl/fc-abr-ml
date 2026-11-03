"""T1: build the RP13 week's window cache (2023-12-01..07, first 6000 in hash order, PREREG4 trace rule via puffer6).
The RP13 week is BURNED (owner-approved LEDGER "burn" event, af1f6bf) and is development data for R14 T1 only.
Writes datasets/puffer/windows6_rp13.npz in the main worktree (MAIN, default /home/user/fc-abr). Resumable: rerun."""
import datetime as dt
import os
import sys
from pathlib import Path

MAIN = Path(os.environ.get("FCABR_MAIN", "/home/user/fc-abr"))
sys.path.insert(0, str(MAIN / "pipeline"))
import puffer6  # noqa: E402
from puffer4 import CACHE  # noqa: E402

puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
puffer6.SEALED_OK = True
if not (CACHE / "windows6_rp13.npz").exists():
    puffer6.build("rp13")
print("ok", CACHE / "windows6_rp13.npz")
