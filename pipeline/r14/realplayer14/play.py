"""R14 copy of realplayer13/play.py (PIPELINE_R14.md 6.3). Changes, each tested in tests/test_play14.py with fakes:
- a session that fails is retried INSIDE the lane: the whole window (every slot, same order, same lane) is replayed up to
  RETRIES times (``from_findings14.run_window_with_retry``); R13 let the exception kill the lane and the keeper then
  restarted all 8 lanes;
- a window that fails RETRIES + 1 times becomes a row ``{"failed": true, "failure": {...}}`` (no metrics, no log): the gate
  excludes it from every slot (PREREG_R14 D11, ``claim14.final``) and the keeper does not replay it;
- a dead decider still kills the lane (every later window would fail for the same reason);
- the per-window print carries no metric (statistics-7: nobody may see a window's QoE before the analysis);
- rows carry ``retries`` (the failed attempts of a window that finally succeeded).
R13 copy of realplayer11/play.py (real rows carry the SSIM metrics; the simulator column is R13's physics v5).

Play trace windows in the real player across parallel lanes; one JSON row per window, resumable.

A job is one window: every policy of the job plays it once, in a per-window order drawn from a fixed seed, on one
lane (so the policies of a window share a lane and run back to back). A lane is a process with its own decision
worker; every session is its own mahimahi shell (``harness.run_session``); one segment server serves all lanes. A row holds, per policy, the metrics4 of the
real session, the metrics4 of the same policy on the same window in the simulator, and the player's log (gzip
JSON lines file). Rows already present in the output are skipped, so an interrupted run resumes where it stopped.
"""
from __future__ import annotations

import gzip
import json
import multiprocessing as mp
import random
from collections.abc import Callable
from pathlib import Path
from typing import Any

from harness import Decider, SegmentServer, run_session, stage, stalls_of, to_session


def _sim_metrics(policy: str, bw: list[float], rtt: list[float], name: str) -> dict[str, float]:
    """The same policy on the same window in R13's simulator (physics v5, fill 0.5, its own abandonment rule or A1;
    Fugu on the trace-estimated TCP_INFO), with the SSIM metrics: ``r13.play_one``."""
    import r13
    import specs13
    from abr.data.traces import Trace, TraceSample
    from control import make_policy
    tr = Trace(name, 0, tuple(TraceSample(b, r, 0.0, 0.0, 0.0, 0.0) for b, r in zip(bw, rtt)))
    return r13.play_one(make_policy(policy), tr, specs13.tcp_stats())


def _real_metrics(res: dict[str, Any], name: str) -> dict[str, float]:
    """metrics4 of the real session, with the SSIM metrics (metrics13) of its rungs and stalls."""
    from metrics13 import session_ssim
    from p4 import metrics4
    s = to_session(res, name)
    return {**metrics4(s), **session_ssim(s)}


RETRIES = 3          # whole-window replays after a failed session (TODO(D11): the registered N)


def _play_job(job: dict[str, Any], lane: int, decider: Any, run: Callable[..., dict[str, Any]] = run_session,
              real: Callable[[dict[str, Any], str], dict[str, float]] | None = None,
              sim: Callable[[str, list[float], list[float], str], dict[str, float]] | None = None,
              retries: int = RETRIES) -> dict[str, Any]:
    """One window on one lane: every slot back to back, replayed whole on a failure; the finished row or a failed row."""
    from from_findings14 import run_window_with_retry
    real = real or _real_metrics
    sim = sim or _sim_metrics

    def run_slot(sid: str, pol: str) -> dict[str, Any]:
        return run(decider, sid, pol, job["bw"], job["rtt"], job["n_segments"])
    wid = f"w{job['i']}"
    try:
        got, tries = run_window_with_retry(run_slot, job["order"], wid, retries=retries)
    except RuntimeError as e:
        if decider.proc.poll() is not None:
            raise RuntimeError(f"the decider of lane {lane} died: {e}") from e
        return {"i": job["i"], "name": job["name"], "lane": lane, "order": job["order"], "failed": True,
                "failure": {"error": str(e)[:300]}, "retries": retries + 1}
    out: dict[str, Any] = {"i": job["i"], "name": job["name"], "lane": lane, "order": job["order"], "retries": len(tries),
                           "real": {}, "sim": {}, "hiccups": {}, "cpu_busy": {}, "logs": {}}
    if tries:
        out["tries"] = tries
    for slot, pol in job["order"]:
        res = got[slot]
        res["bw_kbps"] = job["bw"]
        out["real"][slot] = real(res, job["name"])
        out["sim"][slot] = sim(pol, job["bw"], job["rtt"], job["name"])
        out["hiccups"][slot] = len(res["stalls"]) - len(stalls_of(res))
        out["cpu_busy"][slot] = res["cpu_busy"]
        out["logs"][slot] = {k: res[k] for k in ("log", "stalls", "startup_s", "t_end", "dropped", "server", "link")}
    return out


def _lane_worker(n: int, jobs: Any, results: Any) -> None:
    import torch
    torch.set_num_threads(1)
    decider = Decider(n)
    try:
        while (job := jobs.get()) is not None:
            results.put(_play_job(job, n, decider))
    finally:
        decider.close()


def _next_result(results: Any, lanes: list[Any]) -> dict[str, Any]:
    """The next finished window; raises if a lane process died (a crashed lane would otherwise hang the run)."""
    import queue
    while True:
        try:
            return results.get(timeout=30)
        except queue.Empty:
            dead = [p for p in lanes if p.exitcode not in (None, 0)]
            if dead:
                raise RuntimeError(f"a lane process exited with {dead[0].exitcode}") from None


def play(windows: list[Any], slots: dict[str, Any], n_lanes: int, out: Path, order_seed: int,
         n_segments: int = 49, first_lane: int = 0, only: Callable[[int], bool] | None = None) -> list[dict[str, Any]]:
    """Play every window with every slot's policy; rows (without logs) in window order.

    ``slots`` maps a slot name to a policy name or to a function of the window index returning one (the seed
    rotation of the ML). Logs go to ``out`` with suffix .logs.jsonl.gz. With ``only`` (RP9 Amendment 3: one machine
    of several), only the windows whose index it accepts are played, and the rows returned are the done ones.
    """
    done: dict[int, dict[str, Any]] = {}
    if out.exists():
        done = {r["i"]: r for r in (json.loads(x) for x in out.read_text().splitlines() if x.strip())}
    todo = [i for i in range(len(windows)) if i not in done and (only is None or only(i))]
    if todo:
        stage()
        server = SegmentServer()
        ctx = mp.get_context("spawn")
        jobs, results = ctx.Queue(), ctx.Queue()
        for i in todo:
            w = windows[i]
            pols = [(s, p(i) if callable(p) else p) for s, p in slots.items()]
            random.Random(order_seed * 1_000_003 + i).shuffle(pols)
            jobs.put({"i": i, "name": w.name, "order": pols, "n_segments": n_segments,
                      "bw": [x.bandwidth_kbps for x in w.samples], "rtt": [x.rtt_ms for x in w.samples]})
        lanes = [ctx.Process(target=_lane_worker, args=(n, jobs, results))
                 for n in range(first_lane, first_lane + n_lanes)]
        for _ in lanes:
            jobs.put(None)
        for proc in lanes:
            proc.start()
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("a") as fh, gzip.open(str(out) + ".logs.jsonl.gz", "at") as lg:
            for _ in todo:
                r = _next_result(results, lanes)
                logs = r.pop("logs", None)                      # a failed window has no logs
                if logs is not None:
                    lg.write(json.dumps({"i": r["i"], "logs": logs}) + "\n")
                    lg.flush()
                fh.write(json.dumps(r) + "\n")
                fh.flush()
                done[r["i"]] = r
                print(f"window {r['i']} lane {r['lane']}: " + ("FAILED after retries" if r.get("failed") else
                      f"played ({r['retries']} retries)"), flush=True)       # no metric: nobody reads a window before the analysis
        for proc in lanes:
            proc.join()
        server.close()
        for proc in lanes:
            if proc.exitcode != 0:
                raise RuntimeError(f"lane process exited with {proc.exitcode}")
    return [done[i] for i in range(len(windows)) if only is None or i in done]
