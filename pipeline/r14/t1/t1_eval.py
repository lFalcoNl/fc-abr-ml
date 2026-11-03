"""R14 T1: exact offline re-evaluation of abandon11.condition11 (learned11) on real per-second checks, for a grid of
browser-calibrated knobs fixed in the LEDGER hypothesis (039efc2 on main), with 5-fold window-grouped CV.

Knobs (all stricter than or equal to r11c's, so on closed-loop r11c data a candidate's fires are a subset of r11c's
checks and a download r11c fired on that the candidate has not fired on by then is scored as continued):
  ts (thr_scale), g (guard_s), smk (steady_min_k), P (persist), m (margin_s).  r11c = (1.5, inf, 1, 1, 0).
"""
from __future__ import annotations

import itertools
import json
import math
import sys
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "results"
R11C = (1.5, math.inf, 1.0, 1, 0.0)
GRID = list(itertools.product((1.5, 1.75, 2.0, 2.25, 2.5, 3.0), (math.inf, 0.0, 1.0, 2.0, 3.0), (1.0, 2.0, 3.0),
                              (1, 2), (0.0, 0.5, 1.0)))


def load(tag: str) -> dict[str, np.ndarray]:
    ds = dict(np.load(OUT / f"checks_{tag}.npz"))
    if tag == "r11c_pilot":              # the r11c controller's rule threshold is already seed threshold x 1.5
        ds["thr"] = ds["thr"] / 1.5
    return ds


def held(ds: dict[str, np.ndarray], ts: float, g: float, smk: float, m: float) -> np.ndarray:
    k, got, rl, rp = ds["k"], ds["got"], ds["r_last"], ds["r_prev"]
    size, low, rtt, buf, q = ds["size_r"], ds["size_0"], ds["rtt_s"], ds["buf"], ds["q"]
    useful = ds["useful"] > 0
    with np.errstate(divide="ignore", invalid="ignore"):
        rate = rl / np.maximum(1e-3, np.minimum(1.0, k - rtt))
        stale = np.minimum(q, np.maximum(0.0, size - got))
        left = buf - k
        mx, mn = np.fmax(rl, rp), np.fmin(rl, rp)
        shape = ~np.isnan(rp) & (mn >= 0.8 * mx) & (mx > 0.0)
        sf = (size - got) / rate - left > np.maximum(0.0, 2.0 * rtt + (stale + low) / rate - left) + m
        steady = useful & (k >= smk) & shape & sf
        trig = useful & (k >= 1.0) & (ds["p_old"] > ds["thr"] * ts)
        if not math.isinf(g):
            caut = np.minimum(rate, got / np.maximum(1e-3, k - rtt))
            blocks = (caut > 0.0) & (left - (size - got) / caut >= g)
            trig &= ~blocks
    return steady | trig


def fires(ds: dict[str, np.ndarray], setting: tuple[float, float, float, int, float]) -> dict[int, int]:
    """{download id: row of the first fire}.  Rows are in check order within a download."""
    ts, g, smk, P, m = setting
    h = held(ds, ts, g, smk, m)
    dl = (ds["pos"] * 1000 + ds["j"]).astype(np.int64)
    out: dict[int, int] = {}
    run, cur = 0, -1
    for r in range(len(dl)):
        g_ = int(dl[r])
        if g_ != cur:
            cur, run = g_, 0
        if g_ in out:
            continue
        run = run + 1 if h[r] else 0
        if run >= P:
            out[g_] = r
    return out


def score(ds: dict[str, np.ndarray], fr: dict[int, int], mask_pos: np.ndarray | None = None) -> dict[str, float]:
    dl = (ds["pos"] * 1000 + ds["j"]).astype(np.int64)
    u, first = np.unique(dl, return_index=True)
    keep = np.ones(len(u), bool) if mask_pos is None else np.isin(ds["pos"][first], mask_pos)
    u, first = u[keep], first[keep]
    sc = ds["stall_cont"][first]
    f = np.array([g in fr for g in u.tolist()])
    rows = np.array([fr.get(int(g), -1) for g in u])
    fa = int((f & (sc == 0)).sum())
    st = f & (sc > 0)
    miss = int((~f & (sc > 0)).sum())
    av = float(np.maximum(0.0, ds["stall_cont"][rows[st]] - ds["stall_low"][rows[st]]).sum()) if st.any() else 0.0
    net = float((ds["stall_low"][rows[f]] - ds["stall_cont"][rows[f]]).sum()) if f.any() else 0.0
    return {"downloads": int(len(u)), "stalled_if_continued": int((sc > 0).sum()), "fires": int(f.sum()),
            "false_abandons": fa, "stalled_fired": int(st.sum()), "misses": miss, "averted_s": round(av, 3),
            "net_stall_s_change_first_order": round(net, 3)}


def eligible(c: dict[str, float], ref: dict[str, float]) -> bool:
    return c["misses"] <= ref["misses"] and c["averted_s"] >= 0.98 * ref["averted_s"] - 1e-9


def pick(cands: dict[Any, dict[str, float]], ref: dict[str, float]) -> Any:
    ok = [s for s, c in cands.items() if eligible(c, ref)]
    return min(ok, key=lambda s: (cands[s]["false_abandons"], -cands[s]["averted_s"], GRID.index(s)))


def name(s: tuple) -> str:
    return f"ts{s[0]}_g{s[1]}_smk{s[2]}_P{s[3]}_m{s[4]}"


def main() -> None:
    obs, pil = load("r10b_obs"), load("r11c_pilot")
    fo = {s: fires(obs, s) for s in GRID}
    fp = {s: fires(pil, s) for s in GRID}
    pos = np.unique(obs["pos"]).astype(int)
    res: dict[str, Any] = {"grid_size": len(GRID), "sanity_r11c_obs": score(obs, fo[R11C]),
                           "sanity_r11c_pilot": score(pil, fp[R11C]),
                           "pilot_real_fires": int(len(set((pil["pos"] * 1000 + pil["j"])[pil["fired_real"] > 0])))}
    folds, chosen = [], []
    held_tot: dict[str, float] = {}
    ref_tot: dict[str, float] = {}
    for f in range(5):
        tr, te = pos[pos % 5 != f], pos[pos % 5 == f]
        ref_tr = score(obs, fo[R11C], tr)
        cands = {s: score(obs, fo[s], tr) for s in GRID}
        s = pick(cands, ref_tr)
        chosen.append(s)
        c_te, r_te = score(obs, fo[s], te), score(obs, fo[R11C], te)
        for kk in ("fires", "false_abandons", "misses", "stalled_fired", "averted_s", "net_stall_s_change_first_order",
                   "stalled_if_continued", "downloads"):
            held_tot[kk] = held_tot.get(kk, 0) + c_te[kk]
            ref_tot[kk] = ref_tot.get(kk, 0) + r_te[kk]
        folds.append({"fold": f, "chosen": name(s), "train_fa": cands[s]["false_abandons"], "train_ref_fa": ref_tr[
            "false_abandons"], "heldout": c_te, "heldout_r11c": r_te})
    res["cv_folds"] = folds
    res["cv_heldout_candidate"] = {k: round(v, 3) for k, v in held_tot.items()}
    res["cv_heldout_r11c"] = {k: round(v, 3) for k, v in ref_tot.items()}
    allc = {s: score(obs, fo[s]) for s in GRID}
    s_all = pick(allc, res["sanity_r11c_obs"])
    modal = max(set(chosen), key=lambda s: (chosen.count(s), s == s_all))
    res["chosen_all_data"], res["final_candidate"] = name(s_all), name(modal)
    res["final_setting"] = list(modal)
    res["final_obs"], res["final_pilot"] = allc[modal], score(pil, fp[modal])
    cvc, cvr = res["cv_heldout_candidate"], res["cv_heldout_r11c"]
    fa_drop = 1.0 - cvc["false_abandons"] / max(1, cvr["false_abandons"])
    c1 = fa_drop >= 0.30 and cvc["misses"] <= cvr["misses"] and cvc["averted_s"] >= 0.98 * cvr["averted_s"]
    pr, pc = res["sanity_r11c_pilot"], res["final_pilot"]
    c2 = pc["false_abandons"] <= pr["false_abandons"] and pc["misses"] <= pr["misses"]
    res["acceptance_offline"] = {"cv_fa_drop": round(fa_drop, 4), "crit1_cv_obs": bool(c1), "crit2_pilot": bool(c2),
                                 "crit3_sim": "pending (t1_sim)"}
    # frontier (descriptive, all data): fewest FA at each miss count
    front: dict[int, Any] = {}
    for s, c in allc.items():
        mm = c["misses"]
        if mm not in front or c["false_abandons"] < front[mm][1]["false_abandons"]:
            front[mm] = (name(s), c)
    res["frontier_obs_by_misses"] = {str(k): v for k, v in sorted(front.items())}
    res["top10_obs_eligible"] = [(name(s), allc[s], score(pil, fp[s])) for s in sorted(
        (s for s in GRID if eligible(allc[s], res["sanity_r11c_obs"])),
        key=lambda s: (allc[s]["false_abandons"], -allc[s]["averted_s"]))[:10]]
    (OUT / "eval.json").write_text(json.dumps(res, indent=1, default=str))
    print(json.dumps({k: res[k] for k in ("sanity_r11c_obs", "sanity_r11c_pilot", "pilot_real_fires",
                                          "cv_heldout_candidate", "cv_heldout_r11c", "final_candidate",
                                          "chosen_all_data", "final_obs", "final_pilot", "acceptance_offline")},
                     indent=1))
    for f_ in folds:
        print(f_["fold"], f_["chosen"], f_["train_fa"], f_["train_ref_fa"])


if __name__ == "__main__":
    sys.exit(main())
