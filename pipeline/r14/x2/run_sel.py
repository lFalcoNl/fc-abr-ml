"""SEL 1200 rows of an X2 cell (pre-registered, LEDGER_X2.md): ML instance = window i mod 5 (analysis14 'imod'), the pick's levers, decider = the final
round's two fold models (mean logits) in mode a | top3 | prior.  Rows in cand15's v2 layout -> cand15/runs/sel_v2/x2_<mode>_r<R>.s<k>of<n>.jsonl (+ 'lat':
p50/p99/max per-decision seconds of the search + student).  'pick' mode reruns the pick through the harness (control: must equal its stored rows).
  R15_SELNPZ=... python3 -I run_sel.py K/N MODE ROUND"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import harness as H  # noqa: E402
import student as ST  # noqa: E402

RUNS = HERE.parent / "w3" / "cand15" / "runs" / "sel_v2"


def main():
    k, n = map(int, sys.argv[1].split("/"))
    mode, rnd = sys.argv[2], int(sys.argv[3])
    H.init()
    S, R = H.S, H.R
    key = f"x2_{mode}_r{rnd}"
    dec = "pick" if mode == "pick" else ST.Decider([HERE / "models" / f"r{rnd}_f{f}.npz" for f in (0, 1)], mode)
    S.VARIANTS[key] = dict(H._LV)
    lat = []

    def ml_session(w_, seed, lv_, o=None):
        recs, s = H.run(w_, seed, dec, label=False)
        lat[:] = [r["lat"] for r in recs]
        return s
    R.ml_session = ml_session
    mk = S.loader()
    f = RUNS / f"{key}.s{k}of{n}.jsonl"
    done = set()
    if f.exists():
        done = {json.loads(l)["i"] for l in f.read_text().splitlines() if l.strip()}
    for w in json.loads(S.LIST.read_text())["windows"]:
        if w["i"] % n != k or w["i"] in done:
            continue
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"]
        t1 = time.perf_counter()
        m, alt, st = S.play_one_v2(tr, key, w["i"] % 5)
        L = np.asarray(lat)
        row = {"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": key, "v": 2, "m": m, "alt": alt, "st": st,
               "secs": round(time.perf_counter() - t1, 3), "lat": [float(np.percentile(L, 50)), float(np.percentile(L, 99)), float(L.max())]}
        with f.open("a") as fh:
            fh.write(json.dumps(row) + "\n")
    print("DONE", key, k, n, flush=True)


if __name__ == "__main__":
    main()
