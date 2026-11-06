#!/usr/bin/env python3
"""R17 step 0 list: the ~10 burned calib300 slow windows that carry R15's browser stall excess (STALL_DIAG): the ten largest (ML browser stall seconds - W3 sim twin stall seconds, 7b5a76cf).
    python realdash14/r17_step0_list.py --logs <calib_final/tmp> --slow <calib_final/slow_ids.json> --out realdash14/lists/r17_step0.json
Uses only the burned calib300 logs and the W3 sim rows; window ids as in calib_report (rp9 + 100000)."""
import argparse, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import score_rows as SR  # noqa: E402
import stall_diag as SD  # noqa: E402


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--logs", required=True); ap.add_argument("--slow", required=True); ap.add_argument("--out", required=True); ap.add_argument("--n", type=int, default=10)
    a = ap.parse_args(); slow = set(json.loads(Path(a.slow).read_text())); sim = {}
    for w, o in (("rp13", 0), ("rp9", 100000)):
        b = subprocess.run(["git", "show", f"7b5a76cf:pipeline/r14/w3/cand15/runs/m/calib300_{w}_r150k76/merged/ml.jsonl"], capture_output=True, text=True, cwd=ROOT).stdout
        for l in b.splitlines():
            r = json.loads(l); sim[r["i"] + o] = r["m"]["stall_duration_s"]
    ex = {}
    for f in sorted(Path(a.logs).glob("*.logs.jsonl.gz")):
        off = 100000 if f.name.startswith("rp9") else 0; wk = f.name.split("_")[0]
        for win in SR.iter_windows(f):
            i = win["i"] + off
            if i in slow and "ml" in win["logs"] and i in sim:
                tot, rows = SD.diagnose(win["logs"]["ml"]); ex[i] = (sum(tot.values()) - sim[i], wk, win["i"])
    top = sorted(ex, key=lambda i: -ex[i][0])[:a.n]
    names = {}
    import numpy as np
    for wk in ("rp13", "rp9"):
        z = np.load(ROOT / f"datasets/puffer/windows6_{wk}.npz"); names[wk] = z["names"]
    out = {"rule": "ten largest ML browser-minus-sim stall seconds among the 200 burned calib300 slow windows (STALL_DIAG)", "windows": [{"id": i, "week": ex[i][1], "pos": ex[i][2], "name": str(names[ex[i][1]][ex[i][2]]), "excess_s": round(ex[i][0], 3)} for i in top]}
    Path(a.out).write_text(json.dumps(out, indent=1)); print([x["id"] for x in out["windows"]], round(sum(x["excess_s"] for x in out["windows"]), 1))


if __name__ == "__main__":
    main()
