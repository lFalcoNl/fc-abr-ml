#!/usr/bin/env python3
"""R14 single-look analysis (PREREG_R14_REALWORLD.md section 5). The same code judges the dev gate and the final look.

    python pipeline/r14/w4/analysis14.py ROWS.jsonl [--seed 14050] [--out result.json] [--md result.md]
    python pipeline/r14/w4/analysis14.py --selftest

Input (JSONL, one object per line), either form:
  window row: {"i": 17, "name": "<recording>#<k>", "arms": {"ml": SCORE, "dashjs_throughput": SCORE, ...}}
  arm row:    {"i": 17, "name": "<recording>#<k>", "arm": "ml", "score": SCORE}
SCORE is the dict returned by pipeline/r14/metrics/score_session.score() (branch claude/r14-w2, ab26f35): it holds
"primary" = {yin_qoe_bitrate, rebuffer_ratio, vmaf_mean} and the secondary metrics as top-level keys. The cluster
(recording) of a window is row["recording"] if given, else name.split("#")[0] (common.recording_of). An optional
row["regime"] (network regime label) adds a per-regime secondary table. If the ML arm is given as seeds "ml_s0".."ml_sK"
and no "ml" arm exists, the ML score of a window is the mean over its seeds (per metric).

Primary (the claim): 12 one-sided superiority tests, ML vs each of 4 comparators x 3 metrics, on the paired per-window
difference oriented so that positive = ML better (rebuffer ratio: comparator minus ML). Statistic: the mean
difference; recording-clustered paired bootstrap (clusters resampled with replacement, B = 10000, numpy
default_rng(seed)); p = (1 + #{bootstrap means <= 0}) / (B + 1); Holm step-down across the 12 at family-wise alpha 0.05.
Every window must have all 5 arms with all 3 primary metrics (paired design); otherwise the analysis refuses unless
allow_incomplete=True, which drops such windows and reports how many (the prereg states which rule applies).

Secondary (reported, not part of the claim): for every secondary metric and arm the mean with a two-sided 95%
cluster-bootstrap CI, and the ML-minus-comparator difference (ML-better orientation) with its 95% CI; across-window
tails (p90/p99/max stall time, p99/max startup) per arm with 95% CIs; per-regime primary differences with 95% CIs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any, Iterable

import numpy as np

ARMS = ("ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")
ML = "ml"
COMPARATORS = ARMS[1:]
PRIMARY = ("yin_qoe_bitrate", "rebuffer_ratio", "vmaf_mean")
SECONDARY = ("p1203_o46", "stall_count", "stall_duration_s", "startup_time_s", "delivered_bitrate_kbps",
             "switch_count", "switch_magnitude_rungs", "switch_magnitude_kbps", "yin_qoe_vmaf", "worst_stall_s",
             "worst_segment_vmaf", "vmaf_p5", "worst_segment_bitrate_kbps", "worst_switch_step_rungs")
LOWER_BETTER = frozenset({"rebuffer_ratio", "stall_count", "stall_duration_s", "startup_time_s", "switch_count",
                          "switch_magnitude_rungs", "switch_magnitude_kbps", "worst_stall_s",
                          "worst_switch_step_rungs"})
TAILS = (("stall_duration_s", 0.90), ("stall_duration_s", 0.99), ("stall_duration_s", 1.0),
         ("startup_time_s", 0.99), ("startup_time_s", 1.0))
ALPHA = 0.05
B = 10000
SEED = 14050
CHUNK = 500
B_TAIL = 2000           # resamples for the tail-quantile CIs (secondary; sorting cost)


# ----------------------------------------------------------------------------------------------------- input
def recording_of(row: dict[str, Any]) -> str:
    return str(row.get("recording") or str(row["name"]).split("#")[0])


def _metric(score: dict[str, Any], m: str) -> float | None:
    v = score.get("primary", {}).get(m) if m in PRIMARY else None
    if v is None:
        v = score.get(m)
    return None if v is None else float(v)


def _ml_from_seeds(arms: dict[str, Any]) -> dict[str, Any] | None:
    seeds = [arms[k] for k in sorted(arms) if k.startswith("ml_s")]
    if not seeds:
        return None
    out: dict[str, Any] = {"primary": {}}
    for m in (*PRIMARY, *SECONDARY):
        vals = [_metric(s, m) for s in seeds]
        v = None if any(x is None for x in vals) else float(np.mean(vals))
        (out["primary"] if m in PRIMARY else out)[m] = v
    return out


def windows(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalise arm rows / window rows to window rows {"i", "name", "recording", "regime", "arms": {arm: score}}."""
    by: dict[int, dict[str, Any]] = {}
    for r in rows:
        w = by.setdefault(int(r["i"]), {"i": int(r["i"]), "name": r["name"], "recording": recording_of(r),
                                        "regime": r.get("regime"), "arms": {}})
        if w["name"] != r["name"]:
            raise ValueError(f"window {r['i']}: two names {w['name']!r} / {r['name']!r}")
        if "arms" in r:
            dup = set(r["arms"]) & set(w["arms"])
            w["arms"].update(r["arms"])
        else:
            dup = {r["arm"]} & set(w["arms"])
            w["arms"][r["arm"]] = r["score"]
        if dup:
            raise ValueError(f"window {r['i']}: arm(s) {sorted(dup)} given twice")
    for w in by.values():
        if ML not in w["arms"]:
            s = _ml_from_seeds(w["arms"])
            if s is not None:
                w["arms"][ML] = s
    return [by[i] for i in sorted(by)]


def complete(w: dict[str, Any]) -> bool:
    return all(a in w["arms"] and all(_metric(w["arms"][a], m) is not None for m in PRIMARY) for a in ARMS)


def column(ws: list[dict[str, Any]], arm: str, m: str) -> np.ndarray:
    return np.array([np.nan if (v := _metric(w["arms"].get(arm, {}), m)) is None else v for w in ws], dtype=float)


def advantage(ml: np.ndarray, comp: np.ndarray, m: str) -> np.ndarray:
    """Per-window ML advantage: positive = ML better."""
    return comp - ml if m in LOWER_BETTER else ml - comp


# ------------------------------------------------------------------------------------------------- bootstrap
class Boot:
    """Cluster bootstrap weights, shared by every statistic of one analysis (same resamples for all tests)."""

    def __init__(self, clusters: list[str], b: int = B, seed: int = SEED):
        ids = sorted(set(clusters))
        pos = {c: k for k, c in enumerate(ids)}
        self.cl = np.array([pos[c] for c in clusters])
        self.k, self.b, self.seed = len(ids), b, seed

    def weights(self, b: int | None = None) -> Iterable[np.ndarray]:
        """Yields (chunk x k) cluster multiplicities (multinomial(k, 1/k) per resample = k clusters drawn with
        replacement); deterministic in (seed, b, k)."""
        rng = np.random.default_rng(self.seed)
        b = self.b if b is None else b
        done, pv = 0, np.full(self.k, 1.0 / self.k)
        while done < b:
            n = min(CHUNK, b - done)
            done += n
            yield rng.multinomial(self.k, pv, size=n).astype(float)

    def means_many(self, xs: list[np.ndarray]) -> list[np.ndarray]:
        """Bootstrap distributions (shape (b,)) of the window means of each x (NaN windows excluded), all from the
        same resamples."""
        s = np.zeros((self.k, len(xs)))
        c = np.zeros((self.k, len(xs)))
        for j, x in enumerate(xs):
            ok = ~np.isnan(x)
            s[:, j] = np.bincount(self.cl[ok], weights=x[ok], minlength=self.k)
            c[:, j] = np.bincount(self.cl[ok], minlength=self.k)
        out = np.concatenate([(w @ s) / np.maximum(w @ c, 1e-300) for w in self.weights()])
        return [out[:, j] for j in range(len(xs))]

    def means(self, x: np.ndarray) -> np.ndarray:
        return self.means_many([x])[0]

    def quantile(self, x: np.ndarray, q: float, b: int) -> np.ndarray:
        """Bootstrap distribution (first b resamples) of the across-window q-quantile of x (q = 1.0: max)."""
        ok = ~np.isnan(x)
        xs, cl = x[ok], self.cl[ok]
        return np.array([_wquantile(xs, row[cl], q) for w in self.weights(b) for row in w])


def _wquantile(x: np.ndarray, w: np.ndarray, q: float) -> float:
    keep = w > 0
    x, w = x[keep], w[keep]
    if q >= 1.0:
        return float(x.max())
    o = np.argsort(x, kind="stable")
    cw = np.cumsum(w[o])
    return float(x[o][np.searchsorted(cw, q * cw[-1] - 1e-9)])


def holm(p: list[float], alpha: float = ALPHA) -> tuple[list[float], list[bool]]:
    """Holm step-down: adjusted p-values and rejections at family-wise alpha."""
    n = len(p)
    order = sorted(range(n), key=lambda i: (p[i], i))
    adj, run = [0.0] * n, 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (n - rank) * p[i]))
        adj[i] = run
    return adj, [a <= alpha for a in adj]


def _ci(d: np.ndarray, level: float = 0.95) -> list[float]:
    lo, hi = np.quantile(d, [(1 - level) / 2, 1 - (1 - level) / 2])
    return [float(lo), float(hi)]


# -------------------------------------------------------------------------------------------------- analysis
def analyse(rows: Iterable[dict[str, Any]], seed: int = SEED, b: int = B, alpha: float = ALPHA,
            allow_incomplete: bool = False, secondary: bool = True) -> dict[str, Any]:
    ws_all = windows(rows)
    ws = [w for w in ws_all if complete(w)]
    dropped = len(ws_all) - len(ws)
    if dropped and not allow_incomplete:
        bad = [w["i"] for w in ws_all if not complete(w)][:10]
        raise SystemExit(f"{dropped} of {len(ws_all)} windows lack an arm or a primary metric (first {bad}): refusing")
    if len(ws) < 2:
        raise SystemExit("fewer than 2 complete windows")
    boot = Boot([w["recording"] for w in ws], b, seed)
    tests = []
    pairs = [(c, m) for c in COMPARATORS for m in PRIMARY]
    diffs = [advantage(column(ws, ML, m), column(ws, c, m), m) for c, m in pairs]
    for (c, m), d, bm in zip(pairs, diffs, boot.means_many(diffs)):
        tests.append({"comparator": c, "metric": m, "ml_mean": float(np.mean(column(ws, ML, m))),
                      "comparator_mean": float(np.mean(column(ws, c, m))), "advantage": float(d.mean()),
                      "ci95": _ci(bm), "p": (1 + int(np.sum(bm <= 0.0))) / (b + 1)})
    adj, rej = holm([t["p"] for t in tests], alpha)
    for t, a, r in zip(tests, adj, rej):
        t["p_holm"], t["reject"] = a, r
    out: dict[str, Any] = {
        "analysis": "R14 analysis14", "analysis_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "seed": seed, "B": b, "alpha": alpha, "n_windows": len(ws), "n_recordings": boot.k,
        "n_windows_input": len(ws_all), "n_windows_dropped_incomplete": dropped,
        "primary": tests, "passed": int(sum(rej)), "of": len(tests),
        "decision": "PASS" if all(rej) else "FAIL"}
    if secondary:
        out["secondary"] = _secondary(ws, boot)
    return out


def _secondary(ws: list[dict[str, Any]], boot: Boot) -> dict[str, Any]:
    per_metric: dict[str, Any] = {}
    for m in (*PRIMARY, *SECONDARY):
        cols = {a: column(ws, a, m) for a in ARMS}
        if all(np.isnan(v).all() for v in cols.values()):
            per_metric[m] = {"missing": True}
            continue
        e: dict[str, Any] = {"lower_better": m in LOWER_BETTER, "arms": {}, "ml_advantage": {}}
        for a, v in cols.items():
            e["arms"][a] = {"mean": None if np.isnan(v).all() else float(np.nanmean(v)),
                            "ci95": None if np.isnan(v).all() else _ci(boot.means(v)),
                            "n": int((~np.isnan(v)).sum())}
        for c in COMPARATORS:
            d = advantage(cols[ML], cols[c], m)
            e["ml_advantage"][c] = None if np.isnan(d).all() else {
                "mean": float(np.nanmean(d)), "ci95": _ci(boot.means(d)), "n": int((~np.isnan(d)).sum())}
        per_metric[m] = e
    tails: dict[str, Any] = {}
    for m, q in TAILS:
        key = f"{m}_{'max' if q >= 1 else 'p%d' % round(q * 100)}"
        tails[key] = {}
        for a in ARMS:
            v = column(ws, a, m)
            if np.isnan(v).all():
                tails[key][a] = None
                continue
            ok = ~np.isnan(v)
            tails[key][a] = {"value": _wquantile(v[ok], np.ones(ok.sum()), q),
                             "ci95": _ci(boot.quantile(v, q, min(boot.b, B_TAIL)))}
    regimes: dict[str, Any] = {}
    labels = sorted({w["regime"] for w in ws if w["regime"] is not None})
    for g in labels:
        sub = [w for w in ws if w["regime"] == g]
        sb = Boot([w["recording"] for w in sub], boot.b, boot.seed)
        regimes[g] = {"n": len(sub), "ml_advantage": {
            c: {m: {"mean": float(d.mean()), "ci95": _ci(sb.means(d))}
                for m in PRIMARY for d in [advantage(column(sub, ML, m), column(sub, c, m), m)]}
            for c in COMPARATORS}}
    return {"metrics": per_metric, "tails": tails, "regimes": regimes}


# -------------------------------------------------------------------------------------------------- markdown
def markdown(res: dict[str, Any]) -> str:
    def f(x: float) -> str:
        return f"{x:.4g}"
    L = [f"# R14 analysis: {res['decision']} ({res['passed']} of {res['of']} primary tests)", "",
         f"{res['n_windows']} windows, {res['n_recordings']} recordings (dropped incomplete: "
         f"{res['n_windows_dropped_incomplete']}); cluster bootstrap B={res['B']}, seed {res['seed']}; "
         f"one-sided, Holm across {res['of']}, alpha {res['alpha']}; analysis14 sha256 {res['analysis_sha256'][:16]}.",
         "", "## Primary (ML advantage: positive = ML better)", "",
         "| comparator | metric | ML mean | comparator mean | ML advantage | 95% CI | p | p (Holm) | reject |",
         "|---|---|---|---|---|---|---|---|---|"]
    for t in res["primary"]:
        L.append(f"| {t['comparator']} | {t['metric']} | {f(t['ml_mean'])} | {f(t['comparator_mean'])} | "
                 f"{f(t['advantage'])} | [{f(t['ci95'][0])}, {f(t['ci95'][1])}] | {t['p']:.5f} | "
                 f"{t['p_holm']:.5f} | {'yes' if t['reject'] else 'no'} |")
    sec = res.get("secondary")
    if sec:
        L += ["", "## Secondary (reported, not tested): arm means and ML advantage, 95% CIs", "",
              "| metric | " + " | ".join(ARMS) + " | " + " | ".join(f"adv vs {c}" for c in COMPARATORS) + " |",
              "|---|" + "---|" * (len(ARMS) + len(COMPARATORS))]
        for m, e in sec["metrics"].items():
            if e.get("missing"):
                L.append(f"| {m} | " + " | ".join(["n/a"] * (len(ARMS) + len(COMPARATORS))) + " |")
                continue
            cells = [("n/a" if e["arms"][a]["mean"] is None else
                      f"{f(e['arms'][a]['mean'])} [{f(e['arms'][a]['ci95'][0])}, {f(e['arms'][a]['ci95'][1])}]")
                     for a in ARMS]
            cells += [("n/a" if e["ml_advantage"][c] is None else
                       f"{f(e['ml_advantage'][c]['mean'])} [{f(e['ml_advantage'][c]['ci95'][0])}, "
                       f"{f(e['ml_advantage'][c]['ci95'][1])}]") for c in COMPARATORS]
            L.append(f"| {m}{' (lower better)' if e['lower_better'] else ''} | " + " | ".join(cells) + " |")
        L += ["", "### Tails (across windows)", "", "| tail | " + " | ".join(ARMS) + " |", "|---|" + "---|" * len(ARMS)]
        for k, e in sec["tails"].items():
            L.append(f"| {k} | " + " | ".join("n/a" if e[a] is None else f(e[a]["value"]) + (
                f" [{f(e[a]['ci95'][0])}, {f(e[a]['ci95'][1])}]" if e[a]["ci95"] else "") for a in ARMS) + " |")
        if sec["regimes"]:
            L += ["", "### Per regime: ML advantage on the primary metrics, 95% CIs", "",
                  "| regime | n | comparator | " + " | ".join(PRIMARY) + " |", "|---|---|---|" + "---|" * len(PRIMARY)]
            for g, e in sec["regimes"].items():
                for c in COMPARATORS:
                    L.append(f"| {g} | {e['n']} | {c} | " + " | ".join(
                        f"{f(e['ml_advantage'][c][m]['mean'])} [{f(e['ml_advantage'][c][m]['ci95'][0])}, "
                        f"{f(e['ml_advantage'][c][m]['ci95'][1])}]" for m in PRIMARY) + " |")
    return "\n".join(L) + "\n"


def read_jsonl(p: Path) -> list[dict[str, Any]]:
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]


# -------------------------------------------------------------------------------------------------- selftest
def synthetic(n: int, effect: dict[str, float], seed: int, per_rec: int = 4, rec_sd: float = 1.0,
              noise_sd: float = 1.0) -> list[dict[str, Any]]:
    """Window rows: per-recording random effect shared by all arms, plus noise; ML gets +effect[m] (in ML-better
    units, i.e. a lower rebuffer ratio for rebuffer_ratio)."""
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n):
        r = i // per_rec
        rows.append({"i": i, "name": f"rec{r}#{i % per_rec}", "arms": {}})
    base = {m: rng.normal(0, rec_sd, n // per_rec + 1) for m in PRIMARY}
    for a in ARMS:
        for w in rows:
            r = int(w["name"][3:].split("#")[0])
            p = {}
            for m in PRIMARY:
                v = base[m][r] + rng.normal(0, noise_sd)
                if a == ML:
                    v += -effect.get(m, 0.0) if m in LOWER_BETTER else effect.get(m, 0.0)
                p[m] = float(v)
            w["arms"][a] = {"primary": p, "stall_count": float(rng.poisson(1.0)), "startup_time_s": float(rng.gamma(2, .5))}
    return rows


def selftest(sims: int = 400, n: int = 200) -> dict[str, Any]:
    """(a) known effect: every one of the 12 tests rejects; (b) null: per-test rejection rate of the unadjusted
    one-sided test is about alpha (within 3 binomial SEs), and the Holm family-wise rate is <= alpha (+3 SE)."""
    eff = {m: 0.6 for m in PRIMARY}
    r = analyse(synthetic(400, eff, 1), seed=7, b=2000)
    assert r["decision"] == "PASS" and r["passed"] == 12, r["passed"]
    rate_raw, fwer = [], 0
    for s in range(sims):
        rr = analyse(synthetic(n, {}, 1000 + s), seed=s, b=999, secondary=False)
        rate_raw += [t["p"] <= ALPHA for t in rr["primary"]]
        fwer += rr["passed"] > 0
    raw = float(np.mean(rate_raw))
    se = math.sqrt(ALPHA * (1 - ALPHA) / sims)
    # the 12 indicators of a sim are correlated (shared ML arm): the sims-based SE is the conservative one
    out = {"known_effect_passed": r["passed"], "null_per_test_rate": raw, "null_fwer_holm": fwer / sims,
           "sims": sims, "tolerance": 3 * se}
    assert abs(raw - ALPHA) <= 3 * se, out
    assert fwer / sims <= ALPHA + 3 * se, out
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("rows", nargs="?")
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--B", type=int, default=B)
    ap.add_argument("--allow-incomplete", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--md")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        print(json.dumps(selftest(), indent=1))
        return
    if not a.rows:
        ap.error("ROWS.jsonl required")
    res = analyse(read_jsonl(Path(a.rows)), seed=a.seed, b=a.B, allow_incomplete=a.allow_incomplete)
    js = json.dumps(res, indent=1)
    if a.out:
        Path(a.out).write_text(js + "\n")
    md = markdown(res)
    if a.md:
        Path(a.md).write_text(md)
    print(md if (a.out or a.md) else js)


if __name__ == "__main__":
    sys.exit(main())
