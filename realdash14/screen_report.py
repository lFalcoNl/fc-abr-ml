#!/usr/bin/env python3
"""Report of the R16 multi-arm browser screen (burned slow windows, paired): python realdash14/screen_report.py --workers N --labels r15,c1,c2a,c4 --out DIR [--sim label=rows.jsonl ...]
Merges claude/r14-w1-<prefix>-K (K<N), scores the event logs centrally (score_rows.score_window), pairs every candidate with the r15 control, ThroughputRule and BOLA of the SAME window
(r15 run), and reports per candidate (slow, rebuffer_ratio = mean per window, recording-clustered paired bootstrap, B=4000): ML-Thr, ML-BOLA, candidate-R15 differences with 95% CI and z
(negative = ML lower rebuffer = better), vmaf_mean, and rho = browser/sim mean rebuffer ratio when --sim rows (W3 twin, {"i","m":{...}}) are given. Rows per label, missing windows, ML meta/tree hashes."""
import argparse, collections, json, subprocess, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import score_rows as SR  # noqa: E402
OFF = {"rp13": 0, "rp9": 100000, "dev4": 200000}


def show(ref, rel):
    r = subprocess.run(["git", "show", f"{ref}:{rel}"], cwd=ROOT, capture_output=True); return r.stdout if r.returncode == 0 else None


def boot(vals, rec, B=4000, seed=16):
    v = np.asarray(vals, float); recs = sorted(set(rec)); idx = {r: [k for k, x in enumerate(rec) if x == r] for r in recs}
    rng = np.random.default_rng(seed); n = len(recs); m = v.mean(); bs = []
    for _ in range(B):
        pick = rng.integers(0, n, n); sel = [k for p in pick for k in idx[recs[p]]]; bs.append(v[sel].mean())
    bs = np.array(bs); sd = bs.std(); return m, (float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))), (m / sd if sd > 0 else float("nan"))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--workers", type=int, required=True); ap.add_argument("--labels", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--prefix", default="screen"); ap.add_argument("--extra-prefixes", default="", help="comma list of reassignment branch prefixes (screenR): same slice numbers, rows deduped by (arm, window), first complete session by start time kept"); ap.add_argument("--list", default="screen_primary"); ap.add_argument("--groups", default=""); ap.add_argument("--earlier-r15", default="", help="scored rows of an earlier R15 browser run (calib300 browser.scored.jsonl): noise floor = new r15 minus old r15 on the same windows"); ap.add_argument("--sim", nargs="*", default=[]); ap.add_argument("--B", type=int, default=4000)
    a = ap.parse_args(); labels = a.labels.split(","); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
    subprocess.run(["git", "fetch", "-q", "origin"] + [f"+claude/r14-w1-{a.prefix}-{k}:refs/remotes/origin/claude/r14-w1-{a.prefix}-{k}" for k in range(a.workers)], cwd=ROOT, capture_output=True)
    want = {w: set(json.loads((ROOT / f"realdash14/lists/{a.list}_{w}.json").read_text())) for w in OFF if (ROOT / f"realdash14/lists/{a.list}_{w}.json").exists()}
    S = collections.defaultdict(dict); name = {}; meta = collections.defaultdict(collections.Counter); tmp = out / "tmp"; tmp.mkdir(exist_ok=True)
    prefixes = [a.prefix] + [x for x in a.extra_prefixes.split(",") if x]
    subprocess.run(["git", "fetch", "-q", "origin"] + [f"+claude/r14-w1-{pf}-{k}:refs/remotes/origin/claude/r14-w1-{pf}-{k}" for pf in prefixes[1:] for k in range(a.workers)], cwd=ROOT, capture_output=True)
    T = collections.defaultdict(dict); dups = collections.Counter()
    for k, pf in [(k, pf) for pf in prefixes for k in range(a.workers)]:
        ref = f"origin/claude/r14-w1-{pf}-{k}"
        for L in labels:
            for w in want:
                rel = f"realdash14/runs/screen/screen_{L}_{w}_{k}.jsonl"; rb, lb = show(ref, rel), show(ref, rel + ".logs.jsonl.gz")
                if rb is None or lb is None: continue
                nm = {json.loads(l)["i"]: json.loads(l)["name"] for l in rb.decode().splitlines() if l.strip()}
                lp = tmp / f"{L}_{w}_{k}.gz"; lp.write_bytes(lb)
                for win in SR.iter_windows(lp):
                    i = win["i"] + OFF[w]
                    if win["i"] not in want[w]: continue
                    arms, bad = SR.score_window(win, vmaf, ssim); name[i] = nm.get(win["i"], str(win["i"]))
                    for slot, sc in arms.items():
                        key = L if slot == "ml" else slot
                        if slot != "ml" and L != "r15": continue
                        reqs = ((win["logs"][slot].get("extra") or {}).get("requests")) or []
                        ts = reqs[0]["start"] if reqs and reqs[0].get("start") else float("inf")
                        if i in S[key]:
                            dups[key] += 1                                    # duplicate (arm, window): keep the first complete session by start time
                            if ts >= T[key][i]: continue
                        S[key][i] = sc; T[key][i] = ts
                    c = ((((win["logs"].get("ml") or {}).get("extra") or {}).get("meta") or {}).get("candidate") or {})
                    if "ml" in win["logs"]: meta[L][(c.get("config"), c.get("frozen_verified"), str(c.get("tree_sha256"))[:10])] += 1
    sim = {}
    for s in a.sim:
        L, p = s.split("="); sim[L] = {json.loads(l)["i"]: json.loads(l)["m"] for l in Path(p).read_text().splitlines() if l.strip()}
    groups = {"all": None}
    if a.groups:
        for k, v in json.loads(Path(a.groups).read_text()).items():
            groups[k] = set(v)
    R = {"windows_expected": sum(len(v) for v in want.values()), "rows": {k: len(S[k]) for k in S}, "meta": {L: {str(k): v for k, v in c.items()} for L, c in meta.items()},
         "missing_per_arm": {k: sorted(i for w in want for i in (x + OFF[w] for x in want[w]) if i not in S.get(k, {})) for k in labels + ["dashjs_throughput", "dashjs_bola"]}, "duplicates_dropped": dict(dups), "groups": {}}
    for gname, gids in groups.items():
        G = {}
        for L in labels:
            d = {}
            for ref_, nm_ in (("dashjs_throughput", "minus_thr"), ("dashjs_bola", "minus_bola")) + ((("r15", "minus_r15"),) if L != "r15" else ()):
                common = sorted(i for i in S.get(L, {}) if i in S.get(ref_, {}) and (gids is None or i in gids))        # complete cases per (candidate, comparator) pair
                if len(common) < 3: d[nm_] = {"n": len(common)}; continue
                rec = [name[i].split("#")[0] for i in common]
                for m in ("rebuffer_ratio", "vmaf_mean"):
                    x = np.array([S[L][i][m] - S[ref_][i][m] for i in common], float); mean, ci, z = boot(x, rec, a.B)
                    d[f"{m}_{nm_}"] = {"n": len(common), "recordings": len(set(rec)), "mean": mean, "ci95": ci, "z": z}
            own = [i for i in S.get(L, {}) if gids is None or i in gids]
            d["own_rows"] = len(own); d["rebuffer_ratio_mean"] = float(np.mean([S[L][i]["rebuffer_ratio"] for i in own])) if own else None; d["vmaf_mean"] = float(np.mean([S[L][i]["vmaf_mean"] for i in own])) if own else None
            if L in sim:
                both = [i for i in own if i in sim[L]]
                if both:
                    sm = np.mean([sim[L][i]["rebuffer_ratio"] for i in both]); d["rho_browser_over_sim_rebuffer"] = float(np.mean([S[L][i]["rebuffer_ratio"] for i in both]) / sm) if sm > 0 else None
            G[L] = d
        G["comparators"] = {k: {"rows": len([i for i in S.get(k, {}) if gids is None or i in gids]), "rebuffer_ratio_mean": float(np.mean([S[k][i]["rebuffer_ratio"] for i in S.get(k, {}) if gids is None or i in gids])) if S.get(k) else None} for k in ("dashjs_throughput", "dashjs_bola")}
        R["groups"][gname] = G
    if a.earlier_r15:
        old = {json.loads(l)["i"]: json.loads(l)["arms"]["ml"] for l in Path(a.earlier_r15).read_text().splitlines() if l.strip()}
        R["noise_floor_r15_new_minus_old"] = {}
        for gname, gids in groups.items():
            ids = sorted(i for i in S.get("r15", {}) if i in old and (gids is None or i in gids))
            if len(ids) >= 3:
                rec = [name[i].split("#")[0] for i in ids]
                for m in ("rebuffer_ratio", "vmaf_mean"):
                    mean, ci, z = boot(np.array([S["r15"][i][m] - old[i][m] for i in ids], float), rec, a.B)
                    R["noise_floor_r15_new_minus_old"].setdefault(gname, {})[m] = {"n": len(ids), "mean": mean, "ci95": ci, "z": z, "sd_per_window": float(np.std([S["r15"][i][m] - old[i][m] for i in ids]))}
    (out / "screen.json").write_text(json.dumps(R, indent=1)); print(json.dumps({k: R[k] for k in ("windows_expected", "rows", "meta")}, indent=1)); print("missing per arm:", {k: len(v) for k, v in R["missing_per_arm"].items()})
    for g, G in R["groups"].items():
        for L in labels:
            print(g, L, {k: (v.get("n"), round(v["mean"], 5), [round(x, 5) for x in v["ci95"]], round(v["z"], 2)) for k, v in G[L].items() if isinstance(v, dict) and k.startswith("rebuffer") and "mean" in v})


if __name__ == "__main__":
    main()
