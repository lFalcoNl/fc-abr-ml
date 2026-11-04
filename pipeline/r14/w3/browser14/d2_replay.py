"""Replay of the frozen ML decider (sw15, via W1's decider14.CandidateSession) on a logged browser session, capturing the planner's own
forecast for every decision.

The inputs of each /decide are rebuilt from the W1 log (buffer_s = decisions[k].buffer_s, playing, `last` = first completed request of
index k-1 as arms.js builds it); parity = replayed rung == logged rung. Captured per decision from the RCABR10/StallThr policy:
  rates   (taus x horizon) capacity quantile kbit/s per planned segment (policy._step_rates; row MEDIAN = median, row 3 = tau 0.1)
  p_stall per rung (the stall classifier, policy._clf.last)
  rtt_ms  of the state; sizes_ahead[0][rung]
"""
import json
import os
import sys
import types
from pathlib import Path

ROOT = os.environ.get("D2_ROOT", "/home/user/fc-abr-ml")
SCRATCH = os.environ.get("D2_SCRATCH", "/tmp/claude-0/-home-user-fc-abr-ml/a1815ec3-fc5d-5747-befd-8fd7bfd692ca/scratchpad")
DECIDER_SRC = os.environ.get("D2_DECIDER", SCRATCH + "/w1/realdash14/decider14.py")   # W1's decider14.py (branch claude/r14-w1 fcbc69f7)

_D = None


def decider():
    global _D
    if _D is not None:
        return _D
    os.environ["LADDER14_BASE"] = ROOT
    for p in (ROOT + "/abr_v2/src", ROOT + "/pipeline", ROOT + "/pipeline/r14"):
        sys.path.insert(0, p)
    sys.path.insert(0, ROOT + "/pipeline/r14/w3/ladder14")
    import ladder14 as L
    spec = {"segment_duration_s": L.SEG_S, "n_segments": L.N_SEG, "sizes_bytes": [list(r) for r in L.SIZES_BYTES]}
    sp = Path(SCRATCH) / "media_spec_ladder14.json"
    sp.write_text(json.dumps(spec))
    os.environ["RD14_MEDIA_SPEC"] = str(sp)
    # decider14 locates the repo root from its own file; point it at the W3 checkout (same code base) without editing W1's file
    src = Path(DECIDER_SRC).read_text().replace("HERE = Path(__file__).resolve().parent", f'HERE = Path("{ROOT}/realdash14")')
    m = types.ModuleType("decider14")
    m.__file__ = ROOT + "/realdash14/decider14.py"
    sys.modules["decider14"] = m
    exec(compile(src, "decider14.py", "exec"), m.__dict__)
    _D = m
    return m


def done_requests(extra):
    """First completed request of every index, in completion order (arms.js st.done)."""
    seen, out = set(), []
    for r in extra["requests"]:
        if r["index"] in seen:
            continue
        seen.add(r["index"])
        out.append(r)
    return out


def replay_session(extra, playing_first=False, with_checks=True):
    """-> list of per-decision dicts (k, logged rung, replayed rung, forecast...). playing_first: playing flag of the k=1 decision."""
    D = decider()
    from abr.policy.rcabr9 import MEDIAN
    ms = D.make_session("ml_s0", "d2")
    pol = ms.policy
    cap = {}
    orig = pol.scores

    def scores(state):
        out = orig(state)
        cap["state"], cap["scores"] = state, out
        cap["rates"] = None if getattr(pol, "_step_rates", None) is None else pol._step_rates.copy()
        p = getattr(getattr(pol, "_clf", None), "last", None)
        cap["p"] = None if p is None else [float(x) for x in p]
        return out
    pol.scores = scores
    done = done_requests(extra)
    aband = {a["index"] for a in extra["abandons"]}
    checks = {}
    for c in extra["ml_checks"]:
        checks.setdefault(c["index"], []).append(c)
    out = []
    for dec in extra["decisions"]:
        k = dec["k"]
        cap.clear()
        body = {"path": "/decide", "k": k, "buffer_s": dec["buffer_s"], "playing": True if k > 1 else ((playing_first or dec["buffer_s"] != 2) if k == 1 else False), "last": None}
        if k > 0:
            if k - 1 >= len(done):
                break
            d = done[k - 1]
            ab = d["index"] in aband
            fs = d["start"]
            if ab:                                   # first attempt started earlier (not in `requests`): use the first check's elapsed time
                ck = checks.get(d["index"])
                if ck and ck[0].get("elapsed_s"):
                    fs = d["end"] - (d["t_end"] - ck[0]["t"]) - ck[0]["elapsed_s"] * 1000
            body["last"] = {"rung": d["rung"], "bytes": d["bytes"], "fetch_s": (d["end"] - fs) / 1000, "final_s": (d["end"] - d["start"]) / 1000,
                            "ttfb_s": (d["first_byte"] - d["start"]) / 1000, "abandoned": ab}
        rep = D.answer(ms, body)
        rec = {"k": k, "rung_log": dec["rung"], "rung_rep": rep["rung"], "buffer_s": dec["buffer_s"]}
        st = cap.get("state")
        if st is not None and cap.get("rates") is not None:
            rt = st.rtt_ms / 1000.0
            ahead = st.sizes_ahead_kbit[0]
            rm, r10 = cap["rates"][MEDIAN, 0], cap["rates"][3, 0]
            rec.update(rtt_s=rt, rate_med=float(rm), rate_q10=float(r10), size_kbit=[float(x) for x in ahead],
                       pred_dl_med=[rt + float(a) / float(rm) for a in ahead], pred_dl_q10=[rt + float(a) / float(r10) for a in ahead],
                       p_stall=cap.get("p"), rates0=[float(x) for x in cap["rates"][:, 0]])
        if with_checks and rep["check"]:
            res = []
            for c in checks.get(k, []):
                a = D.answer(ms, {"path": "/progress", "sec": c["k"], "got_kbit": c["got_kbit"], "ttfb_s": c["ttfb_s"], "buffer_s": dec["buffer_s"]})
                res.append((c["k"], c["abandon"], bool(a["abandon"])))
            rec["checks"] = res
        out.append(rec)
    return out


def _work(args):
    i, extra = args
    try:
        o = replay_session(extra, False, with_checks=True)
    except Exception as e:                                   # keep going; the analysis counts missing sessions
        return i, {"error": repr(e)}
    for r in o:                                              # compact
        for key in ("rates0", "size_kbit", "pred_dl_med", "pred_dl_q10", "p_stall"):
            if key in r:
                r[key] = [round(x, 4) for x in r[key]]
        for key in ("rtt_s", "rate_med", "rate_q10"):
            if key in r:
                r[key] = round(r[key], 4)
    return i, o


if __name__ == "__main__":
    # python3 d2_replay.py OUT.json.gz [nproc]: replay every ML session of the precheck logs
    import gzip
    import multiprocessing as mp
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from d2_load import load_all
    rdir = os.environ.get("D2_PRECHECK", SCRATCH + "/w1/realdash14/results/precheck")
    A = load_all(rdir)
    jobs = [(i, L["ml"]["extra"]) for i, L in sorted(A.items()) if "ml" in L]
    with mp.get_context("spawn").Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 3) as pool:
        res = dict(pool.imap_unordered(_work, jobs))
    with gzip.open(sys.argv[1], "wt") as fh:
        json.dump({str(k): v for k, v in sorted(res.items())}, fh)
    n = sum(len(v) for v in res.values() if isinstance(v, list))
    ok = sum(r["rung_log"] == r["rung_rep"] for v in res.values() if isinstance(v, list) for r in v)
    print("sessions", len(res), "decisions", n, "rung parity", ok, f"{ok / max(n, 1):.4f}")
