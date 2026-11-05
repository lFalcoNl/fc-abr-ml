"""ML mistake audit (coordinator 13:53Z), data: the pick (K = R15_PLAN_K, 76 for the audit) on SEL 1200 (instance i mod 5 = W3's sel_v2k76imod rows) or on the X2
train6 list (instance pos mod 5).  Every decision gets the clairvoyant label (harness: the pick's own search on the true future, same K/lam/H/j2/tv/fetch rule)
and the audit fields below; after the session each decision is linked to what happened (stall charged to its segment, replacement chain it started, wasted
replacements by the V4 rule, download time).  Diagnosis only: nothing here trains on SEL.
  R15_PLAN_K=76 [R15_SELNPZ=...] python3 -I audit_collect.py sel|train6 K/N      -> $X2_DATA/audit_<list>/s<K>of<N>.npz
Per decision: J (3 scenarios x 8), comb, Jt (8), r_pick, r_exec (rung of the new segment as executed), last, buf, k, playing;
first-step model predictions (sim_b adv on the rebuilt state) for the pick's rung on the TRUE trace and on each scenario: stall (rebuf + startup), time to the
new segment's arrival; the same on the true trace for the oracle's rung; mean capacity over the next 8 s (true; each scenario);
realized: stall charged to segment k (sim15 rebuf[k]), new-segment download time, replacements started and how many of them were wasted (landed < 0.33 s before
the playhead reached the index), ABANDON_LOAD refusal."""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import harness as H  # noqa: E402
from collect import DATA, windows  # noqa: E402

LEAD = 0.33


def first_step(probe: Any, trace: Any, St: Any, r: int) -> tuple[float, float]:
    import srch15 as SR
    srch = probe.srch
    env = SR.ScenEnv(trace, srch.K)
    if srch.fetch_rule is not None:
        from abr.eval.physics5 import penalized
        env.fetch = penalized(srch.fetch_rule, 0.5)
    sr = SR.RungValues(env, srch.H, srch.beam)
    S1, inf = sr.adv(St, int(r))
    return float(inf.rebuf + inf.startup_inc), float(S1.t - St.t)


def post(rec: dict, traces: list, St: Any, St_t: Any, tr: Any, probe: Any) -> None:
    rp = int(rec["r_pick"])
    a = int(np.flatnonzero(rec["Jt"] >= rec["Jt"].max() - 1e-12)[0])
    rec["pt_pick"] = first_step(probe, tr, St_t, rp)
    rec["pt_orc"] = first_step(probe, tr, St_t, a)
    rec["ps_pick"] = [first_step(probe, x, St, rp) for x in traces[:3]]
    j0 = int(np.floor(St_t.t))
    rec["true8"] = float(np.mean([s.bandwidth_kbps for s in tr.samples[j0:j0 + 8]]))


def playhead_time(ph: list, pos: float) -> float:
    """Wall time at which the media position reaches pos (piecewise-linear breakpoints [[t, p], ...]; inf if never)."""
    for (t0, p0), (t1, p1) in zip(ph, ph[1:]):
        if p0 <= pos + 1e-9 <= p1 + 1e-9 and p1 > p0:
            return t0 + (pos - p0) * (t1 - t0) / (p1 - p0)
    return float("inf")


def link(recs: list[dict], s: Any) -> None:
    seq = s.sim15["seq"]
    copies = s.sim15.get("copies")
    ph = s.sim15.get("playhead") or []
    n_seen = {}
    nmax = -1
    trig: dict[int, list] = {}
    for idx, rung in seq:
        j = n_seen.get(idx, 0); n_seen[idx] = j + 1
        if idx == nmax + 1:
            nmax = idx
            trig.setdefault(idx, []).insert(0, ("new", idx, rung, j))
        else:
            trig.setdefault(nmax + 1, []).append(("rep", idx, rung, j))
    for r in recs:
        k = int(r["k"])
        ev = trig.get(k, [])
        new = [e for e in ev if e[0] == "new"]
        reps = [e for e in ev if e[0] == "rep"]
        r["r_exec"] = new[0][2] if new else -1
        r["n_rep"] = len(reps)
        wasted = 0
        if copies is not None:
            for _, idx, rung, j in reps:
                t_arr = copies[idx][j][1]
                if t_arr > playhead_time(ph, 2.0 * idx) - LEAD:
                    wasted += 1
        r["n_rep_wasted"] = wasted
        r["t_arr"] = float(copies[k][new[0][3]][1]) if (copies is not None and new) else float("nan")      # wall time the new segment k landed
        r["stall_real"] = float(s.rebuffer_s[k]) if k < len(s.rebuffer_s) else 0.0
        r["dl_real"] = float(s.download_s[k]) if k < len(s.download_s) else 0.0


def main() -> None:
    lst = sys.argv[1]
    k, n = map(int, sys.argv[2].split("/"))
    H.init()
    out = DATA / f"audit_{lst}"
    out.mkdir(parents=True, exist_ok=True)
    if lst == "sel":
        S = H.S
        mk0 = S.loader()
        wl = [dict(w, inst=w["i"] % 5) for w in json.loads(S.LIST.read_text())["windows"]]
        def mk(w): return mk0(w["set"], w["pos"])
    else:
        mk6 = H.train6_loader()
        wl = [dict(w, inst=w["pos"] % 5) for w in windows()]
        def mk(w): return mk6(w["pos"])
    keys = ("win", "slow", "k", "buf", "last", "playing", "r_pick", "r_exec", "ab", "J", "comb", "Jt", "pt_pick", "pt_orc", "ps_pick", "true8", "scen8",
            "n_rep", "n_rep_wasted", "stall_real", "dl_real", "sess_stall", "t", "t_arr")
    rows = {kk: [] for kk in keys}
    t0 = time.perf_counter()
    copies_out = {}
    for w in (x for x in wl if x["i"] % n == k):
        tr = mk(w)
        assert tr.name == w["name"]
        c, pr = H.probe_for(w["inst"])
        pr.post = post
        recs, s = H.run(tr, w["inst"], "pick", label=True)
        pr.post = None
        link(recs, s)
        copies_out[w["i"]] = [[[rr, round(t, 6)] for rr, t in cc] for cc in s.sim15["copies"]]
        for r in recs:
            r["win"], r["slow"], r["sess_stall"] = w["i"], w["stratum"] == "slow", float(sum(s.rebuffer_s))
            r["scen8"] = np.asarray(r["scen"], float)[:, :8].mean(1)
            for kk in keys:
                rows[kk].append(r[kk])
    np.savez_compressed(out / f"s{k}of{n}.npz", **{kk: np.asarray(v) for kk, v in rows.items()})
    (out / f"copies_s{k}of{n}.json").write_text(json.dumps(copies_out))
    print("DONE", lst, k, n, len(rows["k"]), f"{time.perf_counter() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
