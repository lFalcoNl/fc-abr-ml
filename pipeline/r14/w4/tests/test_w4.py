#!/usr/bin/env python3
"""W4 tests: analysis14 (known effect, null rate, Holm, input forms), power14 (analytic power, plan), draw14 (rules,
window lists), freeze_draw14.sh end to end in a throwaway git repo (offline: no push, stubbed completeness).

    python pipeline/r14/w4/tests/test_w4.py          # FREEZE14_FULL=1 adds the 2000-sim null-rate check (~35 s)
"""
from __future__ import annotations

import json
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


class TestAnalysis(unittest.TestCase):
    def test_holm(self):
        adj, rej = A.holm([0.01, 0.04, 0.03, 0.005])
        self.assertEqual([round(x, 6) for x in adj], [0.03, 0.06, 0.06, 0.02])
        self.assertEqual(rej, [True, False, False, True])
        self.assertTrue(np.array_equal(P.holm_matrix(np.array([[0.01, 0.04, 0.03, 0.005]]), 0.05)[0], rej))

    def test_known_effect_and_null_selftest(self):
        out = A.selftest(sims=2000 if os.environ.get("FREEZE14_FULL") else 300, n=200)
        self.assertEqual(out["known_effect_passed"], 12)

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
        self.assertIn("| fugu | vmaf_mean |", A.markdown(r1))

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


class TestPower(unittest.TestCase):
    def test_selftest(self):
        out = P.selftest()
        self.assertIsNotNone(out["plan_N"])
        self.assertEqual(out["plan_N_joint"] % 500, 0)

    def test_joint_default_and_source(self):
        c, t = P.dev_diffs(A.synthetic(800, {m: 0.3 for m in A.PRIMARY}, 11))
        r = P.plan(c, t, sims=300, source="browser")
        self.assertEqual((r["criterion"], r["step"], r["cap"], r["source"]), ("joint", 500, 6000, "browser"))
        self.assertEqual(r["N"], r["N_joint"])
        self.assertGreaterEqual(r["all_12_joint_power_at_N"], 0.9)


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

    def test_window_lists(self):
        wl = D.window_lists(3000, 123)
        allw = sorted(x["i"] for segs in wl.values() for s in segs for x in s)
        self.assertEqual(allw, list(range(3000)))
        self.assertEqual({len(s[0]) + len(s[1]) for s in wl.values()}, {60})
        self.assertEqual(D.owner(0), 0)
        self.assertEqual(D.owner(4), 0)
        self.assertEqual(D.owner(5), 1)
        self.assertEqual(D.owner(250), 0)
        self.assertTrue(all(x["i"] < 1500 for s in wl.values() for x in s[0]))
        self.assertEqual(sorted(wl[0][0][0]["arm_order"]), sorted(D.ARMS))
        self.assertEqual(D.arm_order(123, 7), D.arm_order(123, 7))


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
                  "pipeline/r14/metrics/score_session.py", "third_party/itu_p1203/itu_p1203/__init__.py"):
            (r / f).parent.mkdir(parents=True, exist_ok=True)
            (r / f).write_text(f"# {f}\n")
        self.pins = ["pin.py", "realdash14/harness14.py", "realdash14/player.html", "realplayer13/harness.py",
                     "pipeline/r14/metrics/score_session.py"]
        c, t = P.dev_diffs(A.synthetic(1200, {m: 0.3 for m in A.PRIMARY}, 5))
        pj = P.plan(c, t, sims=300, source="browser")
        self.N = pj["N"]
        self.assertIsNotNone(self.N)
        (r / "power.json").write_text(json.dumps(pj))
        _sh("git init -q -b claude/test && git config user.email t@t && git config user.name t && "
            "git remote add origin https://github.com/lFalcoNl/fc-abr-ml.git && git add -A && "
            "git commit -qm base && git update-ref refs/remotes/origin/r14-media HEAD", r)
        self.repo = r
        self.base = _sh("git rev-parse HEAD", r).stdout.strip()
        self.write_conf()

    def write_conf(self, cand_sha=None, drop_pin=None, env=None):
        import platform
        r = self.repo
        sha = lambda p: __import__("hashlib").sha256((r / p).read_bytes()).hexdigest()  # noqa: E731
        conf = {"candidate": {"cand.json": cand_sha or sha("cand.json")},
                "pinned": {p: sha(p) for p in self.pins if p != drop_pin},
                "media": {"branch": "r14-media", "commit": _sh("git rev-parse origin/r14-media", r).stdout.strip(),
                          "vmaf_table": "pipeline/r14/media/vmaf_table.json",
                          "vmaf_table_sha256": sha("pipeline/r14/media/vmaf_table.json")},
                "power": {"path": "power.json", "sha256": sha("power.json")}, "N": self.N,
                "environment": {"chrome_for_testing_version": "141.0.7390.37",
                                "chrome_binary_sha256": "128b0505afab" + "0" * 49 + "669",
                                "mahimahi_commit": "f1346c3", "torch_wheel": "torch-2.4.1+cpu-cp312-linux_x86_64",
                                "python": platform.python_version(), "numpy": np.__version__, "scipy": "none",
                                "dashjs": {"version": "4.7.4", "settings": {"stableBufferTime": 12,
                                                                            "bufferTimeAtTopQuality": 30,
                                                                            "fastSwitchEnabled": True}},
                                "lanes": 4, **(env or {})},
                "commits": {"score_session": self.base, "p1203": self.base}}
        (r / "pipeline" / "r14" / "w4" / "freeze14.json").write_text(json.dumps(conf, indent=1))
        _sh("git add -A && git commit -qm conf", r)

    def write_power(self, **kw):
        c, t = P.dev_diffs(A.synthetic(1200, {m: 0.3 for m in A.PRIMARY}, 5))
        pj = P.plan(c, t, sims=300, **kw)
        (self.repo / "power.json").write_text(json.dumps(pj))
        self.N = pj["N"]
        self.write_conf()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_freeze(self):
        return _sh(["bash", "pipeline/r14/w4/freeze_draw14.sh"], self.repo,
                   {"FREEZE14_NO_PUSH": "1", "DRAW14_FAKE_COMPLETE": "2023-04,2024-09"}, check=False)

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

    def test_refuses_simulator_effect_scale_1(self):
        self.write_power(source="simulator", effect_scale=1.0)
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("effect scale 1.0 on simulator rows", p.stdout + p.stderr)

    def test_refuses_non_joint_power(self):
        self.write_power(source="browser", criterion="per_test")
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("criterion", p.stdout + p.stderr)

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
