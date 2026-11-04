"""Playhead / replacement-trigger agreement of the candidate15 bookkeeping with sim15's own state, on real sessions.
For every ML decision k: the wrapper's predicted replacement (cov index, rung) vs the request sequence sim15 executed before the new segment k
(sim15.seq: replacement requests are the requests of indices < k issued before the first request of k); and for decisions without replacement the
wrapper's playhead p = 2k - min(buffer, target) vs sim15's p = 2k - (buffer at the request, qc_delay 0), taken from the fetch rule's arguments.
  python3 -I playhead15.py OUT.json [N_PER_STRATUM]"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run15 as R  # noqa: E402

if __name__ == "__main__":
    out, n = Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 8
    R.init()
    sim14, sim15 = R.sim14, R.sim15
    import puffer6, datetime as dt
    from abr.eval import abandon
    puffer6.FIRST_DAY["rp13"], puffer6.KEEP6["rp13"] = dt.date(2023, 12, 1), 6000
    puffer6.SEALED_OK = True
    pc = json.loads((sim14.HERE / "notes14" / "precheck240.json").read_text())["windows"]
    wins = [p for _, p in pc["slow"][:n]] + [p for _, p in pc["normal"][:n]]
    levers = {"base_c0": {}, "full": {"repl_scale": 1.0, "repl_guard": 8, "qc_s": 0.36}, "c1_only": {"repl_scale": 1.0}}
    res = {}
    for lname, lv in levers.items():
        agg = dict(sessions=0, decisions=0, replace_pred=0, replace_actual=0, trigger_agree=0, cov_agree=0, cov_checked=0, rung_agree=0,
                   blocked_by_abandon_load=0, p_checked=0, p_max_abs_diff=0.0, p_exact=0, last_dl_checked=0, last_dl_agree=0)
        for pos in wins:
            w = puffer6.load("rp13", [pos])[0]
            seed = pos % 5
            c = R.cand15(seed, lv)
            rec = []
            inner_rule = c.fetch_rule or abandon.fetch_a1
            def rule(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap, _r=inner_rule, _rec=rec):
                _rec.append(buffer_s)
                return _r(trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap)
            # rule objects may be classes with extra protocol (start/check); only wrap plain callables
            if not callable(inner_rule) or hasattr(inner_rule, "start"):
                rule = None
            o = sim15.Opts(replace=True, abandon_block=True, qc_delay_s=0.0, port="dashjs14")
            s = sim15.run_session15(sim14._watch(c.policy), rule or c.fetch_rule, w, c.first_rung(), False, o)
            seq = s.sim15["seq"]
            log = c.policy.log
            agg["sessions"] += 1
            agg["blocked_by_abandon_load"] = agg.get("blocked_by_abandon_load", 0) + s.sim15["blocked"]
            # replay seq -> per decision (k) replacement requests + the last_dl state before decision k
            last_dl = {}
            ev = {}
            first_new = {}
            for j, (idx, r) in enumerate(seq):
                if idx not in first_new:
                    first_new[idx] = j
            pos_ev = 0
            snap = {}
            hist = []                                     # last_dl as of before request j
            for j, (idx, r) in enumerate(seq):
                hist.append(dict(last_dl))
                if idx in first_new and first_new[idx] == j:
                    k = idx
                    # replacement requests are the contiguous run of redo requests right before j
                    m = j
                    while m > 0 and seq[m - 1][0] < k and first_new.get(seq[m - 1][0], -1) != m - 1:
                        m -= 1
                    ev[k] = seq[m:j]
                    snap[k] = hist[m]
                last_dl[idx] = r
            for L_ in log:
                k = L_["k"]
                if k not in ev:
                    continue
                agg["decisions"] += 1
                red = ev[k]
                act = len(red) > 0
                agg["replace_pred"] += int(L_["replace"]); agg["replace_actual"] += int(act)
                agg["trigger_agree"] += int(L_["replace"] == act)
                if act and L_["replace"]:
                    agg["cov_checked"] += 1
                    agg["cov_agree"] += int(red[0][0] == L_["cov"])
                    agg["rung_agree"] += int(red[0][1] == L_["rung"])
                # the wrapper's record of rb (rung buffered at cov) vs sim15's last_dl at cov
                if L_["rb"] is not None and L_["cov"] in snap[k]:
                    agg["last_dl_checked"] += 1
                    agg["last_dl_agree"] += int(snap[k][L_["cov"]] == L_["rb"])
                    if snap[k][L_["cov"]] != L_["rb"] and agg.setdefault("mism", []) is not None and len(agg["mism"]) < 6:
                        agg["mism"].append((pos, k, L_["cov"], L_["rb"], snap[k][L_["cov"]], [x for x in seq if x[0] >= L_["cov"] - 1][:14]))
                if not act and rule is not None and k < len(rec):
                    psim = 2.0 * k - rec[k]
                    d = abs(psim - L_["p"])
                    agg["p_checked"] += 1; agg["p_max_abs_diff"] = max(agg["p_max_abs_diff"], d); agg["p_exact"] += int(d < 1e-9)
        res[lname] = agg
        print(lname, agg, flush=True)
    out.write_text(json.dumps({"windows_rp13": wins, "levers": levers, "result": res}, indent=1))
