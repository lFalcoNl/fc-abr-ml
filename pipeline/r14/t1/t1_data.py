"""R14 T1: labelled real-browser progress checks of the ML's abandonment rule (development data only).

Sources (all burned / development):
  * realplayer11/runs/r10b_obs   observe-only real run (ML r10b rule evaluated each second, never abandons): every
                                 download is seen to its end, so the continue outcome is the REAL logged one.
  * realplayer11/runs/r11c_pilot closed-loop real pilot of r11c: real per-second checks up to r11c's fire; a fired
                                 download's continue outcome is counterfactual (real progress up to the fire second,
                                 then the window's trace for the rest).
  * RP13 (pipeline/p13_runs/sealed_rp13, burned): ran WITHOUT RP13_CHECKLOG, so no per-second progress or trigger
                                 state was logged; see t1_rp13.py (per-download fires, trace-labelled).

Per check we store the RAW inputs of abandon11.condition11 (so every knob of the learned11 rule can be re-evaluated
exactly offline): k, got, last two per-second deliveries, sizes, buffer, rtt, stale queue, the usefulness test, the
learned trigger's probability (abandon9c of the session's seed via the real controller code), the seed threshold,
and the labels: stall_cont (stall if the download is continued to its end) and stall_low (stall if abandoned at k:
stale bits drained, two round trips, rung-0 refetch on the trace; as real_trigger14 / abandonnet10-11).
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
import numpy as np

HERE = Path(__file__).resolve().parent
MAIN = Path("/home/user/fc-abr")
PIPE = MAIN / "pipeline"
RUNS = MAIN / "realplayer11" / "runs"
for p in (str(MAIN / "abr_v2" / "src"), str(PIPE), str(MAIN / "realplayer11")):
    if p not in sys.path:
        sys.path.insert(0, p)
OUT = HERE / "results"
COLS = ("pos", "i", "seed", "j", "k", "got", "r_last", "r_prev", "size_r", "size_0", "buf", "rtt_s", "q", "useful",
        "p_old", "thr", "stall_cont", "stall_low", "fired_real", "cont_real", "playing")


def _session(pos: int, i: int, log: list[dict[str, Any]], checks: Any, decides: list[dict[str, Any]], win: Any,
             tag: str) -> tuple[dict[str, list[Any]], int]:
    from control import Download, MeasuredSession

    from abr.eval.abandon import _deliver
    from abr.eval.abandon9 import session_context
    from abr.eval.abandon10 import queue_estimate, worth_it
    sid = f"w{pos}-ml"
    pol = decides[0].get("policy") if decides and decides[0].get("policy") else f"r10b_s{i % 5}"
    if tag == "r10b_obs":
        pol = f"r10b_s{i % 5}"
    ms = MeasuredSession(pol)
    rule = ms.abandon
    col: dict[str, list[Any]] = {k: [] for k in COLS}
    mism = 0
    for j, x in enumerate(log):
        if j > 0:
            p = log[j - 1]
            ms.record(Download(int(p["rung"]), p["bytes"] * 8 / 1000.0, float(p["fetch_s"]), float(p["final_s"]),
                               float(p["ttfb_s"]) * 1000.0, bool(p["abandoned"])))
        if j >= len(decides):
            break
        d = decides[j]
        rung = ms.decide(float(d["buffer_s"]), bool(d["playing"]))
        want = int(x.get("decided", x["rung"])) if x.get("abandoned") else int(x["rung"])
        if x.get("abandoned") and x.get("abandoned_info"):
            want = int(x["abandoned_info"]["from"])
        cs = checks.get((sid, j), [])
        if rung != want:
            mism += 1
            continue
        if not ms.checking or not cs:
            continue
        r0, sizes, _ = ms._request
        ctx, lvl, rtt_ms = session_context(ms.policy)
        q = rule.fill * queue_estimate(ms.policy)
        buf = float(cs[0]["buffer_s"])
        t0 = float(x["request_t"])
        bb = float(x["buffer_before_s"])
        fired = bool(x.get("abandoned"))
        playing = bool(d["playing"])
        if not fired:
            stall_cont = max(0.0, float(x["fetch_s"]) - bb) if playing else 0.0
        else:                                   # counterfactual: real progress to the fire, trace for the rest
            kf, gf = float(cs[-1]["sec"]), float(cs[-1]["got_kbit"])
            e, _, _ = _deliver(win, t0 + kf, max(0.0, sizes[r0] - gf), 0.0, True)
            stall_cont = max(0.0, e - t0 - bb) if playing else 0.0
        from abr.eval.abandon9 import progress_features2
        prev, rates = 0.0, []
        for c in cs:
            k, got = float(c["sec"]), float(c["got_kbit"])
            rtt_s = c["ttfb_s"] if c["ttfb_s"] is not None else k
            rates.append(got - prev)
            xf = progress_features2(k, got, rates, sizes[r0], sizes[0], buf, ms.ladder.segment_duration_s, r0,
                                    len(sizes), ctx, lvl, rtt_ms)
            prev = got
            rate = rates[-1] / max(1e-3, min(1.0, k - rtt_s))
            stale = min(q, max(0.0, sizes[r0] - got))
            useful = worth_it(sizes[r0], got, sizes[0], rate, rtt_s, stale)
            p_old = float(rule.net.prob(xf[None, :])[0]) if useful else 0.0
            e2, _, _ = _deliver(win, t0 + k, stale + sizes[0], 2.0 * rtt_s, True)
            low = max(0.0, e2 - t0 - bb) if playing else 0.0
            vals = {"pos": pos, "i": i, "seed": i % 5, "j": j, "k": k, "got": got, "r_last": rates[-1],
                    "r_prev": rates[-2] if len(rates) >= 2 else np.nan, "size_r": sizes[r0], "size_0": sizes[0],
                    "buf": buf, "rtt_s": float(rtt_s), "q": q, "useful": useful, "p_old": p_old,
                    "thr": rule.threshold, "stall_cont": stall_cont, "stall_low": low, "fired_real": fired,
                    "cont_real": not fired, "playing": playing}
            for name in COLS:
                col[name].append(vals[name])
    return col, mism


def build(tag: str) -> dict[str, np.ndarray]:
    path = OUT / f"checks_{tag}.npz"
    if path.exists():
        return dict(np.load(path))
    import torch
    torch.set_num_threads(1)
    import gate_rp9
    import r9
    import r11  # noqa: F401  (registers rp9)
    import r11_progress
    idx = json.loads((RUNS / f"{tag}.indices.json").read_text())
    key = "ml"
    logs = {}
    for e in gate_rp9.log_lines(RUNS / f"{tag}.jsonl.logs.jsonl.gz"):
        lg = e["logs"]
        k2 = key if key in lg else next(n for n in lg if n.startswith("ml") or n.startswith("r1"))
        logs[e["i"]] = lg[k2]["log"]
    order = sorted(logs)
    wins = dict(zip(order, r9.windows("rp9", [idx[p] for p in order]), strict=True))
    checks, decides = r11_progress.checks_by_download(tag), r11_progress.decides_by_session(tag)
    cols: dict[str, list[Any]] = {k: [] for k in COLS}
    t0, mism = time.time(), 0
    for n, pos in enumerate(order):
        c, m = _session(pos, idx[pos], logs[pos], checks, decides.get(f"w{pos}-ml", []), wins[pos], tag)
        mism += m
        for k, v in c.items():
            cols[k].extend(v)
        if n % 25 == 0:
            print(f"[{tag}] {n + 1}/{len(order)} sessions {len(cols['k'])} checks mism {mism} {time.time() - t0:.0f}s",
                  flush=True)
    out = {k: np.asarray(v, dtype=np.float64) for k, v in cols.items()}
    out["n_rung_mismatch"] = np.asarray([mism])
    OUT.mkdir(parents=True, exist_ok=True)
    np.savez(path.with_suffix(".tmp.npz"), **out)
    path.with_suffix(".tmp.npz").rename(path)
    return out


def summary(ds: dict[str, np.ndarray]) -> dict[str, Any]:
    dl = ds["pos"] * 1000 + ds["j"]
    u, first = np.unique(dl, return_index=True)
    sc = ds["stall_cont"][first]
    return {"checks": int(len(dl)), "downloads_checked": int(len(u)), "windows": int(len(np.unique(ds["pos"]))),
            "stalled_if_continued": int((sc > 0).sum()), "stall_s_if_continued": round(float(sc.sum()), 2),
            "fired_real": int(ds["fired_real"][first].sum()), "useful_checks": int(ds["useful"].sum()),
            "helpful_checks": int(((ds["stall_cont"] > ds["stall_low"] + 1e-6) & (ds["useful"] > 0)).sum()),
            "rung_mismatches": int(ds["n_rung_mismatch"][0])}


if __name__ == "__main__":
    for t in sys.argv[1:] or ["r10b_obs", "r11c_pilot"]:
        print(t, json.dumps(summary(build(t))), flush=True)
