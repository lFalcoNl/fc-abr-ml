"""sim14 tests (plain script, no pytest): python3 -I test_sim14.py

 1. pin check refuses a tampered metric file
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
import score14  # noqa: E402
import sim14  # noqa: E402

PARITY_WINDOWS = [("rp13", 8), ("rp9", 426), ("rp13", 80)]    # dev-train hard sample: 3 stalls; 1 abandonment; 1 stall + all 8 rungs
SCORE_WINDOWS = [0, 1, 2, 344, 396, 426]


def test_pin_refuses() -> str:
    old = score14.PIN_DIR
    tmp = Path(tempfile.mkdtemp())
    try:
        for f in score14.PINS:
            shutil.copy(old / f, tmp / f)
        (tmp / "cta2066.py").write_text((tmp / "cta2066.py").read_text() + "\n# tamper\n")
        score14.PIN_DIR = tmp
        try:
            score14.verify()
        except RuntimeError as e:
            return f"refused: {str(e)[:70]}"
        raise AssertionError("tampered file accepted")
    finally:
        score14.PIN_DIR = old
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
        rec_c = CAND.build(key, sim14.VARIANT_JSON)
        rec = Recorder(rec_c)
        s = sim14.session_of(rec_c, w)
        dec_ev = [e for e in rec.events if e[0] == "decide"]
        assert len(dec_ev) == 49, len(dec_ev)                       # k = 1..49 (k=0 is not consulted: physics v4)
        # stand-alone decider: a fresh build, only the recorded inputs
        dec_c = CAND.build(json.loads(json.dumps(rec_c.spec, sort_keys=True)), json.loads(sim14.VARIANT_JSON.read_text()))
        assert dec_c.policy is not rec_c.policy
        dec_c.reset()
        rule = dec_c.fetch_rule
        n_dec = n_fetch = mism = 0
        for ev in rec.events:
            if ev[0] == "decide":
                n_dec += 1
                got = dec_c.decide(CAND.state_from_json(ev[1]))
                mism += got != max(0, min(7, ev[2]))
            else:
                n_fetch += 1
                mism += dataclasses.astuple(rule(*ev[1])) != ev[2]
        sim_rungs = list(s.rungs)
        res[f"{split}/{i}"] = {"seed": seed, "decisions": n_dec, "fetch_calls": n_fetch, "mismatches": mism,
                           "abandons": s.abandons, "stalls": sum(1 for x in s.rebuffer_s if x > 1e-6), "rungs": sim_rungs[:12]}
        assert mism == 0, (i, mism)
    return res


if __name__ == "__main__":
    sim14.init()
    out = {"pin_refusal": test_pin_refuses(), "pins_vs_git": score14.verify_against_git(),
           "horizon_scorer": test_horizon_and_scorer(), "parity": test_parity(), "stats": sim14.STATS}
    print(json.dumps(out, indent=1))
    print("ALL PASS")
