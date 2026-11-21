"""R13: Fugu's tabulated DP equals a line-by-line recursive port of Puffer's puffer.cc (update_value / get_qvalue),
and the TTP raw input equals ttp.py's training rows (puffer13.row) for the same chunks."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "abr_v2" / "src"))
sys.path.insert(0, str(ROOT / "pipeline"))

from abr.config import Config  # noqa: E402
from abr.policy import fugu13 as F  # noqa: E402


def puffer_cc(prob, ban, ssims, b0, last_ssim, n_buf, chunk_len):
    """puffer.cc, recursion as written (levels 0..H; level 0 is the last sent chunk)."""
    H = prob.shape[0]
    cs = {0: [last_ssim if last_ssim is not None else 0.0]}
    for i in range(1, H + 1):
        cs[i] = list(ssims[i - 1])
    is_init = last_ssim is None
    memo = {}

    def value(i, b, f):
        if (i, b, f) not in memo:
            memo[(i, b, f)] = update(i, b, f)[0]
        return memo[(i, b, f)]

    def update(i, b, f):
        if i == H:
            return cs[i][f], 0
        best, mq = None, 0.0
        for g in range(prob.shape[1]):
            if ban[i][g]:
                continue
            q = cs[i][f]
            if not (is_init and i == 0):
                q -= abs(cs[i][f] - cs[i + 1][g])
            for st in range(F.DIM_OUT):
                p = prob[i][g][st]
                if p < F.ST_PROB_EPS:
                    continue
                reb = st - b
                nb = min(max(-reb, 0) + chunk_len, n_buf)
                reb = max(reb, 0)
                q += p * (value(i + 1, nb, g) - F.REBUFFER_COEFF * reb * F.UNIT_BUF)
            if best is None or q > mq:
                mq, best = q, g
        return mq, best
    return update(0, b0, 0)[1]


def test_dp_matches_puffer_cc():
    lad = Config().ladder
    pol = F.FuguPolicy.__new__(F.FuguPolicy)
    pol.n_buf, pol.chunk_len = 30, 8
    rng = np.random.default_rng(0)
    for trial in range(40):
        H, nf = 5, lad.n_rungs
        prob = rng.dirichlet(np.ones(F.DIM_OUT) * 0.3, size=(H, nf))
        prob = np.where(prob < F.ST_PROB_EPS, 0.0, prob)
        ban = rng.random((H, nf)) < 0.15
        ban[:, 0] = False
        ssims = np.sort(rng.uniform(8, 20, size=(H, nf)), axis=1)
        b0 = int(rng.integers(0, 31))
        last = None if trial % 5 == 0 else float(rng.uniform(8, 20))
        # the tabulated DP sums over every bin (zero probabilities contribute nothing): same as skipping them
        assert pol._dp(prob, ban, ssims, b0, last) == puffer_cc(prob, ban, ssims, b0, last, 30, 8)


def test_raw_input_matches_training_rows():
    import puffer13
    rng = np.random.default_rng(1)
    n = 12
    tcp = rng.uniform(1, 100, size=(n, 5))
    size = rng.uniform(100, 2000, size=n)
    trans = rng.uniform(0.1, 3, size=n)
    ok = np.ones(n, dtype=bool)
    pol = F.FuguPolicy.__new__(F.FuguPolicy)
    for j in range(n):                     # chunk j about to be sent, run starting at 0
        past = [(tuple(tcp[p]), size[p], trans[p]) for p in range(max(0, j - 8), j)]
        x = pol.raw_input(past, tuple(tcp[j]))
        x[-1] = size[j]
        assert np.allclose(np.asarray(x, dtype=np.float32), puffer13.row(j, 0, 0, tcp, size, trans, ok)), j
