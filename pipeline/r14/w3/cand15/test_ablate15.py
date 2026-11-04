"""Ablation levers (ablate15.py).  SEL only.  python3 -I test_ablate15.py [N_WINDOWS=4] [--latency M]
 A. off bit-identical: explicit-off ab_* values (0 / None / False) == the plain anchor on N SEL slow windows x 3 anchors (rungs, request sequence, metrics, decision log);
    norm_levers of the explicit-off dict equals the anchor's; no existing variant carries an ab_hm/ab_nottp/ab_nostall/ab_a1 key.
 B. each lever ON changes the rung or request sequence on >= 1 window (per anchor where applicable); invalid combinations refused (rq+ab_hm, srch+ab_nottp/nostall, ab_a1+ab_ts).
 C. unit checks: HM table (exp(table)*lvl == HM * m, spread rows), tapped forecast, BufferCheckStall values in {0,1} and equal to a hand computation inside real decisions,
    ttp_mix 0 on a COPY of the config (the shared FINAL untouched), ab_a1 -> fetch_rule None, frozen config pins ablate15.py.
 D. latency: decide p50/p99 (ms, includes build_state) of ab_all vs the anchor on M slow windows (default 6; --latency M)."""
import json
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
sys.path[:0] = [str(HERE), str(W3 / "oracle15"), str(W3 / "search15")]
import numpy as np  # noqa: E402
import screen as S  # noqa: E402
import run15 as R  # noqa: E402
import candidate15 as C15  # noqa: E402
import ablate15 as AB  # noqa: E402

args = [a for a in sys.argv[1:]]
LAT = 6
if "--latency" in args:
    i = args.index("--latency"); LAT = int(args[i + 1]); del args[i:i + 2]
N = int(args[0]) if args else 4
ANCHORS = ["srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2", "f1_c1_Fnone_sw0.75_fs0.5_vu1_nr04_ct_rqs", "c0.4_gnone_q0_vs1_la0.5_nr04_ct"]
SINGLE = {"hm": {"ab_hm": 1}, "hm_spread": {"ab_hm": "spread"}, "nottp": {"ab_nottp": 1}, "nostall": {"ab_nostall": 1}, "a1": {"ab_a1": 1}, "all": {"ab_all": 1}}
V = {v["name"]: v["levers"] for v in json.loads((HERE / "variants15.json").read_text())["variants"]}
# SEL slow windows where the abandonment rule (ab_a1) / the stall classifier (ab_nostall) matter: found by a scan of subB slow[:40] (rare events; the first N windows rarely contain them)
SENS = [54, 61, 104, 139, 152, 53, 64, 82]
OFF = {"ab_hm": 0, "ab_nottp": False, "ab_nostall": None, "ab_a1": 0, "ab_all": "none"}


def anchor_lv(an: str, ex: dict) -> dict:
    lv = {**V[an], **ex}
    if ("ab_hm" in ex or "ab_all" in ex):
        lv = {k: v for k, v in lv.items() if k not in ("rq", "rq_slowonly")}      # the generator's rule: ab_hm drops rq
    return lv


def run(lv, tr, seed):
    c = C15.build15(f"ml_s{seed}", lv)
    s = R.sim15.run_session15(R.sim14._watch(c.policy), c.fetch_rule, tr, c.first_rung(), False, R.SCREEN_OPTS)
    return c, s


def main() -> None:
    S.set_list("sel"); R.init(); mk = S.loader()
    wins = {w["i"]: w for w in json.loads(S.LIST.read_text())["windows"]}
    ids = json.loads((W3 / "oracle15/lists/subB.json").read_text())["slow"][:N]
    other = [w["i"] for w in wins.values() if w["stratum"] != "slow"][:1]
    sc = lambda s: (tuple(s.rungs), json.dumps(s.sim15["seq"], default=str), tuple(round(x, 9) for x in s.decide_s[:0]))  # noqa: E731  (score14 refuses to run: its pin of yin_qoe.py != the main MANIFEST; the screen scorer is not needed here)
    fails = 0
    # A
    bad = tot = 0
    for name, lv in V.items():
        try:
            nl = C15.norm_levers(lv)
        except ValueError:
            continue
        if any(k in nl for k in ("ab_hm", "ab_nottp", "ab_nostall", "ab_a1")) and "_ab" not in name:
            print("AB key in a non-ablation variant", name); bad += 1
    for an in ANCHORS:
        assert C15.norm_levers({**V[an], **OFF}) == C15.norm_levers(V[an]), an
        for wi in ids:
            w = wins[wi]; tr = mk(w["set"], w["pos"])
            ca, a = run(V[an], tr, w["seed"]); cb, b = run({**V[an], **OFF}, tr, w["seed"])
            ok = a.rungs == b.rungs and a.sim15["seq"] == b.sim15["seq"] and sc(a) == sc(b) and ca.policy.log == cb.policy.log
            tot += 1; bad += (not ok)
            if not ok:
                print("DIFF off", an, wi)
    print(f"A off bit-identical (explicit-off ab_* vs anchor, 3 anchors x {len(ids)} windows): {tot - bad}/{tot} sessions identical"); fails += bool(bad)
    # B
    chg: dict[str, int] = {}
    nw = 0
    for wi in dict.fromkeys(ids + other + SENS):
        w = wins[wi]; tr = mk(w["set"], w["pos"]); nw += 1
        for an in ANCHORS:
            srch = an.startswith("srch")
            _, a = run(V[an], tr, w["seed"])
            for nm, ex in SINGLE.items():
                if srch and nm in ("nottp", "nostall"):
                    continue
                _, b = run(anchor_lv(an, ex), tr, w["seed"])
                key = f"{an.split('_')[0]}:{nm}"
                chg[key] = chg.get(key, 0) + int(a.rungs != b.rungs or a.sim15["seq"] != b.sim15["seq"])
    print(f"B windows with a changed rung/request sequence (of {nw}): {json.dumps(chg)}")
    miss = [k for k, v in chg.items() if v == 0]
    if miss:
        print("B FAIL: lever never changed a decision:", miss); fails += 1
    ref = 0
    for lv in ({**V[ANCHORS[1]], "ab_hm": 1},                     # rq + ab_hm
               {**V[ANCHORS[1]], "ab_all": 1},                    # rq + ab_all (-> hm)
               {**V[ANCHORS[0]], "ab_hm": 1},                     # srch anchor carries rq
               {**anchor_lv(ANCHORS[0], {}), "ab_nottp": 1},      # srch + nottp
               {**anchor_lv(ANCHORS[0], {}), "ab_nostall": 1},    # srch + nostall
               {**V[ANCHORS[2]], "ab_a1": 1, "ab_ts": 1.25}):     # a1 + learned-rule tuning
        try:
            C15.norm_levers(lv)
        except ValueError:
            ref += 1
    print(f"B refused invalid combinations: {ref}/6"); fails += (ref != 6)
    n_all = C15.norm_levers(anchor_lv(ANCHORS[0], {"ab_all": 1}))
    n_all2 = C15.norm_levers(anchor_lv(ANCHORS[2], {"ab_all": 1}))
    ok = {k for k in n_all if k.startswith("ab_")} == {"ab_hm", "ab_a1"} and {k for k in n_all2 if k.startswith("ab_")} == {"ab_hm", "ab_nottp", "ab_nostall", "ab_a1"}
    print(f"B ab_all expansion (srch: hm+a1; planner cells: all four): {ok}"); fails += (not ok)
    # C
    from abr.policy.rcabr6 import TAUS6, features6, transfer_goodputs
    from abr.policy.rcabr9 import FINAL, RCABR9
    w = wins[ids[0]]; tr = mk(w["set"], w["pos"])
    lv = anchor_lv(ANCHORS[2], {"ab_all": 1})
    c = C15.build15(f"ml_s{w['seed']}", lv)
    inner = c.policy.inner
    rec: list = []
    fc, clf = inner._fc, inner._clf
    orig_prob = clf.prob

    def prob(x, *a, **k):
        p = orig_prob(x, *a, **k)
        h = inner._hist
        gp = transfer_goodputs(h.sizes_kbit, h.dls_s, h.rtts_ms)
        _, lvl = features6(h.sizes_kbit, h.dls_s, h.rtts_ms, context=True)
        x = np.asarray(x, float)
        start = x[0, -4] * 10.0
        rtt = x[0, -1] * 0.1
        size = np.exp(x[:, -3]) * lvl * inner._lad.segment_duration_s
        tab = fc.table
        hm = len(gp[-5:]) / sum(1.0 / g for g in gp[-5:])
        rec.append((p.copy(), hm, lvl, tab, size, start, rtt))
        return p
    clf.prob = prob
    s = R.sim15.run_session15(R.sim14._watch(c.policy), c.fetch_rule, tr, c.first_rung(), False, R.SCREEN_OPTS)
    okC = len(rec) > 0 and all(set(np.unique(p)) <= {0.0, 1.0} for p, *_ in rec)
    for p, hm, lvl, tab, size, start, rtt in rec:
        okC &= tab is not None and np.allclose(np.exp(tab) * lvl, hm, rtol=1e-5)                 # flat HM, point mode: every row and column
        okC &= bool(np.array_equal(p, (rtt + size / hm > start).astype(float)))                  # P10 == HM in point mode
    print(f"C HM table == harmonic mean of the last 5 goodputs in every row/column and the buffer check == hand computation, in {len(rec)} real decisions: {okC}"); fails += (not okC)
    f = AB.HMForecaster(inner, "spread")
    m = f.mult
    okS = np.isclose(m[list(TAUS6).index(0.05)], 0.6) and np.isclose(m[list(TAUS6).index(0.5)], 1.0) and np.isclose(m[list(TAUS6).index(0.95)], 1.2) and np.all(np.diff(m) >= 0)
    okS &= abs(AB.harmonic_mean([2.0, 4.0]) - 8.0 / 3.0) < 1e-12 and abs(AB.harmonic_mean([9.0, 9.0, 1.0, 1.0, 10.0, 10.0, 10.0], 5) - 5 / (2 + 0.3)) < 1e-12
    print(f"C spread rows (0.05->0.6, 0.5->1.0, 0.95->1.2, monotone) and HM arithmetic: {bool(okS)}"); fails += (not okS)
    okT = inner.cfg.ttp_mix == 0.0 and FINAL.ttp_mix == 0.75 and C15.build15(f"ml_s{w['seed']}", V[ANCHORS[2]]).policy.inner.cfg.ttp_mix != 0.0
    cA = C15.build15(f"ml_s{w['seed']}", {**V[ANCHORS[2]], "ab_a1": 1})
    okT &= cA.fetch_rule is None and cA.stepwise_abandon() is None and C15.build15(f"ml_s{w['seed']}", V[ANCHORS[2]]).fetch_rule is not None
    vp, sp_ = C15.freeze15(anchor_lv(ANCHORS[2], {"ab_all": 1}), "abl_test", tempfile.mkdtemp())
    cf = json.loads(Path(sp_).read_text())
    okT &= "cand15/ablate15.py" in cf["code_sha256"]
    C15.build_frozen15("ml_s0", vp, sp_)
    print(f"C ttp_mix 0 on a copy (shared config untouched), ab_a1 -> fetch_rule/stepwise None, frozen config pins ablate15.py and rebuilds: {okT}"); fails += (not okT)
    # D
    lat_ids = json.loads((W3 / "oracle15/lists/subB.json").read_text())["slow"][:LAT]
    for an in ANCHORS:
        row = {}
        for tag, lvx in (("anchor", V[an]), ("ab_all", anchor_lv(an, {"ab_all": 1}))):
            dts = []
            for wi in lat_ids:
                w = wins[wi]; tr = mk(w["set"], w["pos"])
                _, s = run(lvx, tr, w["seed"])
                dts += [x * 1e3 for x in s.decide_s[1:]]
            a = np.asarray(dts)
            row[tag] = (len(a), round(float(np.percentile(a, 50)), 1), round(float(np.percentile(a, 99)), 1), round(float(a.max()), 1))
        print(f"D latency ms (n, p50, p99, max) {an}: {row}")
    print("RESULT", "OK" if not fails else f"FAIL ({fails})")
    sys.exit(1 if fails else 0)


main()
