# The lemma's premise, measured

Status: measured on the VALIDATION suite only (56 traces, 16 of them real windows
carved from the training recordings). Held-out data is untouched by everything on
this page. Primary checkpoint is the LOCKED model, `artifacts/v6/model.pt`, with
`artifacts/v5/model.pt` reported underneath as an independent corroboration.
Reproduce with
`PYTHONPATH=src ../.venv-ml/bin/python scripts_probe_horizon.py artifacts/v6/model.pt`.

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

On the locked v6 checkpoint:

| configuration | step delta | premise holds over H | required | honoured | validation QoE |
|---|---|---|---|---|---|
| per-step, as shipped v1..v6 | 0.200 | **0.508** | 0.80 | **no** | **4.544** |
| horizon budget, delta_H 0.20 | 0.040 | 0.706 | 0.80 | no | 3.384 |
| horizon budget, delta_H 0.30 | 0.060 | 0.702 | 0.70 | **yes** | 3.536 |
| horizon budget, delta_H 0.40 | 0.080 | 0.678 | 0.60 | yes | 3.799 |
| horizon budget, delta_H 0.50 | 0.100 | 0.643 | 0.50 | yes | 4.015 |

The v5 checkpoint gives the same picture independently, which matters because it
rules out the effect being one checkpoint's quirk: per-step 0.503 at 4.579, and
0.698 / 0.691 / 0.667 / 0.635 across the same horizon grid at 3.267 / 3.435 /
3.665 / 3.999. The one difference is where the budget starts being honoured, at
delta_H 0.40 on v5 and 0.30 on v6.

## What this says

**The shipped certificate does not honour the budget it states.** At `delta = 0.20`
the horizon premise holds 0.508 of the time where the claim requires 0.80. This is
audit finding B-01 with a number attached, and it is a correctness issue in the
manuscripts, not only in the code: the sentence that makes the uncoverage level a
tunable stall-probability budget on the horizon is not supported at this operating
point.

**The Bonferroni correction helps and is not sufficient.** Spending `delta` across
the horizon raises the premise rate from 0.508 to 0.706, which closes about two
thirds of the gap, and no further. Conformal coverage is marginal and assumes the
residuals are exchangeable; a fade breaks exchangeability, and no choice of level
repairs that. The correction makes the budget arithmetic right under the assumption
the per-step bound already needs, which is all it was ever going to do.

**A correct guarantee is available, at a price.** On the locked model the budget is
honoured from `delta_H = 0.30` down: 0.702 against the 0.70 required, then 0.678
against 0.60 and 0.643 against 0.50. So there is an operating point where the
stated guarantee is true, and the tightest of them costs 1.008 validation QoE
against the per-step configuration.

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
same coverage from a tighter starting point, so the 1.160 QoE at `delta_H = 0.20`
is an upper bound on the true price, not the price.

That is the one change v7 carries.

## What the manuscripts may and may not say

Permitted, because it is measured:

* The bound is calibrated per step and is accurate per step: 0.781 synthetic and
  0.812 real against a 0.80 target.
* Over the five-segment horizon the lemma's premise holds 0.508 of the time, so
  the certificate's stall-freedom conclusion is reached on about half the
  decisions rather than on the 0.80 the level implies.
* Spending the level across the horizon raises that to 0.702 and makes the budget
  honoured at `delta_H = 0.30`, at a cost of 1.008 validation QoE.
* The controller therefore exposes an SLO dial whose price is measured, not
  assumed, and the empirical stall outcome at the shipped operating point stands
  on its own: 8 stall sessions of 43 on real traces, the joint best in the roster.

Not permitted at the shipped operating point:

* That the uncoverage level is a tunable stall-probability budget over the
  horizon. It is a per-step miscoverage level, and the horizon statement needs
  `horizon_budget` turned on and a `delta_H` at or above 0.30.
* Any phrasing that quotes the QoE of the per-step configuration and the
  guarantee of the horizon configuration as properties of one system.
