# PREREG8 Part B report: the ML did not reach the target on dev data; Part C was not run

Written 2026-10-21 for `CLOUD_AUDIT_WIN_PROMPT.md` part B. Every number here is on open development data:
- dev6 (2022-02-15..21, 1500 windows);
- devcheck (2022-07-01..07, 1500 windows, the second week a candidate must also improve on);
- TRAIN (train6 positions).

confirm8 (2023-10) and test8 (2024-01) were never read: `puffer8.SEALED_OK` was never set, and no gate8 exists.
The iteration ledger is `pipeline/LEDGER.jsonl` (entries `P8-B-*`). The runs are in `pipeline/p8_runs`.

## 1. Outcome

**Part B stopped by its rule: 20 iterations without a new best. The target was not reached, so Part C (pre-registration,
confirm8, test8) was not run.**

The target is superiority on QoE and the five stall metrics over every comparator, for the 5-seed mean and for every
seed. It fails because no ML variant was both:
- above TTP-MPC on QoE, and
- below BOLA, RobustMPC and the tuned TTP-MPC6 on stalls.

On both weeks the ML trades between those two groups of comparators; it does not dominate both.

Best counts (tests passed of 288; `ml8.target`):

| candidate | dev6 | devcheck |
|---|---|---|
| h1 (PREREG6's frozen ML, the baseline) | 182 | 199 |
| B9 (the ML's own transmission-time predictor retrained under rule A1, weight 0.75) | 191 | 184 |
| B15 (B9 with the g8c forecasters: session context, A1 rollouts, DAgger) | 191 | 191 |

A new best had to exceed the best count on dev6 and also improve on devcheck. B9 and B15 gain on dev6 but lose on
devcheck. The baseline remains the best.

ITERATION_TABLE_PLACEHOLDER

## 2. The comparator roster (frozen before any ML-vs-roster result)

Each comparator was tuned on dev6 by pooled linear QoE over an equal grid (A3):
- MPC, RobustMPC and the TTP-MPC variants: horizon {3, 5, 8} x stall weight {16, 24, 32} x startup {lowest, own};
- BOLA: buffer target {6..15} x startup.

PREREG8_PLAN Amendments 1 and 2 were written after tuning showed that the audit's retraining under rule A1 weakened
TTP-MPC and Pensieve, and before any ML-vs-roster number. They let every variant compete and keep the strongest:
- the A1-label predictors;
- no-A1 predictors from the same recipe;
- the PREREG4/6 checkpoints.

This can only make the target harder.

| comparator | chosen variant and setting | dev6 QoE | alternatives (dev6 QoE) |
|---|---|---|---|
| TTP-MPC | PREREG4 predictor, h5 mu16 | 12.288 | no-A1 recipe 12.272, A1 recipe 12.207 |
| TTP-MPC6 | PREREG6 predictor, h5 mu24 | 12.280 | no-A1 parity 12.253, A1 parity 12.172 |
| MPC | h3 mu32 | 12.039 | |
| RobustMPC | h3 mu16 | 11.412 | |
| BOLA | buffer target 6 s | 11.461 | |
| Pensieve-Puffer | PREREG4 checkpoint | 11.825 | 5 retrained seeds 11.10-11.42 |

| dev6 (devcheck) | QoE | rebuffer s | stall count | longest stall s | stalled share |
|---|---|---|---|---|---|
| TTP-MPC | 12.288 (12.744) | 0.689 (0.449) | 0.213 (0.181) | 0.167 (0.113) | 8.7% (5.1%) |
| TTP-MPC6 | 12.280 (12.730) | 0.635 (0.428) | 0.153 (0.149) | 0.128 (0.108) | 5.2% (3.9%) |
| RobustMPC | 11.412 (11.893) | 0.588 (0.390) | 0.121 (0.129) | 0.086 (0.074) | 2.7% (2.7%) |
| BOLA | 11.461 (11.941) | 0.570 (0.388) | 0.119 (0.123) | 0.071 (0.075) | 2.4% (2.2%) |
| h1, 5-seed mean | 12.274 (12.740) | 0.658 (0.415) | 0.157 (0.138) | 0.145 (0.096) | 5.2% (3.3%) |
| lowest rung always (floor) | -0.103 | 0.526 | 0.094 | 0.030 | 0.40% |

## 3. Blocking comparators and metrics

Best candidate B15, 5-seed mean:
- **TTP-MPC on QoE.** +0.006 (dev6, p 0.17) and +0.008 (devcheck, p 0.08): not significant.
- **TTP-MPC6 on all five stall metrics, on both weeks.** For example, rebuffer is 0.019 s worse on dev6.
- **RobustMPC and BOLA on all five stall metrics, on both weeks.** On dev6 the stalled share is 3.0 and 3.4 points
  worse, and rebuffer 0.07 and 0.08 s worse.

MPC and Pensieve-Puffer are beaten on every test.

## 4. Why: bound analysis

### Planner knobs move along a steep frontier

The h1 seed-0 forecaster on dev6, varying the stall weight 16 to 128 and the risk quantile 0.1 down to 0.02, moves
QoE from 12.277 to 12.184. The stalled share falls from 5.3% to 3.1% and then saturates (`P8-B-frontier`).

A hard per-download risk cap of 0.3% (B1) reaches 2.5% stalled at QoE 11.788. That is still above BOLA's 2.4%, at a
cost of 0.49 QoE.

No setting gets near BOLA's or RobustMPC's stall levels while keeping TTP-MPC's QoE.

### The traces allow far fewer stalls

The lowest rung played always stalls in 6 of 1500 dev6 windows (0.4%). These are outages no rung survives. BOLA stalls
in 36 windows, the ML in about 80.

The ML's avoidable stalls are mostly sudden capacity collapses during a high-rung download, rescued late by the
abandonment rule (`pipeline/stalls8.py`). Of h1 seed 0's 240 stalls, 143 are on the lowest rung in outage windows.

### What a perfect predictor would buy (`pipeline/oracle8.py`, a bound, never a candidate)

h1 seed 0 with an oracle that replays the next download on the true trace and skips stalling rungs:
- QoE 12.321, stalled 0.47% (the floor is 0.40%), longest stall 0.032;
- it passes all 40 seed-level tests of the provisional roster.

So the planner could meet the target with a perfect next-download stall predictor. The target is not ruled out by
the traces or by the planner. It is ruled out by how well a stall can be predicted from what a player observes.

### How good the predictor would have to be

Imperfect oracle: a stalling rung is flagged with probability R, a safe one with probability F.

| R | F | QoE | stalled | seed-level tests |
|---|---|---|---|---|
| 0.9 | 2% | 12.046 | 1.1% | 38 of 40 (fails QoE vs TTP-MPC by 0.24) |
| 0.78 | 5% | 11.628 | 1.8% | 32 of 40 |

Stalls occur in about 0.3% of decisions. Each false flag costs a full rung (the ladder steps by 3-6 Mb/s) plus two
switches. So the predictor needs high recall at a false-flag rate well below 2%.

### How good the predictors are

On held-out TRAIN recordings:
- **The ML's implied stall risk** (dev6, chosen rungs above the lowest): AUC 0.894. Recall is 2% at a 0.1% false-flag
  rate, 5% at 0.5%, and 29% at 2%.
- **A dedicated classifier** trained with counterfactual per-rung labels under rule A1 (`pipeline/stallnet8.py`): AUC
  0.983. Recall is 17%, 40% and 70% at the same rates.
- **Collapse prediction** (mean capacity over 4-12 s below 0.3 x level): AUC 0.89-0.95.
- **Richer causal inputs:** session context helped the forecast by 2.5% in pinball loss; the RTT history did not.

Even the dedicated classifier is far from what the oracle bound needs. Used as a constraint (B16, B17), it moves
along the same frontier.

### Reading

With per-segment observations (sizes, download times, RTTs), sudden collapses are not predictable sharply enough.
An ML that matches TTP-MPC's QoE stalls about twice as often as BOLA or RobustMPC. One that stalls as rarely gives up
0.5 QoE or more.

Dominating both groups would take information that this simulator's state does not carry, such as in-download
progress or transport signals. Puffer's TTP uses those, but they are not in these traces.

## 5. What changed in the code (all in new modules; locked files untouched)

- `abr/policy/rcabr8.py`: RC-ABR 8, with the open TTP bin priced at its training mean (`tail_s`), a per-download
  chance constraint (`max_risk`), an A1-aware DP (`a1_plan`), a stall-event cost, a stall-classifier constraint, and
  features8 inputs. All are settings; with none set it decides exactly as RC-ABR 6 (unit tests).
- `pipeline/forecast8.py` (g8c forecasters), `ttp8_train.py` (A1 and no-A1 recipes), `stallnet8.py`, `stalls8.py`,
  `oracle8.py`, `featval8.py`, `tune8.py`, `specs8.py`, `iter8.py`, `screen8.py`.

## 6. Housekeeping

- A first launch of the no-A1 parity training ran from the wrong directory and wrote a one-line error log to
  `/ttp8_parity_noa1.log` at the filesystem root. It is harmless; deleting it was blocked by a safety check. The job
  was relaunched correctly.
- The merged tuning file would exceed GitHub's 100 MB limit. `tune8.py` reads the per-variant run files instead,
  and the freeze is identical.
