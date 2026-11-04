"""VALIDATION: sim14 vs sim15 vs the browser (W1 pre-check 240 + pilot 240 windows) per arm x slow/normal.
  python3 -I validate15.py W1_RESULTS_DIR OUT_DIR   (reads OUT_DIR/rows_*.jsonl from run_windows15.py; writes VALIDATION.json/.md)
Browser: redo = a completed request whose index was already completed earlier in the session (fastSwitch replacement; abandonment
refetches are not redo because the aborted attempt never completed); stalls/rebuffer from W1's scored rows (same pinned scorer).
Bootstrap: 2000 resamples of WINDOWS (percentile 95% CI), seed 14."""
import glob
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from emp_check15 import iter_windows  # noqa: E402

SLOT = {"dashjs_throughput": "dashjs_throughput", "dashjs_bola": "dashjs_bola", "released_robustmpc": "robustmpc",
        "released_fugu": "fugu", "ml": "ml"}
METRICS = ["redo_per_session", "redo_byte_share", "stall_window_share", "rebuffer_ratio", "stall_count"]


def browser(rdir):
    out = {}                                            # (set,pos) -> slot -> stats
    for st, pat in (("precheck", "precheck/precheck_*"), ("pilot_rp9", "pilot/pilot_rp9_*"), ("pilot_rp13", "pilot/pilot_rp13_*")):
        for lf in sorted(glob.glob(f"{rdir}/{pat}.jsonl.logs.jsonl.gz")):
            sf = lf.replace(".jsonl.logs.jsonl.gz", ".scored.jsonl")
            scored = {}
            for l in open(sf):
                r = json.loads(l)
                scored[r["i"]] = r["arms"]
            for w in iter_windows(lf):
                i = w["i"]
                if i not in scored or (st, i) in out:
                    continue
                d = {}
                for slot, L in w["logs"].items():
                    if slot not in scored[i]:
                        continue
                    R = sorted(L["extra"]["requests"], key=lambda r: r["start"])
                    seen, redo, rb, tb = set(), 0, 0, 0
                    for r in R:
                        tb += r["bytes"]
                        if r["index"] in seen:
                            redo += 1
                            rb += r["bytes"]
                        seen.add(r["index"])
                    s = scored[i][slot]
                    d[slot] = dict(redo=redo, redo_bytes=rb, total_bytes=tb, stall_count=s["stall_count"], rebuffer_ratio=s["rebuffer_ratio"])
                out[(st, i)] = d
    return out


def stats(rows):
    """rows: list of dict(redo, redo_bytes, total_bytes, stall_count, rebuffer_ratio) -> vector of the 5 metrics (point estimate)."""
    a = lambda k: np.array([r[k] for r in rows], float)
    return np.array([a("redo").mean(), a("redo_bytes").sum() / max(a("total_bytes").sum(), 1), (a("stall_count") > 0).mean(),
                     a("rebuffer_ratio").mean(), a("stall_count").mean()])


def boot(rows, rng, n=2000):
    arr = np.array([[r["redo"], r["redo_bytes"], r["total_bytes"], r["stall_count"], r["rebuffer_ratio"]] for r in rows], float)
    m = len(arr)
    res = []
    for _ in range(n):
        x = arr[rng.integers(0, m, m)]
        res.append([x[:, 0].mean(), x[:, 1].sum() / max(x[:, 2].sum(), 1), (x[:, 3] > 0).mean(), x[:, 4].mean(), x[:, 3].mean()])
    res = np.array(res)
    return np.percentile(res, 2.5, 0), np.percentile(res, 97.5, 0)


def simrow(a):
    return dict(redo=a["redo_requests"], redo_bytes=a["redo_bytes"], total_bytes=a["total_bytes"], stall_count=a["stall_count"],
                rebuffer_ratio=a["rebuffer_ratio"])


def main(rdir, odir):
    odir = Path(odir)
    B = browser(rdir)
    sim = {}
    for f in sorted(glob.glob(str(odir / "rows_[0-9]*.jsonl"))):              # ladder14 port (sim14 default): all arms, 4 variants
        for l in open(f):
            r = json.loads(l)
            sim[(r["set"], r["pos"])] = r
    extra = [("rowsqc_[0-9]*.jsonl", ""), ("rows_dj14_*.jsonl", "dj14_"), ("rowsqc_dj14_*.jsonl", "dj14_")]   # dashjs14 port; qc variant files
    for pat, pre in extra:
        for f in sorted(glob.glob(str(odir / pat))):
            for l in open(f):
                r = json.loads(l)
                k = (r["set"], r["pos"])
                if k in sim:
                    for arm, vs in r["arms"].items():
                        for v, a in vs.items():
                            sim[k]["arms"][arm][pre + v] = a
    dj = {k for k, r in sim.items() if "dj14_sim15" in r["arms"]["dashjs_bola"]}
    keys = sorted(k for k in set(B) & set(sim) if k in dj and "sim15_qc" in sim[k]["arms"]["ml"])
    rng = np.random.default_rng(14)
    variants = ["sim14", "sim15", "sim15_oh10", "sim15_noblock", "dj14_sim14", "dj14_sim15", "dj14_sim15_oh10", "dj14_sim15_noblock", "sim15_qc", "dj14_sim15_qc"]
    out = {"n_windows_browser": len(B), "n_windows_sim": len(sim), "n_common": len(keys), "groups": {}}
    groups = {"slow": lambda k: sim[k]["slow"], "normal": lambda k: not sim[k]["slow"]}
    for gname, sel in list(groups.items()) + [("slow_precheck", None), ("slow_pilot", None), ("all", None)]:
        if gname == "slow_precheck":
            ks = [k for k in keys if sim[k]["slow"] and k[0] == "precheck"]
        elif gname == "slow_pilot":
            ks = [k for k in keys if sim[k]["slow"] and k[0] != "precheck"]
        elif gname == "all":
            ks = keys
        else:
            ks = [k for k in keys if sel(k)]
        out["groups"][gname] = {"n_windows": len(ks), "arms": {}}
        for arm, slot in SLOT.items():
            br = [B[k][slot] for k in ks if slot in B[k]]
            kk = [k for k in ks if slot in B[k]]
            if not br:
                continue
            lo, hi = boot(br, rng)
            e = {"n": len(br), "browser": dict(zip(METRICS, stats(br).tolist())),
                 "browser_ci": {m: [float(lo[j]), float(hi[j])] for j, m in enumerate(METRICS)}}
            for v in variants:
                if v not in sim[kk[0]]["arms"][arm]:
                    continue
                sr = [simrow(sim[k]["arms"][arm][v]) for k in kk]
                vlo, vhi = boot(sr, rng, 500)
                val = stats(sr)
                e[v] = {"value": dict(zip(METRICS, val.tolist())), "ci": {m: [float(vlo[j]), float(vhi[j])] for j, m in enumerate(METRICS)},
                        "in_browser_ci": {m: bool(lo[j] <= val[j] <= hi[j]) for j, m in enumerate(METRICS)}}
            out["groups"][gname]["arms"][arm] = e
    (odir / "VALIDATION.json").write_text(json.dumps(out, indent=1))
    L = ["# sim15 validation against W1 browser rows (burned dev data)", "",
         f"Windows with browser logs and sim rows: {len(keys)} (precheck rp13 + pilot rp9/rp13). ML = frozen sw15, seed = position % 5, reported not fitted.",
         "Cells: browser [95% bootstrap CI over windows] | sim14 | sim15 (replacement on). * = sim value inside the browser CI.", ""]
    names = {"redo_per_session": "re-downloads / session", "redo_byte_share": "re-downloaded byte share", "stall_window_share": "share of windows with a stall",
             "rebuffer_ratio": "rebuffer ratio (mean)", "stall_count": "stalls / session (mean)"}
    for gname in ("slow", "normal", "slow_precheck", "slow_pilot"):
        g = out["groups"][gname]
        L += [f"## {gname} windows (n={g['n_windows']})", "", "| arm | metric | browser [CI] | sim14 | sim15 | sim15 +10ms | sim15 +qc 0.36 s | 4.7.4 port: sim14 | sim15 | sim15 +qc 0.36 s |", "|---|---|---|---|---|---|---|---|---|---|"]
        for arm, e in g["arms"].items():
            for m in METRICS:
                b, ci = e["browser"][m], e["browser_ci"][m]
                f = lambda v: f"{v:.4f}" if m != "redo_per_session" and m != "stall_count" else f"{v:.2f}"
                cell = lambda v: (f"{f(e[v]['value'][m])}{'*' if e[v]['in_browser_ci'][m] else ''}" if v in e else "")
                L.append(f"| {arm} | {names[m]} | {f(b)} [{f(ci[0])}, {f(ci[1])}] | {cell('sim14')} | {cell('sim15')} | {cell('sim15_oh10')} | {cell('sim15_qc')} | "
                         f"{cell('dj14_sim14')} | {cell('dj14_sim15')} | {cell('dj14_sim15_qc')} |")
        L.append("")
    (odir / "VALIDATION.md").write_text("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
