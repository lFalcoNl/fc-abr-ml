#!/usr/bin/env python3
"""Per-session scores of an arbiter (single round or an ensemble of rounds) next to every
baseline, on VALIDATION (suite=val) or on the frozen GPS test pool (suite=gps; only after the
selection rule is committed, once). Clustered paired statistics are computed by
scripts_report_gps.py-style code in --stats.

Usage: ABR_REAL_SPLIT=expanded_norway ARBITER_EXPERTS=... [ARBITER_FC=...] PYTHONPATH=src \
  python scripts_eval_arbiter.py <arbiter_dir> <rounds e.g. 1,2,3> <val|gps> out.json
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import torch
from scipy import stats

from abr.cli import _roster
from abr.config import Config
from abr.eval.metrics import linear_qoe
from abr.eval.simulator import SimConfig, simulate
from abr.policy.pensieve import PensievePolicy
from abr.training import arbiter as A
from abr.training.pensieve_rl import load_pensieve

if os.environ.get("ABR_REAL_SPLIT") != "expanded_norway":
    sys.exit("set ABR_REAL_SPLIT=expanded_norway")
ART = Path("artifacts")
_G: dict = {}


def _suite(which):
    root = Path(".").resolve().parent
    cfg = Config()
    if which == "val":
        from abr.data.real_traces import selected_train_val_suites
        from abr.data.scenarios import build_suite
        _, va = selected_train_val_suites(root)
        out = [("synthetic", t, t.name.split("#")[0] + f"_s{t.seed}") for t in build_suite(cfg.seeds.val, duration_s=240)]
        return out + [("real", t, re.sub(r"#\d+$", "", t.name)) for t in va]
    if which == "regimes":
        # REGIME_STUDY_RULE.md: 40 fresh seeds per environment type, used for nothing else
        from abr.data.scenarios import build_suite
        suite = build_suite(tuple(range(300, 340)), duration_s=240)
        return [(t.name, t, f"{t.name}_s{t.seed}") for t in suite]
    if which == "fresh":
        # synthetic sessions on seeds used for NOTHING else (train 7,42,123,999; val 5,19,31,53;
        # eval 8,13,29,37,47,61,71,91): an unbiased check of choices made on validation
        from abr.data.scenarios import build_suite
        fresh = build_suite((101, 103, 107, 109, 113, 127, 131, 137), duration_s=240)
        return [("synthetic", t, t.name.split("#")[0] + f"_s{t.seed}") for t in fresh]
    sys.argv_backup = sys.argv
    import scripts_score_gps_scenarios as S
    T = S._traces(root)
    pool = json.loads((Path("evidence/gps_scenarios/scenarios.json")).read_text())["pool"]
    return [(c["network"], T[c["window"]], re.sub(r"_p\d+$", "", c["recording"]))
            for c in pool if c["window"] in T]


def _baselines(cfg):
    r = _roster(cfg, ART / "v8" / "model.pt")
    keep = {k: r[k] for k in ("ewma", "bola", "robustmpc", "fcabr_safe")}
    for name, path in (("pensieve_v12", ART / "v12_baselines" / "pensieve.pt"),
                       ("pensieve_v11", ART / "v11_baselines" / "pensieve_s123.pt"),
                       ("comyco_v12", ART / "v12_baselines" / "comyco.pt")):
        net, _ = load_pensieve(str(path))
        keep[name] = PensievePolicy(net, cfg.ladder, name=name)
    return keep


def _init(adir, rounds, which):
    torch.set_num_threads(1)
    _G["suite"] = _suite(which)
    nets = []
    for r in rounds:
        sd = torch.load(Path(adir) / (r if isinstance(r, str) else f"arbiter_r{r}.pt"))
        n_in = sd["net.0.weight"].shape[1]
        net = A.ArbiterNet(n_in, len(A.EXPERT_NAMES))
        net.load_state_dict(sd)
        nets.append(net.eval())
    _G["nets"] = nets


def _ep(i):
    cfg = Config()
    group, t, cluster = _G["suite"][i]
    simc = SimConfig(policy=cfg.policy)
    row = {"group": group, "name": t.name, "cluster": cluster, "q": {}, "rebuffer_s": {}, "bitrate": {},
           "startup_s": {}, "smooth": {}, "stall_events": {}, "n_seg": 0}
    pols = dict(_baselines(cfg))
    pols["arbiter"] = A.ArbiterPolicy(_G["nets"], A.build_experts(cfg), cfg.ladder)
    for name, p in pols.items():
        s = simulate(p, t, cfg.ladder, simc)
        q = linear_qoe(s, cfg.eval.mu_primary)
        row["q"][name], row["rebuffer_s"][name], row["bitrate"][name] = q.qoe, q.total_rebuffer_s, q.mean_bitrate_mbps
        row["startup_s"][name], row["smooth"][name], row["stall_events"][name] = s.startup_s, q.smoothness_penalty, q.stall_events
        row["n_seg"] = s.n_segments
    return row


def report(rows, ours="arbiter"):
    names = list(rows[0]["q"])
    groups = sorted({r["group"] for r in rows})
    lines = [f"sessions {len(rows)}, clusters {len({r['cluster'] for r in rows})}, groups {groups}",
             "| controller | equal-group mean | pooled mean | rebuffer s | " + " | ".join(groups) + " |",
             "|---|---|---|---|" + "---|" * len(groups)]
    gm = {}
    for k in names:
        per = [np.mean([r["q"][k] for r in rows if r["group"] == g]) for g in groups]
        gm[k] = float(np.mean(per))
        lines.append(f"| {k} | {gm[k]:.3f} | {np.mean([r['q'][k] for r in rows]):.3f} | "
                     f"{np.mean([r['rebuffer_s'][k] for r in rows]):.2f} | " + " | ".join(f"{x:.3f}" for x in per) + " |")
    # clustered paired test on the equal-group-weighted difference: each cluster's mean difference,
    # weighted so every group contributes equally
    by = defaultdict(list)
    for r in rows:
        by[r["cluster"]].append(r)
    n_g = {g: len({r["cluster"] for r in rows if r["group"] == g}) for g in groups}
    lines.append(f"\n{ours} vs each baseline (cluster-level, groups weighted equally):")
    lines.append("| baseline | diff (equal-group) | % | clusters won | p | p_adj BH |")
    lines.append("|---|---|---|---|---|---|")
    base = [k for k in names if k != ours]
    ps, rs = [], []
    for b in base:
        d, w = [], []
        for v in by.values():
            g = v[0]["group"]
            d.append(np.mean([r["q"][ours] - r["q"][b] for r in v]))
            w.append(1.0 / (len(groups) * n_g[g]))
        d, w = np.asarray(d), np.asarray(w)
        z = d * w * len(d)                       # weighted mean = mean of z
        p = float(stats.ttest_1samp(z, 0.0).pvalue)
        ps.append(p)
        rs.append((b, float(z.mean()), 100 * float(z.mean()) / abs(gm[b]) if gm[b] else float("nan"), int((d > 0).sum()), len(d)))
    order = np.argsort(ps)
    adj = np.empty(len(ps))
    run = 1.0
    for i in range(len(ps) - 1, -1, -1):
        run = min(run, ps[order[i]] * len(ps) / (i + 1))
        adj[order[i]] = run
    for (b, m, pct, won, n), p, pa in zip(rs, ps, adj):
        lines.append(f"| {b} | {m:+.3f} | {pct:+.1f}% | {won}/{n} | {p:.3g} | {pa:.3g} |")
    best = max(base, key=lambda k: gm[k])
    lines.append(f"\nbest baseline by the primary metric (equal-group mean): {best} ({gm[best]:.3f})")
    if "startup_s" in rows[0]:
        lines.append("\nSecondary: share of sessions with any stall, rebuffer ratio, and a mu re-scoring "
                     "(controllers configured for mu = 16; equal-group means):")
        lines.append("| controller | sessions with a stall | rebuffer ratio | mu 4.3 | mu 16 | mu 50 |")
        lines.append("|---|---|---|---|---|---|")
        for k in names:
            def qmu(r, mu):
                return r["bitrate"][k] - mu * (r["rebuffer_s"][k] + r["startup_s"][k]) / r["n_seg"] - r["smooth"][k]
            mus = [float(np.mean([np.mean([qmu(r, mu) for r in rows if r["group"] == g]) for g in groups]))
                   for mu in (4.3, 16.0, 50.0)]
            share = np.mean([r["stall_events"][k] > 0 for r in rows])
            ratio = np.mean([r["rebuffer_s"][k] / (r["rebuffer_s"][k] + r["n_seg"] * 4.004) for r in rows])
            lines.append(f"| {k} | {100 * share:.1f}% | {ratio:.4f} | " + " | ".join(f"{x:.3f}" for x in mus) + " |")
    return "\n".join(lines)


def main() -> None:
    adir, rounds, which, out = sys.argv[1], [int(x) if x.isdigit() else x for x in sys.argv[2].split(",")], sys.argv[3], Path(sys.argv[4])
    n = len(_suite(which))
    with ProcessPoolExecutor(int(os.environ.get("WORKERS", "5")), initializer=_init,
                             initargs=(adir, rounds, which)) as ex:
        rows = list(ex.map(_ep, range(n)))
    txt = report(rows)
    if which == "gps":
        sc = json.loads(Path("evidence/gps_scenarios/scenarios.json").read_text())["scenarios"]
        by = {r["name"]: r for r in rows}
        keys = [k for k in rows[0]["q"]]
        tab = ["\nThe 10 GPS scenarios, easy to hard (faithful QoE, mu = 16):",
               "| L | network | env | " + " | ".join(keys) + " | best |", "|---|---|---|" + "---|" * (len(keys) + 1)]
        T = {}
        for s in sc:
            r = next((v for n, v in by.items() if n.replace("/Static/", "/").replace("/Driving/", "/") == s["window"]), None)
            if r is None:
                tab.append(f"| {s['level']} | {s['network']} | {s['mode']} | missing |")
                continue
            tab.append(f"| {s['level']} | {s['network']} | {s['mode']} | " + " | ".join(f"{r['q'][k]:.2f}" for k in keys)
                       + f" | {max(keys, key=lambda k: r['q'][k])} |")
        txt += "\n".join(tab)
    out.write_text(json.dumps({"arbiter": adir, "rounds": rounds, "suite": which,
                               "experts": A.EXPERT_NAMES, "fc": os.environ.get("ARBITER_FC"),
                               "rows": rows, "report": txt}, indent=1))
    print(txt)


if __name__ == "__main__":
    main()
