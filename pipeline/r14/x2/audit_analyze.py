"""ML mistake audit, analysis (data: audit_collect.py).  Regret c = max Jt - Jt[r_pick]: the one-step clairvoyant regret of the pick's decision in its OWN
objective (J = VMAF-sum of unplayed segments - 40 x (stall + startup s), H6 rollout + j2 continuation + tv2, on the true future from the decider's state).
  python3 -I audit_analyze.py sel   -> results/audit_sel.json (+ the tables printed as markdown)"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from collect import DATA  # noqa: E402

THR = 0.05          # s: a stall counts
CATS = [("startup", "startup k<=4"), ("end", "end of session k>=44"), ("U1", "wrong up-switch that starts a fastSwitch chain"),
        ("U2", "wrong up-switch, no chain"), ("D1", "late / missed down-switch (pick too high, no up-switch)"),
        ("D2", "unnecessary or too-deep down-switch"), ("H1", "missed / too-small up-switch (pick too low, no down-switch)")]
CAUSES = [("M", "player-model error (model on the true trace != realized)"), ("C/L", "forecast had a scenario pointing to the oracle's rung; risk weighting chose otherwise"),
          ("F-tail", "true capacity outside the forecast band in the direction of the error (below P05 / above P50)"),
          ("F/L-shape", "true 8-s level inside the band; no scenario supports the oracle's rung (timing/shape of the future)")]


def load(lst):
    parts = [dict(np.load(f)) for f in sorted((DATA / f"audit_{lst}").glob("s*of*.npz"))]
    return {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}


def first_max(v):
    return int(np.flatnonzero(v >= v.max() - 1e-12)[0])


def main():
    lst = sys.argv[1] if len(sys.argv) > 1 else "sel"
    d = load(lst)
    n = len(d["k"])
    ix = np.arange(n)
    rp, last, k = d["r_pick"].astype(int), d["last"].astype(int), d["k"].astype(int)
    a = np.array([first_max(j) for j in d["Jt"]])
    c = d["Jt"].max(1) - d["Jt"][ix, rp]
    slow = d["slow"].astype(bool)
    hi, lo = rp > a, rp < a
    nrep = d["n_rep"]
    cat = np.full(n, "", object)
    cat[(k <= 4)] = "startup"
    cat[(cat == "") & (k >= 44)] = "end"
    rest = cat == ""
    cat[rest & hi & (rp > last) & (nrep > 0)] = "U1"
    cat[rest & hi & (rp > last) & (nrep == 0)] = "U2"
    cat[rest & hi & (rp <= last)] = "D1"
    cat[rest & lo & (rp < last)] = "D2"
    cat[rest & lo & (rp >= last)] = "H1"
    # causes
    scen_arg = np.array([[first_max(J[s]) for s in range(3)] for J in d["J"]])
    supported = (scen_arg == a[:, None]).any(1)
    p05, p20, p50 = d["scen8"][:, 0], d["scen8"][:, 1], d["scen8"][:, 2]
    tru = d["true8"]
    el_real = d["t_arr"] - d["t"]
    model_err = (np.abs(d["pt_pick"][:, 0] - d["stall_real"]) > THR) | (np.abs(d["pt_pick"][:, 1] - el_real) > THR)
    cause = np.full(n, "", object)
    cause[model_err] = "M"
    m = cause == ""
    cause[m & supported] = "C/L"
    m = cause == ""
    cause[m & ((hi & (tru < p05)) | (lo & (tru > p50)))] = "F-tail"
    cause[(cause == "") ] = "F/L-shape"
    mist = c > 1e-9
    # overlays
    stall = d["stall_real"] > THR
    prev_dir = np.zeros(n)
    dirn = np.sign(rp - last)
    same_prev = np.r_[False, d["win"][1:] == d["win"][:-1]]
    prev_dir[1:] = dirn[:-1]
    osc = same_prev & (dirn != 0) & (prev_dir == -dirn)
    p05_stall = d["ps_pick"][:, 0, 0]
    contra = stall & (p05_stall <= THR) & (tru >= p05)
    wasted = d["n_rep_wasted"] > 0
    out = {"n_decisions": int(n), "n_windows": int(len(np.unique(d["win"]))), "model_err_decisions": int(model_err.sum())}

    def tot(mask, s):
        mm = mask & (slow == s)
        return float(c[mm].sum())
    T = {s: float(c[slow == s].sum()) for s in (True, False)}
    nw = {s: len(np.unique(d["win"][slow == s])) for s in (True, False)}
    out["regret_per_window"] = {"slow": T[True] / nw[True], "normal": T[False] / nw[False]}
    out["agree"] = {"slow": float((rp == a)[slow].mean()), "normal": float((rp == a)[~slow].mean())}
    # calibration of the scenario 8-s means (the band the causes use)
    out["coverage_true8_below"] = {nm: {q: float((tru < v)[sel].mean()) for q, v in (("P05", p05), ("P20", p20), ("P50", p50))} for nm, sel in (("slow", slow), ("normal", ~slow))}
    rows = []
    for key, desc in CATS:
        mm = mist & (cat == key)
        r = {"type": key, "desc": desc, "n": int(mm.sum()), "n_slow": int((mm & slow).sum()), "n_normal": int((mm & ~slow).sum()),
             "share_slow": tot(mm, True) / T[True], "share_normal": tot(mm, False) / T[False],
             "stall_after_s_per_win_slow": float(d["stall_real"][mm & slow].sum() / nw[True]),
             "causes_slow": {cz: tot(mm & (cause == cz), True) / T[True] for cz, _ in CAUSES},
             "causes_normal": {cz: tot(mm & (cause == cz), False) / T[False] for cz, _ in CAUSES}}
        top = np.argsort(-c * mm)[:3]
        r["examples"] = [{"win": int(d["win"][i]), "slow": bool(slow[i]), "k": int(k[i]), "buf": round(float(d["buf"][i]), 2), "last": int(last[i]), "pick": int(rp[i]),
                          "oracle": int(a[i]), "regret_J": round(float(c[i]), 1), "true8": round(float(tru[i])), "P05/P20/P50_8": [round(float(x)) for x in d["scen8"][i]],
                          "scen_argmax": scen_arg[i].tolist(), "stall_real": round(float(d["stall_real"][i]), 2), "n_rep": int(nrep[i]), "wasted": int(d["n_rep_wasted"][i]),
                          "cause": cause[i]} for i in top if mm[i]]
        rows.append(r)
    out["types"] = rows
    out["overlays"] = {}
    for nm, mm in (("stall on its own segment (> 0.05 s)", stall), ("oscillation (reverses the previous switch)", osc),
                   ("wasted fastSwitch replacement", wasted), ("contradicts own forecast (stalled; P05 predicted no stall; true8 >= P05)", contra)):
        mm2 = mm & mist
        out["overlays"][nm] = {"n": int(mm.sum()), "n_with_regret": int(mm2.sum()), "share_slow": tot(mm2, True) / T[True], "share_normal": tot(mm2, False) / T[False],
                               "stall_s_per_win_slow": float(d["stall_real"][mm & slow].sum() / nw[True]), "stall_s_per_win_normal": float(d["stall_real"][mm & ~slow].sum() / nw[False])}
        if nm.startswith("contradicts"):
            top = np.argsort(-d["stall_real"] * mm)[:3]
            out["overlays"][nm]["examples"] = [{"win": int(d["win"][i]), "k": int(k[i]), "buf": round(float(d["buf"][i]), 2), "last": int(last[i]), "pick": int(rp[i]),
                                                "stall_real": round(float(d["stall_real"][i]), 2), "p05_pred_stall": round(float(p05_stall[i]), 2), "true8": round(float(tru[i])),
                                                "P05_8": round(float(p05[i])), "n_rep": int(nrep[i]), "dl_real": round(float(d["dl_real"][i]), 2)} for i in top if mm[i]]
    out["causes_total"] = {nm: {cz: tot(mist & (cause == cz), s) / T[s] for cz, _ in CAUSES} for nm, s in (("slow", True), ("normal", False))}
    out["stall_total_s_per_win"] = {"slow": float(d["stall_real"][slow].sum() / nw[True]), "normal": float(d["stall_real"][~slow].sum() / nw[False])}
    out["stall_oracle_first_step_avoidable_s_per_win_slow"] = float(np.clip(d["pt_pick"][:, 0] - d["pt_orc"][:, 0], 0, None)[slow].sum() / nw[True])
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / f"audit_{lst}.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k_: v for k_, v in out.items() if k_ != "types"}, indent=1)[:4000])
    for r in rows:
        print(r["type"], r["n_slow"], r["n_normal"], "share slow %.3f normal %.3f" % (r["share_slow"], r["share_normal"]), {k_: round(v, 3) for k_, v in r["causes_slow"].items()})


if __name__ == "__main__":
    main()
