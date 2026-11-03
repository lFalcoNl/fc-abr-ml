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

    def test_ml_seed_mean(self):
        rows = A.synthetic(40, {}, 6)
        for w in rows:
            ml = w["arms"].pop("ml")
            w["arms"]["ml_s0"] = {"primary": {m: v + 1 for m, v in ml["primary"].items()}}
            w["arms"]["ml_s1"] = {"primary": {m: v - 1 for m, v in ml["primary"].items()}}
            w["_ml"] = ml
        ws = A.windows(rows)
        self.assertAlmostEqual(A._metric(ws[0]["arms"]["ml"], "vmaf_mean"), rows[0]["_ml"]["primary"]["vmaf_mean"])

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
        r = A.analyse(rows, b=300)
        self.assertEqual(r["secondary"]["metrics"]["switch_magnitude_kbps"], {"missing": True})
        self.assertGreater(r["primary"][2]["advantage"], 0)


class TestPower(unittest.TestCase):
    def test_selftest(self):
        out = P.selftest()
        self.assertIsNotNone(out["plan_N"])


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


@unittest.skipIf(os.environ.get("FREEZE14_IN_FREEZE"), "inside freeze_draw14.sh: no recursion")
class TestFreezeEndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="w4freeze"))
        r = self.tmp / "repo"
        (r / "pipeline" / "r14" / "w4").mkdir(parents=True)
        for f in ["analysis14.py", "power14.py", "draw14.py", "freeze14.py",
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
        c, t = P.dev_diffs(A.synthetic(1200, {m: 0.3 for m in A.PRIMARY}, 5))
        pj = P.plan(c, t, sims=300, step=100, cap=2000)
        self.N = pj["N"]
        (r / "power.json").write_text(json.dumps(pj))
        _sh("git init -q -b claude/test && git config user.email t@t && git config user.name t && git add -A && "
            "git commit -qm base && git update-ref refs/remotes/origin/r14-media HEAD", r)
        self.repo = r
        self.write_conf()

    def write_conf(self, cand_sha=None):
        r = self.repo
        sha = lambda p: __import__("hashlib").sha256((r / p).read_bytes()).hexdigest()  # noqa: E731
        conf = {"candidate": {"cand.json": cand_sha or sha("cand.json")}, "pinned": {"pin.py": sha("pin.py")},
                "media": {"branch": "r14-media", "commit": _sh("git rev-parse origin/r14-media", r).stdout.strip(),
                          "vmaf_table": "pipeline/r14/media/vmaf_table.json",
                          "vmaf_table_sha256": sha("pipeline/r14/media/vmaf_table.json")},
                "power": {"path": "power.json", "sha256": sha("power.json")}, "N": self.N}
        (r / "pipeline" / "r14" / "w4" / "freeze14.json").write_text(json.dumps(conf, indent=1))
        _sh("git add -A && git commit -qm conf", r)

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

    def test_refuses_modified_analysis(self):
        f = self.repo / "pipeline" / "r14" / "w4" / "analysis14.py"
        f.write_text(f.read_text() + "\n# edit\n")
        _sh("git commit -qam edit", self.repo)
        p = self.run_freeze()
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("analysis14.py differs", p.stdout + p.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=1)
