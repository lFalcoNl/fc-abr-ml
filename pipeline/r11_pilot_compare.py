#!/usr/bin/env python3
"""R11: a real-player pilot of a candidate against RP9's real rows of the same windows (development data).

    python3 pipeline/r11_pilot_compare.py r11a_pilot      # realplayer11/runs/<tag>.* -> r11_runs/pilot_<tag>.json

The pilot played the candidate alone on RP9-week windows (the ML seed of window i is i mod 5, as in RP9). Its real
sessions are paired, window by window, with RP9's real sessions of the same windows (sealed_rp9/rows_look3.jsonl):
r10b (RP9's ML) and the six comparators. The comparators' sessions were played at another time on other machines, so
the pairing carries more noise than a same-run pairing, but no bias from the windows. Reported: means and paired
differences with a 95% window-bootstrap interval, for the extra-abandon windows, the others, and all.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

PIPE = Path(__file__).resolve().parent
REPO = PIPE.parent
sys.path.insert(0, str(PIPE))
METRICS = ("qoe_lin", "bitrate_mbps", "rebuffer_s", "stall_count", "stalled", "abandons", "switches")
COMPS = ("ttp_mpc", "ttp_mpc6", "mpc", "robustmpc", "bola", "pensieve_puffer")


def ci(d: np.ndarray, seed: int = 11, n: int = 4000) -> list[float]:
    rng = np.random.default_rng(seed)
    bs = d[rng.integers(0, len(d), (n, len(d)))].mean(axis=1)
    return [round(float(np.quantile(bs, 0.025)), 4), round(float(np.quantile(bs, 0.975)), 4)]


def main() -> None:
    import gate_rp9 as g
    tag = sys.argv[1]
    run = REPO / "realplayer11" / "runs"
    idx = json.loads((run / f"{tag}.indices.json").read_text())
    pilot = {idx[r["i"]]: r for r in (json.loads(x) for x in (run / f"{tag}.jsonl").read_text().splitlines() if x.strip())}
    rp9 = {r["i"]: r for r in g.read_rows(g.OUT / "rows_look3.jsonl")}
    extra = {i for i, r in rp9.items() if i >= 1024 and r["real"]["ml"]["abandons"] > r["sim"]["ml"]["abandons"]}
    out: dict = {"windows": len(pilot)}
    for part, keep in (("extra", lambda i: i in extra), ("others", lambda i: i not in extra), ("all", lambda i: True)):
        ws = sorted(i for i in pilot if keep(i))
        if not ws:
            continue
        cand = {m: np.array([pilot[i]["real"]["ml"][m] for i in ws]) for m in METRICS}
        res: dict = {"n": len(ws), "candidate_real": {m: round(float(v.mean()), 4) for m, v in cand.items()},
                     "candidate_sim": {m: round(float(np.mean([pilot[i]["sim"]["ml"][m] for i in ws])), 4) for m in METRICS}}
        for name, slot in (("r10b", "ml"), *((c, c) for c in COMPS)):
            other = {m: np.array([rp9[i]["real"][slot][m] for i in ws]) for m in METRICS}
            res[f"rp9_{name}"] = {m: round(float(v.mean()), 4) for m, v in other.items()}
            d = {m: cand[m] - other[m] for m in METRICS}
            res[f"cand_minus_{name}"] = {m: {"diff": round(float(d[m].mean()), 4), "ci95": ci(d[m])} for m in METRICS}
        out[part] = res
    dest = PIPE / "r11_runs" / f"pilot_{tag}.json"
    dest.write_text(json.dumps(out, indent=1) + "\n")
    for part in ("extra", "others", "all"):
        r = out.get(part)
        if not r:
            continue
        print(f"\n== {part} ({r['n']} windows): candidate real QoE {r['candidate_real']['qoe_lin']}, stalled "
              f"{r['candidate_real']['stalled']}, abandons {r['candidate_real']['abandons']} | RP9 r10b QoE "
              f"{r['rp9_r10b']['qoe_lin']}, stalled {r['rp9_r10b']['stalled']}, abandons {r['rp9_r10b']['abandons']}")
        for name in ("r10b", *COMPS):
            q, s = r[f"cand_minus_{name}"]["qoe_lin"], r[f"cand_minus_{name}"]["stalled"]
            print(f"   minus {name:16s} QoE {q['diff']:+.4f} {q['ci95']}   stalled {s['diff']:+.4f} {s['ci95']}")


if __name__ == "__main__":
    main()
