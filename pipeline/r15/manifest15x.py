#!/usr/bin/env python3
"""Checks and MANIFEST15x.json for train15x.  python3 -I manifest15x.py OUTROOT  (OUTROOT/<yyyy-mm>/train15x_<yyyy-mm>*)
Checks: chunk sha256 = month record; protected recordings in the kept windows = 0; duplicate names; recordings in
more than one month (a session crossing a month boundary at 11:00 UTC, reported)."""
import collections
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MONTHS = ["2021-07", "2021-08", "2021-09", "2021-10", "2021-11", "2021-12", "2022-01"]
root = Path(sys.argv[1])
prot = set(json.loads((HERE / "protected_recs.json").read_text())["recordings"])
months, names_all, rec_month = [], [], collections.defaultdict(set)
for m in MONTHS:
    rec = json.loads((root / m / f"train15x_{m}.json").read_text())
    names = []
    for c in rec["chunks"]:
        f = root / m / c["file"]
        assert hashlib.sha256(f.read_bytes()).hexdigest() == c["sha256"], f
        names += [str(n) for n in np.load(f)["names"]]
    assert len(names) == rec["kept"] and hashlib.sha256("\n".join(names).encode()).hexdigest() == rec["names_sha256"]
    for n in names:
        rec_month[n.split("#")[0]].add(m)
    names_all += names
    rec["branch"] = f"r15-data-{m}"
    rec["protected_recordings_in_kept"] = sum(n.split("#")[0] in prot for n in names)
    months.append(rec)
dup = len(names_all) - len(set(names_all))
multi = sorted(r for r, ms in rec_month.items() if len(ms) > 1)
man = {"split": "train15x", "rule": "puffer6 trace rule / 240-s windows / hash order / RTT fill (puffer4 locked functions); "
       "per month the first 15000 windows in hash order after dropping protected recordings", "builder": "pipeline/r15/train15x.py",
       "protected_lists": json.loads((HERE / "protected_recs.json").read_text())["files"],
       "protected_recordings": len(prot), "protected_overlap_in_kept": sum(m["protected_recordings_in_kept"] for m in months),
       "windows": len(names_all), "recordings": len(rec_month), "duplicate_names": dup,
       "recordings_in_two_months": multi, "months": months}
(HERE / "MANIFEST15x.json").write_text(json.dumps(man, indent=1))
print(json.dumps({k: v for k, v in man.items() if k not in ("months", "protected_lists")}))
for m in months:
    print(m["month"], m["seen"], m["kept"], m["recordings"], m["slow"], m["slow_share"], m["protected_windows_dropped"], m["days_skipped"])
