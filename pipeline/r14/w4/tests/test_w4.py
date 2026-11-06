#!/usr/bin/env python3
"""W4 tests: analysis14 (known effect, null rate, Holm, input forms), power14 (analytic power, plan), draw14 (rules,
window lists), freeze_draw14.sh end to end in a throwaway git repo (offline: no push, stubbed completeness).

    python pipeline/r14/w4/tests/test_w4.py          # FREEZE14_FULL=1 adds the 2000-sim null-rate check (~35 s)
"""
from __future__ import annotations

import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

W4 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(W4))
import analysis14 as A  # noqa: E402
import draw14 as D  # noqa: E402
import power14 as P  # noqa: E402
import freeze14 as F  # noqa: E402

QUICKNET = "52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971"


class TestAnalysis(unittest.TestCase):
    def test_holm(self):
        adj, rej = A.holm([0.01, 0.04, 0.03, 0.005])
        self.assertEqual([round(x, 6) for x in adj], [0.03, 0.06, 0.06, 0.02])
        self.assertEqual(rej, [True, False, False, True])
        self.assertTrue(np.array_equal(P.holm_matrix(np.array([[0.01, 0.04, 0.03, 0.005]]), 0.05)[0], rej))

    def test_known_effect_and_null_selftest(self):
        out = A.selftest(sims=2000 if os.environ.get("FREEZE14_FULL") else 300, n=200)
        self.assertEqual(out["known_effect_passed"], 10)

    def test_direction_rebuffer(self):
        rows = A.synthetic(300, {"rebuffer_ratio": 0.8}, 2)
        r = A.analyse(rows, b=999, secondary=False)
        for t in r["primary"]:
            if t["metric"] == "rebuffer_ratio":
                self.assertLess(t["ml_mean"], t["comparator_mean"])
                self.assertGreater(t["advantage"], 0)
                self.assertTrue(t["reject"])
        # ML worse on rebuffer ratio (higher) -> never rejected
        r2 = A.analyse(A.synthetic(300, {"rebuffer_ratio": -0.8}, 2), b=999, secondary=False)
        self.assertFalse(any(t["reject"] for t in r2["primary"] if t["metric"] == "rebuffer_ratio"))

    def test_input_forms_equal_and_deterministic(self):
        rows = A.synthetic(80, {"vmaf_mean": 0.3}, 4)
        arm_rows = [{"i": w["i"], "name": w["name"], "arm": a, "score": s} for w in rows for a, s in w["arms"].items()]
        r1, r2 = A.analyse(rows, b=500), A.analyse(arm_rows, b=500)
        self.assertEqual(json.dumps(r1["primary"]), json.dumps(r2["primary"]))
        self.assertEqual(json.dumps(r1), json.dumps(A.analyse(rows, b=500)))
        md = A.markdown(r1)
        prim, _, rest = md.partition("## Excluded cells (descriptive, outside Holm)")
        self.assertTrue(rest, md)
        excl = rest.split("\n## ", 1)[0]
        self.assertNotIn("| fugu | vmaf_mean |", prim)          # DECISIONS 2026-11-05 14:10Z: outside Holm
        self.assertIn("| fugu | vmaf_mean | superiority |", excl)
        self.assertIn("| dashjs_bola | rebuffer_ratio | superiority |", excl)
        self.assertIn("| fugu | rebuffer_ratio |", prim)
        self.assertEqual(excl.count("| n/a | n/a |"), 2)
        self.assertIn("Holm across 10,", md)
        self.assertIn("\ngate_holds = primary_all_rejected (10 Holm-rejected primaries) AND secondary_ok", md)
        self.assertNotIn("12 Holm-rejected", md)

    def test_ml_seed_imod(self):
        rows = A.synthetic(40, {}, 6)
        for w in rows:
            ml = w["arms"].pop("ml")
            for k in range(5):
                w["arms"][f"ml_s{k}"] = {**ml, "primary": {m: v + k for m, v in ml["primary"].items()}}
            w["_ml"] = ml
        ws = A.windows(rows)
        for w, r in zip(ws, rows):
            self.assertAlmostEqual(A._metric(w["arms"]["ml"], "vmaf_mean"), r["_ml"]["primary"]["vmaf_mean"] + w["i"] % 5)
        wm = A.windows(rows, "mean")
        self.assertAlmostEqual(A._metric(wm[0]["arms"]["ml"], "vmaf_mean"), rows[0]["_ml"]["primary"]["vmaf_mean"] + 2)
        r = A.analyse(rows, b=300, seed_mean_descriptive=True)
        self.assertEqual(r["ml_seed_rule"], "imod")
        self.assertIn("descriptive", r["descriptive_seed_mean"]["note"])
        # worst-case sensitivity uses the worst seed: ML lower on higher-better metrics than the imod analysis
        sv = r["sensitivity_worst_case"]
        self.assertEqual(sv["windows_with_ml_seeds"], 40)
        vm = [t for t in sv["primary"] if t["metric"] == "vmaf_mean"][0]
        self.assertLess(vm["ml_mean"], [t for t in r["primary"] if t["metric"] == "vmaf_mean"][0]["ml_mean"])
        # only seed i mod 5 present (the final test): the window is complete; a missing seed is a reported drop
        one = [{"i": w["i"], "name": w["name"], "arms": {**{a: w["arms"][a] for a in A.COMPARATORS},
                                                         f"ml_s{w['i'] % 5}": w["arms"][f"ml_s{w['i'] % 5}"]}}
               for w in rows]
        self.assertTrue(all(A.complete(w) for w in A.windows(one)))
        del one[7]["arms"]["ml_s2"]
        r2 = A.analyse(one, b=200, allow_incomplete=True, secondary=False)
        self.assertEqual(r2["drops"]["by_arm_and_cause"], {"ml": {"missing_seed_ml_s2": 1}})
        both = [dict(rows[0], arms={**rows[0]["arms"], "ml": rows[0]["_ml"]})]
        with self.assertRaises(ValueError):
            A.windows(both)

    def test_drops_per_arm_and_cause(self):
        rows = A.synthetic(40, {}, 8)
        del rows[1]["arms"]["fugu"]
        del rows[2]["arms"]["fugu"]
        rows[3]["arms"]["robustmpc"]["primary"]["vmaf_mean"] = None
        with self.assertRaises(SystemExit) as cm:
            A.analyse(rows, b=200)
        self.assertIn("missing_arm", str(cm.exception))
        r = A.analyse(rows, b=200, allow_incomplete=True, secondary=False)
        self.assertEqual(r["drops"], {"n_windows_dropped": 3, "by_arm_and_cause": {
            "robustmpc": {"missing_vmaf_mean": 1}, "fugu": {"missing_arm": 2}}})

    def test_all_nan_secondary_hard_fails(self):
        rows = A.synthetic(40, {}, 9)
        for w in rows:
            for s in w["arms"].values():
                s["p1203_o46"] = None
        with self.assertRaises(SystemExit) as cm:
            A.analyse(rows, b=200)
        self.assertIn("p1203_o46", str(cm.exception))
        r = A.analyse(rows, b=200, allow_missing_secondary=["p1203_o46"])
        self.assertEqual(r["secondary"]["metrics"]["p1203_o46"], {"missing": True})

    def test_gate_tails_and_regimes(self):
        rows = A.synthetic(400, {m: 0.6 for m in A.PRIMARY}, 10)
        for w in rows:      # ML has long startups in 15 % of windows; BOLA never does
            w["arms"]["ml"]["startup_time_s"] = 8.0 if w["i"] % 20 < 3 else 1.0
            w["arms"]["dashjs_bola"]["startup_time_s"] = 1.0
            w["regime"] = "slow" if w["i"] % 2 else "fast"
        r = A.analyse(rows, b=999)
        g = r["gate"]
        self.assertTrue(g["primary_all_rejected"])
        self.assertFalse(g["pass"])
        self.assertTrue(any(v["where"] == "tail" and v["metric"] == "startup_time_s_p90" and
                            v["comparator"] == "dashjs_bola" for v in g["violations"]), g["violations"])
        self.assertTrue(any(v["where"].startswith("regime:") for v in g["violations"]))
        self.assertIn("## Gate: FAIL", A.markdown(r))
        # same rows without the startup defect: no tail violation
        for w in rows:
            w["arms"]["ml"]["startup_time_s"] = 1.0
        g2 = A.analyse(rows, b=999)["gate"]
        self.assertFalse(any(v["where"] == "tail" for v in g2["violations"]), g2["violations"])

    def test_gate_excluded_cell_regime_invariant(self):
        """Audit R3 A1: the same rows with and without regime labels give the same gate decision when only an
        excluded cell (fugu:vmaf_mean) differs; the excluded cell is reported descriptively, never a violation."""
        rows = A.synthetic(800, {m: 0.6 for m in A.PRIMARY}, 31)
        for w in rows:
            if w["i"] % 2:          # fugu far better on mean VMAF in the slow regime only (an excluded cell)
                w["arms"]["fugu"]["primary"]["vmaf_mean"] = w["arms"]["ml"]["primary"]["vmaf_mean"] + 3.0
        g0 = A.analyse(rows, b=999)["gate"]
        for w in rows:
            w["regime"] = "slow" if w["i"] % 2 else "fast"
        g1 = A.analyse(rows, b=999)["gate"]
        for k in ("gate_holds", "primary_all_rejected", "secondary_ok", "pass"):
            self.assertEqual(g0[k], g1[k], k)
        self.assertTrue(g1["gate_holds"], g1["violations"])
        self.assertEqual(g1["pass"], g1["gate_holds"])
        self.assertFalse(any((v["comparator"], v["metric"]) in A.EXCLUDED_CELLS for v in g1["violations"]))
        ex = [x for x in g1["excluded_cells_descriptive"]
              if x["where"] == "regime:slow" and x["comparator"] == "fugu" and x["metric"] == "vmaf_mean"]
        self.assertEqual(len(ex), 1)
        self.assertLess(ex[0]["p"], 0.001)

    def test_gate_excluded_secondary(self):
        """DECISIONS 2026-11-05 14:54Z: a Fugu-better vmaf_p5 (same dimension as the excluded fugu:vmaf_mean) no longer
        fails the gate and is listed descriptively. DECISIONS 2026-11-05 18:12Z (owner): a Fugu-better ssim_db_abs_change
        is descriptive only; a Fugu-better ssim_db_switch_part (real switching) fails the gate."""
        self.assertIn(("fugu", "vmaf_p5"), A.EXCLUDED_SECONDARY)
        self.assertIn(("dashjs_bola", "stall_duration_s_p90"), A.EXCLUDED_SECONDARY)
        self.assertFalse(any(m == "ssim_db_abs_change" for _, m in A.EXCLUDED_SECONDARY))
        for c, m in A.EXCLUDED_SECONDARY:
            self.assertTrue(m in A.SECONDARY or m in {A._tail_key(t, q) for t, q in A.TAILS}, m)
        rows = A.synthetic(400, {m: 0.6 for m in A.PRIMARY}, 41)
        for w in rows:
            w["arms"]["fugu"]["vmaf_p5"] = w["arms"][A.ML]["vmaf_p5"] + 2.0
        g = A.analyse(rows, b=999)["gate"]
        self.assertTrue(g["gate_holds"], g["violations"])
        ex = [x for x in g["excluded_cells_descriptive"] if x["comparator"] == "fugu" and x["metric"] == "vmaf_p5"]
        self.assertEqual(len(ex), 1)
        self.assertLess(ex[0]["p"], 0.001)
        for m in ("ssim_db_abs_change", "ssim_db_switch_part"):
            rows = A.synthetic(400, {x: 0.6 for x in A.PRIMARY}, 41)
            for w in rows:
                w["arms"]["fugu"][m] = max(0.0, w["arms"][A.ML][m] - 1.0)
                w["arms"][A.ML][m] += 1.0
            g = A.analyse(rows, b=999)["gate"]
            if m == "ssim_db_abs_change":
                self.assertTrue(g["gate_holds"], g["violations"])
                ex = [x for x in g["excluded_cells_descriptive"] if x["comparator"] == "fugu" and x["metric"] == m]
                self.assertEqual(len(ex), 1)
                self.assertLess(ex[0]["p"], 0.001)
            else:
                self.assertFalse(g["gate_holds"])
                self.assertTrue(any(v["comparator"] == "fugu" and v["metric"] == m for v in g["violations"]))

    def test_smoothness_cell_is_switch_part(self):
        """DECISIONS 2026-11-05 18:12Z (owner): ssim_db_switch_part is a lower-better gate cell vs every comparator;
        ssim_db_abs_change is reported (SECONDARY) but outside the gate; switch_count / switch_magnitude_rungs gate."""
        self.assertIn("ssim_db_switch_part", A.SECONDARY)
        self.assertIn("ssim_db_switch_part", A.LOWER_BETTER)
        self.assertIn("ssim_db_abs_change", A.SECONDARY)
        for c in A.COMPARATORS:
            self.assertIn((c, "ssim_db_abs_change"), A.GATE_EXCLUDED)
            for m in ("ssim_db_switch_part", "switch_count", "switch_magnitude_rungs"):
                self.assertNotIn((c, m), A.GATE_EXCLUDED)
        g = A.analyse(A.synthetic(200, {m: 0.6 for m in A.PRIMARY}, 3), b=499)["gate"]
        excluded = {(x["metric"], x["comparator"]) for x in g["excluded_cells_descriptive"]}
        for c in A.COMPARATORS:
            self.assertIn(("ssim_db_abs_change", c), excluded)
            self.assertNotIn(("ssim_db_switch_part", c), excluded)
        self.assertIn("ssim_db_switch_part", A.analyse(A.synthetic(40, {}, 3), b=199)["secondary"]["metrics"])

    def test_total_bytes_descriptive_redownload_gated(self):
        """DECISIONS 2026-11-06 02:01Z (owner, "picture quality over data use"): a comparator better on total_bytes no
        longer fails the gate (reported in excluded_cells_descriptive, pooled and per regime); a comparator better on
        redownload_bytes still does."""
        self.assertIn("total_bytes", A.DESCRIPTIVE_SECONDARY)
        self.assertNotIn("redownload_bytes", A.DESCRIPTIVE_SECONDARY)
        for c in A.COMPARATORS:
            self.assertIn((c, "total_bytes"), A.GATE_EXCLUDED)
            self.assertNotIn((c, "redownload_bytes"), A.GATE_EXCLUDED)
        for m in ("total_bytes", "redownload_bytes"):
            rows = A.synthetic(400, {x: 0.6 for x in A.PRIMARY}, 43)
            for w in rows:
                w["regime"] = "slow" if w["i"] % 2 else "fast"
                for c in A.COMPARATORS:
                    w["arms"][c][m] = 0.5 * w["arms"][A.ML][m]
            g = A.analyse(rows, b=999)["gate"]
            gated = {x["metric"] for x in g["violations"]} | {x["metric"] for x in g["uncorrected_005"]}
            if m == "total_bytes":
                self.assertTrue(g["gate_holds"], g["violations"])
                self.assertNotIn(m, gated)
                ex = [x for x in g["excluded_cells_descriptive"] if x["metric"] == m]
                self.assertEqual({x["comparator"] for x in ex if x["where"] == "pooled"}, set(A.COMPARATORS))
                self.assertTrue(any(x["where"].startswith("regime:") for x in ex))
                self.assertTrue(all(x["p"] < 0.001 for x in ex if x["where"] == "pooled"))
            else:
                self.assertFalse(g["gate_holds"])
                self.assertEqual({v["comparator"] for v in g["violations"] if v["metric"] == m}, set(A.COMPARATORS))
                self.assertFalse(any(x["metric"] == m for x in g["excluded_cells_descriptive"]))

    def test_switch_part_reproduces_w3_decomposition(self):
        """The scorer's split (score_session.ssim_db_split) reproduces W3 Stage 0's decomposition (claude/r14-w3
        138f64b5, pipeline/r14/w3/cand15/stage0.py split(), copied verbatim below) per session and pooled 50/50 over
        slow / normal, for an ML-, Fugu- and RobustMPC-like arm on a tiny synthetic example; switch + rung-mix =
        ssim_db_abs_change exactly."""
        sys.path.insert(0, str(W4.parent / "metrics"))
        import score_session as S

        def w3_split(rungs, ss):
            sd = [ss[str(r)][i] for i, r in enumerate(rungs)]
            n = len(sd) - 1
            mix = sum(abs(b - a) for (a, b), r0, r1 in zip(zip(sd, sd[1:]), rungs, rungs[1:]) if r0 == r1) / n
            sw = sum(abs(b - a) for (a, b), r0, r1 in zip(zip(sd, sd[1:]), rungs, rungs[1:]) if r0 != r1) / n
            return mix, sw

        rng = np.random.default_rng(15)
        ss = {str(r): list(8.0 + 2.0 * r + rng.normal(0, 0.6, 12)) for r in range(6)}
        arms = {"ml": [[2] * 6 + [3] * 6, [1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1, 1]],          # few switches, rung-mix heavy
                "fugu": [[3, 4, 3, 4, 3, 3, 4, 3, 4, 4, 3, 4], [2, 3, 2, 2, 3, 2, 3, 3, 2, 3, 2, 2]],
                "robustmpc": [[2, 3, 4, 3, 2, 3, 4, 4, 3, 2, 3, 4], [1, 2, 1, 2, 3, 2, 1, 2, 2, 1, 2, 3]]}
        for arm, (slow, normal) in arms.items():
            pooled = {}
            for k, rungs in (("slow", slow), ("normal", normal)):
                sd = [ss[str(r)][i] for i, r in enumerate(rungs)]
                mix, sw = S.ssim_db_split(rungs, sd)
                self.assertEqual((mix, sw), w3_split(rungs, ss), arm)
                absc = sum(abs(b - a) for a, b in zip(sd, sd[1:])) / (len(sd) - 1)   # score_session's abs_change
                self.assertAlmostEqual(mix + sw, absc, places=12)
                pooled[k] = (mix, sw, absc)
            p = [0.5 * a + 0.5 * b for a, b in zip(pooled["slow"], pooled["normal"])]
            self.assertAlmostEqual(p[0] + p[1], p[2], places=12)
        self.assertEqual(S.ssim_db_split([3], [10.0]), (0.0, 0.0))

    def test_primary_rows_carry_z(self):
        """Audit R3 A3: boot_sd and z = advantage / boot_sd on every primary and excluded-cell row."""
        r = A.analyse(A.synthetic(200, {m: 0.6 for m in A.PRIMARY}, 5), b=999, secondary=False)
        for t in r["primary"] + r["excluded_cells"]["tests"]:
            self.assertGreater(t["boot_sd"], 0)
            self.assertAlmostEqual(t["z"], t["advantage"] / t["boot_sd"])

    def test_gate_holm_family_null(self):
        """DECISIONS 02:50Z: an ML equal to the comparators on every secondary passes the Holm-corrected family
        (the uncorrected list still shows chance cells); the family covers pooled, regime and tail cells."""
        for seed in (21, 22, 23):
            rows = A.synthetic(1200, {m: 0.6 for m in A.PRIMARY}, seed)
            for w in rows:
                w["regime"] = "r%d" % (w["i"] % 4)
            g = A.analyse(rows, b=999)["gate"]
            self.assertTrue(g["pass"], (seed, g["violations"]))
            self.assertGreater(g["family_size"], 300)
            self.assertGreater(len(g["uncorrected_005"]), 0)

    def test_natural_mix_reweighting(self):
        rows = A.synthetic(800, {m: 0.6 for m in A.PRIMARY}, 24)
        for w in rows:      # half slow; the VMAF advantage exists only in the slow stratum
            w["stratum"] = "slow" if (w["i"] // 4) % 2 else "normal"
            if w["stratum"] == "normal":
                w["arms"]["ml"]["primary"]["vmaf_mean"] -= 0.6
        r = A.analyse(rows, b=999, natural_slow_share=0.05)
        nm = r["natural_mix"]
        self.assertEqual(r["strata_counts"], {"normal": 400, "slow": 400})
        self.assertAlmostEqual(nm["sample_shares"]["slow"], 0.5)
        full = [t for t in r["primary"] if t["metric"] == "vmaf_mean" and t["comparator"] == "robustmpc"][0]["advantage"]
        nat = nm["metrics"]["vmaf_mean"]["robustmpc"]["mean"]
        self.assertAlmostEqual(full, 0.3, delta=0.15)
        self.assertAlmostEqual(nat, 0.03, delta=0.15)
        self.assertIn("## Natural mix", A.markdown(r))
        bad = [dict(w, stratum="x") if w["i"] == 0 else w for w in rows]
        with self.assertRaises(SystemExit):
            A.analyse(bad, b=200, natural_slow_share=0.05)

    def test_incomplete_refused(self):
        rows = A.synthetic(40, {}, 7)
        del rows[3]["arms"]["fugu"]
        with self.assertRaises(SystemExit):
            A.analyse(rows, b=200)
        r = A.analyse(rows, b=200, allow_incomplete=True, secondary=False)
        self.assertEqual(r["n_windows_dropped_incomplete"], 1)

    def test_score_session_format(self):
        """A score_session.score()-shaped dict (primary + secondary top-level keys, None VMAF-variants allowed)."""
        s = {"startup_time_s": 1.0, "stall_count": 0.0, "stall_duration_s": 0.0, "rebuffer_ratio": 0.0,
             "delivered_bitrate_kbps": 2000.0, "switch_count": 2.0, "switch_magnitude_rungs": 3.0,
             "worst_stall_s": 0.0, "yin_qoe_bitrate": 1500.0, "vmaf_mean": 90.0, "yin_qoe_vmaf": 80.0,
             "p1203_o46": 4.1, "primary": {"yin_qoe_bitrate": 1500.0, "rebuffer_ratio": 0.0, "vmaf_mean": 90.0}}
        rows = [{"i": i, "name": f"r{i // 2}#{i % 2}", "arms": {a: json.loads(json.dumps(s)) for a in A.ARMS}}
                for i in range(20)]
        for w in rows:
            w["arms"]["ml"]["primary"]["vmaf_mean"] += 1 + 0.1 * (w["i"] % 3)
        miss = [m for m in A.SECONDARY if m not in s]
        r = A.analyse(rows, b=300, allow_missing_secondary=miss)
        self.assertEqual(r["secondary"]["metrics"]["switch_magnitude_kbps"], {"missing": True})
        self.assertGreater(r["primary"][2]["advantage"], 0)


class TestPanelFixes(unittest.TestCase):
    """DECISIONS 2026-11-04 17:20Z items 5, 6, 7, 9, 10."""

    def test_secondary_and_family_label(self):
        for m in ("redownload_bytes", "total_bytes", "ssim_db_mean", "ssim_db_abs_change", "puffer_objective"):
            self.assertIn(m, A.SECONDARY)
        for m in ("redownload_bytes", "total_bytes", "ssim_db_abs_change"):
            self.assertIn(m, A.LOWER_BETTER)
        self.assertNotIn("puffer_objective", A.LOWER_BETTER)
        r = A.analyse(A.synthetic(40, {}, 1), b=200, secondary=False)
        self.assertTrue(r["family"].startswith("DECISIONS 2026-11-05 14:10Z: 10 one-sided SUPERIORITY"))
        self.assertNotIn("04:50Z", r["family"])
        self.assertTrue(all(t["type"] == "sup" for t in r["primary"]) and len(r["primary"]) == 10)
        self.assertEqual({(t["comparator"], t["metric"]) for t in r["excluded_cells"]["tests"]}, set(A.EXCLUDED_CELLS))
        self.assertNotIn("fugu:vmaf_mean", [A.test_key(t) for t in A.default_tests()])
        r2 = A.analyse(A.synthetic(40, {}, 1), b=200, secondary=False, tests=A.ni_family())
        self.assertIn("NON-DEFAULT", r2["family"])

    def test_yin_weight_sensitivity_incl_6000(self):
        self.assertIn("mu = mu_s = 6000", A.YIN_SENSITIVITY["yin_qoe_bitrate_avoid_rebuffering"])
        rows = A.synthetic(200, {"yin_qoe_bitrate": 0.5}, 4)
        for w in rows:
            for a, sc in w["arms"].items():
                # ML wins under balanced weights but loses under mu = 6000 (stall-heavy ML)
                sc["yin_qoe_bitrate_avoid_rebuffering"] = sc["primary"]["yin_qoe_bitrate"] - (1.5 if a == "ml" else 0)
        r = A.analyse(rows, b=500)
        ys = r["yin_weight_sensitivity"]["presets"]
        self.assertGreater(ys["yin_qoe_bitrate"]["tests"]["fugu"]["advantage"], 0)
        self.assertLess(ys["yin_qoe_bitrate_avoid_rebuffering"]["tests"]["fugu"]["advantage"], 0)
        self.assertGreater(ys["yin_qoe_bitrate_avoid_rebuffering"]["tests"]["fugu"]["p_one_sided"], 0.5)
        self.assertTrue(ys["yin_qoe_bitrate_avoid_instability"]["missing"])
        self.assertIn("Yin-weight sensitivity", A.markdown(r))

    def test_main_table_strata_natural_and_sesoi(self):
        rows = A.synthetic(400, {"vmaf_mean": 3.0, "rebuffer_ratio": 0.5, "yin_qoe_bitrate": 0.5}, 8)
        for w in rows:
            w["stratum"] = "slow" if w["i"] % 2 else "normal"
        r = A.analyse(rows, b=300, natural_slow_share=0.05)
        mt = {x["test"]: x for x in r["main_table"]}
        self.assertEqual(len(mt), 10)
        v = mt["dashjs_bola:vmaf_mean"]
        self.assertEqual(set(v["strata"]), {"slow", "normal"})
        self.assertIsNotNone(v["natural_mix"])
        self.assertEqual(v["sesoi_label"]["sesoi"], 2.0)
        self.assertTrue(v["sesoi_label"]["clears_sesoi"])
        self.assertAlmostEqual(v["sesoi_label"]["jnd_fraction"], v["pooled"]["advantage"] / 6.0)
        rb = mt["fugu:rebuffer_ratio"]["sesoi_label"]
        self.assertAlmostEqual(rb["value"], mt["fugu:rebuffer_ratio"]["pooled"]["advantage"] * 3600)
        self.assertIn("%", mt["fugu:yin_qoe_bitrate"]["sesoi_label"]["unit"])
        md = A.markdown(r)
        self.assertIn("## Main table", md)
        self.assertIn("stratum slow", md)
        # labels are interpretive: same tests with or without them
        self.assertEqual([t["reject"] for t in r["primary"]],
                         [t["reject"] for t in A.analyse(rows, b=300, secondary=False)["primary"]])

    def test_frozen_n_and_incomplete_run(self):
        rows = A.synthetic(40, {m: 0.5 for m in A.PRIMARY}, 9)
        for w in rows:
            w["stratum"] = "slow" if w["i"] % 2 else "normal"
        ok = A.analyse(rows, b=200, frozen_n=40, natural_slow_share=0.05, secondary=False)
        self.assertEqual(ok["frozen_n"], 40)
        with self.assertRaisesRegex(SystemExit, "frozen N = 50"):
            A.analyse(rows, b=200, frozen_n=50, natural_slow_share=0.05)
        with self.assertRaisesRegex(SystemExit, "exclusive"):
            A.analyse(rows, b=200, frozen_n=40, allow_incomplete=True, natural_slow_share=0.05)
        with self.assertRaisesRegex(SystemExit, "natural_slow_share"):
            A.analyse(rows, b=200, frozen_n=40)
        gap = json.loads(json.dumps(rows))
        del gap[5]["arms"]["fugu"]
        with self.assertRaisesRegex(SystemExit, "incomplete run, void"):
            A.analyse(gap, b=200, frozen_n=40, natural_slow_share=0.05)
        gap[5]["failed_sessions"] = {"fugu": {"attempts": 3, "cause": "browser crash"}}
        r = A.analyse(gap, b=200, frozen_n=40, natural_slow_share=0.05, secondary=False)
        self.assertEqual(r["n_windows_dropped_incomplete"], 1)
        self.assertTrue(r["drop_deviation_over_2pct"])            # 1 of 40 > 2%
        gap[5]["failed_sessions"] = {"fugu": {"attempts": 2, "cause": "x"}}
        with self.assertRaises(SystemExit):
            A.analyse(gap, b=200, frozen_n=40, natural_slow_share=0.05)
        short = [w for w in rows if w["i"] != 39]
        with self.assertRaisesRegex(SystemExit, "void"):
            A.analyse(short, b=200, frozen_n=40, natural_slow_share=0.05)

    def test_descriptive_arm_and_fastswitch_replicate(self):
        rows = A.synthetic(200, {m: 0.5 for m in A.PRIMARY}, 10)
        for w in rows:
            w["arms"]["dashjs_dynamic"] = json.loads(json.dumps(w["arms"]["dashjs_bola"]))
            w["stratum"] = "slow" if w["i"] % 2 else "normal"
        base = A.analyse(A.synthetic(200, {m: 0.5 for m in A.PRIMARY}, 10), b=300)
        r = A.analyse(rows, b=300)
        self.assertEqual([t["p"] for t in r["primary"]], [t["p"] for t in base["primary"]])   # outside Holm
        dd = r["descriptive_arms"]["dashjs_dynamic"]["tests"]
        self.assertEqual(set(dd), {f"dashjs_dynamic:{m}" for m in A.PRIMARY})
        fo = A.analyse_descriptive(rows, "fastSwitchEnabled=false replicate", b=300)
        self.assertEqual(len(fo["tests"]), 12)
        self.assertEqual(set(fo["strata"]), {"slow", "normal"})
        self.assertNotIn("p_holm", json.dumps(fo))
        md = A.markdown({**r, "fastswitch_off_replicate": fo})
        self.assertIn("fastSwitchEnabled=false replicate", md)
        self.assertIn("Descriptive arm dashjs_dynamic", md)


class TestNonInferiority(unittest.TestCase):
    """DECISIONS 04:50Z family: 10 superiority + 2 rebuffer NI tests (bola, robustmpc; delta 0.001), Holm over 12."""
    NI = {("dashjs_bola", "rebuffer_ratio"), ("robustmpc", "rebuffer_ratio")}

    @staticmethod
    def rows(shift: float, n: int = 400, seed: int = 5):
        """Strong QoE/VMAF effect; rebuffer ratios: every arm = the same per-window base (ties), ML = base + shift."""
        rows = A.synthetic(n, {"yin_qoe_bitrate": 1.0, "vmaf_mean": 1.0}, seed)
        rng = np.random.default_rng(seed)
        for w in rows:
            base = float(rng.uniform(0.0, 0.01))
            for a, sc in w["arms"].items():
                sc["primary"]["rebuffer_ratio"] = base + (shift if a == A.ML else 0.0)
        return rows

    def test_default_family(self):
        d = A.default_tests()                 # DECISIONS 2026-11-05 14:10Z: 10 superiority tests (14:50Z: 12)
        self.assertEqual(len(d), 10)
        self.assertTrue(all(t["type"] == "sup" and t["margin"] == 0.0 for t in d))
        self.assertEqual({(t["comparator"], t["metric"]) for t in d} | set(A.EXCLUDED_CELLS),
                         {(t["comparator"], t["metric"]) for t in A.full_family()})
        self.assertEqual(A.EXCLUDED_CELLS, {("fugu", "vmaf_mean"), ("dashjs_bola", "rebuffer_ratio")})
        self.assertEqual(len(A.full_family()), 12)
        spec = A.ni_family()                  # superseded 14:35Z family, kept for the NI machinery
        self.assertEqual(len(spec), 12)
        ni = {(t["comparator"], t["metric"]) for t in spec if t["type"] == "ni"}
        self.assertEqual(ni, self.NI | {("fugu", "vmaf_mean")})
        self.assertTrue(all(t["margin"] == 0.001 for t in spec if t["type"] == "ni" and t["metric"] == "rebuffer_ratio"))
        self.assertEqual([t["margin"] for t in spec if (t["comparator"], t["metric"]) == ("fugu", "vmaf_mean")], [1.0])
        self.assertEqual(sum(t["type"] == "ni" for t in spec), 3)
        self.assertTrue(all(t["margin"] == 0.0 for t in spec if t["type"] == "sup"))
        with self.assertRaises(ValueError):
            A.norm_tests([{"comparator": "fugu", "metric": "vmaf_mean", "type": "ni", "margin": 0.0}])

    def test_equal_rebuffer_ni_passes_sup_fails(self):
        r = A.analyse(tests=A.ni_family(), rows=self.rows(0.0), seed=14050, b=2000, secondary=False)
        for t in r["primary"]:
            if t["metric"] != "rebuffer_ratio":
                self.assertTrue(t["reject"], t)
            elif (t["comparator"], t["metric"]) in self.NI:
                self.assertEqual(t["type"], "ni")
                self.assertAlmostEqual(t["p"], 1 / 2001)
                self.assertTrue(t["reject"], t)
            else:
                self.assertEqual(t["type"], "sup")
                self.assertAlmostEqual(t["p"], 1.0)           # advantage exactly 0 in every resample
                self.assertFalse(t["reject"], t)
        # 4 Yin + 4 VMAF + 2 NI pass; the 2 rebuffer superiority tests (fugu, throughput) fail
        self.assertEqual((r["passed"], r["decision"]), (10, "FAIL"))

    def test_ml_worse_by_two_thousandths_ni_fails(self):
        r = A.analyse(tests=A.ni_family(), rows=self.rows(0.002), seed=14050, b=2000, secondary=False)
        for t in r["primary"]:
            if (t["comparator"], t["metric"]) in self.NI:
                self.assertAlmostEqual(t["advantage"], -0.002)
                self.assertFalse(t["reject"], t)
                self.assertAlmostEqual(t["p"], 1.0)
        # ML worse by 0.0005 (inside the margin): NI passes, superiority does not
        r2 = A.analyse(tests=A.ni_family(), rows=self.rows(0.0005), seed=14050, b=2000, secondary=False)
        self.assertTrue(all(t["reject"] for t in r2["primary"] if (t["comparator"], t["metric"]) in self.NI))
        self.assertFalse(any(t["reject"] for t in r2["primary"]
                             if t["metric"] == "rebuffer_ratio" and (t["comparator"], t["metric"]) not in self.NI))

    def test_ni_p_is_shifted_bootstrap(self):
        rows = A.synthetic(200, {"rebuffer_ratio": 0.3}, 8)
        ws = [w for w in A.windows(rows) if A.complete(w)]
        boot = A.Boot([w["recording"] for w in ws], 999, 3)
        d = A.advantage(A.column(ws, A.ML, "rebuffer_ratio"), A.column(ws, "fugu", "rebuffer_ratio"), "rebuffer_ratio")
        bm = boot.means_many([d])[0]
        spec = [{"comparator": "fugu", "metric": "rebuffer_ratio", "type": "ni", "margin": 0.5}]
        t = A._primary_tests(ws, boot, 999, 0.05, spec)[0]
        self.assertAlmostEqual(t["p"], (1 + np.sum(bm + 0.5 <= 0)) / 1000)
        sup = A._primary_tests(ws, boot, 999, 0.05, [{**spec[0], "type": "sup", "margin": 0.0}])[0]
        self.assertLessEqual(t["p"], sup["p"])               # NI with a positive margin is easier than superiority

    def test_holm_mixed_ordering(self):
        # mixed sup/NI p-values pooled in one family of 12 (Holm is blind to the test type)
        p = [0.0001, 0.2, 0.004, 0.03, 0.01, 0.9, 0.0004, 0.012, 0.5, 0.006, 0.02, 0.0002]
        adj, rej = A.holm(p)
        order = sorted(range(12), key=lambda i: p[i])
        run = 0.0
        for rank, i in enumerate(order):
            run = max(run, min(1.0, (12 - rank) * p[i]))
            self.assertAlmostEqual(adj[i], run)
        self.assertEqual([i for i in range(12) if rej[i]], [0, 2, 6, 9, 11])
        # in an analysis result: p_holm is the Holm adjustment over all 12 entries, NI and sup alike
        r = A.analyse(tests=A.ni_family(), rows=self.rows(0.0), seed=14050, b=2000, secondary=False)
        adj2, rej2 = A.holm([t["p"] for t in r["primary"]])
        self.assertEqual([t["p_holm"] for t in r["primary"]], adj2)
        self.assertEqual([t["reject"] for t in r["primary"]], rej2)
        # a failed superiority test (p = 1) blocks nothing above it, but Holm stops at it: NI with p tiny still passes
        self.assertTrue(all(t["reject"] for t in r["primary"] if t["type"] == "ni"))

    def test_strata_reported_not_gating(self):
        rows = self.rows(0.0, 200)
        for w in rows:
            w["stratum"] = "slow" if w["i"] % 8 < 4 else "normal"
        r = A.analyse(rows, b=500, secondary=False)
        self.assertEqual(set(r["strata_primary"]), {"slow", "normal"})
        self.assertEqual(len(r["strata_primary"]["slow"]["tests"]), 10)
        self.assertIn("non-inferiority", A.markdown({**A.analyse(rows, b=300, tests=A.ni_family()), "secondary": None}))


class TestNIPower(unittest.TestCase):
    @staticmethod
    def phi_pow(mu, delta, N, sigma=1.0):
        return 0.5 * math.erfc(-((mu + delta) * math.sqrt(N) / sigma - 1.6448536) / math.sqrt(2))

    def test_single_ni_power_closed_form(self):
        rng = np.random.default_rng(3)
        n, mu, delta = 6000, 0.0, 0.05
        d = rng.normal(mu, 1.0, n)
        d = d - d.mean() + mu
        pop = P.Pop([f"r{i}" for i in range(n)], {"t": d}, margins={"t": delta})
        for N in (500, 1000, 2000):
            pw = float(pop.simulate(N, 6000, 4).mean())
            self.assertAlmostEqual(pw, self.phi_pow(mu, delta, N), delta=0.03)
        # superiority at the same mean has power ~alpha, so the margin is what is being powered
        sup = float(P.Pop([f"r{i}" for i in range(n)], {"t": d}).simulate(1000, 6000, 4).mean())
        self.assertAlmostEqual(sup, 0.05, delta=0.02)

    def test_joint_power_family(self):
        # 12 independent-ish tests (one window per recording), 9 sup + 3 NI at the NI family's own keys
        rng = np.random.default_rng(9)
        n = 6000
        keys = [A.test_key(t) for t in A.ni_family()]
        tests = {}
        for k in keys:
            x = rng.normal(0, 1, n)
            ni = k.endswith("rebuffer_ratio") and k.split(":")[0] in ("dashjs_bola", "robustmpc")
            vni = k == "fugu:vmaf_mean"
            tests[k] = x - x.mean() + (0.0 if ni else (-0.9 if vni else 0.12))
        cl = [f"r{i}" for i in range(n)]
        nim = {A.test_key(t): t["margin"] for t in A.ni_family()}
        pop = P.Pop(cl, tests, margins=nim)
        self.assertEqual(sorted(pop.margin[pop.margin > 0]), [0.001, 0.001, 1.0])
        # VMAF NI vs fugu: advantage -0.9 with margin 1.0 is mean + margin = +0.1 (> 0): powered like a +0.1 superiority test
        # with the NI advantage 0 and margin 0.001 the NI tests are nearly unpowered: joint power ~ 0
        self.assertLess(float(pop.simulate(1000, 2000, 1).all(1).mean()), 0.2)
        # give the two NI tests an advantage of +0.12 as well: joint power is high and below the min per-test power
        for k in keys:
            if k.endswith("rebuffer_ratio") and k.split(":")[0] in ("dashjs_bola", "robustmpc"):
                tests[k] = tests[k] + 0.12
        rej = P.Pop(cl, tests, margins=nim).simulate(1500, 3000, 2)
        joint, per = float(rej.all(1).mean()), rej.mean(0)
        self.assertLessEqual(joint, per.min() + 1e-9)
        self.assertGreater(joint, 0.5)

    def test_plan_uses_family_margins(self):
        c, t = P.dev_diffs(A.synthetic(800, {m: 0.3 for m in A.PRIMARY}, 11))
        r = P.plan(c, t, sims=200, step=500, cap=1000)
        self.assertEqual(sorted(k for k, v in r["margins"].items() if v > 0), [])     # 14:50Z: all superiority

    def test_vmaf_ni_vs_fugu(self):
        # ML VMAF 0.5 below fugu everywhere (clear NI pass at margin 1.0, clear sup fail); 1.5 below: NI fails
        for shift, want in ((-0.5, True), (-1.5, False)):
            rows = A.synthetic(1500, {"yin_qoe_bitrate": 1.0}, 21)
            for w in rows:
                w["arms"][A.ML]["primary"]["vmaf_mean"] = w["arms"]["fugu"]["primary"]["vmaf_mean"] + shift
            r = A.analyse(rows, seed=14050, b=2000, secondary=False, tests=A.ni_family())
            t = next(t for t in r["primary"] if (t["comparator"], t["metric"]) == ("fugu", "vmaf_mean"))
            self.assertEqual((t["type"], t["margin"]), ("ni", 1.0))
            self.assertEqual(bool(t["reject"]), want, (shift, t))


class TestPower(unittest.TestCase):
    def test_selftest(self):
        out = P.selftest()
        self.assertIsNotNone(out["plan_N"])
        self.assertEqual(out["plan_N_joint"] % 500, 0)

    def test_joint_default_and_source(self):
        c, t = P.dev_diffs(A.synthetic(800, {m: 0.3 for m in A.PRIMARY}, 11))
        r = P.plan(c, t, sims=300, source="browser")
        self.assertEqual((r["criterion"], r["step"], r["cap"], r["source"], r["target"]), ("joint", 500, 3000, "browser", 0.99))
        self.assertEqual(r["n_tests"], 10)
        self.assertEqual(r["N"], r["N_joint"])
        self.assertGreaterEqual(r["joint_power_at_N"], 0.99)
        self.assertEqual(r["joint_power_at_cap"], r["curve"]["3000"]["all"])


@unittest.skipUnless((W4.parents[2] / "pipeline" / "TEST_LOOKS.jsonl").exists(), "not in the full repository")
class TestExcludedSuperset(unittest.TestCase):
    """EXCLUDED holds every week drawn in any draw*.json and every week of a TEST_LOOKS.jsonl look."""
    ROOT = W4.parents[2]
    DATE = __import__("re").compile(r"^(20\d\d-\d\d)(-\d\d)?$")

    def _drawn(self):
        out = {}
        for f in sorted(self.ROOT.glob("pipeline/**/draw*.json")):
            if "r14/w4/freeze" in str(f):
                continue
            d = json.loads(f.read_text())
            for k, v in d.items():          # top-level date values are the drawn weeks (lists = orders, not draws)
                if isinstance(v, str) and self.DATE.match(v):
                    out.setdefault(v[:7], []).append(f"{f.name}:{k}")
        return out

    def _looks(self):
        out = {}

        def walk(x, path):
            if isinstance(x, dict):
                for k, v in x.items():
                    if k in ("week", "test_week", "month") and isinstance(v, str) and self.DATE.match(v):
                        out.setdefault(v[:7], []).append(path + k)
                    walk(v, path + k + ".")
            elif isinstance(x, list):
                for v in x:
                    walk(v, path)
        tl = self.ROOT / "pipeline" / "TEST_LOOKS.jsonl"
        for n, line in enumerate(tl.read_text().splitlines()):
            if line.strip():
                walk(json.loads(line), f"TEST_LOOKS:{n + 1}:")
        return out

    def test_superset(self):
        drawn, looks = self._drawn(), self._looks()
        self.assertGreaterEqual(len(drawn), 6, drawn)          # draw9, draw_rp9, rp10, s11, r13 (3 weeks)
        self.assertGreaterEqual(len(looks), 6, looks)
        for m, src in {**drawn, **looks}.items():
            self.assertIn(m, D.EXCLUDED, f"{m} ({src}) is not excluded")
        self.assertFalse(set(D.EXCLUDED) & set(D.never_read()))


class TestDraw(unittest.TestCase):
    def test_excluded(self):
        nr = D.never_read()
        for m in ("2024-07", "2023-12", "2024-08", "2023-11", "2023-02", "2024-04", "2022-01"):
            self.assertNotIn(m, nr)
        self.assertEqual(len(nr) + len(D.EXCLUDED), 36)

    def test_slow_rule(self):
        self.assertEqual(D.slow_features([10000.0] * 100), (10000.0, 10000.0))
        dip = [10000.0] * 100
        dip[40:48] = [1000.0] * 8                 # one 8-s dip at 1 Mb/s: slow by the m8 clause
        self.assertTrue(D.is_slow(dip))
        dip[47] = 10000.0                         # only 7 s low: mean of the worst 8 s = (7*1000+10000)/8 > 1500
        self.assertFalse(D.is_slow(dip))
        self.assertTrue(D.is_slow([5000.0] * 100))         # median clause
        self.assertFalse(D.is_slow([6000.0] * 100))
        self.assertFalse(D.is_slow([10000.0] * 100 + [0.0] * 50))   # only the first 100 s count
        with self.assertRaises(ValueError):
            D.slow_features([1.0] * 99)
        # same verdicts as the numpy computation of slowrule.py on burned rp9 traces
        z = np.load(W4.parents[2] / "datasets" / "puffer" / "windows6_rp9.npz") if (
            W4.parents[2] / "datasets" / "puffer" / "windows6_rp9.npz").exists() else None
        if z is not None:
            cap = z["cap"][:300, :100]
            m8 = np.array([np.convolve(r, np.ones(8) / 8, "valid").min() for r in cap])
            ref = (m8 < 1500) | (np.median(cap, 1) < 6000)
            self.assertEqual([D.is_slow(r) for r in cap], list(ref))

    def test_enrich_select(self):
        rng = np.random.default_rng(3)
        flags = list(rng.random(20000) < 0.05)
        e = D.enrich_select(flags, 1000, 7)
        self.assertEqual((e["status"], e["fallback"], e["n"], e["n_slow"]), ("ok", False, 1000, 500))
        self.assertEqual([w["i"] for w in e["windows"]], list(range(1000)))
        self.assertEqual(sum(w["stratum"] == "slow" for w in e["windows"]), 500)
        self.assertTrue(all(flags[w["hash_pos"]] == (w["stratum"] == "slow") for w in e["windows"]))
        self.assertAlmostEqual(e["natural_slow_share"], 0.05, delta=0.01)
        self.assertEqual(e, D.enrich_select(flags, 1000, 7))           # deterministic
        self.assertNotEqual(e["windows"], D.enrich_select(flags, 1000, 8)["windows"])
        first = [w["stratum"] for w in e["windows"][:250]]               # strata mixed in analysis order
        self.assertTrue(80 < first.count("slow") < 170, first.count("slow"))
        f2 = D.enrich_select(flags[:8000], 1000, 7)                      # 8000 * 5 % ~ 400 slow < 500: fallback
        self.assertEqual(f2["status"], "too_few_slow") if sum(flags[:8000]) < D.SLOW_MIN else None
        f3 = D.enrich_select(flags[:16000], 2000, 7)                     # ~800 slow < 1000: fallback, all slow
        self.assertEqual((f3["status"], f3["fallback"]), ("ok", True))
        self.assertEqual(f3["n_slow"], sum(flags[:16000]))
        self.assertEqual(f3["n"], 2 * f3["n_slow"])

    def test_window_lists(self):
        for n in (3000, 6000, 9000, 12000):
            wl = D.window_lists(n, 123)
            allw = sorted(x["i"] for d in wl.values() for s in d["segments"] for x in s)
            self.assertEqual(allw, list(range(n)))
            self.assertEqual({len(s) for d in wl.values() for s in d["segments"]}, {60})
            self.assertEqual({len(d["segments"]) for d in wl.values()}, {n // 3000})
            for k, d in wl.items():                     # the launch kit's owner / segment rule (gate14.plan)
                mine = [i for i in range(n) if D.owner(i) == k]
                self.assertEqual([x["i"] for s in d["segments"] for x in s], mine)
                for s_, seg in enumerate(d["segments"]):
                    self.assertEqual([x["i"] for x in seg], mine[60 * s_: 60 * s_ + 60])
            rep = sorted(x["window"] for d in wl.values() for x in d["replicate"])
            self.assertEqual(rep, list(range(n, n + 500)))
            self.assertEqual({len(d["replicate"]) for d in wl.values()}, {10})
            self.assertTrue(all(D.owner(x["p"]) == k for k, d in wl.items() for x in d["replicate"]))
        self.assertEqual(D.owner(0), 0)
        self.assertEqual(D.owner(4), 0)
        self.assertEqual(D.owner(5), 1)
        self.assertEqual(D.owner(250), 0)
        x = wl[0]["segments"][0][0]
        self.assertEqual(sorted(x["arm_order"]), sorted(D.ARMS))
        self.assertEqual(sorted(x["arm_order6"]), sorted(D.ARMS + ("dashjs_dynamic",)))
        self.assertEqual(sorted(wl[3]["replicate"][0]["arm_order6"]), sorted(D.ARMS + ("dashjs_dynamic",)))
        self.assertEqual(D.arm_order(123, 7), D.arm_order(123, 7))
        self.assertEqual(D.arm_order6(123, 7), D.arm_order6(123, 7))
        with self.assertRaises(ValueError):
            D.segment(0, 4250)
        for n in (500, 1500, 2500, 3500):               # DECISIONS 2026-11-05 14:09Z: N a multiple of 500
            wl = D.window_lists(n, 123)
            self.assertEqual(sorted(x["i"] for d in wl.values() for s in d["segments"] for x in s), list(range(n)))
            own = n // 50
            self.assertEqual({tuple(len(s) for s in d["segments"]) for d in wl.values()},
                             {tuple([60] * (own // 60) + ([own % 60] if own % 60 else []))})
        with self.assertRaises(ValueError):
            D.window_lists(1250, 123)
        lr = D.list_record(6000, "2023-04-01")
        self.assertEqual(lr["windows"], list(range(6000)))
        self.assertEqual(lr["replicate"]["windows"], list(range(6000, 6500)))
        self.assertFalse(lr["replicate"]["fastSwitchEnabled"])

    def test_replicate_select_disjoint(self):
        rng = np.random.default_rng(3)
        flags = list(rng.random(60000) < 0.05)
        e = D.enrich_select(flags, 3000, 7, replicate_each=250)
        rp = e["replicate"]
        self.assertEqual((rp["n_slow"], rp["n_normal"], rp["short"]), (250, 250, False))
        main = {w["hash_pos"] for w in e["windows"]}
        reps = [w["hash_pos"] for w in rp["windows"]]
        self.assertFalse(main & set(reps))
        self.assertEqual([w["i"] for w in rp["windows"]], list(range(3000, 3500)))
        last_s = max(w["hash_pos"] for w in e["windows"] if w["stratum"] == "slow")
        self.assertTrue(all(w["hash_pos"] > last_s for w in rp["windows"] if w["stratum"] == "slow"))
        for w in rp["windows"]:
            self.assertEqual(bool(flags[w["hash_pos"]]), w["stratum"] == "slow")
        self.assertEqual(e, D.enrich_select(flags, 3000, 7, replicate_each=250))           # deterministic
        self.assertNotIn("replicate", D.enrich_select(flags, 3000, 7))                     # main sample unchanged
        self.assertEqual(e["windows"], D.enrich_select(flags, 3000, 7)["windows"])
        short = D.enrich_select(flags[:32000], 3000, 7, replicate_each=250)["replicate"]    # ~100 slow left
        self.assertTrue(short["short"] and short["n_slow"] < 250 and short["n_normal"] == 250)


def _mix(clusters):
    """50/50 strata for synthetic rows (alternate recordings)."""
    return {"strata": ["slow" if int(c[3:]) % 2 else "normal" for c in clusters], "mix": {"slow": 0.5, "normal": 0.5}}


def _sh(cmd, cwd, env=None, check=True):
    return subprocess.run(cmd, cwd=cwd, env={**os.environ, **(env or {})}, capture_output=True, text=True,
                          shell=isinstance(cmd, str), check=check)


class TestDevWeek(unittest.TestCase):
    """draw_devweek14.py in a throwaway repo: seed commit, then one commit with draw + LEDGER + EXCLUDED."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="w4dev"))
        r = self.repo = self.tmp / "repo"
        (r / "pipeline" / "r14" / "w4").mkdir(parents=True)
        for f in ("draw14.py", "draw_devweek14.py", "HASHES14.json"):
            shutil.copy(W4 / f, r / "pipeline" / "r14" / "w4" / f)
        (r / "pipeline" / "LEDGER.jsonl").write_text('{"event": "x"}\n')
        _sh("git init -q -b claude/test && git config user.email t@t && git config user.name t && "
            "git remote add origin https://github.com/lFalcoNl/fc-abr-ml.git && git add -A && git commit -qm base", r)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_dev(self, fake="2023-04,2024-09"):
        return _sh([sys.executable, "pipeline/r14/w4/draw_devweek14.py", "run"], self.repo,
                   {"DEVWEEK14_NO_PUSH": "1", "DRAW14_FAKE_COMPLETE": fake}, check=False)

    def test_run(self):
        p = self.run_dev()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        r = self.repo
        log = _sh("git log --format=%s -3", r).stdout.splitlines()
        self.assertTrue(log[1].startswith("R14 devweek seed"), log)
        self.assertTrue(log[0].startswith("R14 devweek draw"), log)
        # the seed commit holds only the seed and the LEDGER line, nothing drawn
        files = _sh("git show --name-only --format= HEAD~1", r).stdout.split()
        self.assertEqual(sorted(files), ["pipeline/LEDGER.jsonl", "pipeline/r14/w4/devweek/devweek_seed14.json"])
        d = json.loads((r / "pipeline/r14/w4/devweek/draw_devweek14.json").read_text())
        self.assertIn(d["devweek14"], ("2023-04-01", "2024-09-01"))
        self.assertEqual(d["seed_commit"], _sh("git rev-parse HEAD~1", r).stdout.strip())
        m = d["devweek14"][:7]
        chk = _sh([sys.executable, "-B", "-c", "import sys; sys.path.insert(0, 'pipeline/r14/w4'); import draw14, json; "
                   "print(json.dumps([sorted(draw14.EXCLUDED), draw14.never_read()]))"], r).stdout
        ex, nr = json.loads(chk)
        self.assertIn(m, ex)
        self.assertNotIn(m, nr)
        self.assertEqual(len(ex) + len(nr), 36)
        self.assertEqual(ex, sorted(ex))
        led = [json.loads(x) for x in (r / "pipeline/LEDGER.jsonl").read_text().splitlines()]
        self.assertEqual([x["event"] for x in led[1:]], ["devweek seed", "devweek draw"])
        self.assertEqual(led[2]["week"], d["devweek14"])
        h = json.loads((r / "pipeline/r14/w4/HASHES14.json").read_text())["draw14.py"]
        self.assertEqual(h, __import__("hashlib").sha256((r / "pipeline/r14/w4/draw14.py").read_bytes()).hexdigest())
        self.assertEqual(_sh("git status --porcelain", r).stdout, "")
        self.assertNotEqual(self.run_dev().returncode, 0)          # once only

    def test_refusals(self):
        (self.repo / "stray").write_text("x")
        p = self.run_dev()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("dirty", p.stderr)
        (self.repo / "stray").unlink()
        _sh("git remote set-url origin https://github.com/x/mirror.git", self.repo)
        p = self.run_dev()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("origin", p.stderr)
        self.assertFalse((self.repo / "pipeline/r14/w4/devweek").exists())

    def test_uniform_over_months(self):
        import random
        months = D.never_read()
        first = [None] * 0
        for s in range(3000):
            o = list(months)
            random.Random(s).shuffle(o)
            first.append(o[0])
        counts = [first.count(m) for m in months]
        self.assertLess(max(counts) - min(counts), 3000 / len(months) * 0.6, counts)


@unittest.skipIf(os.environ.get("FREEZE14_IN_FREEZE"), "inside freeze_draw14.sh: no recursion")
class TestFreezeEndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="w4freeze"))
        r = self.tmp / "repo"
        (r / "pipeline" / "r14" / "w4").mkdir(parents=True)
        for f in ["analysis14.py", "power14.py", "draw14.py", "draw_devweek14.py", "freeze14.py",
                  "freeze_draw14.sh", "PREREG_R14_REALWORLD.md", "HASHES14.json"]:
            shutil.copy(W4 / f, r / "pipeline" / "r14" / "w4" / f)
        (r / "pipeline" / "r14" / "w4" / "tests").mkdir()
        shutil.copy(W4 / "tests" / "test_w4.py", r / "pipeline" / "r14" / "w4" / "tests" / "test_w4.py")
        for lk in ("lock_rp10.py", "lock_s11.py", "lock_r13.py"):      # stand-ins that check clean
            (r / "pipeline" / lk).write_text("import sys; sys.exit(0)\n")
        (r / "pipeline" / "r14" / "media").mkdir()
        (r / "pipeline" / "r14" / "media" / "vmaf_table.json").write_text('{"x": 1}\n')
        (r / "cand.json").write_text('{"cand": 1}\n')
        (r / "pin.py").write_text("# pinned\n")
        for f in ("realdash14/harness14.py", "realdash14/player.html", "realplayer13/harness.py",
                  "third_party/itu_p1203/itu_p1203/__init__.py"):
            (r / f).parent.mkdir(parents=True, exist_ok=True)
            (r / f).write_text(f"# {f}\n")
        (r / "pipeline" / "r14" / "metrics").mkdir()
        for f in ("score_session.py", "cta2066.py", "p1203_inputs.py", "yin_qoe.py"):   # the real scorer: the W4
            shutil.copy(W4.parent / "metrics" / f, r / "pipeline" / "r14" / "metrics" / f)  # tests import it
        self.pins = ["pin.py", "realdash14/harness14.py", "realdash14/player.html", "realplayer13/harness.py",
                     "pipeline/r14/metrics/score_session.py"]
        c, t = P.dev_diffs(A.synthetic(1200, {m: 0.3 for m in A.PRIMARY}, 5))
        pj = P.plan(c, t, sims=300, source="browser", effect_scale=0.8, **_mix(c))
        self.N = pj["N"]
        self.assertIsNotNone(self.N)
        (r / "power.json").write_text(json.dumps(pj))
        _sh("git init -q -b claude/test && git config user.email t@t && git config user.name t && "
            "git remote add origin https://github.com/lFalcoNl/fc-abr-ml.git && git add -A && "
            "git commit -qm base && git update-ref refs/remotes/origin/r14-media HEAD", r)
        self.repo = r
        self.base = _sh("git rev-parse HEAD", r).stdout.strip()
        import time
        g, per = F.DRAND_CHAINS[QUICKNET]
        self.round = int((time.time() + 3600 - g) // per) + 2           # a round one hour ahead
        self.beacon = self.tmp / "beacon.json"
        self.write_beacon(self.round)
        self.write_conf()

    def write_beacon(self, rnd, randomness=None):
        sig = __import__("hashlib").sha256(f"sig{rnd}".encode()).hexdigest() * 3      # 96 hex chars (stand-in)
        rd = randomness or __import__("hashlib").sha256(bytes.fromhex(sig)).hexdigest()
        self.beacon.write_text(json.dumps({"round": rnd, "randomness": rd, "signature": sig}))

    TIME_CAP = {"n": 11500, "windows_per_hour": 1000, "measured_utc": "2026-11-05T12:00:00Z",
                "deadline_utc": "2026-11-05T23:30:00Z", "reserved_windows": 0, "basis": "test"}

    def write_conf(self, cand_sha=None, drop_pin=None, env=None, drand=None, time_cap=None):
        import platform
        r = self.repo
        sha = lambda p: __import__("hashlib").sha256((r / p).read_bytes()).hexdigest()  # noqa: E731
        conf = {"candidate": {"cand.json": cand_sha or sha("cand.json")},
                "pinned": {p: sha(p) for p in self.pins if p != drop_pin},
                "media": {"branch": "r14-media", "commit": _sh("git rev-parse origin/r14-media", r).stdout.strip(),
                          "vmaf_table": "pipeline/r14/media/vmaf_table.json",
                          "vmaf_table_sha256": sha("pipeline/r14/media/vmaf_table.json")},
                "power": {"path": "power.json", "sha256": sha("power.json")}, "N": self.N,
                "time_cap": time_cap or self.TIME_CAP,
                "environment": {"chrome_for_testing_version": "141.0.7390.37",
                                "chrome_binary_sha256": "128b0505afab" + "0" * 49 + "669",
                                "mahimahi_commit": "f1346c3", "torch_wheel": "torch-2.4.1+cpu-cp312-linux_x86_64",
                                "python": platform.python_version(), "numpy": np.__version__, "scipy": "none",
                                "dashjs": {"version": "4.7.4", "settings": {"stableBufferTime": 12,
                                                                            "bufferTimeAtTopQuality": 30,
                                                                            "fastSwitchEnabled": True}},
                                "lanes": 4, **(env or {})},
                "commits": {"score_session": self.base, "p1203": self.base},
                "seed_source": "drand", "drand": drand or {"chain_hash": QUICKNET, "round": self.round}}
        (r / "pipeline" / "r14" / "w4" / "freeze14.json").write_text(json.dumps(conf, indent=1))
        _sh("git add -A && git commit -qm conf", r)

    def write_power(self, **kw):
        c, t = P.dev_diffs(A.synthetic(1200, {m: 0.3 for m in A.PRIMARY}, 5))
        pj = P.plan(c, t, sims=300, **{**_mix(c), "effect_scale": 0.8, **kw})
        (self.repo / "power.json").write_text(json.dumps(pj))
        self.N = pj["N"]
        self.write_conf()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_freeze(self):
        return _sh(["bash", "pipeline/r14/w4/freeze_draw14.sh"], self.repo,
                   {"FREEZE14_NO_PUSH": "1", "DRAW14_FAKE_COMPLETE": "2023-04,2024-09",
                    "FREEZE14_DRAND_BEACON": str(self.beacon)}, check=False)

    def test_full_run(self):
        p = self.run_freeze()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        log = _sh("git log --format=%s -3", self.repo).stdout.splitlines()
        self.assertTrue(log[2].startswith("R14 freeze"), log)
        self.assertTrue(log[1].startswith("R14 seed"), log)
        self.assertTrue(log[0].startswith("R14 draw"), log)
        fz = self.repo / "pipeline" / "r14" / "w4" / "freeze"
        dr = json.loads((fz / "draw14.json").read_text())
        self.assertIn(dr["week"], ("2023-04-01", "2024-09-01"))
        self.assertEqual(len(list((fz / "windows").glob("m*.json"))), 50)
        n = sum(len(s) for f in (fz / "windows").glob("m*.json") for s in json.loads(f.read_text())["segments"])
        self.assertEqual(n, self.N)
        self.assertEqual(self.N % 500, 0)
        lst = json.loads((fz / "list14.json").read_text())
        self.assertEqual(lst["windows"], list(range(self.N)))
        self.assertEqual(len(lst["replicate"]["windows"]), 500)
        self.assertEqual(sum(len(json.loads(f.read_text())["replicate"]) for f in (fz / "windows").glob("m*.json")), 500)
        pre = (self.repo / "pipeline" / "PREREG_R14.md").read_text()
        self.assertNotIn("{N}", pre)
        self.assertNotIn("TEMPLATE.", pre)
        self.assertIn("Frozen 20", pre)
        self.assertIn(f"N = {self.N} windows", pre)
        self.assertIn("141.0.7390.37", pre)
        self.assertIn("criterion joint", pre)
        # the seed was committed in its own commit, after the prereg, before the draw
        seed_commit = _sh("git log -1 --format=%H -- pipeline/r14/w4/freeze/seed14.json", self.repo).stdout.strip()
        self.assertEqual(dr["seed_commit"], seed_commit)
        # the seed comes from the pre-named drand round (DECISIONS 17:20Z item 10), named in the prereg
        sd = json.loads((fz / "seed14.json").read_text())
        b = json.loads(self.beacon.read_text())
        self.assertEqual(sd["drand"]["round"], self.round)
        self.assertEqual(sd["seed"], F.drand_seed(QUICKNET, self.round, b["randomness"]))
        self.assertTrue((fz / "drand_beacon14.json").exists())
        self.assertIn(f"drand round **{self.round}**", pre)
        self.assertEqual(_sh("git status --porcelain", self.repo).stdout, "")
        # run once
        self.assertNotEqual(self.run_freeze().returncode, 0)

    def test_refuses_dirty(self):
        (self.repo / "stray.txt").write_text("x")
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("dirty", p.stderr)
        self.assertFalse((self.repo / "pipeline" / "PREREG_R14.md").exists())

    def test_refuses_hash_mismatch(self):
        self.write_conf(cand_sha="0" * 64)
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("cand.json", p.stdout + p.stderr)
        self.assertFalse((self.repo / "pipeline" / "r14" / "w4" / "freeze").exists())

    def test_refuses_simulator_rows(self):
        self.write_power(source="simulator", effect_scale=0.5)
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("simulator power rows are refused", p.stdout + p.stderr)

    def test_refuses_effect_scale_1_any_source(self):
        for src in ("browser", "confirm"):
            self.write_power(source=src, effect_scale=1.0)
            p = self.run_freeze()
            self.assertNotEqual(p.returncode, 0)
            self.assertIn("effect scale 1.0 must be", p.stdout + p.stderr)
            self.assertFalse((self.repo / "pipeline" / "PREREG_R14.md").exists())

    def test_refuses_past_or_unknown_drand_round(self):
        self.write_conf(drand={"chain_hash": QUICKNET, "round": 1000})
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("not in the future", p.stdout + p.stderr)
        self.write_conf(drand={"chain_hash": "ab" * 32, "round": self.round})
        p = self.run_freeze()
        self.assertIn("not a known League of Entropy chain", p.stdout + p.stderr)

    def test_os_seed_fallback(self):
        c = json.loads((self.repo / "pipeline/r14/w4/freeze14.json").read_text())
        c["seed_source"] = "os"
        c["drand"] = {"chain_hash": QUICKNET, "round": 1}           # ignored with seed_source os
        (self.repo / "pipeline/r14/w4/freeze14.json").write_text(json.dumps(c, indent=1))
        _sh("git add -A && git commit -qm os", self.repo)
        p = _sh(["bash", "pipeline/r14/w4/freeze_draw14.sh"], self.repo,
                {"FREEZE14_NO_PUSH": "1", "DRAW14_FAKE_COMPLETE": "2023-04,2024-09"}, check=False)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        log = _sh("git log --format=%s -3", self.repo).stdout.splitlines()
        self.assertTrue(log[1].startswith("R14 seed: OS randomness"), log)
        fz = self.repo / "pipeline/r14/w4/freeze"
        sd = json.loads((fz / "seed14.json").read_text())
        self.assertEqual(sd["seed_source"], "os")
        self.assertFalse((fz / "drand_beacon14.json").exists())
        self.assertIn("OS random generator", (self.repo / "pipeline/PREREG_R14.md").read_text())
        # the seed commit precedes the draw commit
        self.assertEqual(json.loads((fz / "draw14.json").read_text())["seed_commit"],
                         _sh("git log -1 --format=%H -- pipeline/r14/w4/freeze/seed14.json", self.repo).stdout.strip())

    def test_refuses_missing_seed_source(self):
        c = json.loads((self.repo / "pipeline/r14/w4/freeze14.json").read_text())
        del c["seed_source"]
        (self.repo / "pipeline/r14/w4/freeze14.json").write_text(json.dumps(c, indent=1))
        _sh("git add -A && git commit -qm noseed", self.repo)
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("seed_source", p.stdout + p.stderr)

    def test_refuses_bad_beacon_after_prereg(self):
        self.write_beacon(self.round, randomness="00" * 32)
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("not sha256(signature)", p.stdout + p.stderr)
        self.assertTrue((self.repo / "pipeline" / "PREREG_R14.md").exists())        # prereg committed first
        self.assertFalse((self.repo / "pipeline" / "r14" / "w4" / "freeze" / "seed14.json").exists())

    def test_n_rule_min_cap_power_time(self):
        # DECISIONS 2026-11-05 14:09Z: N = min(3000, P, T); P ignored when no grid N reaches 0.99; no refusal on power
        self.write_power(source="browser", effect_scale=0.02)
        pj = json.loads((self.repo / "power.json").read_text())
        self.assertEqual((pj["N"], pj["step"], pj["cap"], pj["power_below_target"], pj["N_joint"]),
                         (3000, 500, 3000, True, None))
        self.assertLess(pj["joint_power_at_N"], 0.99)
        tc = {**self.TIME_CAP, "reserved_windows": 10000, "n": 1500}          # 1000/h x 11.5 h - 10000 -> T = 1500
        self.assertEqual(F.frozen_n({"time_cap": tc}, pj), (1500, []))
        self.assertEqual(F.frozen_n({"time_cap": self.TIME_CAP}, pj), (3000, []))   # T 11500, P none -> cap
        self.assertEqual(F.frozen_n({"time_cap": self.TIME_CAP}, {**pj, "N_joint": 1000}), (1000, []))   # P binds
        self.assertIn("time_cap: n", F.frozen_n({"time_cap": {**tc, "n": 2000}}, pj)[1][0])            # T recomputed
        self.assertTrue(F.frozen_n({"time_cap": {**tc, "deadline_utc": "2026-11-06T23:30:00Z"}}, pj)[1])
        self.assertTrue(F.frozen_n({"time_cap": {**tc, "reserved_windows": 11400, "n": 0}}, pj)[1])     # T < 500
        self.assertTrue(F.frozen_n({"time_cap": tc}, {**pj, "step": 3000})[1])                          # grid 500
        self.assertTrue(F.check_power({"N": 3000, "time_cap": tc}, pj))                                  # N != rule
        self.assertTrue(F.check_power({"N": 1500, "time_cap": tc}, {**pj, "power_below_target": False}))
        self.N = 1500
        self.write_conf(time_cap=tc)
        p = self.run_freeze()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        fz = self.repo / "pipeline" / "r14" / "w4" / "freeze"
        sd = json.loads((fz / "seed14.json").read_text())
        self.assertEqual((sd["N"], sd["P_power_N_joint"], sd["T_time_cap"]["n"]), (1500, None, 1500))
        self.assertEqual(sd["joint_power_at_N"], pj["curve"]["1500"]["all"])
        self.assertEqual(json.loads((fz / "list14.json").read_text())["windows"], list(range(1500)))
        n = sum(len(s) for f in (fz / "windows").glob("m*.json") for s in json.loads(f.read_text())["segments"])
        self.assertEqual(n, 1500)
        pre = (self.repo / "pipeline" / "PREREG_R14.md").read_text()
        self.assertIn(f"min(3000, P = None, T = 1500): {pj['curve']['1500']['all']}", pre)

    def test_refuses_non_joint_power(self):
        self.write_power(source="browser", criterion="per_test")
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("criterion", p.stdout + p.stderr)

    def test_refuses_no_mix(self):
        self.write_power(source="browser", strata=None, mix=None)
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("50/50", p.stdout + p.stderr)

    def test_refuses_wrong_origin(self):
        _sh("git remote set-url origin https://github.com/someone/mirror.git", self.repo)
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("origin", p.stderr)

    def test_refuses_missing_pin_and_bad_env(self):
        self.write_conf(drop_pin="realplayer13/harness.py",
                        env={"dashjs": {"version": "4.7.4", "settings": {"stableBufferTime": 15}}})
        p = self.run_freeze()
        out = p.stdout + p.stderr
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("realplayer13/harness.py not pinned", out)
        self.assertIn("stableBufferTime", out)

    def test_refuses_score_session_commit_mismatch(self):
        f = self.repo / "pipeline" / "r14" / "metrics" / "score_session.py"
        f.write_text("# changed\n")
        self.write_conf()          # pins the changed file; the commit still points at the old one
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("score_session.py differs from its version", p.stdout + p.stderr)

    def test_refuses_modified_analysis(self):
        f = self.repo / "pipeline" / "r14" / "w4" / "analysis14.py"
        f.write_text(f.read_text() + "\n# edit\n")
        _sh("git commit -qam edit", self.repo)
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("analysis14.py differs", p.stdout + p.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=1)
