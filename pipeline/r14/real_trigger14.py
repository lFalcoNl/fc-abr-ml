"""R14 fix candidate "real trigger": the abandonment trigger fine-tuned on the REAL player's progress (rp13risk-1,
fairness-5/planner-1 context).  New file; no locked file is edited and none is imported with side effects beyond what
the gates themselves import.

What is REAL here and what is a STUB (also stated in fix_real_trigger.md):

REAL
  * ``build_dataset``: every progress check of the observe-only real run (realplayer11/runs/r10b_obs*, ML r10b, rule
    evaluated each second, never abandoning, so each download is seen to its end with its real outcome) replayed through
    the real player's own controller code (``control.MeasuredSession``) exactly as pipeline/r11_trigeval.py does, so the
    feature vector is ``abandon9.progress_features2`` of the REAL per-second progress.  Labels: ``stall_cont`` is the
    stall the download really caused (fetch_s - buffer_before_s, logged); ``stall_low`` is what abandoning at that second
    would have cost (stale bits drained, two round trips, rung-0 refetch, on the window's trace, as abandonnet10/11's
    bank).  The label "abandoning now helps" = stall_cont > stall_low.  Same label as R10/R11, real features, real outcome.
  * ``finetune``: StallNet-format MLP (128-128-1), warm-started from the seed's own trigger (abandon9c_s{k}.pt),
    L2-SP regularised towards it, class-weighted BCE on the checks where the rule consults the net (usefulness test true).
    Saved in the SAME file format as abandon9c, so ``realplayer13/control.make_abandon`` and ``r11.build`` take it as
    ``abandon_net`` without any code change (the browser needs a spec, not a new rule).
  * ``calibrate_base_thr``: the "same threshold policy as abandon11": the head's base threshold is the value at which the
    head's trigger fires on as many (training) downloads as the old trigger at its own seed threshold x1.0; the rule
    then runs at base x1.5 (``thr_scale`` 1.5, steady test, persist 1, guard off: cand_r11c.json's abandon11 block).
  * ``offline_eval``: leave-windows-out cross-validation on the real downloads (folds by window).
STUB / NOT DONE
  * only ONE real data source is labelled (r10b_obs: 275 windows, 10207 downloads, 59 real stalls).  The closed-loop
    runs (r10b_extra*, r11a/r11c pilots) abandon, so a download's outcome is censored; they are not used for labels.
  * the head is a fine-tune of an MLP; no second architecture, no hyper-parameter search beyond the pre-stated grid.
  * the browser rule needs no new code; the pilot harness (realplayer14) is specified, not written here.
"""
from __future__ import annotations

import json
import math
import sys
import time
import os
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True                       # the main checkout is read only
import numpy as np

HERE = Path(__file__).resolve().parent
MAIN = Path(os.environ.get("FCABR_REPO") or next(q for q in Path(__file__).resolve().parents if (q / "pipeline" / "lock_r13.py").is_file()))
PIPE = MAIN / "pipeline"
RUNS = MAIN / "realplayer11" / "runs"
for p in (str(MAIN / "abr_v2" / "src"), str(PIPE), str(MAIN / "realplayer11")):
    if p not in sys.path:
        sys.path.insert(0, p)

OUT = HERE / "results_real_trigger"
MODELS = OUT / "models"
CAND = PIPE / "p11_specs" / "cand_r11c.json"
THR = (0.24, 0.20, 0.19, 0.22, 0.19)                  # cand_r10b.json abandon_threshold per seed (re-read in seed_thresholds)
FILL = 0.5
SCALE = 1.5                                           # cand_r11c.json abandon11.thr_scale

# pre-stated head hyper-parameters (grid is in exp_real_trigger.py, fixed before the first cross-validation)
HP = {"epochs": 12, "lr": 3e-4, "l2sp": 3e-3, "pos_weight": 20.0, "batch": 512}


def seed_thresholds() -> list[float]:
    spec = json.loads((PIPE / "p10_specs" / "cand_r10b.json").read_text())
    return [float(s["abandon_threshold"]) for s in spec["seeds"]]


# ----------------------------------------------------------------------------------------------------- dataset

def _session(item: tuple[int, list[dict[str, Any]]], idx: list[int], checks: Any, decides: Any, win: Any
             ) -> dict[str, list[Any]]:
    """One observed session -> a dict of per-check columns (see build_dataset)."""
    from control import Download, MeasuredSession

    from abr.eval.abandon import _deliver
    from abr.eval.abandon9 import progress_features2, session_context
    from abr.eval.abandon10 import queue_estimate, steady_fires, worth_it
    pos, log = item
    i = idx[pos]
    ms = MeasuredSession(f"r10b_s{i % 5}")
    rule = ms.abandon
    col: dict[str, list[Any]] = {k: [] for k in ("x", "pos", "i", "j", "k", "got", "useful", "steady", "p_old",
                                                  "thr", "stall_cont", "stall_low", "mism")}
    for j, x in enumerate(log):
        if j > 0:
            p = log[j - 1]
            ms.record(Download(int(p["rung"]), p["bytes"] * 8 / 1000.0, float(p["fetch_s"]), float(p["final_s"]),
                               float(p["ttfb_s"]) * 1000.0, bool(p["abandoned"])))
        d = decides[f"w{pos}-ml"][j]
        rung = ms.decide(float(d["buffer_s"]), bool(d["playing"]))
        cs = checks.get((f"w{pos}-ml", j), [])
        if not ms.checking or not cs or rung != x["rung"]:
            col["mism"].append(int(rung != x["rung"]))
            continue
        r0, sizes, _ = ms._request
        ctx, lvl, rtt_ms = session_context(ms.policy)
        q = rule.fill * queue_estimate(ms.policy)
        buf, seg = float(cs[0]["buffer_s"]), ms.ladder.segment_duration_s
        stall_cont = max(0.0, float(x["fetch_s"]) - float(x["buffer_before_s"])) if bool(d["playing"]) else 0.0
        t0 = float(x["request_t"])
        prev, rates = 0.0, []
        for c in cs:
            k, got = float(c["sec"]), float(c["got_kbit"])
            rtt_s = c["ttfb_s"] if c["ttfb_s"] is not None else k
            rates.append(got - prev)
            xf = progress_features2(k, got, rates, sizes[r0], sizes[0], buf, seg, r0, len(sizes), ctx, lvl, rtt_ms)
            prev = got
            rate = rates[-1] / max(1e-3, min(1.0, k - rtt_s))
            stale = min(q, max(0.0, sizes[r0] - got))
            useful = worth_it(sizes[r0], got, sizes[0], rate, rtt_s, stale)
            steady = bool(useful and len(rates) >= 2 and min(rates[-2:]) >= 0.8 * max(rates[-2:]) > 0.0 and
                          steady_fires(sizes[r0], got, sizes[0], rate, rtt_s, stale, buf - k, rule.margin_s))
            p_old = float(rule.net.prob(xf[None, :])[0]) if useful else 0.0
            e2, _, _ = _deliver(win, t0 + k, stale + sizes[0], 2.0 * rtt_s, True)      # abandon at k (trace)
            low = max(0.0, e2 - t0 - float(x["buffer_before_s"]))
            for name, v in (("x", xf), ("pos", pos), ("i", i), ("j", j), ("k", k), ("got", got), ("useful", useful),
                            ("steady", steady), ("p_old", p_old), ("thr", rule.threshold), ("stall_cont", stall_cont),
                            ("stall_low", low), ("mism", 0)):
                col[name].append(v)
    return col


def build_dataset(tag: str = "r10b_obs", limit: int = 0, path: Path | None = None) -> dict[str, np.ndarray]:
    """Per-check table of an observe-only run, cached as npz.  ``limit`` > 0: only the first N sessions (smoke)."""
    path = path or OUT / f"dataset_{tag}{'_n%d' % limit if limit else ''}.npz"
    if path.exists():
        return {k: v for k, v in np.load(path).items()}
    import torch
    torch.set_num_threads(1)
    import gate_rp9
    import r9
    import r11                                        # noqa: F401  (registers the rp9 week as development split "rp9")
    import r11_progress
    idx = json.loads((RUNS / f"{tag}.indices.json").read_text())
    logs = {e["i"]: e["logs"]["ml"]["log"] for e in gate_rp9.log_lines(RUNS / f"{tag}.jsonl.logs.jsonl.gz")}
    order = sorted(logs)[: limit or None]
    wins = dict(zip(order, r9.windows("rp9", [idx[p] for p in order]), strict=True))
    checks, decides = r11_progress.checks_by_download(tag), r11_progress.decides_by_session(tag)
    cols: dict[str, list[Any]] = {}
    t0 = time.time()
    for n, pos in enumerate(order):
        c = _session((pos, logs[pos]), idx, checks, decides, wins[pos])
        for k, v in c.items():
            cols.setdefault(k, []).extend(v)
        if n % 25 == 0:
            print(f"[dataset {tag}] {n + 1}/{len(order)} sessions {len(cols['k'])} checks {time.time() - t0:.0f}s",
                  flush=True)
    out = {k: (np.stack(v).astype(np.float32) if k == "x" else np.asarray(v, dtype=np.float64)) for k, v in cols.items()}
    out["n_rung_mismatch"] = np.asarray([int(np.sum(out.pop("mism")))])
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez(path.with_suffix(".tmp.npz"), **out)
    path.with_suffix(".tmp.npz").rename(path)
    return out


def download_ids(ds: dict[str, np.ndarray]) -> np.ndarray:
    """An integer per (session, download) so checks of one download can be grouped."""
    return (ds["pos"] * 1000 + ds["j"]).astype(np.int64)


# --------------------------------------------------------------------------------------------------------- head

def load_pt(path: Path) -> dict[str, Any]:
    import torch
    return torch.load(path, map_location="cpu", weights_only=False)


def _net(width: int) -> Any:
    import torch
    return torch.nn.Sequential(torch.nn.Linear(width, 128), torch.nn.ReLU(), torch.nn.Linear(128, 128),
                               torch.nn.ReLU(), torch.nn.Linear(128, 1))


def finetune(ds: dict[str, np.ndarray], rows: np.ndarray, seed: int, hp: dict[str, float] | None = None,
             base: Path | None = None) -> dict[str, Any]:
    """Warm-start from abandon9c_s{seed}, L2-SP towards it, on ``rows`` (bool mask) where the net is consulted."""
    import torch
    hp = {**HP, **(hp or {})}
    d = load_pt(base or PIPE / "p9_models" / f"abandon9c_s{seed}.pt")
    mu, sd = np.asarray(d["mu"], np.float32), np.asarray(d["sd"], np.float32)
    net = _net(len(mu))
    net.load_state_dict(d["state"])
    ref = [p.detach().clone() for p in net.parameters()]
    sel = rows & (ds["useful"] > 0)
    x = torch.as_tensor((ds["x"][sel] - mu) / sd)
    y = torch.as_tensor((ds["stall_cont"][sel] > ds["stall_low"][sel] + 1e-6).astype(np.float32))
    torch.manual_seed(7000 + seed)
    opt = torch.optim.Adam(net.parameters(), hp["lr"])
    for _ in range(int(hp["epochs"])):
        perm = torch.randperm(len(x))
        for a in range(0, len(x), int(hp["batch"])):
            b = perm[a: a + int(hp["batch"])]
            lg = net(x[b])[:, 0]
            w = 1.0 + (hp["pos_weight"] - 1.0) * y[b]
            loss = (torch.nn.functional.binary_cross_entropy_with_logits(lg, y[b], weight=w, reduction="sum")
                    / w.sum()) + hp["l2sp"] * sum(((p - r) ** 2).sum() for p, r in zip(net.parameters(), ref))
            opt.zero_grad()
            loss.backward()
            opt.step()
    return {"state": net.state_dict(), "mu": mu, "sd": sd, "seed": 7000 + seed,
            "n_rows": int(sel.sum()), "n_pos": int(y.sum().item())}


class Head:
    """Numpy forward of a fine-tuned checkpoint (StallNet's maths, from a dict)."""

    def __init__(self, d: dict[str, Any]) -> None:
        self.mu, self.sd = d["mu"], d["sd"]
        self.w = [d["state"][f"{i}.weight"].numpy() for i in (0, 2, 4)]
        self.b = [d["state"][f"{i}.bias"].numpy() for i in (0, 2, 4)]

    def prob(self, x: np.ndarray) -> np.ndarray:
        h = (x - self.mu) / self.sd
        for i in range(3):
            h = h @ self.w[i].T + self.b[i]
            if i < 2:
                h = np.maximum(h, 0.0)
        return 1.0 / (1.0 + np.exp(-h[:, 0]))


def save_head(d: dict[str, Any], path: Path) -> None:
    import torch
    path.parent.mkdir(parents=True, exist_ok=True)
    torch.save({"state": d["state"], "mu": d["mu"], "sd": d["sd"], "seed": d["seed"]}, path)


def calibrate_base_thr(p_new: np.ndarray, rows: np.ndarray, ds: dict[str, np.ndarray], target_fires: int) -> float:
    """Base threshold: the head's trigger (without the steady test) fires on ``target_fires`` downloads of ``rows``."""
    dl = download_ids(ds)
    sel = rows & (ds["useful"] > 0)
    best: dict[int, float] = {}
    for g, p in zip(dl[sel], p_new[sel], strict=True):                  # a download fires at its maximum probability
        best[int(g)] = max(best.get(int(g), 0.0), float(p))
    mx = np.sort(np.fromiter(best.values(), float))[::-1]
    if target_fires >= len(mx):
        return 0.0
    return float((mx[target_fires - 1] + mx[target_fires]) / 2.0)


def old_trigger_fires(ds: dict[str, np.ndarray], rows: np.ndarray) -> int:
    """Downloads of ``rows`` on which the old trigger alone (seed threshold x1.0) fires."""
    dl = download_ids(ds)
    sel = rows & (ds["useful"] > 0) & (ds["p_old"] > ds["thr"])
    return int(len(set(dl[sel].tolist())))


# ----------------------------------------------------------------------------------------------- offline scoring

def fire_second(ds: dict[str, np.ndarray], sel: np.ndarray, p: np.ndarray, thr: np.ndarray) -> dict[int, tuple[float, int]]:
    """{download id: (second, row index)} of the rule's first fire: useful and (steady or p > thr)."""
    dl = download_ids(ds)
    out: dict[int, tuple[float, int]] = {}
    for r in np.flatnonzero(sel):
        g = int(dl[r])
        if g in out:
            continue
        if ds["useful"][r] > 0 and (ds["steady"][r] > 0 or p[r] > thr[r]):
            out[g] = (float(ds["k"][r]), int(r))
    return out


def score(ds: dict[str, np.ndarray], sel: np.ndarray, fires: dict[int, tuple[float, int]], ref: dict[int, tuple[float, int]]
          ) -> dict[str, float]:
    """False alarms, stalled downloads fired on, how many no later than ``ref``, first-order stall seconds averted."""
    dl = download_ids(ds)
    stall: dict[int, float] = {}
    for r in np.flatnonzero(sel):
        stall.setdefault(int(dl[r]), float(ds["stall_cont"][r]))
    n_dl = len(stall)
    fa = sum(1 for g in fires if stall[g] == 0.0)
    st = [g for g in fires if stall[g] > 0.0]
    n_stalled = sum(1 for v in stall.values() if v > 0.0)
    late = sum(1 for g in st if g in ref and fires[g][0] <= ref[g][0])
    averted = sum(max(0.0, float(ds["stall_cont"][fires[g][1]] - ds["stall_low"][fires[g][1]])) for g in st)
    hurt = sum(max(0.0, float(ds["stall_low"][fires[g][1]] - ds["stall_cont"][fires[g][1]])) for g in fires)
    return {"downloads": n_dl, "stalled_downloads": n_stalled, "fires": len(fires), "false_alarms": fa,
            "stalled_fired": len(st), "stalled_fired_no_later_than_ref": late,
            "stall_s_averted_first_order": round(averted, 2), "stall_s_added_by_refetch": round(hurt, 2)}


def offline_eval(ds: dict[str, np.ndarray], folds: int = 5, hp: dict[str, float] | None = None, seeds: int = 5,
                 scales: tuple[float, ...] = (1.0, 1.25, 1.5, 2.0, 3.0), log: Any = print) -> dict[str, Any]:
    """Leave-windows-out CV.  Window fold = (pos mod folds).  Per fold: 5 heads fine-tuned on the other folds' checks,
    base thresholds calibrated on the other folds (fires matched to the old trigger at x1.0), then the held-out fold's
    downloads are scored with head k = window i mod 5 at base x scale.  Reference rule: old trigger x1.5 + steady."""
    pos = ds["pos"].astype(int)
    n = len(pos)
    p_new = np.zeros(n)
    base_thr = np.zeros(n)
    fold_info = []
    for f in range(folds):
        test = (pos % folds) == f
        train = ~test
        heads, bt = {}, {}
        for k in range(seeds):
            t0 = time.time()
            d = finetune(ds, train, k, hp)
            heads[k] = Head(d)
            # calibration of the base threshold is done per seed on the TRAIN folds' checks of that seed's windows
            own = train & ((ds["i"].astype(int) % 5) == k)
            pn = heads[k].prob(ds["x"])
            bt[k] = calibrate_base_thr(pn, own, ds, old_trigger_fires(ds, own))
            log(f"[cv fold {f}] seed {k}: {d['n_rows']} rows {d['n_pos']} pos, base thr {bt[k]:.4f} (old {THR[k]}) "
                f"{time.time() - t0:.1f}s")
        for k in range(seeds):
            m = test & ((ds["i"].astype(int) % 5) == k)
            p_new[m] = heads[k].prob(ds["x"][m])
            base_thr[m] = bt[k]
        fold_info.append({"fold": f, "base_thr": [round(bt[k], 4) for k in range(seeds)]})
    allrows = np.ones(n, dtype=bool)
    ref_fires = fire_second(ds, allrows, ds["p_old"], ds["thr"] * SCALE)
    r10_fires = fire_second(ds, allrows, ds["p_old"], ds["thr"])
    res: dict[str, Any] = {"folds": fold_info, "r10_rule_x1.0": score(ds, allrows, r10_fires, r10_fires),
                           "r11c_rule_x1.5_reference": score(ds, allrows, ref_fires, r10_fires), "heads": {}}
    for sc in scales:
        fires = fire_second(ds, allrows, p_new, base_thr * sc)
        res["heads"][f"x{sc}"] = score(ds, allrows, fires, r10_fires)
        # decomposition: steady-test fires are untouched by any trigger
        res["heads"][f"x{sc}"]["trigger_only_fires"] = int(sum(1 for g, (k, r) in fires.items() if ds["steady"][r] == 0))
    # old trigger at the same x-scales for the equal-footing curve
    res["old_trigger_curve"] = {f"x{sc}": score(ds, allrows, fire_second(ds, allrows, ds["p_old"], ds["thr"] * sc),
                                                r10_fires) for sc in scales}
    mults = tuple(round(0.8 + 0.05 * i, 2) for i in range(0, 45))                      # 0.8 .. 3.0
    res["frontier_head"] = {f"x{m}": score(ds, allrows, fire_second(ds, allrows, p_new, base_thr * m), r10_fires)
                            for m in mults}
    res["frontier_old"] = {f"x{m}": score(ds, allrows, fire_second(ds, allrows, ds["p_old"], ds["thr"] * m), r10_fires)
                           for m in mults if m >= 0.8}
    res["equal_fa"] = {"reference_fa": res["r11c_rule_x1.5_reference"]["false_alarms"],
                       "r11c": res["r11c_rule_x1.5_reference"],
                       "head": at_most_fa(res["frontier_head"], res["r11c_rule_x1.5_reference"]["false_alarms"])}
    res["_p_new"] = p_new
    res["_base_thr"] = base_thr
    return res


def at_most_fa(frontier: dict[str, dict[str, float]], fa: int) -> dict[str, Any]:
    """The frontier point with the most fires among those with at most ``fa`` false alarms (the equal-footing point)."""
    ok = [(k, v) for k, v in frontier.items() if v["false_alarms"] <= fa]
    k, v = max(ok, key=lambda kv: (kv[1]["fires"], kv[1]["stalled_fired_no_later_than_ref"]))
    return {"mult": k, **v}


def specs14(head_dir: Path, base_thr: list[float], rel: bool = True) -> dict[str, Any]:
    """r11c's five seed specs with the trigger replaced by the fine-tuned head and its calibrated base threshold.
    cand_r11c.json is read through pipeline/cand13.specs (unchanged); only ``abandon_net``/``abandon_threshold`` change,
    the rule tuple stays ('learned11', (1.5, 0, 0.5, inf, 1, 1, 1))."""
    import cand13
    out = {}
    for k, v in cand13.specs("r11c").items():
        s = json.loads(json.dumps(v))
        seed = int(k.rsplit("_s", 1)[1])
        path = head_dir / f"abandon14_s{seed}.pt"
        s["abandon_net"] = str(path.relative_to(MAIN)) if (rel and str(path).startswith(str(MAIN))) else str(path)
        s["abandon_threshold"] = float(base_thr[seed])
        out[k] = s
    return out
