"""R16 single look at calib300 half B (LEDGER 'R16 browser-fidelity sim' prereg 10:35:56Z + prereg_detail 12:00:58Z).
Profiles: none and FINAL (FIT16.json final sel), each on the 5 timing-jitter members; B slow AND B normal windows; all 5 arms (ML via the fitq queue).
Sim value per window = mean over the 5 members.
GATING (slow): PASS iff for every arm the 95% recording-clustered bootstrap CI (B 4000, seed 14) of mean(browser - sim) slow rebuffer_ratio covers 0.
NON-GATING: r = browser/sim per arm and rho = r_ml / r_thr with recording-bootstrap 95% CIs, per stratum, under none and final; trusted-for-ranking
iff |rho_final - 1| < |rho_none - 1| (final moves rho toward the browser).  Also the browser paired (ML - Thr) window variance per stratum on all 300
calib windows (for z_proj SEs).  B is not used to choose anything.   FIT_REMOTE=8 python3 -I r16/blook16.py BROWSER_PKL  -> r16/BLOOK16.json"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fit16 as F  # noqa: E402

HERE = F.HERE
NB, SEED = 4000, 14


def rows(sel, tag, lf, n):
    items = [(sel, j) for j in range(5)]
    if F.REMOTE:
        F.prepare(items, lf, tag, n)
        return [F.sim_means(F.collect(sel, j, tag, n), ids_of(lf)) for sel, j in items]
    return [F.sim_means(F.run(sel, lf, tag, j), ids_of(lf)) for sel, j in items]


def ids_of(lf):
    return [w["i"] for w in json.loads(lf.read_text())["windows"]]


def rec_of(lf):
    return {w["i"]: w["name"].split("#")[0] for w in json.loads(lf.read_text())["windows"]}


def stats(br, members, ids, recs):
    """per arm: windows with a browser row; sim = member mean.  Recording-clustered bootstrap (one rng stream per call, seed 14)."""
    arms = list(F.ARMS)
    W = {a: [i for i in ids if i in br[a]] for a in arms}
    sim = {a: {i: float(np.mean([m[a][i] for m in members])) for i in W[a]} for a in arms}
    R = sorted({recs[i] for i in ids})
    byrec = {r: [i for i in ids if recs[i] == r] for r in R}
    rng = np.random.default_rng(SEED)
    draws = [rng.integers(0, len(R), len(R)) for _ in range(NB)]
    out = {}

    def agg(a, sample):
        ii = [i for r in sample for i in byrec[R[r]] if i in br[a]]
        b = np.mean([br[a][i] for i in ii]); s = np.mean([sim[a][i] for i in ii])
        return b, s
    full = {a: agg(a, range(len(R))) for a in arms}
    boot = {a: np.array([agg(a, d) for d in draws]) for a in arms}
    for a in arms:
        b, s = full[a]
        diff = boot[a][:, 0] - boot[a][:, 1]
        rr = boot[a][:, 0] / np.where(boot[a][:, 1] > 0, boot[a][:, 1], np.nan)
        lo, hi = np.percentile(diff, [2.5, 97.5])
        out[a] = {"n": len(W[a]), "browser": float(b), "sim": float(s), "diff": float(b - s), "diff_ci": [float(lo), float(hi)],
                  "covers0": bool(lo <= 0 <= hi), "r": float(b / s) if s > 0 else None,
                  "r_ci": [float(x) for x in np.nanpercentile(rr, [2.5, 97.5])],
                  "sim_members": [float(np.mean([m[a][i] for i in W[a]])) for m in members]}
    rho_b = (boot["ml"][:, 0] / boot["ml"][:, 1]) / (boot["dashjs_throughput"][:, 0] / boot["dashjs_throughput"][:, 1])
    rho = (out["ml"]["r"] / out["dashjs_throughput"]["r"]) if out["ml"]["r"] and out["dashjs_throughput"]["r"] else None
    out["_rho"] = {"rho": rho, "ci": [float(x) for x in np.nanpercentile(rho_b, [2.5, 97.5])]}
    out["_pass"] = all(out[a]["covers0"] for a in arms)
    return out


def paired_var(br, ids):
    d = [br["ml"][i] - br["dashjs_throughput"][i] for i in ids if i in br["ml"] and i in br["dashjs_throughput"]]
    return {"n": len(d), "mean": float(np.mean(d)), "var": float(np.var(d, ddof=1))}


def main():
    br = F.browser(sys.argv[1])
    fit = json.loads((HERE / "FIT16.json").read_text())
    final = fit["final"]["sel"] if "final" in fit else fit["FINAL"]["sel"]
    res = {"rule": __doc__, "final_sel": final, "B": NB, "seed": SEED}
    if F.REMOTE:                                   # submit every ML job first (both strata, both profiles, 5 members), comparators run here
        for strat in ("slow", "normal"):
            lf = HERE / "lists" / f"calibB_{strat}.json"
            F.prepare([(sel, j) for sel in ({}, final) for j in range(5)], lf, f"B{strat}", len(ids_of(lf)))
    for strat in ("slow", "normal"):
        lf = HERE / "lists" / f"calibB_{strat}.json"
        ids, recs = ids_of(lf), rec_of(lf)
        tag = f"B{strat}"
        for pn, sel in (("none", {}), ("final", final)):
            res[f"{strat}_{pn}"] = stats(br, rows(sel, tag, lf, len(ids)), ids, recs)
            print(strat, pn, "PASS" if res[f"{strat}_{pn}"]["_pass"] else "FAIL", {a: (round(v["r"], 3) if v["r"] else None, v["covers0"]) for a, v in res[f"{strat}_{pn}"].items() if not a.startswith("_")},
                  "rho", res[f"{strat}_{pn}"]["_rho"], flush=True)
        rn, rf = res[f"{strat}_none"]["_rho"]["rho"], res[f"{strat}_final"]["_rho"]["rho"]
        res[f"{strat}_rho_moves_toward_browser"] = bool(rn is not None and rf is not None and abs(rf - 1) < abs(rn - 1))
    res["GATE_PASS"] = res["slow_final"]["_pass"]
    allw = {}
    for h in ("A", "B"):
        for strat in ("slow", "normal"):
            allw.setdefault(strat, []).extend(ids_of(HERE / "lists" / f"calib{h}_{strat}.json"))
    res["browser_paired_ml_minus_thr"] = {s: paired_var(br, ii) for s, ii in allw.items()}
    (HERE / "BLOOK16.json").write_text(json.dumps(res, indent=1) + "\n")
    print("GATE", "PASS" if res["GATE_PASS"] else "FAIL", "rho_slow none/final", res["slow_none"]["_rho"], res["slow_final"]["_rho"],
          "moves toward browser:", res["slow_rho_moves_toward_browser"], flush=True)


if __name__ == "__main__":
    main()
