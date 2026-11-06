#!/usr/bin/env python3
"""Sim->browser rebuffer ratios of the fcabr slice (R14 audit round 2, task a): r = browser mean / sim mean of rebuffer_ratio per stratum, cluster bootstrap
over recordings (windows of one recording resampled together, browser and sim rows of the same window kept paired).

    python realdash14/fcabr_slice_report.py BROWSER.scored.jsonl --sim-ml DIR_OR_FILE --sim-bola FILE --slow realdash14/lists/precheck240_slow.json --out report.json
Browser rows: score_rows output ({"i","name","arms":{slot: score}}); sim rows: {"i","name","stratum","m":{metrics}} (W3 runs/*.jsonl, ML = slot 'ml', BOLA = 'dashjs_bola')."""
import argparse, glob, json, math, random, sys
from pathlib import Path


def rows(src):
    fs = sorted(glob.glob(str(Path(src) / "*.jsonl"))) if Path(src).is_dir() else [src]
    out = {}
    for f in fs:
        for l in open(f):
            if l.strip():
                r = json.loads(l); out[r["i"]] = r
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("browser"); ap.add_argument("--sim-ml", required=True); ap.add_argument("--sim-bola"); ap.add_argument("--sim-thr"); ap.add_argument("--sim-rmpc"); ap.add_argument("--sim-fugu"); ap.add_argument("--slow", required=True)
    ap.add_argument("--metric", default="rebuffer_ratio"); ap.add_argument("--B", type=int, default=4000); ap.add_argument("--out", required=True)
    a = ap.parse_args()
    slow = set(json.load(open(a.slow)))
    br = {json.loads(l)["i"]: json.loads(l) for l in open(a.browser) if l.strip()}
    sml = rows(a.sim_ml); sbo = rows(a.sim_bola) if a.sim_bola else {}; sth = rows(a.sim_thr) if a.sim_thr else {}; srm = rows(a.sim_rmpc) if a.sim_rmpc else {}; sfu = rows(a.sim_fugu) if a.sim_fugu else {}
    res = {"metric": a.metric, "B": a.B, "strata": {}}
    rng = random.Random(14)
    for name, keep in (("slow", lambda i: i in slow), ("normal", lambda i: i not in slow), ("all", lambda i: True)):
        ids = [i for i in br if keep(i) and i in sml]
        rec = {}
        for i in ids:
            rec.setdefault(br[i]["name"].split("#")[0], []).append(i)
        blocks = list(rec.values())
        def arm_stat(ids_, slot, sim):
            b = [br[i]["arms"][slot][a.metric] for i in ids_ if slot in br[i]["arms"] and i in sim] if sim is not None else [br[i]["arms"][slot][a.metric] for i in ids_ if slot in br[i]["arms"]]
            return b
        def est(ids_):
            o = {}
            bm = [br[i]["arms"]["ml"][a.metric] for i in ids_]
            sm = [sml[i]["m"][a.metric] for i in ids_]
            o["browser_ml"], o["sim_ml"] = sum(bm) / len(bm), sum(sm) / len(sm)
            o["r_ml"] = o["browser_ml"] / o["sim_ml"] if o["sim_ml"] > 0 else None
            idb = [i for i in ids_ if i in sbo and "dashjs_bola" in br[i]["arms"]]
            if idb:
                bb = sum(br[i]["arms"]["dashjs_bola"][a.metric] for i in idb) / len(idb); sb = sum(sbo[i]["m"][a.metric] for i in idb) / len(idb)
                o["browser_bola"], o["sim_bola"], o["n_bola"] = bb, sb, len(idb)
                o["r_bola"] = bb / sb if sb > 0 else None
            idt = [i for i in ids_ if i in sth and "dashjs_throughput" in br[i]["arms"]]
            if idt:
                bt = sum(br[i]["arms"]["dashjs_throughput"][a.metric] for i in idt) / len(idt); st_ = sum(sth[i]["m"][a.metric] for i in idt) / len(idt)
                o["browser_thr"], o["sim_thr"], o["n_thr"] = bt, st_, len(idt)
                o["r_thr"] = bt / st_ if st_ > 0 else None
            for key, slot, sm in (("rmpc", "robustmpc", srm), ("fugu", "fugu", sfu)):
                idx = [i for i in ids_ if i in sm and slot in br[i]["arms"]]
                if idx:
                    bb2 = sum(br[i]["arms"][slot][a.metric] for i in idx) / len(idx); ss2 = sum(sm[i]["m"][a.metric] for i in idx) / len(idx)
                    o["browser_" + key], o["sim_" + key], o["n_" + key] = bb2, ss2, len(idx); o["r_" + key] = bb2 / ss2 if ss2 > 0 else None
            for key, slot in (("thr", "dashjs_throughput"), ("bola", "dashjs_bola"), ("rmpc", "robustmpc"), ("fugu", "fugu")):       # browser ML minus comparator (paired, lower rebuffer = better ML when negative)
                idd = [i for i in ids_ if slot in br[i]["arms"] and "ml" in br[i]["arms"]]
                if idd:
                    o["diff_ml_minus_" + key] = sum(br[i]["arms"]["ml"][a.metric] - br[i]["arms"][slot][a.metric] for i in idd) / len(idd)
            for slot in ("dashjs_throughput", "robustmpc", "fugu"):
                v = [br[i]["arms"][slot][a.metric] for i in ids_ if slot in br[i]["arms"]]
                if v: o["browser_" + slot] = sum(v) / len(v)
            return o
        if not ids:
            res["strata"][name] = {"n": 0}; continue
        pt = est(ids)
        boots = {k: [] for k in ("r_ml", "r_bola", "r_thr", "r_rmpc", "r_fugu", "diff_ml_minus_thr", "diff_ml_minus_bola", "diff_ml_minus_rmpc", "diff_ml_minus_fugu")}
        for _ in range(a.B):
            samp = [i for b in rng.choices(blocks, k=len(blocks)) for i in b]
            e = est(samp)
            for k in boots:
                if e.get(k) is not None: boots[k].append(e[k])
        def ci(v):
            v = sorted(v); return None if len(v) < 50 else [v[int(0.025 * (len(v) - 1))], v[int(0.975 * (len(v) - 1))]]
        res["strata"][name] = {"n": len(ids), "n_recordings": len(blocks), **pt, "r_ml_ci95": ci(boots["r_ml"]), "r_bola_ci95": ci(boots["r_bola"]), "r_thr_ci95": ci(boots["r_thr"]), "r_rmpc_ci95": ci(boots["r_rmpc"]), "r_fugu_ci95": ci(boots["r_fugu"]),
                                  **{k + "_ci95": ci(boots[k]) for k in boots if k.startswith("diff")},
                                  **{k + "_z": (pt[k] / (sum((x - sum(boots[k]) / len(boots[k])) ** 2 for x in boots[k]) / max(1, len(boots[k]) - 1)) ** 0.5 if k in pt and len(boots[k]) > 50 and
                                                (sum((x - sum(boots[k]) / len(boots[k])) ** 2 for x in boots[k])) > 0 else None) for k in boots if k.startswith("diff")}}
    # decision latency of the ML (client-measured, includes IPC)
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n"); print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
