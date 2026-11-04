"""sim14 tests (plain script, no pytest): python3 -I test_sim14.py

 1. pins from origin/main MANIFEST.sha256 (committed copy fallback): real copies pass, tampered refused
 5. ABANDON parity: stepwise candidate14.stepwise_abandon (Learned11) vs the simulator's fetch rule, per download, fire and fire second
 2. K: exactly 50 segments, max segment index 49, no excerpt looping, chunk-0 rungs (ML/Puffer 0, dash.js 2), playing=True at every k>=1
 3. pinned scorer == real_metrics.metrics14(s, 50) on yin_qoe / rebuffer_ratio / vmaf_mean / stall_s / startup_s (3 easy + 3 hard windows)
 4. PARITY: for 3 windows the simulator's candidate (ML seed i%5) records every decide() input State (serialised to JSON and back,
    the wire form of a decider) and output rung plus every fetch-rule call; a FRESH candidate14.build replays the same inputs in order;
    rungs and fetch results must be identical (0 mismatches).
"""
from __future__ import annotations

import dataclasses
import json
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import candidate14 as CAND  # noqa: E402
HERE_T = Path(__file__).resolve().parent
import score14  # noqa: E402
import sim14  # noqa: E402

PARITY_WINDOWS = [("rp13", 8), ("rp9", 426), ("rp13", 80)]    # dev-train hard sample: 3 stalls; 1 abandonment; 1 stall + all 8 rungs
SCORE_WINDOWS = [0, 1, 2, 344, 396, 426]


def test_pin_refuses() -> str:
    """Pins come from origin/main's MANIFEST.sha256 (git) with the committed copy as fallback; real copies pass, tampered refused."""
    man = score14.manifest()
    src = score14._SRC["source"]
    fb = score14.parse_manifest((score14.PIN_DIR / "MANIFEST.sha256").read_text())
    assert fb == man, "committed MANIFEST copy differs from origin/main's"
    score14.verify()                                                  # the real copies pass
    tmp = Path(tempfile.mkdtemp())
    out = []
    try:
        for f in score14.PINS:
            shutil.copy(score14.PIN_DIR / f, tmp / f)
        score14.verify(tmp, man)                                      # an untouched copy passes
        for f in score14.PINS:                                        # tamper each file in turn
            orig = (tmp / f).read_text()
            (tmp / f).write_text(orig + "\n# tamper\n")
            try:
                score14.verify(tmp, man)
            except RuntimeError as e:
                out.append(f)
            else:
                raise AssertionError(f"tampered {f} accepted")
            (tmp / f).write_text(orig)
        bad = dict(man, **{"yin_qoe.py": "0" * 64})                   # PINS vs manifest cross-check
        try:
            score14.verify(tmp, bad)
        except RuntimeError:
            out.append("PINS!=manifest")
        else:
            raise AssertionError("PINS/manifest mismatch accepted")
        return f"manifest from {src}; real copies pass; refused: {out}"
    finally:
        shutil.rmtree(tmp)


def test_horizon_and_scorer() -> dict:
    import ladder14 as L
    from real_metrics import metrics14
    out = {}
    for i in SCORE_WINDOWS:
        w = sim14._D["C"].window("rp9", i)
        for arm in ("ml", "dashjs_bola", "released_mpc"):
            s = sim14.session(arm, w, i % 5)
            assert s.n_segments == 50 and len(s.rungs) == 50 and sim14.STATS["max_segment_index"] <= 49
            assert s.rungs[0] == (2 if arm.startswith("dashjs") else 0), (arm, s.rungs[0])
            a, b = score14.score14(s, 50), metrics14(s, 50)
            for ka, kb in (("yin_qoe_bitrate", "yin_qoe"), ("rebuffer_ratio",) * 2, ("vmaf_mean",) * 2, ("stall_duration_s", "stall_s"),
                           ("startup_time_s", "startup_s"), ("delivered_bitrate_kbps", "bitrate_kbps"), ("stall_count",) * 2,
                           ("switch_count", "switches"), ("yin_qoe_vmaf",) * 2):
                assert abs(a[ka] - b[kb]) <= 1e-6 * max(1.0, abs(b[kb])), (i, arm, ka, a[ka], b[kb])
            out[f"{i}/{arm}"] = {"stalls": a["stall_count"], "worst_stall_s": round(a["worst_stall_s"], 3)}
    assert sim14.STATS["not_playing"] == 0
    return out


class Recorder:
    def __init__(self, cand) -> None:
        self.events: list[tuple] = []
        pol, rule = cand.policy, cand.fetch_rule
        dec = pol.decide

        def decide(state):
            r = dec(state)
            self.events.append(("decide", CAND.state_to_json(state), int(r)))
            return r
        pol.decide = decide
        if rule is not None:
            def fetch(*a):
                f = rule(*a)
                self.events.append(("fetch", a, dataclasses.astuple(f)))
                return f
            pol.fetch_rule = fetch


def test_parity() -> dict:
    res = {}
    for split, i in PARITY_WINDOWS:
        w = sim14._D["C"].window(split, i)
        seed = i % 5
        key = f"ml_s{seed}"
        rec_c = CAND.build(key, sim14.VARIANT_JSON, sim14.FROZEN_CONFIG)
        rec = Recorder(rec_c)
        s = sim14.session_of(rec_c, w)
        dec_ev = [e for e in rec.events if e[0] == "decide"]
        assert len(dec_ev) == 49, len(dec_ev)                       # k = 1..49 (k=0 is not consulted: physics v4)
        # stand-alone decider: a fresh build, only the recorded inputs
        dec_c = CAND.build(json.loads(json.dumps(rec_c.spec, sort_keys=True)), json.loads(sim14.VARIANT_JSON.read_text()), sim14.FROZEN_CONFIG)
        assert dec_c.policy is not rec_c.policy
        dec_c.reset()
        rule = dec_c.fetch_rule
        n_dec = n_fetch = 0
        mism = int(dec_c.decide_first() != s.rungs[0]) + int(rec_c.first_rung() != s.rungs[0])      # k=0: the decider's decide_first() vs the simulator's chunk-0 rung
        for ev in rec.events:
            if ev[0] == "decide":
                n_dec += 1
                got = dec_c.decide(CAND.state_from_json(ev[1]))
                mism += got != max(0, min(7, ev[2]))
            else:
                n_fetch += 1
                mism += dataclasses.astuple(rule(*ev[1])) != ev[2]
        sim_rungs = list(s.rungs)
        res[f"{split}/{i}"] = {"seed": seed, "decisions": n_dec, "fetch_calls": n_fetch, "mismatches": mism, "first_rung": int(s.rungs[0]),
                           "abandons": s.abandons, "stalls": sum(1 for x in s.rebuffer_s if x > 1e-6), "rungs": sim_rungs[:12]}
        assert mism == 0, (i, mism)
    return res


ABANDON_WINDOWS = [("rp9", 6), ("rp13", 4884), ("rp13", 684), ("rp9", 16), ("rp13", 4768),      # most abandonments, rounds 1-4, even rp9 / rp13
                   ("rp9", 236), ("rp9", 104)]    # the two dev-train windows with the deepest dips (<30 kbps for a tick); no ladder14 sanity trace has an outage


def test_abandon_parity() -> dict:
    """Per download: the simulator's fetch rule (fetch_learned11) vs a fresh candidate14.stepwise_abandon (Learned11) fed the
    per-second delivered kbit from _deliver (the values fetch_learned11 sees). Same fire/no-fire and same fire second."""
    from abr.eval.abandon import MIN_ELAPSED_S, _deliver
    res = {}
    tot = {"downloads": 0, "active": 0, "fires": 0, "mismatches": 0}
    for split, i in ABANDON_WINDOWS:
        w = sim14._D["C"].window(split, i)
        seed = i % 5
        rec_c = CAND.build(f"ml_s{seed}", sim14.VARIANT_JSON, sim14.FROZEN_CONFIG)
        rec = Recorder(rec_c)
        s = sim14.session_of(rec_c, w)
        fresh = CAND.build(json.loads(json.dumps(rec_c.spec, sort_keys=True)), json.loads(sim14.VARIANT_JSON.read_text()), sim14.FROZEN_CONFIG)
        assert fresh.policy is not rec_c.policy
        fresh.reset()
        step = CAND.stepwise_abandon(fresh)
        assert step is not None
        n = act = fires = mism = 0
        for ev in rec.events:
            if ev[0] == "decide":
                fresh.decide(CAND.state_from_json(ev[1]))             # keeps the fresh policy's session context identical
                continue
            trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap = ev[1]
            sim_ab, sim_k = bool(ev[2][3]), float(ev[2][4])
            end, _, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
            step.start(rung, sizes, seg_s, buffer_s, playing)
            act += bool(step.active)
            fired, fire_k, k = False, 0.0, MIN_ELAPSED_S
            while step.active and t0 + k < end:                       # the browser's per-second progress
                got = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)[1]
                if step.check(k, got, rtt_s):
                    fired, fire_k = True, k
                    break
                k += 1.0
            n += 1
            fires += fired
            mism += (fired != sim_ab) or (fired and abs(fire_k - sim_k) > 1e-9)
        assert fires == sum(1 for e in rec.events if e[0] == "fetch" and e[2][3]), "fires != simulator abandonments"
        res[f"{split}/{i}"] = {"seed": seed, "downloads": n, "active": act, "fires": fires, "mismatches": int(mism), "session_abandons": s.abandons}
        for k_, v in (("downloads", n), ("active", act), ("fires", fires), ("mismatches", int(mism))):
            tot[k_] += v
    res["TOTAL"] = tot
    assert tot["mismatches"] == 0 and tot["fires"] > 0, tot
    return res


def synth_run(tid: str, seed: int) -> dict:
    """Candidate seed ``seed`` on synthetic trace ``tid`` through sim14; every download replayed through a fresh
    candidate14.stepwise_abandon, every decision through a fresh candidate14.decide. Returns counts + expected record."""
    from abr.eval.abandon import MIN_ELAPSED_S, _deliver
    import synth_traces
    w = synth_traces.trace(tid)
    rec_c = CAND.build(f"ml_s{seed}", sim14.VARIANT_JSON, sim14.FROZEN_CONFIG)
    rec = Recorder(rec_c)
    s = sim14.session_of(rec_c, w)
    fresh = CAND.build(json.loads(json.dumps(rec_c.spec, sort_keys=True)), json.loads(sim14.VARIANT_JSON.read_text()), sim14.FROZEN_CONFIG)
    assert fresh.policy is not rec_c.policy
    fresh.reset()
    step = CAND.stepwise_abandon(fresh)
    assert step is not None
    n = act = fires = mism = dec_n = 0
    dec_mism = int(fresh.decide_first() != s.rungs[0])            # k=0
    decisions, downloads = [], []
    for ev in rec.events:
        if ev[0] == "decide":
            got = fresh.decide(CAND.state_from_json(ev[1]))
            dec_n += 1
            want = max(0, min(7, ev[2]))
            dec_mism += got != want
            decisions.append({"state": ev[1], "rung": want})
            continue
        trace, t0, rung, sizes, rtt_s, seg_s, buffer_s, playing, wrap = ev[1]
        sim_ab, sim_k = bool(ev[2][3]), float(ev[2][4])
        end, _, _ = _deliver(trace, t0, sizes[rung], rtt_s, wrap)
        step.start(rung, sizes, seg_s, buffer_s, playing)
        act += bool(step.active)
        fired, fire_k, k = False, 0.0, MIN_ELAPSED_S
        while step.active and t0 + k < end:
            got = _deliver(trace, t0, sizes[rung], rtt_s, wrap, stop_at=t0 + k)[1]
            if step.check(k, got, rtt_s):
                fired, fire_k = True, k
                break
            k += 1.0
        n += 1
        fires += fired
        bad = (fired != sim_ab) or (fired and abs(fire_k - sim_k) > 1e-9)
        mism += bad
        downloads.append({"t0": round(float(t0), 6), "rung": int(rung), "active": bool(step.active), "fired": bool(sim_ab),
                          "fire_second": sim_k if sim_ab else None})
    assert fires == sum(1 for e in rec.events if e[0] == "fetch" and e[2][3]), "fires != simulator abandonments"
    stalls = sum(1 for x in s.rebuffer_s if x > 1e-6)
    return {"downloads": n, "active": act, "fires": fires, "mismatches": int(mism), "decisions": dec_n, "decide_mismatches": int(dec_mism),
            "stalls": stalls, "session_abandons": s.abandons, "total_rebuffer_s": round(float(sum(s.rebuffer_s)), 6),
            "_expected": {"first_rung": int(s.rungs[0]), "rungs": [int(r) for r in s.rungs], "downloads": downloads, "decisions": decisions}}


Q4_VARIANT = HERE_T / "frozen" / "q4_variant.json"
Q4_CONFIG = HERE_T / "frozen" / "r14_shared_q4.json"
SW15_VARIANT = HERE_T / "frozen" / "sw15_variant.json"
SW15_CONFIG = HERE_T / "frozen" / "r14_shared_sw15.json"
ROW_WINDOWS = [("rp13", 8), ("rp9", 426), ("rp13", 684), ("rp13", 1826)]    # round9 ml_q4 rows: no event / rp9 even / abandonment / 47 s stall


def test_q4_rows(rowfile: Path | None = None, chunk0: int = 2) -> dict:
    """sim14 + candidate14-built q4 (frozen files) reproduces round9's ml_q4 rows exactly (every metric, == on floats)."""
    import gzip
    rows = {(r["split"], r["i"]): r for r in map(json.loads, gzip.open(rowfile or HERE_T.parent / "round9" / "runs" / "ml_q4.jsonl.gz", "rt"))}
    res = {}
    for split, i in ROW_WINDOWS:
        w = sim14._D["C"].window(split, i)
        ref = rows[(split, i)]
        assert w.name == ref["name"]
        s = sim14.session("ml", w, i % 5)
        m = score14.score14(s, 50)
        assert s.rungs[0] == ref["chunk0_rung"] == chunk0
        diff = [k for k in set(m) | set(ref["m"]) if m.get(k) != ref["m"].get(k)]
        assert not diff, (split, i, [(k, m.get(k), ref["m"].get(k)) for k in diff])
        res[f"{split}/{i}"] = {"metrics_compared": len(ref["m"]), "mismatches": 0, "stalls": m["stall_count"], "abandons": m.get("abandons")}
    return res


def test_refusals() -> dict:
    """build refuses: q4 under the n2 frozen config (variant sha + missing r5/r6 pins), a tampered config, an unsupported chunk0."""
    import copy
    out = {}
    v = json.loads(Q4_VARIANT.read_text())
    for name, cfgp in (("q4 variant under n2 config", CAND.FROZEN_DEFAULT),):
        try:
            CAND.build("ml_s0", v, cfgp)
        except RuntimeError as e:
            out[name] = str(e)[:60]
        else:
            raise AssertionError(name)
    cfg = json.loads(Q4_CONFIG.read_text())
    tmp = Path(tempfile.mkdtemp())
    try:
        for name, mut in (("r6common hash", lambda c: c["code_sha256"].__setitem__("W3:round6/r6common.py", "0" * 64)),
                          ("r5common unpinned", lambda c: c["code_sha256"].pop("W3:round5/r5common.py")),
                          ("mu", lambda c: c.__setitem__("stall_p0_mu", 1.0)),
                          ("build_path", lambda c: c.__setitem__("build_path", "r4"))):
            c = copy.deepcopy(cfg)
            mut(c)
            c["sha256"] = CAND.config_sha(c)                   # a consistent config: only the pin differs
            p = tmp / "c.json"
            p.write_text(json.dumps(c))
            try:
                CAND.build("ml_s0", v, p)
            except RuntimeError as e:
                out[name] = str(e)[:70]
            else:
                raise AssertionError(name)
        v2 = copy.deepcopy(v)
        v2["variant"]["chunk0"] = "planner"
        try:
            CAND.parse_chunk0(v2["variant"])
        except RuntimeError as e:
            out["chunk0=planner"] = str(e)[:50]
        else:
            raise AssertionError("planner")
        assert [CAND.parse_chunk0({"chunk0": c}) for c in ("rung0", "rung2", 5)] + [CAND.parse_chunk0({})] == [0, 2, 5, 0]
    finally:
        shutil.rmtree(tmp)
    return out


def test_synth_abandon_parity(write_expected: str | None = None) -> dict:
    """Synthetic outage traces (synth_traces.py), 5 seeds each: 0 fire/no-fire + fire-second mismatches, 0 decide() mismatches."""
    import synth_traces
    res, exp = {}, {}
    for tid in synth_traces.SPECS:
        tot = {"downloads": 0, "active": 0, "fires": 0, "mismatches": 0, "decisions": 0, "decide_mismatches": 0, "stalls": 0}
        per_seed = {}
        for seed in range(5):
            r = synth_run(tid, seed)
            per_seed[str(seed)] = r.pop("_expected")
            per_seed[str(seed)].update({k: r[k] for k in ("fires", "stalls", "total_rebuffer_s")})
            for k in tot:
                tot[k] += r[k]
        res[tid] = tot
        exp[f"synth_{tid}"] = per_seed
        assert tot["mismatches"] == 0 and tot["decide_mismatches"] == 0, (tid, tot)
    if write_expected:
        (HERE_T / write_expected).write_text(json.dumps({"note": f"simulator output, candidate14 {sim14.VARIANT_JSON.name} + {(sim14.FROZEN_CONFIG or CAND.FROZEN_DEFAULT).name}, seeds 0-4; first_rung = candidate.decide_first() (k=0); rungs = 50 chosen rungs (index 0 = first chunk); "
                                                      "decisions = k=1..49 state (CAND.state_to_json) + rung; downloads = per fetch in order",
                                                      "traces": exp}, separators=(",", ":"), sort_keys=True) + "\n")
    return res


if __name__ == "__main__":
    sim14.init()
    out = {"pin_refusal": test_pin_refuses(), "pins_vs_git": score14.verify_against_git(),
           "horizon_scorer": test_horizon_and_scorer(), "parity": test_parity(), "abandon_parity": test_abandon_parity(), "synth_abandon_parity": test_synth_abandon_parity("expected_synth.json"), "stats": sim14.STATS}
    sim14.configure(Q4_VARIANT, Q4_CONFIG)                      # ---- q4: chunk0 rung 2 + stall_p0 (round5/6 build path)
    out["q4"] = {"rows": test_q4_rows(), "refusals": test_refusals(), "parity": test_parity(), "abandon_parity": test_abandon_parity(),
                 "synth_abandon_parity": test_synth_abandon_parity("expected_synth_q4.json"), "stats": sim14.STATS}
    sim14.configure(SW15_VARIANT, SW15_CONFIG)                  # ---- sw15 = t4 + switch_weight 1.5 (round13b)
    out["sw15"] = {"rows": test_q4_rows(HERE_T.parent / "round13" / "runs" / "ml_sw15.jsonl.gz"), "parity": test_parity(), "abandon_parity": test_abandon_parity(),
                   "synth_abandon_parity": test_synth_abandon_parity("expected_synth_sw15.json"), "stats": sim14.STATS}
    print(json.dumps(out, indent=1))
    print("ALL PASS")
