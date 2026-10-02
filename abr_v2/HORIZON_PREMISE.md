# The lemma's premise, measured

Status: measured on the VALIDATION suite only (56 traces, 16 of them real windows
carved from the training recordings). Held-out data is untouched by everything on
this page. Checkpoint: `artifacts/v5/model.pt`. Reproduce with
`PYTHONPATH=src ../.venv-ml/bin/python scripts_probe_horizon.py artifacts/v5/model.pt`.

## What the certificate claims, and what it delivers

The safety lemma reduces stall-freedom to coverage of the throughput lower bound.
Its premise is not a statement about the next segment: the certified trajectory
holds a rung for `horizon = 5` segments, so the premise needs the realised
throughput to clear the bound at every one of them. The uncoverage level is then
presented as a tunable stall-probability budget over that horizon.

The bound shipped through v6 is a split-conformal bound at level `1 - delta` with
`delta = 0.20`. That is calibrated per step, and per step it is accurate:

| substrate | per-step coverage | target |
|---|---|---|
| synthetic | 0.781 | 0.80 |
| real | 0.812 | 0.80 |

The premise the lemma actually needs is the conjunction over five segments, and
there it is a different story. Measured against the throughput the player really
realised while fetching each segment, not against the trace's per-second samples,
because the drain calculation depends on each segment's effective throughput and
a single bad second inside a healthy segment does not invalidate it:

| configuration | step delta | premise holds over H | required | validation QoE |
|---|---|---|---|---|
| per-step, as shipped v1..v6 | 0.200 | **0.503** | 0.80 | **4.579** |
| horizon budget, delta_H 0.20 | 0.040 | 0.698 | 0.80 | 3.267 |
| horizon budget, delta_H 0.30 | 0.060 | 0.691 | 0.70 | 3.435 |
| horizon budget, delta_H 0.40 | 0.080 | 0.667 | 0.60 | 3.665 |
| horizon budget, delta_H 0.50 | 0.100 | 0.635 | 0.50 | 3.999 |

## What this says

**The shipped certificate does not honour the budget it states.** At `delta = 0.20`
the horizon premise holds 0.503 of the time where the claim requires 0.80. This is
audit finding B-01 with a number attached, and it is a correctness issue in the
manuscripts, not only in the code: the sentence that makes the uncoverage level a
tunable stall-probability budget on the horizon is not supported at this operating
point.

**The Bonferroni correction helps and is not sufficient.** Spending `delta` across
the horizon raises the premise rate from 0.503 to 0.698, which closes about two
thirds of the gap, and no further. Conformal coverage is marginal and assumes the
residuals are exchangeable; a fade breaks exchangeability, and no choice of level
repairs that. The correction makes the budget arithmetic right under the assumption
the per-step bound already needs, which is all it was ever going to do.

**A correct guarantee is available, at a price.** The budget is honoured at
`delta_H = 0.40` (0.667 against 0.60) and at `delta_H = 0.50` (0.635 against 0.50).
So there is an operating point where the stated guarantee is true, and it costs
0.914 validation QoE against the per-step configuration.

**Guarantee strength and QoE are in direct tension, and that is the finding.** The
honest reading is not that one of these configurations is correct and the others
are wrong. It is that this controller has an SLO dial with a measured price list,
which is the guarantee-first scorecard the publication plan already chose over a
QoE leaderboard. What the papers may not do is quote the QoE of the per-step
configuration and the guarantee of the horizon configuration in the same breath.

## How much of the price is inefficiency

Some of it is, and that is worth recovering before the trade is accepted as real.
The quantile head is pinball-trained at tau in {0.1, 0.2, 0.3}; deployed at a
per-step level of 0.04 the policy picks the nearest, tau = 0.1, and the conformal
margin has to carry the whole distance from the 0.1 quantile to a 0.04-level bound.
With a 50-sample window that margin is the 48th of 50 order statistics: both very
conservative and very noisy. A head trained at the deployed tau would reach the
same coverage from a tighter starting point, so the 1.312 QoE at `delta_H = 0.20`
is an upper bound on the true price, not the price.

That is the one change v7 carries.
