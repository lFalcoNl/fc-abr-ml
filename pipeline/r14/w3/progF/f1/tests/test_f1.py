"""Unit tests of the F1 scaffolding on tiny synthetic data (no train6 access).

  cd /home/user/fc-abr-ml && python3 -I pipeline/r14/w3/progF/f1/tests/test_f1.py
"""
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

F1 = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(F1))
import dataset as D  # noqa: E402
import fcommon as F  # noqa: E402
import metrics as M  # noqa: E402
import models as MD  # noqa: E402
import train as T  # noqa: E402

F.repo_imports()


def synthetic_shard(path: Path, recs: list[str], per_rec: int = 2, n: int = 30, seed: int = 0, base: int = 0) -> None:
    """A shard in the dataset.py schema with random content: `per_rec` windows per recording, `n` decisions per window."""
    rng = np.random.default_rng(seed)
    acc: dict[str, list] = {k: [] for k in ("feats", "y", "valid", "lvl", "t0", "scal", "n_dl", "tok_off", "slow_on", "slow_gt", "beh", "pos", "roll", "k", "rec")}
    toks, wcap, wpos, tok_n = [], [], [], 0
    for r in recs:
        for w in range(per_rec):
            pos = base + len(wpos)
            wpos.append(pos)
            cap = rng.uniform(500, 20000, F.WIN_S).astype(np.float32)
            wcap.append(cap)
            tok = np.abs(rng.normal(size=(n, F.N_TOK))).astype(np.float32) * 100 + 1
            toks.append(tok)
            lvl = rng.uniform(1000, 8000, n).astype(np.float32)
            t0 = np.sort(rng.uniform(10, 180, n)).astype(np.float32)
            y, valid = F.targets(cap, t0, lvl)
            feats = rng.normal(size=(n, F.N_FEAT6C)).astype(np.float32)
            feats[:, F.LVL_IDX] = np.log(lvl / 1000)
            for k, v in dict(feats=feats, y=y, valid=valid, lvl=lvl, t0=t0, scal=np.abs(rng.normal(size=(n, F.N_SCAL))).astype(np.float32),
                             n_dl=np.arange(1, n + 1, dtype=np.int16), tok_off=np.full(n, tok_n, np.int64),
                             slow_on=(rng.random(n) < 0.3).astype(np.int8), slow_gt=np.zeros(n, np.int8), beh=np.zeros(n, np.int8),
                             pos=np.full(n, pos, np.int32), roll=np.full(n, pos * 16, np.int32), k=np.arange(1, n + 1, dtype=np.int16),
                             rec=np.full(n, r)).items():
                acc[k].append(v)
            tok_n += n
    cat = {k: np.concatenate(v) for k, v in acc.items()}
    names, ix = np.unique(cat.pop("rec"), return_inverse=True)
    cat.update(rec_names=names, rec_ix=ix.astype(np.int32), tok=np.concatenate(toks), win_pos=np.asarray(wpos, np.int32), win_cap=np.stack(wcap),
               fold=np.asarray([F.fold_of(str(x)) for x in names], np.int8)[ix], meta=np.asarray("{}"))
    D.save_atomic(path, cat)


class TestCommon(unittest.TestCase):
    def test_targets_constant_capacity(self):
        cap = np.full(240, 4000.0)
        y, valid = F.targets(cap, np.array([0.0, 100.0, 220.0]), np.array([2000.0, 4000.0, 2000.0]))
        np.testing.assert_allclose(y[0], np.log(2.0), atol=1e-6)
        np.testing.assert_allclose(y[1], 0.0, atol=1e-6)
        self.assertTrue(valid[0].all() and valid[1].all())
        self.assertFalse(valid[2].all())                       # 220 + 48 > 240: wrapped
        self.assertTrue(valid[2, 0])                           # 220 + 1 <= 240

    def test_targets_step(self):
        cap = np.concatenate([np.full(10, 1000.0), np.full(230, 5000.0)])
        y, _ = F.targets(cap, np.array([8.0]), np.array([1000.0]))
        # horizon 4 s from t = 8: 2 s at 1000 + 2 s at 5000 = mean 3000
        np.testing.assert_allclose(y[0, 3], np.log(3.0), atol=1e-6)
        # fractional start
        y2, _ = F.targets(cap, np.array([9.5]), np.array([1000.0]))
        np.testing.assert_allclose(y2[0, 0], np.log(3000.0 / 1000.0), atol=1e-6)      # 0.5 s at 1000 + 0.5 s at 5000

    def test_folds_group_and_stable(self):
        recs = [f"puffer/rec{i}=" for i in range(200)]
        f = [F.fold_of(r) for r in recs]
        self.assertEqual(f, [F.fold_of(r) for r in recs])
        self.assertEqual(set(f), set(range(5)))
        self.assertTrue(0 < sum(F.es_holdout(r) for r in recs) < 60)

    def test_slow_rules(self):
        self.assertFalse(F.slow_of([]))
        self.assertTrue(F.slow_of([1000.0] * 4))                                  # 4-mean < 1500
        self.assertTrue(F.slow_of([5000.0] * 6))                                  # median < 6000
        self.assertFalse(F.slow_of([20000.0] * 8))
        self.assertTrue(F.w4b_window(np.full(100, 800.0)))
        self.assertFalse(F.w4b_window(np.full(100, 30000.0)))

    def test_seq_inputs_mask_and_goodput(self):
        tok = np.zeros((2, F.SEQ_LEN, F.N_TOK), np.float32)
        tok[0, -1] = [8000, 2.0, 100.0, 12.0, 0, 3, 0.5]            # 8000 kbit in 2 s with 100 ms RTT -> goodput 8000/1.9
        x, mask = F.seq_inputs(tok, np.array([1, 0]), np.array([4000.0, 4000.0]))
        self.assertTrue(mask[0, -1] and not mask[0, :-1].any() and not mask[1].any())
        np.testing.assert_allclose(x[0, -1, 3], np.log(8000 / 1.9 / 4000), atol=1e-5)
        self.assertTrue((x[0, :-1] == 0).all())


class TestMetrics(unittest.TestCase):
    def setUp(self):
        self.rng = np.random.default_rng(1)
        from scipy.special import ndtri
        self.z = ndtri(F.TAUS)

    def tables(self, n, mu=0.0, sd=1.0):
        return np.broadcast_to(mu + sd * self.z[None, :, None], (n, F.NQ, F.NH)).copy()

    def test_pinball_and_coverage_of_true_quantiles(self):
        n = 40000
        y = self.rng.normal(size=(n, 1)).repeat(F.NH, 1)
        tab = self.tables(n)
        cv = M.coverage(tab, y)
        np.testing.assert_allclose(cv[:, 0], F.TAUS, atol=0.01)
        pb = M.pinball(tab, y)
        shifted = M.pinball(tab + 1.0, y)
        self.assertTrue((shifted > pb).all())
        self.assertTrue(np.isfinite(pb).all())

    def test_valid_mask_excluded(self):
        y = np.zeros((10, F.NH))
        tab = self.tables(10)
        valid = np.ones((10, F.NH), bool)
        valid[:, 3:] = False
        pb = M.pinball(tab, y + 100.0, valid)
        self.assertTrue((pb[:, 3:] == 0).all() and (pb[:, :3] > 0).all())

    def test_conformal_fixes_bias_and_is_monotone(self):
        n = 30000
        y = self.rng.normal(0.8, 1.0, size=(n, 1)).repeat(F.NH, 1)             # forecast is biased by -0.8
        tab = self.tables(n)
        slow = self.rng.random(n) < 0.3
        cal, test = np.arange(n // 2), np.arange(n // 2, n)
        cf = M.ConformalRecal(False).fit(tab[cal], y[cal])
        new = cf.apply(tab[test])
        np.testing.assert_allclose(M.coverage(new, y[test])[:, 0], F.TAUS, atol=0.02)
        self.assertTrue((np.diff(new, axis=1) >= -1e-12).all())
        # slow-conditioned: slow decisions have a different bias
        y2 = y + np.where(slow, 0.5, 0.0)[:, None]
        cf2 = M.ConformalRecal(True).fit(tab[cal], y2[cal], slow=slow[cal])
        new2 = cf2.apply(tab[test], slow[test])
        for s in (True, False):
            sel = slow[test] == s
            np.testing.assert_allclose(M.coverage(new2, y2[test], sel=sel)[F.Q["P20"], 0], 0.2, atol=0.03)
        cf3 = M.ConformalRecal.from_json(cf2.to_json())
        np.testing.assert_allclose(cf3.apply(tab[test], slow[test]), new2)

    def test_dip_onsets(self):
        cap = np.full(100, 10000.0)
        cap[40:60] = 1000.0
        on = M.dip_onsets(cap)
        self.assertEqual(len(on), 1)
        self.assertTrue(36 <= on[0] <= 40)             # the 4-s window starting at tau already overlaps the dip from tau = 37
        self.assertEqual(len(M.dip_onsets(np.full(100, 5000.0))), 0)

    def test_dip_lead_oracle_vs_blind(self):
        cap = np.full(120, 10000.0)
        cap[50:70] = 1000.0
        t0 = np.arange(10.0, 100.0, 2.0)
        n = len(t0)
        lvl = np.full(n, 10000.0)
        roll, pos = np.zeros(n, np.int64), np.zeros(n, np.int64)
        C = M._Cn(cap)
        real = (C(t0 + 4) - C(t0)) / 4
        oracle = np.broadcast_to(np.log(np.maximum(real, 1.0) / 10000.0)[:, None, None], (n, F.NQ, F.NH)).copy()
        blind = np.zeros((n, F.NQ, F.NH))
        o = M.dip_lead(oracle, lvl, t0, roll, pos, {0: cap})
        b = M.dip_lead(blind, lvl, t0, roll, pos, {0: cap})
        self.assertEqual(o["n_onsets"], 1)
        self.assertEqual(o["miss_rate"], 0.0)
        self.assertGreaterEqual(o["lead_mean_s"], 0.0)
        self.assertEqual(b["miss_rate"], 1.0)


class TestData(unittest.TestCase):
    def test_load_seq_gather_and_splits(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            recs = [f"puffer/r{i}=" for i in range(40)]
            synthetic_shard(td / "b0000_s1.npz", recs[:20], seed=1, base=0)
            synthetic_shard(td / "b0001_s1.npz", recs[20:], seed=2, base=1000)
            data = D.Data(D.shard_files(td))
            self.assertEqual(len(data), 40 * 2 * 30)
            tok, nv = data.seq(np.array([0, 5, 29]))
            self.assertEqual(tok.shape, (3, F.SEQ_LEN, F.N_TOK))
            self.assertEqual(list(nv), [1, 6, 30])
            self.assertTrue((tok[0, :-1] == 0).all() and (tok[0, -1] != 0).any())
            self.assertTrue((tok[1, -6:] != 0).any(axis=-1).all() and (tok[1, :-6] == 0).all())
            # example 29's last token is the window's 30th token
            np.testing.assert_array_equal(tok[2, -1], data.tok[data["tok_off"][29] + 29])
            for tf in (None, 0, 3):
                sp = T.splits(data, tf)
                self.assertEqual(sum(len(v) for v in sp.values()), len(data))
                if tf is not None:
                    self.assertTrue((data["fold"][sp["test"]] == tf).all())
                    self.assertTrue(len(sp["train"]) and len(sp["cal"]))
            self.assertEqual(data.win_cap_of(1000).shape, (F.WIN_S,))

    def test_select_range_refused(self):
        with self.assertRaises(SystemExit):
            D.assert_positions_ok([100, 8000])
        with self.assertRaises(SystemExit):
            D.build_block([9999], {}, 1)
        D.assert_positions_ok([7999, 10000])

    def test_rollout_examples_on_synthetic_trace(self):
        from abr.config import Config
        from abr.data.traces import synth_trace
        lad = Config().ladder
        tr = synth_trace("syn#0.0", 3, duration_s=240, mean_kbps=6000.0)
        cap = np.asarray([s.bandwidth_kbps for s in tr.samples])

        class Fixed:
            name = "fixed2"

            def reset(self):
                pass

            def decide(self, state):
                return 2
        r = D.rollout_examples(tr, cap, Fixed(), lad, 1, 0)
        n = len(r["lvl"])
        self.assertGreater(n, 10)
        self.assertEqual(r["feats"].shape, (n, F.N_FEAT6C))
        self.assertEqual(len(r["tok"]), n)                                          # one token per decision at stride 1
        self.assertEqual(list(r["n_dl"]), list(range(1, n + 1)))
        self.assertTrue((np.diff(r["t0"]) > 0).all())
        np.testing.assert_allclose(F.lvl_of_feats(r["feats"]), r["lvl"], rtol=1e-4)
        self.assertTrue((r["tok"][:, 0] > 0).all() and (r["tok"][:, 1] > 0).all())
        self.assertTrue((r["tok"][1:, 6] >= 0).all() and r["tok"][0, 6] == 0)
        r2 = D.rollout_examples(tr, cap, Fixed(), lad, 3, 1)                        # stride keeps every 3rd decision; tokens stay complete
        self.assertEqual(len(r2["tok"]), n)
        self.assertTrue(len(r2["lvl"]) in (n // 3, n // 3 + 1))
        y, valid = F.targets(cap, r["t0"], r["lvl"])
        self.assertTrue(np.isfinite(y).all())


class TestModels(unittest.TestCase):
    def inputs(self, B=6, n_valid=(1, 5, 32, 32, 12, 2)):
        rng = np.random.default_rng(0)
        tok = np.abs(rng.normal(size=(B, F.SEQ_LEN, F.N_TOK))).astype(np.float32) * 50 + 1
        nv = np.asarray(n_valid[:B])
        tok = np.where(np.arange(F.SEQ_LEN)[None, :, None] >= (F.SEQ_LEN - nv)[:, None, None], tok, 0.0).astype(np.float32)
        feats = rng.normal(size=(B, F.N_FEAT6C)).astype(np.float32)
        feats[:, F.LVL_IDX] = np.log(rng.uniform(1, 8, B))
        scal = np.abs(rng.normal(size=(B, F.N_SCAL))).astype(np.float32) * 5
        return tok, nv, feats, scal

    def test_all_archs_shape_and_monotone(self):
        import torch
        tok, nv, feats, scal = self.inputs()
        x, mask = F.seq_inputs(tok, nv, F.lvl_of_feats(feats))
        for arch in MD.ARCHS:
            net = MD.Net(arch, hidden=32).eval()
            with torch.no_grad():
                out = net(torch.as_tensor(x), torch.as_tensor(mask), torch.as_tensor(feats), torch.as_tensor(scal)).numpy()
            self.assertEqual(out.shape, (6, F.NQ, F.NH), arch)
            self.assertTrue(np.isfinite(out).all(), arch)
            self.assertTrue((np.diff(out, axis=1) > 0).all(), arch)             # strictly monotone quantiles

    def test_transformer_ignores_padding_content(self):
        import torch
        tok, nv, feats, scal = self.inputs()
        x, mask = F.seq_inputs(tok, nv, F.lvl_of_feats(feats))
        net = MD.Net("transformer", hidden=32).eval()
        a = [torch.as_tensor(v) for v in (x, mask, feats, scal)]
        junk = x.copy()
        junk[~mask] = 7.0
        with torch.no_grad():
            o1 = net(*a).numpy()
            o2 = net(torch.as_tensor(junk), *a[1:]).numpy()
        np.testing.assert_allclose(o1, o2, atol=1e-5)

    def test_tcn_causal(self):
        """Changing an early token must not change the output at an earlier position of the conv stack; the last-step output depends only on the
        receptive field (31 steps): changing token 0 of a full 32-step sequence leaves it unchanged."""
        import torch
        tok, nv, feats, scal = self.inputs(2, (32, 32))
        x, mask = F.seq_inputs(tok, nv, F.lvl_of_feats(feats))
        net = MD.Net("tcn", hidden=32).eval()
        x2 = x.copy()
        x2[:, 0] += 5.0
        with torch.no_grad():
            args = [torch.as_tensor(v) for v in (mask, feats, scal)]
            o1 = net(torch.as_tensor(x), *args).numpy()
            o2 = net(torch.as_tensor(x2), *args).numpy()
        np.testing.assert_allclose(o1, o2, atol=1e-5)
        x3 = x.copy()
        x3[:, -1] += 5.0                                                       # but the newest token matters
        with torch.no_grad():
            o3 = net(torch.as_tensor(x3), *args).numpy()
        self.assertGreater(np.abs(o1 - o3).max(), 1e-4)

    def test_adapter_and_tracker_roundtrip(self):
        import torch
        net = MD.Net("gru", hidden=16)
        cf = M.ConformalRecal(True)
        tab = np.zeros((50, F.NQ, F.NH))
        cf.fit(tab, np.random.default_rng(0).normal(size=(50, F.NH)), slow=np.arange(50) % 2 == 0, )
        fc = MD.F1Forecaster(net, cf)
        trk = MD.TokenTracker()
        t = 0.0
        for i in range(40):
            dl = 1.0 + 0.1 * i
            t += dl + 0.5
            trk.update(2000.0 + i, dl, 80.0, 6.0, 0.0, 2, t)
        self.assertEqual(len(trk.seq()), F.SEQ_LEN)
        self.assertAlmostEqual(float(trk.seq()[1, 6]), 0.5, places=4)
        feats = np.zeros(F.N_FEAT6C, np.float32)
        feats[F.LVL_IDX] = np.log(4.0)
        out = fc.predict(trk.seq(), feats, trk.scal(t, 6.0, True, 2), slow=True)
        self.assertEqual(out.shape, (F.NQ, F.NH))
        self.assertTrue((np.diff(out, axis=0) >= 0).all())
        with tempfile.TemporaryDirectory() as td:
            fc.save(Path(td) / "m.pt")
            fc2 = MD.F1Forecaster.load(Path(td) / "m.pt")
            np.testing.assert_allclose(fc2.predict(trk.seq(), feats, trk.scal(t, 6.0, True, 2), slow=True), out, atol=1e-6)
        short = fc.predict(trk.seq()[:3], feats, trk.scal(t, 6.0, True, 2))        # a short history works (front padded)
        self.assertEqual(short.shape, (F.NQ, F.NH))

    def test_training_reduces_loss_on_synthetic(self):
        import torch
        torch.set_num_threads(1)
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            synthetic_shard(td / "b0000_s1.npz", [f"puffer/r{i}=" for i in range(30)], seed=3)
            data = D.Data(D.shard_files(td))
            sp = T.splits(data, 0)
            logs = []
            net, info = T.fit(data, sp["train"], sp["es"], "gru", epochs=2, bs=256, hidden=16, log=logs.append)
            self.assertEqual(len(info["history"]), 2)
            self.assertTrue(np.isfinite(info["best_es"]))
            rep, fc = T.evaluate(net, data, sp)
            self.assertIn("conformal_slow", rep)
            self.assertTrue(0.0 <= rep["raw"]["all"]["cov"]["P50"]["mean"] <= 1.0)
            self.assertLess(info["history"][1]["train"], info["history"][0]["train"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
