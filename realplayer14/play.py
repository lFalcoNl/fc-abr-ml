"""R14 copy of realplayer13/play.py (PIPELINE_R14.md 6.3). Changes, each tested in tests/test_play14.py with fakes:
- a session that fails is retried INSIDE the lane: the whole window (every slot, same order, same lane) is replayed up to
  RETRIES times (``from_findings14.run_window_with_retry``); R13 let the exception kill the lane and the keeper then
  restarted all 8 lanes;
- a window that fails RETRIES + 1 times with WINDOW-level classes becomes a row ``{"failed": true, "failure": {...}}`` (no metrics, no log): the gate
  excludes it from every slot (PREREG_R14 D11, ``claim14.final``) and the keeper does not replay it;
- a MACHINE-level fault (classes quiet_hang, conn_refused, decider_dead) raises out of the lane instead of
  becoming a failed row (the keeper restarts the shard, the window replays unseen); retries back off 10/30/60 s.
  Phase B review M1: 'timeout' (a session that kept reporting but hit the hard limit) is WINDOW-level now, and 2 or more
  lanes recording any failure within 10 minutes (read from lane_failures.log, only lines since this play started) is a
  machine-level escalation that stops the shard;
- every failed attempt appends ``<UTC> lane L window i attempt a slot S class C`` to the keeper's lane_failures.log, and a
  failed row keeps ``tries`` = every attempt's slot and class;
- rows carry P.1203 variants (p1203 registered, p1203_14, p1203_1080) on both sides and the Chromium sha256 in the logs;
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
import os
import random
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

from harness import ROOT, Decider, SegmentServer, run_session, stage, stalls_of, to_session


P1203_KEEP = ("p1203_14", "p1203_1080")      # the registered input is metrics4's own "p1203"; these two are R14's (metrics-2)


def _p1203_extra(session: Any, registered: float | None = None) -> dict[str, float]:
    """P.1203 variants of one session beyond the registered input: p1203_14 (1080p, the study's ladder, audio MOS 5) and
    p1203_1080 (registered ladder, 1080p). Real and sim sides call this on their own session object. Only the variants
    that are kept (and, for the check, the registered one) are computed (L8). ``registered`` = metrics4's own ``p1203`` of
    the same session: the registered variant recomputed here must equal it (a free consistency check that the variants
    are computed on the same session object); a difference raises."""
    from from_findings14 import p1203_variants
    v = p1203_variants(session, which=(*P1203_KEEP, *(("p1203_reg",) if registered is not None else ())))
    if registered is not None and abs(v["p1203_reg"] - registered) > 1e-9 * max(1.0, abs(registered)):
        raise ValueError(f"P.1203 consistency: the variant code gives {v['p1203_reg']!r} for the registered input, "
                         f"metrics4 gave {registered!r}")
    return {k: v[k] for k in P1203_KEEP}


def _sim_metrics(policy: str, bw: list[float], rtt: list[float], name: str) -> dict[str, float]:
    """The same policy on the same window in R13's simulator (physics v5, fill 0.5, its own abandonment rule or A1;
    Fugu on the trace-estimated TCP_INFO), with the SSIM metrics (``r13.play_one``'s computation, through
    ``from_findings14.play_one14`` which keeps the session) and the P.1203 variants of that session."""
    import specs13
    from from_findings14 import play_one14
    from abr.data.traces import Trace, TraceSample
    from abr.eval import abandon
    from control import make_policy
    tr = Trace(name, 0, tuple(TraceSample(b, r, 0.0, 0.0, 0.0, 0.0) for b, r in zip(bw, rtt)))
    m, session = play_one14(make_policy(policy), tr, specs13.tcp_stats(), abandon.fetch_a1, variants=False)
    return m | _p1203_extra(session, m.get("p1203"))


def _real_metrics(res: dict[str, Any], name: str) -> dict[str, float]:
    """metrics4 of the real session, with the SSIM metrics (metrics13) of its rungs and stalls and the P.1203 variants."""
    from metrics13 import session_ssim
    from p4 import metrics4
    s = to_session(res, name)
    m4 = metrics4(s)
    return {**m4, **session_ssim(s), **_p1203_extra(s, m4.get("p1203"))}


RETRIES = 3          # whole-window replays after a failed session (D11 draft; the gate pins the registered N)


def lane_failure_log(machine: int | None = None) -> Path | None:
    """``pipeline/p14_runs/rp14_ops/m<K>/lane_failures.log`` (the keeper reads its last line, operations-5): the file named
    by $RP14_LANE_FAILURES, else machine K's (argument or $RP14_MACHINE), else None (no log: a dev run)."""
    if os.environ.get("RP14_LANE_FAILURES"):
        return Path(os.environ["RP14_LANE_FAILURES"])
    k = machine if machine is not None else os.environ.get("RP14_MACHINE")
    if k in (None, ""):
        return None
    return ROOT / "pipeline" / "p14_runs" / "rp14_ops" / f"m{int(k)}" / "lane_failures.log"


def write_lane_failure(path: Path | None, lane: int, window: int, t: dict[str, Any], now: float | None = None) -> str:
    """Append ``<UTC> lane L window i attempt a slot S class C`` for one failed attempt; returns the line."""
    line = (f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() if now is None else now))} lane {lane} "
            f"window {window} attempt {t['attempt']} slot {t['slot']} class {t['class']}")
    if path is not None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a") as fh:                       # O_APPEND: lines of several lanes do not interleave mid-line
            fh.write(line + "\n")
    return line


def _play_job(job: dict[str, Any], lane: int, decider: Any, run: Callable[..., dict[str, Any]] = run_session,
              real: Callable[[dict[str, Any], str], dict[str, float]] | None = None,
              sim: Callable[[str, list[float], list[float], str], dict[str, float]] | None = None,
              retries: int = RETRIES, backoff: Any = None, sleep: Callable[[float], None] = time.sleep) -> dict[str, Any]:
    """One window on one lane: every slot back to back, replayed whole on a window-level failure; the finished row or a
    failed row. A machine-level failure (hang, timeout, connection refused, dead decider) raises ``MachineFault``: the lane
    stops, the keeper restarts the shard and the window replays unseen (no failed row, F-operations-3)."""
    import from_findings14 as ff
    real = real or _real_metrics
    sim = sim or _sim_metrics
    fail_log = Path(job["fail_log"]) if job.get("fail_log") else lane_failure_log()

    def run_slot(sid: str, pol: str) -> dict[str, Any]:
        return run(decider, sid, pol, job["bw"], job["rtt"], job["n_segments"])
    wid = f"w{job['i']}"
    kw = {} if backoff is None else {"backoff": backoff}

    def on_fail(t: dict[str, Any]) -> None:
        write_lane_failure(fail_log, lane, job["i"], t)
        lanes = ff.lane_escalation(fail_log, float(job.get("since", 0.0)))           # M1: a sick machine, not a sick window
        if lanes:
            raise ff.MachineFault(f"machine-level escalation: lanes {lanes} recorded failures within "
                                  f"{ff.ESCALATE_WINDOW_S:.0f} s; the shard stops and the window replays unseen", [t])
    try:
        got, tries = ff.run_window_with_retry(run_slot, job["order"], wid, retries=retries, sleep=sleep, **kw, on_fail=on_fail)
    except RuntimeError as e:
        if decider.proc.poll() is not None:
            raise ff.MachineFault(f"the decider of lane {lane} died: {e}", getattr(e, "tries", [])) from e
        if isinstance(e, ff.MachineFault) or not isinstance(e, ff.WindowFailure):
            raise
        return {"i": job["i"], "name": job["name"], "lane": lane, "order": job["order"], "failed": True,
                "failure": {"error": str(e)[:300], "class": e.tries[-1]["class"], "slot": e.tries[-1]["slot"]},
                "tries": e.tries, "retries": len(e.tries)}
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
        out["logs"][slot]["chrome_sha256"] = res.get("chrome_sha256")      # operations-6: the browser build of this session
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
         n_segments: int = 49, first_lane: int = 0, only: Callable[[int], bool] | None = None,
         fail_log: Path | None = None) -> list[dict[str, Any]]:
    """Play every window with every slot's policy; rows (without logs) in window order.

    ``slots`` maps a slot name to a policy name or to a function of the window index returning one (the seed
    rotation of the ML). Logs go to ``out`` with suffix .logs.jsonl.gz. With ``only`` (RP9 Amendment 3: one machine
    of several), only the windows whose index it accepts are played, and the rows returned are the done ones.
    ``fail_log``: the keeper's ``lane_failures.log`` (default ``lane_failure_log()``: $RP14_LANE_FAILURES or machine
    $RP14_MACHINE's); one line per failed attempt. A machine-level fault raises out of ``play`` (see ``_play_job``).
    """
    import from_findings14 as ff
    ff.repair_jsonl(out)                                              # L3: a half-written last line of a killed run
    done: dict[int, dict[str, Any]] = {r["i"]: r for r in ff.read_jsonl(out)}
    since = time.time()                                               # M1: failure lines before this play never escalate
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
                      "bw": [x.bandwidth_kbps for x in w.samples], "rtt": [x.rtt_ms for x in w.samples],
                      "fail_log": str(fail_log) if fail_log else None, "since": since})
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
