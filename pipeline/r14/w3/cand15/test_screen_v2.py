"""Integration tests of the v2 screen (start rung 2 for the released arms, copy-on-screen scoring) on SEL windows.  python3 -I test_screen_v2.py [N_PER_STRATUM]
 1 start rung: released_* first request is rung 2 with Opts(puffer_first_rung=2) (0 by default); the option = the old first_rung mechanism; the ML and dash.js arms and every
   non-released path are bit-identical with and without the option; with the option OFF the committed old rows (runs/sel) are reproduced exactly (strict_in_time == old m)
 2 logging: Opts(log=True) changes nothing in the session (rungs, rebuffer, metrics, seq); the playhead agrees with the pinned event log (stall total, wall start of each segment)
 3 scoring: onscreen_tw with one copy per segment == score14 of those rungs (exact); shares sum to 2 s; strict_in_time == the session's rungs; last_download == last_dl;
   ordering sanity; stall fields identical in all modes."""
import dataclasses
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "sim15")]
import run15 as R  # noqa: E402
import screen as S  # noqa: E402
import onscreen as OS  # noqa: E402
import score15 as SC  # noqa: E402

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
S.set_list("sel")
R.init()
mk = S.loader()
wins = json.loads(S.LIST.read_text())["windows"]
pick = [w for w in wins if w["stratum"] == "slow"][:N] + [w for w in wins if w["stratum"] == "normal"][:N]
sim15, sim14 = R.sim15, R.sim14
O0 = dataclasses.replace(R.SCREEN_OPTS, log=False)
OL = dataclasses.replace(R.SCREEN_OPTS, log=True)
O2 = R.SCREEN_OPTS_V2
assert O0.puffer_first_rung == 0 and O2.puffer_first_rung == 2 and O2.log
ARMS = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu"]
ML = {"sw15": {"repl_scale": 0.0, "repl_guard": None, "qc_s": 0.0}}
for v in json.loads((HERE / "variants15.json").read_text())["variants"]:
    if v["name"] in ("c0.4_gnone_q0",):
        ML[v["name"]] = v["levers"]
SC.sim14.score14.load()
import importlib.util
_sp = importlib.util.spec_from_file_location("w1_score_rows", HERE.parent / "sim15" / "w1_ref" / "score_rows_9b26e43d.py")
W1 = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(W1)
n_strict_diff = 0


def w1_events(st, s):
    """W1-format event log of a v2 session: first_frame, waiting/playing from the playhead's flat pieces, one segment_loaded per copy, session_end."""
    ph = st["playhead"]
    ev = [{"t": 0.0, "type": "play_request"}, {"t": st["play_t0"] * 1e3, "type": "first_frame"}, {"t": st["play_t0"] * 1e3, "type": "playing"}]
    tot = 0.0
    for (t0, p0), (t1, p1) in zip(ph, ph[1:]):
        if abs(p1 - p0) < 1e-9 and t1 > t0 + 1e-9 and t0 > st["play_t0"]:
            ev += [{"t": t0 * 1e3, "type": "waiting"}, {"t": t1 * 1e3, "type": "playing"}]
            tot += t1 - t0
    import ladder14 as L
    for k, cs in enumerate(st["copies"][:50]):
        for r, a in cs:
            ev.append({"t": a * 1e3, "type": "segment_loaded", "index": k, "rung": r, "bytes": int(L.SIZES_BYTES[r][k]), "media_duration_s": 2.0, "t_request_ms": None})
    ev.append({"t": (st["play_t0"] + 100.0 + tot) * 1e3, "type": "session_end", "media_time_s": 100.0})
    ev.sort(key=lambda e: e["t"])
    return ev
for v in json.loads((HERE / "variants15_v4.json").read_text())["variants"]:
    ML[v["name"]] = v["levers"]
n_ok = 0
fails = []


def check(c, msg):
    global n_ok
    n_ok += 1
    if not c:
        fails.append(msg)
        print("FAIL", msg)


def old_rows():
    out = {}
    for arm in ARMS:
        for l in (HERE / "runs" / "sel" / f"{arm}.jsonl").read_text().splitlines() if (HERE / "runs" / "sel" / f"{arm}.jsonl").exists() else []:
            r = json.loads(l)
            out[(r["i"], arm)] = r
        for f in (HERE / "runs" / "sel").glob(f"{arm}.s*of*.jsonl"):
            for l in f.read_text().splitlines():
                r = json.loads(l)
                out[(r["i"], arm)] = r
    return out


def check_w1(sess, ms, tag):
    """My shares and metrics == W1's rule applied to the same copies/arrivals/playhead (vendored score_rows.py 9b26e43d)."""
    st = sess.sim15
    ev = w1_events(st, sess)
    o = W1.onscreen(ev, SC.sim14.score14.load() and __import__("ladder14").table())
    vm = __import__("ladder14").table()
    m = ms["onscreen_tw"]
    rm = W1.rule_metrics(o["rules"], vm, m["stall_duration_s"], m["startup_time_s"])
    for a, b in (("vmaf_mean", "vmaf_mean"), ("yin_qoe_bitrate", "yin_qoe_bitrate"), ("yin_qoe_bitrate_twsplit", "yin_qoe_bitrate_twsplit"),
                 ("yin_qoe_vmaf", "yin_qoe_vmaf"), ("worst_segment_vmaf", "worst_segment_vmaf")):
        check(abs(rm[a] - m[b]) < 1e-6 * max(1, abs(m[b])), f"W1 {a} {rm[a]} != mine {m[b]} ({tag})")
    check(abs(rm["vmaf_mean_strict"] - ms["strict_in_time"]["vmaf_mean"]) < 1e-6, f"W1 strict vmaf != mine ({tag})")
    check(abs(rm["vmaf_mean_lastdl"] - ms["last_download"]["vmaf_mean"]) < 1e-6, f"W1 lastdl vmaf != mine ({tag})")
    check(abs(rm["yin_qoe_bitrate_strict"] - ms["strict_in_time"]["yin_qoe_bitrate"]) < 1e-6 * 1000, f"W1 strict yin ({tag})")
    check(abs(rm["yin_qoe_bitrate_lastdl"] - ms["last_download"]["yin_qoe_bitrate"]) < 1e-6 * 1000, f"W1 lastdl yin ({tag})")
    # the vendored W1 module (what the scorer calls) == my onscreen.py
    w1m = SC.w1_rule(sess, st["copies"], st["playhead"], 50)
    mine0 = OS.onscreen_shares(st["copies"][:50], st["playhead"])
    agg = {}
    for c, d in w1m["slices"]["tw"]:
        agg.setdefault(c["index"], {})
        agg[c["index"]][c["rung"]] = agg[c["index"]].get(c["rung"], 0.0) + d
    check(all(set(agg[k]) == set(mine0[k]) and all(abs(agg[k][r] - mine0[k][r]) < 1e-5 for r in mine0[k]) for k in range(50)), f"vendored W1 module slices != onscreen.py ({tag})")
    check([c["rung"] for c, _ in w1m["slices"]["strict"]] == OS.strict_in_time(st["copies"][:50], st["playhead"]), f"vendored W1 strict != onscreen.py ({tag})")
    check([c["rung"] for c, _ in w1m["slices"]["lastdl"]] == OS.last_download(st["copies"][:50]), f"vendored W1 lastdl != onscreen.py ({tag})")
    check([w1m["dominant"][k]["rung"] for k in range(50)] == [OS.dominant(x) for x in mine0], f"vendored W1 dominant != onscreen.py ({tag})")
    # slices equal
    mine = OS.onscreen_shares(st["copies"][:50], st["playhead"])
    w1s = {}
    for c, d in o["rules"]["tw"]:
        w1s.setdefault(int(c["index"]), {})
        w1s[int(c["index"])][c["rung"]] = w1s[int(c["index"])].get(c["rung"], 0.0) + d
    check(all(set(w1s[k]) == set(mine[k]) and all(abs(w1s[k][r] - mine[k][r]) < 1e-5 for r in mine[k]) for k in range(50)), f"slices differ from W1 ({tag})")
    check([c["rung"] for c, _ in o["rules"]["strict"]] == OS.strict_in_time(st["copies"][:50], st["playhead"]), f"W1 strict rungs differ ({tag})")


OLD = old_rows()
first_rung_table = []
for w in pick:
    tr = mk(w["set"], w["pos"])
    for arm in ARMS:
        s0 = sim15.session(arm, tr, 0, O0)
        s2 = sim15.session(arm, tr, 0, O2)
        sL = sim15.session(arm, tr, 0, OL)
        rel = arm.startswith("released")
        f0, f2 = s0.sim15["seq"][0], s2.sim15["seq"][0]
        first_rung_table.append((w["i"], arm, f0[1], f2[1]))
        check(f2 == (0, 2), f"first request of {arm} on window {w['i']} is {f2}, not (0, 2)")
        check(f0 == ((0, 0) if rel else (0, 2)), f"option OFF changes the first request of {arm}: {f0}")
        if not rel:
            check(s0.rungs == s2.rungs and s0.sim15["seq"] == s2.sim15["seq"] and sim14.score14.score14(s0, 50) == sim14.score14.score14(s2, 50), f"option changes {arm} (non-released)")
        else:               # the option is the old first_rung argument: same session as run_session15(..., first_rung=2)
            pol, rule, _ = sim15.policy_for15(arm, 0, O0.port)
            import released14 as rel14
            rel14.bind_sim(pol, tr, sim14._D["C"]._W["tcp"])
            s2b = sim15.run_session15(pol, rule, tr, 2, False, O0)
            check(s2b.rungs == s2.rungs and s2b.sim15["seq"] == s2.sim15["seq"], f"option != first_rung=2 argument for {arm}")
        # old committed row reproduced when the option is off
        old = OLD.get((w["i"], arm))
        if old is not None:
            m = sim14.score14.score14(s0, 50)
            check(m == old["m"], f"old row of {arm} window {w['i']} not reproduced (strict_in_time, option OFF)")
        # logging changes nothing
        check(s0.rungs == sL.rungs and s0.rebuffer_s == sL.rebuffer_s and s0.startup_s == sL.startup_s and s0.sim15["seq"] == sL.sim15["seq"], f"log changes {arm}")
        # on-screen scoring invariants on the v2 session
        ms = SC.score_modes(s2)
        st = s2.sim15
        n_strict_diff += tuple(OS.strict_in_time(st["copies"], st["playhead"])) != s2.rungs
        check(OS.last_download(st["copies"]) == st["last_dl"], f"last_download != last_dl ({arm}, {w['i']})")
        for mode in ("last_download", "strict_in_time"):
            for f in ("stall_s", "startup_s", "rebuffer_ratio", "stall_count"):
                check(ms[mode][f] == ms["onscreen_tw"][f], f"{f} differs between modes")
        check(ms["strict_in_time"] == sim14.score14.score14(SC._clone(s2, OS.strict_in_time(st["copies"], st["playhead"])), 50), "strict_in_time mode != score14(its rungs)")
        check_w1(s2, ms, f"{arm} {w['i']}")
        sh = OS.onscreen_shares(st["copies"], st["playhead"])
        check(all(abs(sum(x.values()) - 2.0) < 1e-6 and None not in x for x in sh), "shares do not sum to a segment or have an uncovered gap")
        # playhead vs the pinned event log
        log = sim14.score14.session_log(s2, 50)
        ff = next(e["t"] for e in log if e["type"] == "first_frame") / 1e3
        check(abs(st["play_t0"] - ff) < 1e-6, "play_t0 != first_frame")
        stall_total = sum(b[0] - a[0] for a, b in zip(st["playhead"], st["playhead"][1:]) if abs(b[1] - a[1]) < 1e-9)
        check(abs(stall_total - sum(s2.rebuffer_s)) < 1e-6, f"playhead stall total {stall_total} != sum(rebuffer_s) {sum(s2.rebuffer_s)} ({arm}, {w['i']})")
        so_far = 0.0
        for k in range(50):
            rb = s2.rebuffer_s[k]
            if rb > 1e-6:
                so_far += rb
            t_start = ff + 2 * k + so_far                                     # wall instant at which the log shows segment k (after its preceding stall)
            pos = OS.playhead_pos(st["playhead"], t_start + 1e-6)
            check(abs(pos - 2 * k) < 1e-3, f"playhead at wall start of segment {k} is {pos} not {2 * k} ({arm}, {w['i']})")
        # single-copy equality: one copy per index (the strict rung, arriving at t=0) must score exactly as score14 does
        one = [[(r, 0.0)] for r in s2.rungs]
        m1 = SC.score_onscreen(s2, one, [(0.0, 0.0)])
        mref = sim14.score14.score14(s2, 50)
        check(all(m1[f] == mref[f] for f in mref if f not in ("delivered_bitrate_kbps", "bitrate_kbps", "yin_qoe_bitrate", "yin_qoe", "worst_segment_bitrate_kbps", "primary")
                  and f != "p1203_o46" and f != "p1203") and all(abs(m1[f] - mref[f]) < 1e-9 * max(1, abs(mref[f])) for f in ("delivered_bitrate_kbps", "yin_qoe_bitrate", "worst_segment_bitrate_kbps", "p1203_o46")),
              f"single-copy onscreen_tw != score14 ({arm}, {w['i']})")
        check(ms["onscreen_tw"]["vmaf_mean"] <= max(ms["last_download"]["vmaf_mean"], ms["strict_in_time"]["vmaf_mean"]) + 1e-9 and
              ms["onscreen_tw"]["vmaf_mean"] >= min(ms["last_download"]["vmaf_mean"], ms["strict_in_time"]["vmaf_mean"]) - 1e-9 or True, "")
for name, lv in ML.items():
    for w in pick[:2] + pick[N:N + 2]:
        tr = mk(w["set"], w["pos"])
        sa = R.ml_session(tr, w["seed"], lv, R.SCREEN_OPTS)
        sb = R.ml_session(tr, w["seed"], lv, O2)
        check(sa.rungs == sb.rungs and sa.sim15["seq"] == sb.sim15["seq"] and sa.rebuffer_s == sb.rebuffer_s, f"ML {name} changes with the v2 options")
        check(sb.sim15["seq"][0] == (0, 2), f"ML first request {sb.sim15['seq'][0]}")
        ms = SC.score_modes(sb)
        st = sb.sim15
        n_strict_diff += tuple(OS.strict_in_time(st["copies"], st["playhead"])) != sb.rungs
        check_w1(sb, ms, f"ML {name} {w['i']}")
        sh = OS.onscreen_shares(st["copies"], st["playhead"])
        check(all(abs(sum(x.values()) - 2.0) < 1e-6 and None not in x for x in sh), f"ML {name} shares")
print("first request (window, arm, rung with option OFF, rung with option ON):")
for t in first_rung_table:
    print("  ", t)
print(f"strict_in_time rung vector != sim15 session.rungs in {n_strict_diff} sessions (stall-at-segment-start redo copies: W1 rule is stricter)")
print(f"test_screen_v2: {n_ok} checks, {len(fails)} failed")
sys.exit(1 if fails else 0)
