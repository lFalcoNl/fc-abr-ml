"""Gate-2 screen rows (LEDGER_X2.md HZ gate 2): the pick + hazard decider on X3's validated D300 list (lists/D300.json = origin/claude/r14-x3 x3/lists/D300.json,
sha 24617d978138678f), ML instance = window i mod 2 (X3 screen estimator), the pick's levers and forecaster (g8c, K=50).  Rows in cand15's v2 layout (+ seed, lat)
-> cand15/runs/x2hz/<key>.s<k>of<n>.jsonl ; key = x2hz_<mode>.  Then rescore_main_keys + rescore_v4 (W3) and hz_score.py.
  R15_SELNPZ=... python3 -I hz_screen.py K/N MODE        (MODE mix | guard | pick)"""
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import harness as H  # noqa: E402
import hz_lever as HZ  # noqa: E402

OUT = HERE.parent / "w3" / "cand15" / "runs" / "x2hz"


def main():
    k, n = map(int, sys.argv[1].split("/"))
    mode = sys.argv[2]
    H.init()
    S, R = H.S, H.R
    key = f"x2hz_{mode}"
    dec = "pick" if mode == "pick" else HZ.Decider(mode)
    S.VARIANTS[key] = dict(H._LV)
    info = {}

    def ml_session(w_, seed, lv_, o=None):
        recs, s = H.run(w_, seed, dec, label=False)
        info["lat"] = [r["lat"] for r in recs]
        info["p"] = [r.get("p_hz", -1.0) for r in recs]
        info["dev"] = sum(int(r["r"] != r["r_pick"]) for r in recs)
        return s
    R.ml_session = ml_session
    mk = S.loader()
    sel = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
    wins = [sel[w["i"]] for w in json.loads((HERE / "lists" / "D300.json").read_text())["windows"]]
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / f"{key}.s{k}of{n}.jsonl"
    done = {json.loads(l)["i"] for l in f.read_text().splitlines() if l.strip()} if f.exists() else set()
    for j, w in enumerate(wins):
        if j % n != k or w["i"] in done:
            continue
        tr = mk(w["set"], w["pos"])
        assert tr.name == w["name"]
        t1 = time.perf_counter()
        sd = w["i"] % 2
        m, alt, st = S.play_one_v2(tr, key, sd)
        L = np.asarray(info["lat"])
        row = {"i": w["i"], "name": w["name"], "stratum": w["stratum"], "key": key, "v": 2, "m": m, "alt": alt, "st": st, "seed": sd,
               "secs": round(time.perf_counter() - t1, 3), "lat": [float(np.percentile(L, 50)), float(np.percentile(L, 99)), float(L.max())],
               "dev": info["dev"], "p_mean": float(np.mean(info["p"]))}
        with f.open("a") as fh:
            fh.write(json.dumps(row) + "\n")
    print("DONE", key, k, n, flush=True)


if __name__ == "__main__":
    main()
