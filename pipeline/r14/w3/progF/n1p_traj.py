"""R15 N1' pre-filter (a) (LEDGER 19:40Z): empirical PIT-trajectory pool from cal_100 (clean-pool training recordings) vs held-out eval_E, same pairs and
0.03 rule as N1 (n1_copula.py, whose pit() is reused).   python3 -I n1p_traj.py CAL.npz[,...] E.npz"""
import json
import sys

import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import n1_copula as N1

uc, ue = N1.pit(sys.argv[1].split(",")), N1.pit([sys.argv[2]])
out = {"n_cal_traj": int(len(uc)), "n_E": int(len(ue)), "pairs": {}}
ok = True
for j, h in enumerate(N1.HS[1:], start=1):
    for name, cond, ev in (("dip_after_good", lambda u: u[:, 0] >= 0.5, lambda u: u[:, j] < 0.2),
                           ("recover_after_bad", lambda u: u[:, 0] < 0.2, lambda u: u[:, j] >= 0.8)):
        emp, pred = float(ev(ue)[cond(ue)].mean()), float(ev(uc)[cond(uc)].mean())
        out["pairs"][f"2s->{h}s {name}"] = {"E_empirical": round(emp, 4), "traj_pool_pred": round(pred, 4), "diff": round(pred - emp, 4)}
        ok &= abs(emp - pred) <= 0.03
out["PASS_a"] = bool(ok)
(N1.W3 / "progF" / "N1P_TRAJ.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
