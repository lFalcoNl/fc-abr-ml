#!/usr/bin/env python3
"""R14 audit, task 6: the planner's contribution. Ablation "ML planner + A1" vs "TTP-MPC + ML trigger" vs full ML.

    cd abr_v2 && python ../pipeline/r14/planner_ablation.py play  --split rp9 --dry
    cd abr_v2 && python ../pipeline/r14/planner_ablation.py score --split rp9 --dry
    nohup python ../pipeline/r14/planner_ablation.py play --split rp9 --arms all --workers 4 > planner_full.log 2>&1 &

Simulator physics v5 (fill 0.5, ``abr.eval.physics5.penalized`` on every fetch rule, A1 included), R13's pool and
metrics (``r13.play_one``: metrics4 + metrics13 SSIM/P.1203; Fugu on the simulator's estimated TCP_INFO), on
development data only (``rp9``: RP9's week, burned since LEDGER R11-start; ``dev6``/``devcheck`` if their window
caches exist). Nothing sealed is touched: the split names are checked against ``r13.DEV_SPLITS``.

Arms (labels in the rows):
  full_ml_s<k>       r11c, seed k: RC-ABR 10 planner + its learned11 abandonment rule (cand13.specs("r11c"))
  planner_a1_s<k>    the same planner, seed k, with the player's rule A1 (the "abandon" keys removed from the spec)
  ttpmpc_trig_s<k>   PREREG9's frozen TTP-MPC (specs8 "ttp_mpc") given seed k's trigger, threshold and learned11 rule
  ttpmpc_a1          PREREG9's frozen TTP-MPC under A1 (the reference the decomposition is measured from)
  pool_<c>           R13's pool under A1 (fugu, bba, mpc, robustmpc, bola, pensieve_puffer), for claim13's tests
  --arms all adds:   ttpmpc6_trig_s<k>, ttpmpc6_a1 (the Fugu approximation that nearly tied in PREREG9),
                     pool_trig_<c>_s0 (every pool comparator given seed 0's trigger, as PREREG9's ablation did)

Rows: one JSON line per window per arm, ``{"i", "name", "m"}``, in <out>/<split>/<label>.jsonl (resumable: a
label's done windows are skipped; a killed run resumes where it stopped; safe under nohup/setsid). ``--dry`` plays at
most 20 windows spread over the split (every N/20-th), writes under planner_runs_dry/ and prints the measured
seconds per window per arm and the estimated wall time of the full run. Every per-window timing is kept in
<out>/<split>/timing.jsonl, so ``estimate`` can be printed again later.

``score`` prints the per-arm means, claim13's simulator target (the 5-seed ML variant against the pool, every
test), the paired recording-clustered bootstrap of each ablation contrast (claim13.one; descriptive, alpha 0.05),
and the two-order decomposition of the gain over TTP-MPC+A1 into the trigger's share and the planner's share
(trigger first / planner first, and their average, the two-player Shapley value). Nothing here is a registered test.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent                       # <worktree>/pipeline/r14: rows and scores go here
MAIN = Path(os.environ.get("FCABR_REPO") or next(
    (q for q in HERE.parents if (q / "pipeline" / "lock_r13.py").is_file()), HERE.parent.parent)).resolve()
# the repository root (imports and inputs; $FCABR_REPO or the ancestor holding pipeline/lock_r13.py)


def repo_default() -> Path:
    """The checkout whose code, models and window caches are imported: the worktree when it holds the inputs
    (p9_runs/draw_rp9.json, the rp9 window cache), else the main checkout. Nothing is written under it
    (PYTHONDONTWRITEBYTECODE; rows go next to this script)."""
    env = os.environ.get("PLANNER_REPO")
    if env:
        return Path(env)
    wt = HERE.parent.parent
    if (wt / "pipeline" / "p9_runs" / "draw_rp9.json").exists() and \
            (wt / "datasets" / "puffer" / "windows6_rp9.npz").exists():
        return wt
    return MAIN


REPO = repo_default()
PIPE = REPO / "pipeline"


def use_repo(repo: Path) -> None:
    global REPO, PIPE
    REPO, PIPE = repo, repo / "pipeline"
    for p in (str(repo / "abr_v2" / "src"), str(PIPE)):
        if p in sys.path:
            sys.path.remove(p)
        sys.path.insert(0, p)
    os.environ["PLANNER_REPO"] = str(repo)                     # the worker processes import the same checkout


use_repo(REPO)

DRY_MAX = 20
SHOW = ("qoe_lin", "rebuffer_s", "stall_count", "longest_stall_s", "stalled", "startup_s", "bitrate_mbps", "ssim_db",
        "ssim_var_db", "ssim_qoe", "p1203", "abandons")
ABANDON_KEYS = ("abandon", "abandon_net", "abandon_threshold")
PAIR_SEED = 14050                                            # descriptive bootstrap seed (not a registered look)
_S: dict[str, Any] = {}


# ----------------------------------------------------------------------------------------------- arms
def r11c_seeds() -> dict[str, dict[str, Any]]:
    import cand13
    return cand13.specs("r11c")                              # {"ml_s0": spec, ...}


def with_trigger(comp: dict[str, Any], seed_spec: dict[str, Any]) -> dict[str, Any]:
    """``comp`` (a comparator spec) given the ML seed's learned11 rule, trigger network and threshold."""
    return {**comp, "abandon": seed_spec["abandon"], "abandon_net": seed_spec["abandon_net"],
            "abandon_threshold": seed_spec["abandon_threshold"]}


def arms(which: str) -> dict[str, dict[str, Any]]:
    import specs8
    import specs13
    seeds = r11c_seeds()
    c8 = specs8.comparators()
    pool = specs13.pool()
    out: dict[str, dict[str, Any]] = {}
    for k in range(5):
        s = seeds[f"ml_s{k}"]
        out[f"full_ml_s{k}"] = s
        out[f"planner_a1_s{k}"] = {a: b for a, b in s.items() if a not in ABANDON_KEYS}
        out[f"ttpmpc_trig_s{k}"] = with_trigger(c8["ttp_mpc"], s)
    out["ttpmpc_a1"] = c8["ttp_mpc"]
    for c in specs13.POOL:
        out[f"pool_{c}"] = pool[c]
    if which == "all":
        for k in range(5):
            out[f"ttpmpc6_trig_s{k}"] = with_trigger(c8["ttp_mpc6"], seeds[f"ml_s{k}"])
        out["ttpmpc6_a1"] = c8["ttp_mpc6"]
        for c in specs13.POOL:
            out[f"pool_trig_{c}_s0"] = with_trigger(pool[c], seeds["ml_s0"])
    return out


class Tracked13:
    """A fugu13/bba13 comparator with the session's download history recorded, as the learned trigger reads it
    (``abandon9.session_context`` and ``abandon10.queue_estimate`` read ``policy._hist``). ``inner`` exposes the
    innermost policy for ``specs13.needs_tcp`` (Fugu's TCP_INFO binding)."""

    def __init__(self, pol: Any) -> None:
        from abr.policy.rcabr6 import History
        self._pol, self._History = pol, History
        self.inner = getattr(pol, "inner", pol)
        self._hist = History()
        self.fetch_rule = None

    @property
    def name(self) -> str:
        return str(self._pol.name)

    def reset(self) -> None:
        self._pol.reset()
        self._hist = self._History()

    def decide(self, state: Any) -> int:
        self._hist.observe(state)
        return int(self._pol.decide(state))


def build(spec: dict[str, Any]) -> Any:
    """specs13.build; a fugu13/bba13 spec with the ML's rule is wrapped (``Tracked13``) and given fetch_learned11.
    Every other kind (the ML, PREREG9's comparators) goes through specs13.build -> r11.build, which already wraps a
    comparator in r9.Tracked and attaches fetch_learned11 at the seed's threshold x thr_scale."""
    import specs13
    if spec.get("kind") in ("fugu13", "bba13") and "abandon" in spec:
        from abr.eval.abandon11 import fetch_learned11
        from abr.policy.stallnet import StallNet
        pol = Tracked13(specs13.build({a: b for a, b in spec.items() if a not in ABANDON_KEYS}))
        rule, args = spec["abandon"]
        if rule != "learned11":
            raise ValueError("the ablation attaches learned11 only")
        ts, margin, fill, guard, min_k, smk, persist = args
        pol.fetch_rule = fetch_learned11(pol, StallNet(str(REPO / spec["abandon_net"])),
                                         float(spec["abandon_threshold"]) * float(ts), float(margin), float(fill),
                                         float(guard), float(min_k), float(smk), int(persist))
        return pol
    return specs13.build(spec)


# ----------------------------------------------------------------------------------------------- play
def positions(split: str, n: int | None, dry: bool) -> list[int]:
    import r13
    full = r13.n_windows(split)
    if dry:
        n = min(n or DRY_MAX, DRY_MAX)
        step = max(1, full // n)
        return list(range(0, full, step))[:n]
    n = full if n is None else min(n, full)
    return list(range(n))


def _init(split: str, pos: list[int], specs: dict[str, Any]) -> None:
    import torch

    import r13
    import specs13
    torch.set_num_threads(1)
    _S.update(wins=r13.r9.windows(split, pos), pols={k: build(v) for k, v in specs.items()},
              tcp=specs13.tcp_stats())


def _one(j: int) -> dict[str, Any]:
    import r13
    w = _S["wins"][j]
    out, secs = {}, {}
    for k, p in _S["pols"].items():
        t0 = time.perf_counter()
        out[k] = r13.play_one(p, w, _S["tcp"])
        secs[k] = time.perf_counter() - t0
    return {"j": j, "name": w.name, "m": out, "secs": secs}


def done_windows(path: Path) -> set[int]:
    if not path.exists():
        return set()
    return {json.loads(x)["i"] for x in path.read_text().splitlines() if x.strip()}


def play(split: str, pos: list[int], specs: dict[str, Any], out: Path, workers: int) -> None:
    import r13
    if split not in r13.DEV_SPLITS:
        raise SystemExit(f"development splits only ({r13.DEV_SPLITS}), not {split!r}")
    d = out / split
    d.mkdir(parents=True, exist_ok=True)
    (d / "positions.json").write_text(json.dumps(pos))
    done = {k: done_windows(d / f"{k}.jsonl") for k in specs}
    for k, v in specs.items():
        (d / f"{k}.spec.json").write_text(json.dumps(v, indent=1))
    todo_j = [j for j, i in enumerate(pos) if any(i not in done[k] for k in specs)]
    if not todo_j:
        print(f"[planner_ablation {split}] every arm complete on {len(pos)} windows", flush=True)
        return
    # arms still missing anywhere; a window skips the arms it already has (resume after a kill)
    missing = {k: v for k, v in specs.items() if any(pos[j] not in done[k] for j in todo_j)}
    fhs = {k: (d / f"{k}.jsonl").open("a") for k in missing}
    tfh = (d / "timing.jsonl").open("a")
    t_start = time.time()
    try:
        with ProcessPoolExecutor(workers, initializer=_init, initargs=(split, pos, missing)) as ex:
            for n_done, r in enumerate(ex.map(_one, todo_j, chunksize=1), 1):
                i = pos[r["j"]]
                for k in missing:
                    if i not in done[k]:
                        fhs[k].write(json.dumps({"i": i, "name": r["name"], "m": r["m"][k]}) + "\n")
                        fhs[k].flush()
                        done[k].add(i)
                tfh.write(json.dumps({"i": i, "secs": r["secs"]}) + "\n")
                tfh.flush()
                el = time.time() - t_start
                print(f"[planner_ablation {split}] window {i} ({n_done}/{len(todo_j)}), {el:.0f} s elapsed, "
                      f"eta {el / n_done * (len(todo_j) - n_done):.0f} s", flush=True)
    finally:
        for fh in fhs.values():
            fh.close()
        tfh.close()


def estimate(split: str, out: Path, workers: int, which: str) -> None:
    """Seconds per window per arm from timing.jsonl, and the wall time of the full split at ``workers`` workers."""
    import numpy as np

    import r13
    path = out / split / "timing.jsonl"
    if not path.exists():
        print("no timing yet", flush=True)
        return
    rows = [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
    per: dict[str, list[float]] = {}
    for r in rows:
        for k, s in r["secs"].items():
            per.setdefault(k, []).append(s)
    labels = list(arms(which))
    print(f"\nseconds per window per arm ({len(rows)} timed windows, {split}):")
    total = 0.0
    for k in labels:
        if k in per:
            m = float(np.mean(per[k]))
            total += m
            print(f"  {k:24s} {m:7.2f} s  (max {max(per[k]):.1f})")
        else:
            print(f"  {k:24s}    -- not timed")
    for sp, n in (("rp9", r13.n_windows("rp9")), ("dev6", r13.n_windows("dev6"))):
        print(f"estimated full run on {sp} ({n} windows, {len(labels)} arms, {workers} workers): "
              f"{total * n / workers / 3600:.1f} h wall ({total * n / 3600:.1f} CPU-h)", flush=True)


# ----------------------------------------------------------------------------------------------- score
def load_rows(split: str, out: Path, labels: list[str]) -> list[dict[str, Any]]:
    d = out / split
    pos = json.loads((d / "positions.json").read_text())
    rows: dict[int, dict[str, Any]] = {i: {"name": None, "m": {}} for i in pos}
    for lab in labels:
        p = d / f"{lab}.jsonl"
        if not p.exists():
            raise SystemExit(f"{lab}: no rows at {p}")
        got = {}
        for e in (json.loads(x) for x in p.read_text().splitlines() if x.strip()):
            got[e["i"]] = e
        miss = [i for i in pos if i not in got]
        if miss:
            raise SystemExit(f"{lab}: {len(miss)} of {len(pos)} windows missing (first {miss[:5]})")
        for i in pos:
            rows[i]["name"] = got[i]["name"]
            rows[i]["m"][lab] = got[i]["m"]
    return [rows[i] for i in pos]


def contrast(rows: list[dict[str, Any]], x: list[str], y: list[str], metrics: tuple[str, ...]) -> dict[str, Any]:
    """Paired recording-clustered bootstrap of arm set ``x`` (seed-mean) minus arm set ``y`` (seed-mean), oriented
    so that a positive diff favours ``x`` (claim13.one's convention: HIGHER / lower-is-better per metric)."""
    import numpy as np

    import claim13
    cl = [claim13.recording_of(r["name"]) for r in rows]
    res = {}
    for m in metrics:
        a = np.mean([[r["m"][l][m] for r in rows] for l in x], axis=0)
        b = np.mean([[r["m"][l][m] for r in rows] for l in y], axis=0)
        diff = (a - b) if claim13.HIGHER.get(m) else (b - a)
        try:                                                 # plain superiority (margin 0) for every metric, NI ones too
            t = claim13.clustered_bootstrap(diff, cl, 0.0, 0.05, PAIR_SEED)
            res[m] = {"diff": float(diff.mean()), "ci": [t.ci_low, t.ci_high], "p": float(t.p_sup)}
        except Exception as e:                               # too few clusters in a dry run, for example
            res[m] = {"diff": float(diff.mean()), "ci": None, "p": None, "note": str(e)[:80]}
    return res


def oriented(rows: list[dict[str, Any]], labs: list[str], m: str) -> float:
    import claim13
    import numpy as np
    v = float(np.mean([[r["m"][l][m] for r in rows] for l in labs]))
    return v if claim13.HIGHER.get(m) else -v


def score(split: str, out: Path, which: str) -> dict[str, Any]:
    import numpy as np

    import claim13
    import specs13
    labels = list(arms(which))
    rows = load_rows(split, out, labels)
    n = len(rows)
    print(f"[planner_ablation score] {split}: {n} windows, {len(labels)} arms\n")
    print(f"{'arm':24s} " + " ".join(f"{m:>10s}" for m in SHOW))
    means = {}
    for lab in labels:
        means[lab] = {m: float(np.mean([r["m"][lab][m] for r in rows])) for m in SHOW}
        print(f"{lab:24s} " + " ".join(f"{means[lab][m]:10.4f}" for m in SHOW))
    seeds = lambda pre: [f"{pre}_s{k}" for k in range(5)]  # noqa: E731
    variants = {"full_ml": seeds("full_ml"), "planner_a1": seeds("planner_a1"), "ttpmpc_trig": seeds("ttpmpc_trig")}
    if which == "all":
        variants["ttpmpc6_trig"] = seeds("ttpmpc6_trig")
    pool = {c: f"pool_{c}" for c in specs13.POOL}
    result: dict[str, Any] = {"split": split, "n_windows": n, "means": means, "target": {}, "contrasts": {},
                              "decomposition": {}}
    print("\nclaim13 simulator target (descriptive here; the registered tests' logic, alpha 0.05, seed SEED_DECIDE):")
    for v, labs in variants.items():
        try:
            t = claim13.sim_target(rows, labs, pool, claim13.SEED_DECIDE)
            bad = [f"{c}:{m} {x['diff']:+.4f} p{x['p']:.3f}" for c, cc in t["units"]["mean"]["comparators"].items()
                   for m, x in cc["tests"].items() if not x["pass"]]
            print(f"  {v:14s} {t['passed']} of {t['of']}; mean-unit misses: {', '.join(bad) or 'none'}")
            result["target"][v] = {"passed": t["passed"], "of": t["of"], "mean_misses": bad}
        except Exception as e:
            print(f"  {v:14s} target not computable ({str(e)[:80]})")
            result["target"][v] = {"error": str(e)[:200]}
    metrics = (*claim13.TESTS, *claim13.SECONDARY)
    pairs = [("full_ml", "planner_a1"), ("full_ml", "ttpmpc_trig"), ("ttpmpc_trig", ["ttpmpc_a1"]),
             ("planner_a1", ["ttpmpc_a1"]), ("full_ml", ["ttpmpc_a1"])]
    if which == "all":
        pairs += [("full_ml", "ttpmpc6_trig"), ("ttpmpc6_trig", ["ttpmpc6_a1"])]
        for c in specs13.POOL:
            pairs.append((["full_ml_s0"], [f"pool_trig_{c}_s0"]))
            pairs.append(([f"pool_trig_{c}_s0"], [f"pool_{c}"]))
    print("\ncontrasts (positive favours the first arm; paired recording-clustered bootstrap, 95% CI, one-sided p):")
    for x, y in pairs:
        xl = variants[x] if isinstance(x, str) else x
        yl = variants[y] if isinstance(y, str) else y
        name = f"{x if isinstance(x, str) else x[0]} - {y if isinstance(y, str) else y[0]}"
        c = contrast(rows, xl, yl, metrics)
        result["contrasts"][name] = c
        print(f"  {name}")
        for m in metrics:
            r = c[m]
            ci = f"[{r['ci'][0]:+.4f}, {r['ci'][1]:+.4f}] p {r['p']:.3f}" if r["ci"] else "(no CI)"
            print(f"      {m:16s} {r['diff']:+.4f} {ci}")
    print("\ndecomposition of (full ML - TTP-MPC+A1), oriented so that positive is better; shares of the planner:")
    print(f"  {'metric':16s} {'total':>9s} {'trig|first':>11s} {'plan|after':>11s} {'plan|first':>11s} "
          f"{'trig|after':>11s} {'planner share (Shapley)':>24s}")
    for m in metrics:
        base = oriented(rows, ["ttpmpc_a1"], m)
        full = oriented(rows, variants["full_ml"], m)
        trig = oriented(rows, variants["ttpmpc_trig"], m)
        plan = oriented(rows, variants["planner_a1"], m)
        total = full - base
        t_first, p_after = trig - base, full - trig
        p_first, t_after = plan - base, full - plan
        share = (0.5 * (p_after + p_first)) / total if abs(total) > 1e-12 else float("nan")
        result["decomposition"][m] = {"total": total, "trigger_first": t_first, "planner_after_trigger": p_after,
                                      "planner_first": p_first, "trigger_after_planner": t_after,
                                      "planner_share_shapley": share}
        print(f"  {m:16s} {total:+9.4f} {t_first:+11.4f} {p_after:+11.4f} {p_first:+11.4f} {t_after:+11.4f} "
              f"{share if not math.isnan(share) else float('nan'):24.2f}")
    (out / split / f"score_{which}.json").write_text(json.dumps(result, indent=1))
    print(f"\nwritten {out / split / f'score_{which}.json'}", flush=True)
    return result


# ----------------------------------------------------------------------------------------------- main
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["play", "score", "estimate", "arms"])
    ap.add_argument("--split", default="rp9")
    ap.add_argument("--n", type=int, default=None, help="windows to play (default: the whole split; dry: 20)")
    ap.add_argument("--dry", action="store_true", help=f"smoke test: at most {DRY_MAX} windows spread over the split")
    ap.add_argument("--arms", default="core", choices=["core", "all"])
    ap.add_argument("--workers", type=int, default=int(os.environ.get("WORKERS", "4")))
    ap.add_argument("--out", default="", help="rows directory (default pipeline/r14/planner_runs[_dry])")
    ap.add_argument("--repo", default="", help=f"checkout to import code, models and window caches from "
                                                f"(default {REPO}); never written to")
    a = ap.parse_args()
    if a.repo:
        use_repo(Path(a.repo).resolve())
    out = Path(a.out) if a.out else HERE / ("planner_runs_dry" if a.dry else "planner_runs")
    if a.cmd == "arms":
        print(json.dumps(arms(a.arms), indent=1))
        return
    if a.cmd == "estimate":
        estimate(a.split, out, a.workers, a.arms)
        return
    if a.cmd == "score":
        score(a.split, out, a.arms)
        return
    pos = positions(a.split, a.n, a.dry)
    specs = arms(a.arms)
    t0 = time.time()
    print(f"[planner_ablation] {a.split}: {len(pos)} windows x {len(specs)} arms, {a.workers} workers, rows -> {out}; "
          f"code and inputs from {REPO}", flush=True)
    play(a.split, pos, specs, out, a.workers)
    print(f"[planner_ablation] done in {time.time() - t0:.0f} s", flush=True)
    estimate(a.split, out, a.workers, a.arms)


if __name__ == "__main__":
    main()
