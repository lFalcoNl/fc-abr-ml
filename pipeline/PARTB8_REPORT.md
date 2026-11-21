# PREREG8 Part B report: the ML did not reach the target on dev data, so Part C was not run

Written 2026-10-22 for `CLOUD_AUDIT_WIN_PROMPT.md` part B. All numbers come from open development data:
- **dev6:** 2022-02-15..21, 1500 windows.
- **devcheck:** 2022-07-01..07, 1500 windows; a candidate must also improve here.
- **TRAIN:** train6 positions.

confirm8 (2023-10) and test8 (2024-01) were never read. `puffer8.SEALED_OK` was never set, and no gate8 exists.

Every iteration is in `pipeline/LEDGER.jsonl` (entries `P8-B-*`), and every run is in `pipeline/p8_runs`.

## 1. Outcome

**Part B stopped by its rule: 20 iterations without a new best. The target was not reached, so Part C
(pre-registration, confirm8, test8) was not run.**

The target asks for superiority over every comparator on QoE and on the five stall metrics, for the 5-seed mean and
for every seed. The six comparators are:
- TTP-MPC and TTP-MPC6;
- MPC and RobustMPC;
- BOLA;
- Pensieve-Puffer.

No ML variant was both:
- above TTP-MPC (and TTP-MPC6) on QoE, and
- below BOLA and RobustMPC on stalls.

Every variant sits on a frontier between those two groups. Moving along it only trades one group's tests for the
other's.

### Progress measure: tests passed of 288 (`ml8.target`)

| candidate | what | dev6 | devcheck |
|---|---|---|---|
| h1 | PREREG6's frozen ML (baseline) | 182 | 199 |
| B9 | ML's own transmission-time predictor retrained under rule A1 (weight 0.75), open bin priced | 191 | 184 |
| B15 | B9 with the g8c forecasters (session context, A1 rollouts, DAgger) | 191 | 191 |
| B18 | B15 at stall weight 24 | 189 | 208 |
| B23 | B18 at stall weight 32 | 186 | 213 |
| B31 | B18 at stall weight 48, horizon 8 | 196 | 215 |
| **B36** | **B18 at stall weight 96 (best)** | **216** | **216** |

A new best had to exceed the best dev6 count and also improve on devcheck. That rule was recorded at the baseline,
before these results. B18, B31 and B36 were new bests; B9, B15, B21 and B23 were not.

**B36's 216 is a ceiling.** In every unit, on both weeks, B36 passes everything except 12 tests:
- QoE vs TTP-MPC;
- QoE vs TTP-MPC6;
- the five stall metrics vs RobustMPC;
- the five stall metrics vs BOLA.

The 20 iterations after B36 (B37-B56) never passed more than these at seed level:
- stall weights 128-768;
- horizon 8/16;
- risk 0.05/0.2;
- the stall classifier;
- per-download risk caps;
- an event cost;
- the A1-aware planner;
- other predictor mixes and forecasters.

At stall weight 768, for example, dev6's stalled share drops below RobustMPC's and BOLA's. But QoE then falls below
MPC's, and bitrate non-inferiority vs TTP-MPC fails, so the count goes down.

The safest variant, B56, uses the no-A1 predictors as the ML's own. On devcheck it beats BOLA's stalls: 1.87% stalled
against 2.2%, and 0.376 s rebuffer against 0.388. But its QoE (12.36) is far below TTP-MPC's (12.74), and on dev6 it
falls below MPC's.

### 5-seed means, dev6 (devcheck)

| | QoE | rebuffer s | stall count | longest stall s | stalled share |
|---|---|---|---|---|---|
| TTP-MPC | 12.288 (12.744) | 0.689 (0.449) | 0.213 (0.181) | 0.167 (0.113) | 8.7% (5.1%) |
| TTP-MPC6 | 12.280 (12.730) | 0.635 (0.428) | 0.153 (0.149) | 0.128 (0.108) | 5.2% (3.9%) |
| RobustMPC | 11.412 (11.893) | 0.588 (0.390) | 0.121 (0.129) | 0.086 (0.074) | 2.7% (2.7%) |
| BOLA | 11.461 (11.941) | 0.570 (0.388) | 0.119 (0.123) | 0.071 (0.075) | 2.4% (2.2%) |
| h1 | 12.274 (12.740) | 0.658 (0.415) | 0.157 (0.138) | 0.145 (0.096) | 5.2% (3.3%) |
| B18 | 12.289 (12.751) | 0.651 (0.412) | 0.159 (0.140) | 0.139 (0.094) | 5.4% (3.4%) |
| B36 | 12.245 (12.710) | 0.609 (0.401) | 0.134 (0.130) | 0.103 (0.088) | 3.6% (2.7%) |
| floor: lowest rung always | -0.103 | 0.526 | 0.094 | 0.030 | 0.40% |

## 2. The comparator roster (frozen before any ML-vs-roster result)

Each comparator was tuned on dev6 by pooled linear QoE over an equal grid (audit finding A3):
- MPC, RobustMPC and the TTP-MPC variants: horizon {3, 5, 8} x stall weight {16, 24, 32} x startup {lowest, own};
- BOLA: buffer target {6, 8, 10, 12, 15} x startup.

Tuning showed that the audit's retraining under rule A1 (finding A4) weakened TTP-MPC and Pensieve. PREREG8_PLAN
Amendments 1 and 2 were then written, before any ML-vs-roster number. They let every variant compete and keep the
strongest:
- the A1-label predictors;
- no-A1 predictors from the same recipes;
- the PREREG4/6 checkpoints.

This can only make the target harder (see the audit addendum in `AUDIT_2026-10-20.md`).

| comparator | chosen | dev6 QoE | other variants (best tuned dev6 QoE) |
|---|---|---|---|
| TTP-MPC | PREREG4 predictor, h5 mu16 | 12.288 | no-A1 recipe 12.272, A1 recipe 12.207 |
| TTP-MPC6 | PREREG6 predictor, h5 mu24 | 12.280 | no-A1 parity 12.253, A1 parity 12.172 |
| MPC | h3 mu32 | 12.039 | |
| RobustMPC | h3 mu16 | 11.412 | |
| BOLA | buffer target 6 s | 11.461 | |
| Pensieve-Puffer | PREREG4 checkpoint | 11.825 | retrained seeds 11.10-11.42 |

## 3. Blocking comparators and metrics

With the best candidate (B36) and the most balanced one (B18), the 5-seed means fail these tests:

| comparator | B18 (dev6 / devcheck) | B36 (dev6 / devcheck) |
|---|---|---|
| TTP-MPC, QoE | +0.001 / +0.007, not significant | -0.043 / -0.034 |
| TTP-MPC6, QoE | passes | -0.035 / -0.020 |
| TTP-MPC6, stall metrics | fail on dev6 | pass |
| RobustMPC, every stall metric | fails on both weeks | fails on both weeks |
| BOLA, every stall metric | fails on both weeks | fails on both weeks |

For B36 against RobustMPC on devcheck, the stalled share is 0.07 points better and rebuffer 0.011 s worse; neither
difference is significant.

MPC and Pensieve-Puffer are beaten on every test by every candidate.

## 4. Why: bound analysis

### Planner settings move along a steep frontier

From stall weight 16 to 768, the 5-seed or seed-0 points run from (QoE 12.29, 5.4% stalled) to (11.98, 2.1%) on
dev6 (`P8-B-frontier`, B18-B44).

TTP-MPC sits at (12.29, 8.7%), BOLA at (11.46, 2.4%), RobustMPC at (11.41, 2.7%). The target needs a point above
TTP-MPC's QoE and below BOLA's stalls at the same time. The frontier passes far from it:
- at TTP-MPC's QoE the ML stalls in about twice BOLA's share of windows;
- at BOLA's stall share the ML has given up about 0.3 QoE.

### The traces allow far fewer stalls

Always playing the lowest rung stalls in only 6 of 1500 dev6 windows (0.4%): outages no rung survives. The ML's
avoidable stalls are mostly sudden capacity collapses during a high-rung download, rescued late by the abandonment
rule (`pipeline/stalls8.py`).

### What a perfect predictor would buy

`pipeline/oracle8.py` is a bound, never a candidate. It gives h1 seed 0 an oracle that replays the next download on
the true trace and skips stalling rungs. The result:
- QoE 12.321;
- stalled 0.47%;
- longest stall 0.032;
- all 40 seed-level tests of the then roster passed.

So the target is not ruled out by the traces or by the planner. It is ruled out by how well a stall can be
predicted.

### How good the predictor would have to be

Imperfect oracle: a stalling rung is flagged with probability R, a safe rung with probability F.
- R 0.9, F 2%: QoE 12.046, so 0.24 below TTP-MPC.
- R 0.78, F 5%: QoE 11.628.

Stalls occur in about 0.3% of decisions. Each false flag costs a full rung (the ladder steps by 3-6 Mb/s) and two
switches.

### How good the predictors are (held-out)

- **The ML's own implied risk** (dev6, chosen rungs above the lowest): AUC 0.894. Recall is 2%, 5% and 29% at false-flag
  rates of 0.1%, 0.5% and 2%.
- **A dedicated stall classifier** (`pipeline/stallnet8.py`, counterfactual per-rung labels under A1, held-out TRAIN
  recordings): AUC 0.983. Recall is 17%, 40% and 70% at the same rates.
- **Collapse prediction:** AUC 0.89-0.95.
- **Richer causal inputs:** session context improved the forecast by 2.5%; RTT history did not help.

Used as a planner constraint, the classifier moves along the same frontier (B16, B17, B24, B29, B38, B46, B47).

### Reading

From per-segment observations (sizes, download times, RTTs), collapses cannot be predicted sharply enough. The ML
can either match TTP-MPC's QoE and stall about twice as often as BOLA or RobustMPC, or stall as rarely as they do and
give up about 0.3 QoE. It cannot do both.

Dominating both groups would need information the simulator's state does not carry, such as in-download progress or
transport signals. Puffer's TTP uses those, but they are not in these traces.

## 5. Code (all new modules; locked files untouched)

- **`abr/policy/rcabr8.py` (RC-ABR 8).** It decides exactly as RC-ABR 6 when none of its new settings are set (unit tests
  `tests/unit/test_rcabr8.py`). The settings:
  - the open TTP bin priced at its training mean (`tail_s`);
  - a per-download risk cap (`max_risk`);
  - an A1-aware DP (`a1_plan`);
  - a stall-event cost;
  - a stall-classifier constraint;
  - features8 inputs.
- **The pipeline scripts:**
  - `pipeline/forecast8.py`: the g8c forecasters, resumable;
  - `ttp8_train.py`: A1 and no-A1 recipes;
  - `stallnet8.py`, `stalls8.py`, `oracle8.py`, `featval8.py`;
  - `tune8.py`, `specs8.py`, `iter8.py`, `screen8.py`.
- **Models:** `pipeline/p8_models` (forecasters, predictors, classifiers, Pensieve seeds).
- **Runs:** `pipeline/p8_runs`.

## 6. Housekeeping

- A first launch of the no-A1 parity training ran from the wrong directory and left a one-line error log at
  `/ttp8_parity_noa1.log` (filesystem root). A safety check blocked deleting it; it is harmless.
- The merged tuning file would exceed GitHub's 100 MB limit, so `tune8.py` reads the per-variant run files instead.
  The freeze is identical.
- The `train_n`/`val_n` counts in `ttp8_fugu.json` and `ttp8_parity.json` (sets 0-4) are sums of indices (a
  reporting bug, fixed for later files); the networks are unaffected.

## 7. Follow-up goal (after the Part B stop): beat BOLA on stalls without losing QoE to it

Asked after Part B ended. The goal: the ML beats BOLA on QoE and on all five stall metrics, for the 5-seed mean and for
each seed, on dev6 and devcheck. It was developed on the same open data; nothing sealed was read, and any sealed
claim would need a new pre-registration. Ledger: `P8-BOLA-*`. Scorer: `pipeline/bola8.py`.

**Why it was hard.** About 20 of BOLA's 33-36 stalled windows are stalls the ML shares to the hundredth of a second.
Both players request a large segment from a full buffer at the same instant, the link collapses, and the player's
abandonment rule decides the outcome for both. So the comparison is decided by a few windows. Planner settings,
a collapse hazard and session caution alone only reached parity.

**What worked.** The candidate bk1 adds three things to B36:
- a dedicated next-download stall classifier as a veto (cap 0.002);
- a no-drain cap (median forecast download at most one segment);
- session caution once the session has stalled: stall weight 1000 and classifier cap 0.0005.

| bk1, 5-seed mean vs BOLA | QoE | rebuffer | rebuffer ratio | stall count | longest stall | stalled share |
|---|---|---|---|---|---|---|
| dev6 | +1.4% | +2.1% | +4.3% | +10.4% | +16.9% | +40.0% |
| devcheck | +1.4% | +6.1% | +9.3% | +5.2% | +29.2% | +26.7% |

All twelve tests are significant (p <= 0.007). Positive means the ML is better.

**Per seed, 7 of 10 seed-week units pass.** The three that miss do so without significance:
- dev6 seed 2: rebuffer and longest stall;
- devcheck seeds 0 and 2: stall count and stalled share (p 0.06-0.19).

Variants tried for the per-seed requirement:
- bk4, bn3: safer, but QoE is no longer significantly above BOLA;
- bq1: collapse-triggered caution, also too safe;
- bq2: cap 0.00175, 4 of 10 seed units;
- the 8000-window classifier (bn1-bn4).

**Cost.** bk1's QoE (11.60 dev6, 12.09 devcheck) is now:
- below TTP-MPC (-5.4%), TTP-MPC6 (-5.4%), MPC (-3.5%) and Pensieve-Puffer (-1.7%) on dev6;
- similar on devcheck.

In exchange, bk1 beats every comparator on every stall metric, and RobustMPC on all six.

### 7b. Every seed against BOLA

To make every seed win, each seed's stall-classifier cap was calibrated on TRAIN-select (train6 8000..8999; no dev
data). The rule: equal QoE for every seed, at the 5-seed mean of a common cap (`pipeline/seedcal8.py`, ledger
`P8-BOLA-seedcal-rule`). The calibrated candidate bcal (caps 0.00162, 0.00195, 0.00119, 0.00218, 0.00193) was run
once with all 5 seeds on both weeks.

| bcal vs BOLA | seed 0 | seed 1 | seed 2 | seed 3 | seed 4 | 5-seed mean |
|---|---|---|---|---|---|---|
| dev6 | all six won | all six won | misses rebuffer, longest (n.s.) | all six won | all six won | all six won |
| devcheck | all six won | all six won | all six won | misses stall count, stalled (n.s.) | all six won | all six won |

8 of 10 seed-week units pass. The two misses lean the ML's way but are not significant (p 0.09-0.19):
- **Seed 2 on dev6** loses mainly two windows, w1331 and w11. Both are sudden collapses (14 to 1.9 Mb/s and 9.1 to
  1.3 Mb/s) that its classifier rated 0.08% and 0.05% likely.
- **Seed 3 on devcheck** has the loosest calibrated cap.

Variants tried for the every-seed requirement:
- a buffer-relative exposure cap (bcb, recalibrated): 5 of 10;
- collapse-triggered caution: QoE no longer significant;
- the 8000-window classifier: no gain at matched QoE.

Seed 1's QoE margin (+0.5-0.6%) leaves no room to make every seed safer.

## 8. RC-ABR 9, a larger stall classifier, and the Part C claim (2026-10-22)

### 8a. RC-ABR 9: the final candidate written out alone

`abr_v2/src/abr/policy/rcabr9.py` keeps only what the final candidate uses:
- RC-ABR 8's 14 settings become 8 (`RCABR9Config`, defaults = bk1);
- one DP planner (capacity atoms + the transmission-time predictor's bins, open bin at `tail_s`) instead of three;
- the three filters (chance constraint, stall-classifier cap, no-drain) applied in one place;
- session caution after an observed stall.

The classifier's inference code moved into the package (`abr.policy.stallnet`), so the controller no longer
imports a pipeline script. RC-ABR 8 stays as the record of the Part B iterations. It now refuses `a1_plan` with
`collapse_rate`, a combination whose collapse branch the A1 planner silently ignored (no spec ever combined them).

**Equivalence.**
- Unit tests: scores are bit-identical to RC-ABR 8 over a session with a stall, under three settings
  (`tests/unit/test_rcabr9.py`).
- Real windows: `pipeline/rcabr9_check.py` replayed bcal on every dev6 and devcheck window with all 5 seeds. All
  **15,000 window-seed runs** were identical in every metric.

### 8b. The stall classifier on all 28,000 TRAIN windows

`pipeline/stallnet9.py` uses stallnet8's recipe unchanged; only the data grow. The bank is stored per decision
(~0.8 GB instead of ~6 GB). Held-out decisions are positions p % 10 == 0, the same for every classifier
(`p8_runs/stallnet9_eval.txt`):

| classifier | windows | AUC (rungs > 0) | recall at 0.1% / 0.5% / 2% false flags |
|---|---|---|---|
| stall8 | 3,000 | 0.983 | 0.23-0.26 / 0.43-0.45 / 0.72-0.73 |
| stall8b | 8,000 | 0.985 | 0.28-0.29 / 0.47-0.48 / 0.75-0.76 |
| stall9 | 28,000 | 0.987 | 0.31-0.32 / 0.51 / 0.77-0.78 |

More data helps, with diminishing returns.

### 8c. The Part C claim (claim8c) and the candidates on dev data

The claim (`pipeline/claim8c.py`, ledger `P8-C-claim-rule`) holds for the 5-seed mean and for each seed alone:
- fewer stalls than every comparator on all five stall metrics;
- higher QoE than BOLA and RobustMPC, the two comparators that stall least.

That is 192 one-sided tests per week, and all of them must pass.

The new classifiers were each calibrated per seed on TRAIN-select to bcal's QoE and run once on both weeks:

| candidate | classifier | dev6 | devcheck | of 384 | BOLA seed-week units |
|---|---|---|---|---|---|
| bcal | stall8 | 189 | 190 | 379 | 8 of 10 |
| bc8b | stall8b | 174 | 186 | 360 | 4 of 10 |
| bc9 | stall9 | 175 | 190 | 365 | 4 of 10 |

The better classifiers did **not** do better on the claim at matched QoE. On dev6 every unit of bc8b and bc9 loses
BOLA's rebuffer time, rebuffer ratio and longest stall (n.s.). The rule therefore kept bcal as the final version.
bcal's own dev numbers came after dev-guided choices, so they are likely optimistic.

**Where the stall time goes** (bcal against BOLA, simulated timelines of every stalled dev window):
- About 800 of the ~830 rebuffer seconds on dev6 are outage stalls that every controller suffers alike (one window
  alone is 211.5 s for everyone). The ML's edge over BOLA is a few seconds on that total.
- **Requests made in the first 15 s of a session lose that edge:** dev6 seed 2 stalls 11.8 s there against BOLA's
  2.3 s, and seed 4 9.0 s. On devcheck, seeds 1-4 stall 3.8 s there against BOLA's 0.
- **After 60 s the ML wins:** 27 s less than BOLA on dev6 and 30-42 s less on devcheck.
- The pattern: the ML jumps to 6-16 Mb/s rungs at segments 3-5 with 7-12 s of buffer. A collapse then forces an
  abandonment whose refetch is still a high rung. BOLA ramps up and has a fuller buffer when it gets there.

### 8d. The dev loop to claim8c

Each iteration was logged before its result (`P8-C-it*`):

| iteration | change | TRAIN-select gate | dev result (of 384) |
|---|---|---|---|
| 1 | cautious session start (first 4 decisions with the after-stall settings) | - | 360 (reverted) |
| 2 | planner switching weight 1.5 | failed (identical frontier) | not run |
| 3 | **price the classified stall probability instead of vetoing on it** | passed (rebuffer -3%, longest -17%, stalled -13% at equal QoE) | **384** |

**Why iteration 3 works.** A hard classifier cap flickers: a rung's probability crosses the cap, the controller is
forced down, then comes back up. Switches rose from 4.4 without a classifier to 7.2 at the strictest cap, and in
linear QoE switching cost the ML ~0.33 against BOLA's ~0.20. Pricing the probability makes small changes move the
score only a little, so they cannot outweigh the switching cost. The QoE saved is then spent on safety by the
equal-QoE calibration.

**The frozen candidate.** bsp9 (per-seed prices 5140-8911) passed claim8c on both dev weeks, 192 of 192 each. It also
set a new best on Part B's original target, 240 of 288 on each week (previous best 216). It was frozen as
`p8_specs/final8c.json`.

### 8e. Part C (PREREG8C): confirm8 FAIL, test8 still sealed

The pre-registration (`pipeline/PREREG8C.md`, lock `80906814814e`) was committed and pushed before the look.
`gate8.py run confirm8` ran once on Puffer 2023-10-01..07, the first 1500 of 410,493 windows.

**Result: FAIL, 165 of 192 tests** (the second bootstrap seed also fails). Under the pre-registration, test8
(2024-01) stays sealed and Part C ends here.

| unit | misses |
|---|---|
| 5-seed mean | RobustMPC: rebuffer, ratio, longest (ML better by 24-28%, p 0.22) |
| seeds 0, 1, 3 | RobustMPC: rebuffer, ratio, longest (better by 23-45%, p 0.13-0.23); stall count and stalled share (better by 46-50%, p 0.058) |
| seed 2 | RobustMPC: rebuffer, ratio, longest (better by 43-49%, p 0.12) |
| seed 4 | RobustMPC: rebuffer, ratio, longest (**worse** by 6-8%), stall count and stalled (better, p 0.13); BOLA: longest stall (better by 28%, p 0.19) |

**What passed:**
- **BOLA:** the 5-seed mean beats it on QoE (+1.6%) and on all five stall metrics (+50% to +55%, p <= 0.002); four of
  five seeds pass all six.
- **TTP-MPC, TTP-MPC6, MPC, Pensieve-Puffer:** every unit beats them on every stall metric (78-98% fewer stalls).
- **RobustMPC:** the ML's QoE is higher (+2.2%).

**Descriptive QoE:** the ML 12.92, against TTP-MPC 13.46, TTP-MPC6 13.47, MPC 13.21, Pensieve 13.11, BOLA 12.72 and
RobustMPC 12.65.

**Reading.**
- **Stalls were rare that week for the low-stall controllers**, so the per-seed tests against RobustMPC had little
  power: the differences lean the ML's way except for seed 4, but they are not significant.
- **RobustMPC was the binding comparator.** The claim's RobustMPC tests, added to the user's BOLA goal when the claim
  was written, are what failed.
- **Nothing here can be changed after the look.** Any further attempt would need a new pre-registration, and only
  test8 remains unread.

### 8f. PREREG8D: test8 FAIL under the narrower claim

After confirm8's FAIL the user chose to spend the last unread week, test8 (Puffer 2024-01-01..07, 3000 windows), on a
new pre-registration (`pipeline/PREREG8D.md`, lock `64b30062de41`).
- **Candidate:** the same frozen final8c.
- **Claim (claim8d, 137 tests), written after seeing confirm8 and disclosed as such:**
  - every unit stalls less than TTP-MPC, TTP-MPC6, MPC and Pensieve on all five metrics;
  - every unit has higher QoE than BOLA and RobustMPC;
  - the 5-seed mean also stalls less than BOLA on all five metrics.
- **Already-read weeks:** dev6, devcheck and confirm8 all scored 137/137 under it.

**Result: FAIL, 133 of 137 tests** (the second bootstrap seed also fails). Every test of every single seed passed.
The four misses are the 5-seed mean's stall tests against BOLA:

| 5-seed mean vs BOLA | ML better by | p |
|---|---|---|
| rebuffer time | +4.4% | 0.365 |
| rebuffer ratio | +4.7% | 0.367 |
| longest stall | +0.5% | 0.475 |
| stalled share | +21.9% | 0.061 |
| stall count (passed) | +13.5% | 0.034 |
| QoE (passed) | +1.7% | < 0.001 |

Stalls were rare that week for the low-stall controllers. The ML rebuffered 0.024 s a window against BOLA's 0.025,
and stalled in 0.5% of windows against 0.7%. With so few events, the differences point the ML's way but are far from
significant.

**What held:**
- **High-QoE comparators:** every unit stalls less than TTP-MPC, TTP-MPC6, MPC and Pensieve on every metric, 57-96%
  fewer, p < 0.001.
- **Low-stall comparators:** every unit has higher QoE than BOLA (+1.7%) and RobustMPC (+1.9%), p < 0.001.

**Descriptive QoE:** the ML 12.90, against TTP-MPC 13.44, TTP-MPC6 13.44, MPC 13.20, Pensieve 13.11, BOLA 12.68 and
RobustMPC 12.65.

### 8g. Where PREREG8 ends

Both sealed weeks are spent, and the candidate's pre-registered claims failed on both:
- claim8c on confirm8, 165 of 192;
- claim8d on test8, 133 of 137.

**What the evidence supports**, consistent on dev6, devcheck, confirm8 and test8 but not as a passed pre-registered
claim:
- the ML stalls far less than the high-QoE controllers (TTP-MPC, TTP-MPC6, MPC, Pensieve) and gives up 1.5-6% QoE
  to them;
- it has 1-2% higher QoE than the low-stall controllers (BOLA, RobustMPC);
- it stalls about as little as BOLA and RobustMPC. Its edge over them is significant in weeks with many stalls (dev)
  and not in weeks with few (confirm8, test8).

## 9. Research step R9: the controller's own abandonment rule (2026-10-22/23)

**Why.** The frontier map (`P8-E-frontier`) showed that no setting of RC-ABR 9's planner has both TTP-MPC's QoE and
BOLA's stall rate. Once a download is under way the planner cannot react to a collapse of the link. The player's rule
A1 (dash.js AbandonRequestsRule) abandons late, and it refetches the highest rung that fits the average rate so far,
which overstates a collapse. R9 (`R9-plan`, logged before any of its results) gives the controller its own rule. It
watches each download second by second, as dash.js's rule does. The comparators keep A1, their standard player.

**Data roles.**
- TRAIN (train6 0..7999 and 10000..29999) trains the networks.
- TRAIN-select (8000..8999) calibrates.
- Four weeks are development data: dev6, devcheck, confirm8 and test8. confirm8 and test8 are spent sealed weeks;
  `r9.py` opens them only after checking their committed looks.
- Every iteration's rule was logged before its result (`LEDGER.jsonl`, R9-*).

**Code (all new; no locked file changed).**
- `abr_v2/src/abr/eval/abandon9.py`: the rules and the scoped swap of the player's fetch, `use(rule)`. The swap
  applies to the ML's sessions only; the comparators run the locked A1 code.
- `pipeline/abandonnet9.py`: the learned trigger's bank and training.
- `pipeline/r9.py`: the runner, with screen, full, ablation and calibration commands.

### 9a. From a bound to a learned trigger (dev6, seed 0, 48 Part B tests)

| step | rule | QoE (TTP-MPC 12.288) | stalled (BOLA 2.40%) | tests |
|---|---|---|---|---|
| A1 | the player's rule (the high-QoE planner fb_p0, which every row uses) | | | 31/48 |
| bound | clairvoyant: abandons exactly the downloads that would stall | 12.502 | 0.40% | 48/48 |
| rules | A1's test, lowest-rung refetch | 12.138 | 1.73% | 45/48 |
| learned v1 | P(continuing stalls) > 0.2, lowest-rung refetch | 12.347 | 2.6% | 44/48 |
| learned v2 + price 500 | per-second rates and lowest-rung feasibility as inputs (AUC 0.962-0.965 held out) | 12.336 | 1.00% | 48/48 |

**What the bound shows.** In-download information is enough to win everything. The realistic rules lose QoE to
false alarms: each abandonment to the lowest rung costs a bitrate drop and two switches.

### 9b. Candidates r9a and r9b on the four development weeks (5 seeds, 288 tests a week)

| candidate | dev6 | devcheck | confirm8 | test8 |
|---|---|---|---|---|
| r9a: learned v2 at 0.2, price 500 | 283 | 288 | 232 | 241 |
| r9b: + steady-rate check, per-seed prices calibrated on TRAIN-select | **288** | **288** | 266 | 286 |

- **r9a** stalled on 2023-24's steady slow links. It took ~1 s stalls after top-rung requests, which neither the
  classifier nor the trigger (both trained on January 2022) flagged. The always-lowest floor showed those stalls were
  avoidable: stalled share 0.03% on test8 and 0.07% on confirm8.
- **r9b** adds a steady-rate check and calibrates each seed's stall price on TRAIN-select to TTP-MPC's QoE there plus
  0.05. It won both 2022 weeks outright.
  - On confirm8 it missed only stall tests against RobustMPC and BOLA. It stalled in 4-6 of 1500 windows; they stalled
    in 10 each.
  - On test8 it missed only seed 3's rebuffer time against RobustMPC and BOLA (p 0.07 and 0.06). That came from one
    outage window, in which an abandonment with less left to download than a whole lowest-rung segment drained the
    buffer.

### 9c. Fixing the rule's faults (g4-g7; screens on the failing seeds)

Replays of the stalled windows showed three faults:
- **Near-complete downloads:** the rule abandoned downloads 73-94% done, and the lowest-rung refetch then stalled
  where finishing would not have.
- **RTT spikes:** under a 4 s RTT it abandoned before the first byte, so the refetch paid the RTT again.
- **Knife-edge downloads:** steady downloads projected ~0.1 s short passed the check's 0.5 s margin.

The fixes:
- **Fallback 5 (g4, g5)** requires every abandonment to be useful: bytes have arrived, and the rest of the download
  takes longer than refetching the lowest rung, at the rate measured since the first byte. The steady-rate check
  compares the stall of continuing with that of refetching.
- **Effect:** confirm8 seed 2 went from 41 to 48 of 48, seed 1 from 41 to 46, and test8 seed 3's stall tests all
  passed. Seed 3's QoE against TTP-MPC then tied.
- **Higher refetches (g6, g7):** refetching the highest rung that fits, instead of the lowest, raised QoE by 0.025-0.04
  but stalled more: 42 and 38 of 48 on confirm8 seed 1. A higher refetch leaves less buffer, and the stalls appear
  later in the session. g5 was kept.

### 9d. Candidate r9c: g5 with recalibrated prices

Under g5, each seed's stall price was recalibrated on TRAIN-select to TTP-MPC's QoE there plus 0.05: [287.1, 1.0,
210.6, 130.6, 1.0]. Seeds 1 and 4 fall short of the target at every price.

| week | tests | note |
|---|---|---|
| devcheck | 288/288 | |
| dev6 | 284/288 | every stall test passes; seeds 1, 3 and 4 tie TTP-MPC on QoE (+0.012 to +0.020, p 0.06-0.19) |
| confirm8, test8 | stopped | r9c already failed dev6 |

**Where the QoE goes (dev6).** The ML's rebuffering is near the floor: 0.53 s a window against TTP-MPC's 0.69, worth
+0.017 QoE. Its bitrate is lower, 13.17-13.21 Mb/s against 13.26. A clairvoyant trigger needs 0.18 abandonments a
window. The learned one makes 0.37-0.56, and each needless abandonment to the lowest rung costs about 0.28 QoE in its
window. **The trigger's precision is what limits QoE.**

A trigger trained on whether abandoning *helps* would barely differ: per check, P(continuing stalls) is 0.0056 and
P(abandoning helps) is 0.0055.

### 9e. An on-policy trigger (r9d)

The trigger was trained on the downloads of a different planner (fb_p0) under rule A1. r9d retrains it on the
candidate's own downloads, played with its own rule (`abandonnet9.py --tag c`). The bank covers 27,775 TRAIN windows
outside TRAIN-select, played by r9c's seed p % 5.

**Held-out (on-policy) evaluation.** The held-out set is 2775 windows, with 0.093 stalling downloads a window.

| trigger | per-check AUC | at 0.2: stalling downloads caught | false alarms a window |
|---|---|---|---|
| b (trained on fb_p0 under A1) | 0.944-0.948 | 0.71-0.81 | 0.15-0.24 |
| c (on-policy) | 0.953-0.955 | 0.65-0.76 | 0.12-0.18 |

**Screens (seed 1 at r9c's price):**

| rule | dev6 QoE | dev6 tests | confirm8 QoE | confirm8 tests |
|---|---|---|---|---|
| g5, trigger b at 0.2 | 12.305 | (QoE tie) | 13.486 | 43/48 |
| trigger c at 0.2 | 12.335 | 48/48 | 13.511 | 45/48 |
| trigger c at 0.18 | 12.329 | 48/48 | 13.504 | 45/48 |

Trigger c at 0.2 raises QoE (+0.03 on dev6, +0.024 on confirm8) and stalls less on confirm8. Candidate r9d is trigger
c at 0.2, with prices recalibrated.

### 9f. Candidates r9d, r9e and r9f (5 seeds, 288 tests a week)

| candidate | change | prices | dev6 | devcheck | confirm8 | test8 |
|---|---|---|---|---|---|---|
| r9d | trigger c, margin +0.05 | 147.0, 336.8, 411.7, 132.9, 345.3 | 285 | **288** | **288** | 286 |
| r9e | margin +0.08 | 1.0, 100.1, 156.0, 1.0, 118.1 | **288** | stopped | stopped | stopped |
| r9f | + RC-ABR 10's low-rung cap (ratio 1.0) | 1.0, 102.9, 168.6, 1.0, 122.7 | **288** | **288** | 277 | **288** |
| r9g | cap ratio 0.75, margin +0.065 | 1.0, 181.3, 275.9, 1.0, 194.4 | 287 | **288** | **288** | **288** |
| r9h | per-seed trigger thresholds | 175.3, 181.3, 258.5, 65.5, 176.6 | 287 | **288** | **288** | stopped |
| **r9i** | r9h with margin +0.075 | 90.5, 95.0, 129.4, 7.9, 111.0 | **288** | **288** | **288** | **288** |

**r9d.**
- **dev6:** three seeds tie TTP-MPC on QoE (+0.017 to +0.020). The +0.05 margin on TRAIN-select becomes only about
  +0.02 on dev6.
- **confirm8:** the stall side now has slack. The ML stalls in 0.07-0.20% of windows against RobustMPC's and BOLA's
  0.67%.
- **test8:** seed 3's rebuffer tests fail on one outage window. After the link recovered to about 0.4 Mb/s (twice the
  lowest rung's rate), its planner took rung 1 four times, each download as long as its segment. That drained the
  buffer from 11 s to 6 s before the link fell back to 0.2 Mb/s. The ML stalled 50.5 s there against everyone's
  43.2 s. r9b's seed 3 had failed test8 on the same window.

**r9e** raises the calibration margin to +0.08, which fixes dev6's QoE ties. Its lower prices make the outage drain
more likely, so its other weeks were stopped in favour of r9f.

**r9f** adds RC-ABR 10 (`abr_v2/src/abr/policy/rcabr10.py`, a new module; RC-ABR 9 is untouched). A rung of at most
1.5 Mb/s, other than the lowest, is allowed only if its median forecast download time is at most one segment duration.
- **Why only the low rungs:** among them a step up gains little bitrate (0.2 to 0.4 or 0.8 Mb/s), while a draining
  download on a near-outage link risks a long stall.
- **Replay:** in the test8 outage window, seed 3 now stays on the lowest rung and stalls 43.2 s, the same as every
  comparator.
- **Cost:** TRAIN-select QoE at price 1 is within 0.001 of r9d's.

**r9f on the spent weeks.**
- **test8: 288/288.** The ML stalls in 0.10-0.20% of windows (BOLA 0.70%, RobustMPC 1.07%), and QoE is +0.03 to +0.05
  over TTP-MPC.
- **confirm8: 277/288.** The misses are stall tests against RobustMPC (and two against BOLA). Seeds 0 and 3 stall
  5.55 s in confirm8's outage window, against everyone's 3.1 s. The cap at ratio 1.0 allowed rung 1 at a median
  forecast of ~3.85 s, just under the segment's 4.0 s; the real downloads took 4.2-6.4 s. Seeds 2 and 4 stall in a
  few more windows than under r9d, because their prices are lower.

**r9g** requires headroom on the low rungs: a median forecast download of at most 0.75 segment durations. In replays,
both outage windows then match every comparator. Its margin of +0.065 lies midway between r9d's and r9f's.

**r9g** misses one test of 1152: seed 0's dev6 QoE against TTP-MPC (+0.022, p 0.052). Seed 0 cannot reach the
calibration target at any price, and it abandons most (0.51 a window on dev6). Its trigger network makes the most false
alarms at 0.2 on TRAIN's held-out windows: 0.183 a window, against 0.124-0.165 for the others.

**r9h** gives each seed the trigger threshold whose held-out false-alarm rate is closest to the median at 0.2 (0.135):
[0.24, 0.20, 0.19, 0.22, 0.19]. Each seed then catches 66-71% of the downloads that would stall.

**r9h** lowers seed 0's abandonments (0.41 a window on dev6, against 0.51), but the calibration turns that gain into
a higher stall price (175 against 1). Seed 0's dev6 QoE therefore stays where it was (+0.021, p 0.053), and the miss
remains. Its confirm8 stall tests have slack (largest p 0.011).

**r9i** raises the margin to +0.075, with prices read off r9h's own TRAIN-select table. It **wins all four
development weeks, 288/288 each**:

| week | largest p | QoE: ML (TTP-MPC) | stalled windows: ML (BOLA) |
|---|---|---|---|
| dev6 | 0.009 | 12.319-12.326 (12.288) | 0.87-0.93% (2.40%) |
| devcheck | 0.001 | 12.787-12.804 (12.744) | 0.47-0.60% (2.2%) |
| confirm8 | 0.034 | 13.498-13.513 (13.462) | 0.13-0.27% (0.67%) |
| test8 | 0.009 | 13.482-13.489 (13.444) | 0.07-0.20% (0.70%) |

These weeks were read in many logged iterations, so the numbers are optimistic. r9i is PREREG9's candidate.

### 9g. PREREG9: one confirmation look and one sealed test

- **Protocol:** `pipeline/PREREG9.md`. The candidate (`p9_specs/final9.json`) and the protocol were committed before
  the weeks were drawn.
- **The draw:** `draw9.py` shuffled the never-read months of 2022-2024 with seed 20261022, reading file sizes only.
  It gave **confirm9 = Puffer 2023-05-01..07** (1500 windows) and **test9 = Puffer 2024-06-01..07** (3000 windows).
- **Lock:** `PREREG9.lock` (fb82e43c40ab) covers 108 files.
- **Claim:** Part B's full target, 288 tests a look (bootstrap seed 9900). test9 runs only after a confirm9 PASS.

**confirm9 (Puffer 2023-05-01..07, 1500 windows): PASS, 288 of 288** (the second bootstrap seed also passes). The
largest p is 0.007, for seed 4's rebuffer time against BOLA.

| controller | QoE | rebuffer s | stall count | longest stall s | stalled windows | bitrate Mb/s |
|---|---|---|---|---|---|---|
| ML seeds 0-4 | 13.273-13.284 | 0.042-0.050 | 0.034-0.036 | 0.006-0.011 | 0.40-0.53% | 13.93-13.94 |
| TTP-MPC | 13.240 | 0.142 | 0.095 | 0.092 | 5.13% | 13.98 |
| TTP-MPC6 | 13.233 | 0.108 | 0.076 | 0.067 | 4.00% | 13.96 |
| MPC | 12.958 | 0.225 | 0.207 | 0.131 | 9.47% | 13.70 |
| RobustMPC | 12.336 | 0.088 | 0.055 | 0.046 | 2.00% | 12.90 |
| BOLA | 12.388 | 0.078 | 0.049 | 0.038 | 1.67% | 12.98 |
| Pensieve-Puffer | 12.819 | 0.316 | 0.341 | 0.121 | 7.27% | 13.63 |

**test9 (Puffer 2024-06-01..07, 3000 windows): PASS, 288 of 288** (the second bootstrap seed also passes). The
largest p is 0.003, for seed 0's stalled share against BOLA.

| controller | QoE | rebuffer s | stall count | longest stall s | stalled windows | bitrate Mb/s |
|---|---|---|---|---|---|---|
| ML seeds 0-4 | 13.345-13.354 | 0.012-0.014 | 0.014-0.015 | 0.005-0.007 | 0.30-0.43% | 13.94-13.95 |
| TTP-MPC | 13.312 | 0.078 | 0.065 | 0.064 | 4.23% | 13.98 |
| TTP-MPC6 | 13.306 | 0.053 | 0.037 | 0.041 | 2.20% | 13.96 |
| MPC | 13.082 | 0.108 | 0.131 | 0.079 | 6.87% | 13.74 |
| RobustMPC | 12.523 | 0.026 | 0.023 | 0.018 | 1.17% | 13.05 |
| BOLA | 12.615 | 0.027 | 0.021 | 0.019 | 0.97% | 13.16 |
| Pensieve-Puffer | 12.911 | 0.250 | 0.274 | 0.101 | 6.07% | 13.66 |

**PREREG9 PASSES:** both pre-registered looks pass Part B's full target, 288 of 288 tests each.
- **What the ML does better:** for its 5-seed mean and for every seed, it has higher QoE than all six comparators. It
  stalls less than every comparator on all five stall metrics (rebuffer time, ratio, count, longest stall, share of
  windows).
- **What it does not lose:** startup and bitrate are non-inferior to every comparator.

**What the result means, and its limits:**
- **Simulation only.** The result is in the trace-driven simulator (physics v4, PREREG4's trace rule), not in a real
  player.
- **The ML is a system.** It is RC-ABR 10 together with its own abandonment rule. The comparators run under dash.js's
  rule A1, their standard player. The ablation below gives the comparators the ML's trigger.
- **How the candidate was found.** It was chosen after many logged iterations on four development weeks, two of them
  spent sealed weeks. The two sealed weeks were drawn at random after the candidate was frozen and were read once each,
  so they are the evidence; the development numbers are not.
- **Earlier results stand.** PREREG8C (confirm8) and PREREG8D (test8) failed, and those failures are part of the
  record.

**Disclosed ablation (dev6, descriptive): the comparators given the ML's trigger.** Each comparator gets seed 0's
trigger (threshold 0.24) and the rest of the ML's abandonment rule in place of A1:

| dev6 | QoE | rebuffer s | stall count | longest stall s | stalled windows |
|---|---|---|---|---|---|
| ML (r9i, seeds 0-4) | 12.319-12.326 | 0.534-0.537 | 0.099-0.102 | 0.036-0.038 | 0.87-0.93% |
| TTP-MPC + trigger | 12.297 | 0.543 | 0.111 | 0.045 | 2.00% |
| TTP-MPC6 + trigger | 12.310 | 0.536 | 0.102 | 0.038 | 1.07% |
| MPC + trigger | 12.026 | 0.557 | 0.123 | 0.054 | 2.67% |
| RobustMPC + trigger | 11.359 | 0.533 | 0.096 | 0.035 | 0.47% |
| BOLA + trigger | 11.470 | 0.537 | 0.097 | 0.038 | 0.53% |
| Pensieve-Puffer + trigger | 11.870 | 0.547 | 0.115 | 0.051 | 2.40% |

**Against these comparators, r9i passes 193 of 288 tests on dev6.**
- RobustMPC and BOLA with the trigger stall less than the ML. They keep their low QoE.
- TTP-MPC6 with the trigger ties the ML on every stall metric and comes within 0.01 of it on QoE.

**So most of PREREG9's win comes from the abandonment rule**, the use of in-download progress information, rather
than from the planner. The fair statement of the result is:
- the ML system (planner and its abandonment rule) beats the six comparators as they run in dash.js's player;
- a comparator given the same learned abandonment rule closes most of the gap.

The ML keeps the highest QoE of all controllers, with or without the trigger on the comparators.

## 10. Research step R10 and RP9: the ML in a real player (2026-10-23/24)

The owner's standing rule is to run a real player once the ML wins in simulation. PREREG9 won, so R10 built a real-player
harness for PREREG9's ML and looked at what the real link changes.

### 10a. The harness (`realplayer9/`)

`realplayer9/` is RP1's harness (Chromium over mahimahi, the exact Python controllers) with two changes.
1. **The ML runs its own abandonment rule.** The page reports each ML download's progress every whole second, and the
   decision worker answers whether to abandon. It uses `abr.eval.abandon_rt.Learned`, a step-function port of
   PREREG9's `fetch_learned`. The comparators keep A1 in the page.
2. **The page decides before the buffer-full wait**, as the simulator does. RP1 decided after it.

**Checks:**
- Decision and abandonment parity against the simulator: 16 of 16 controllers.
- Port parity: 5 of 5 seeds, same abandonment at the same second.
- On a synthetic outage trace, real download times were within 0.3% of the simulator's.

### 10b. What the real link changes: abandonment has a cost (physics v5)

When the player abandons a download, the bytes already sent stay in the bottleneck queue. They still cross the link
ahead of the refetch, and the refetch also needs a new connection.

Measured time from the refetch's request to its first byte:

| source | median | other requests |
|---|---|---|
| RP1's 600 real sessions | 0.61 s | 0.07 s |
| the realplayer9 pilot | 0.65 s | |
| an outage on the synthetic trace | 8 s | |

Physics v4 refetches at once. **Physics v5** (`abr.eval.physics5`) charges the cost: the queued bits drain first,
counted as min(fill × the link queue, the bits not yet received), and the refetch waits two round trips.
- **The fit:** fill 0.5, fitted to 441 real abandonments, predicts a median refetch delay of 0.66 s.
- **The check:** v5 predicts every policy's real rebuffering better than v4 except RobustMPC's, where both are about
  equal; for the ML it gives 2.73 s against 2.74 s real, where v4 gives 2.65 s.

### 10c. The dev pilot of PREREG9's ML (r9i)

The pilot played 100 dev6 windows: 70 of the 262 with a simulated stall, plus 30 others. Each window was played by
all seven policies on 8 lanes, which took 5.3 h.

| real player (raw means) | QoE | stalled windows | rebuffer s |
|---|---|---|---|
| r9i | 7.00 | 7 | 2.74 |
| TTP-MPC | 6.94 | 28 | 3.35 |
| BOLA | 5.57 | 7 | 2.88 |
| RobustMPC | 5.40 | 8 | 2.88 |

- **Stall frequency:** population-weighted, r9i's edge over BOLA is 0.000 and over RobustMPC +0.0025.
- **Where its extra real stalls come from:** every stall it had that the simulator did not predict followed one of its
  own abandonments, whose refetch took 1.8-8.7 s to the first byte.
- **Under v5:** r9i passes dev6 283/288, devcheck 288/288 and confirm8 251/288. On confirm8 it fails the five stall
  tests against RobustMPC, and nearly every ML stall there follows its own abandonment.

### 10d. Adapting the ML to the real link (development weeks under v5)

| candidate | change | dev6 | devcheck | confirm8 | test8 |
|---|---|---|---|---|---|
| r9i | PREREG9's | 283 | 288 | 251 | |
| r10b | drain-aware rule (`abandon10`) + v5 stall classifier (`stall10`) + prices recalibrated under v5 | 288 | 288 | 258 | 267 |
| r10c | r10b + a v5-trained trigger at threshold 0.15 | 285 | 288 | 262 | 241 |

**What did not help:**
- **A global median-download cap:** it costs too much QoE.
- **Higher stall prices:** they barely change outage stalls.
- **A v5-trained trigger:** its held-out AUC is the same as R9's trigger.

**The bound:** a clairvoyant abandonment on r10b's planner removes nearly every stall where the ML stalls and RobustMPC
or BOLA does not.
- So the limit is foresight of outages, which no rule trained on in-download progress achieved.
- In the calm weeks, r10b's stall-frequency edge over RobustMPC and BOLA under v5 is about 0.3 points, with p
  0.05-0.15 at 1500-3000 windows.

**Real re-pilot of r10b** on the pilot's 100 windows (its ML sessions only):
- **Stalled windows:** 5, against 7 for r9i, 7 for BOLA and 8 for RobustMPC.
- **QoE:** 6.92, against 6.94 for TTP-MPC.
- **Population-weighted edges:** QoE over TTP-MPC +0.026; stalled share over BOLA +0.005 and over RobustMPC +0.0075.

### 10e. RP9: the sealed real-player test

- **Protocol and lock:** `PREREG_RP9.md` and `RP9.lock` (7a0b7c04700c), frozen before the look.
- **Candidate:** r10b, with its seed rotated by window, against PREREG9's six comparators in the real player.
- **Tests:** Part B's 8 tests against each comparator, 48 in all.
- **Week:** Puffer 2024-07-01..07, drawn by `draw_rp9.py` (seed 20261024), reading file metadata only. Its first 3000
  windows were taken from 330,308.
- **Sequential design:** looks at 1000, 2000 and 3000 windows, with O'Brien-Fleming nominal levels 0.00068, 0.0161
  and 0.0452, and non-binding futility (a wrong-side estimate with p > 0.9).
- **Power:** 27 of 30 when the real re-pilot is resampled, which is optimistic. The realistic estimate is 40-70%.

**Result: FAIL, 47 of 48 tests** (look 3, the final look, 3000 windows, level 0.04518; scored 2026-10-28 14:08:45 UTC
by `gate_rp9.py look` on machine 0, commit 3558fa5). The second seed is also FAIL, 47 of 48. **The ML does not win all
48 tests in the real player.**

- **The single failed test is QoE against TTP-MPC:** ML minus TTP-MPC +0.0130, 95% CI [-0.0083, +0.0351], p 0.107.
  The ML is ahead, but not by enough to show it.
- **All other 47 tests pass,** including every stall test against all six comparators and QoE against the other five.
- **The simulator, scoring the same 3000 windows (not registered), passes 48 of 48.** There the ML's QoE edge over
  TTP-MPC is +0.049 (p 0.0001). The real link takes away most of that edge (next table).

**The three looks** (`TEST_LOOKS.jsonl`, `sealed_rp9/look{1,2,3}.json`):

| Look | Windows | Level | Registered (seed 9950) | Second seed (9951) | Simulator, same windows (not registered) |
|---|---|---|---|---|---|
| 1 (2026-10-26 22:55 UTC) | 1000 | 0.00068 | CONTINUE, 36 of 48 | CONTINUE, 36 | CONTINUE, 38 |
| 2 (2026-10-28 09:50 UTC) | 2000 | 0.01609 | CONTINUE, 46 of 48 | CONTINUE, 46 | CONTINUE, 45 |
| 3 (2026-10-28 14:08 UTC) | 3000 | 0.04518 | **FAIL, 47 of 48** | FAIL, 47 | PASS, 48 |

The QoE test against TTP-MPC never came close to passing:

| Look | Difference | p |
|---|---|---|
| 1 | +0.006 | 0.38 |
| 2 | -0.002 | 0.56 |
| 3 | +0.013 | 0.107 |

**The 48 tests at look 3:**

| Comparator | Test | Difference (positive = ML better) | 95% CI | p | Pass |
|---|---|---|---|---|---|
| TTP-MPC | qoe_lin (sup) | +0.0130 | [-0.0083, +0.0351] | 0.1068 | **no** |
| TTP-MPC | rebuffer_s (sup) | +0.1159 | [+0.0863, +0.1496] | 0.0001 | yes |
| TTP-MPC | rebuffer_ratio (sup) | +0.0006 | [+0.0004, +0.0007] | 0.0001 | yes |
| TTP-MPC | stall_count (sup) | +0.0683 | [+0.0561, +0.0819] | 0.0001 | yes |
| TTP-MPC | longest_stall_s (sup) | +0.0936 | [+0.0696, +0.1213] | 0.0001 | yes |
| TTP-MPC | stalled (sup) | +0.0453 | [+0.0375, +0.0538] | 0.0001 | yes |
| TTP-MPC | startup_s (NI) | +0.0048 | [-0.0004, +0.0098] | 0.0001 | yes |
| TTP-MPC | bitrate_mbps (NI) | -0.0631 | [-0.0746, -0.0518] | 0.0001 | yes |
| TTP-MPC6 | qoe_lin (sup) | +0.0455 | [+0.0245, +0.0670] | 0.0001 | yes |
| TTP-MPC6 | rebuffer_s (sup) | +0.0936 | [+0.0651, +0.1258] | 0.0001 | yes |
| TTP-MPC6 | rebuffer_ratio (sup) | +0.0005 | [+0.0003, +0.0006] | 0.0001 | yes |
| TTP-MPC6 | stall_count (sup) | +0.0337 | [+0.0257, +0.0422] | 0.0001 | yes |
| TTP-MPC6 | longest_stall_s (sup) | +0.0807 | [+0.0567, +0.1081] | 0.0001 | yes |
| TTP-MPC6 | stalled (sup) | +0.0250 | [+0.0193, +0.0312] | 0.0001 | yes |
| TTP-MPC6 | startup_s (NI) | +0.0039 | [-0.0013, +0.0090] | 0.0001 | yes |
| TTP-MPC6 | bitrate_mbps (NI) | -0.0231 | [-0.0343, -0.0121] | 0.0001 | yes |
| MPC | qoe_lin (sup) | +0.9407 | [+0.9083, +0.9749] | 0.0001 | yes |
| MPC | rebuffer_s (sup) | +0.1308 | [+0.1024, +0.1623] | 0.0001 | yes |
| MPC | rebuffer_ratio (sup) | +0.0006 | [+0.0005, +0.0008] | 0.0001 | yes |
| MPC | stall_count (sup) | +0.1197 | [+0.1000, +0.1405] | 0.0001 | yes |
| MPC | longest_stall_s (sup) | +0.0956 | [+0.0731, +0.1206] | 0.0001 | yes |
| MPC | stalled (sup) | +0.0623 | [+0.0529, +0.0724] | 0.0001 | yes |
| MPC | startup_s (NI) | +0.0016 | [-0.0037, +0.0068] | 0.0001 | yes |
| MPC | bitrate_mbps (NI) | +0.9002 | [+0.8737, +0.9268] | 0.0001 | yes |
| RobustMPC | qoe_lin (sup) | +2.0471 | [+1.9931, +2.1025] | 0.0001 | yes |
| RobustMPC | rebuffer_s (sup) | +0.0253 | [+0.0129, +0.0390] | 0.0001 | yes |
| RobustMPC | rebuffer_ratio (sup) | +0.0001 | [+0.0001, +0.0002] | 0.0001 | yes |
| RobustMPC | stall_count (sup) | +0.0080 | [+0.0037, +0.0124] | 0.0003 | yes |
| RobustMPC | longest_stall_s (sup) | +0.0253 | [+0.0129, +0.0390] | 0.0001 | yes |
| RobustMPC | stalled (sup) | +0.0087 | [+0.0044, +0.0130] | 0.0001 | yes |
| RobustMPC | startup_s (NI) | -0.0014 | [-0.0066, +0.0038] | 0.0001 | yes |
| RobustMPC | bitrate_mbps (NI) | +2.1317 | [+2.0790, +2.1858] | 0.0001 | yes |
| BOLA | qoe_lin (sup) | +1.2117 | [+1.1714, +1.2529] | 0.0001 | yes |
| BOLA | rebuffer_s (sup) | +0.0357 | [+0.0209, +0.0528] | 0.0001 | yes |
| BOLA | rebuffer_ratio (sup) | +0.0002 | [+0.0001, +0.0003] | 0.0001 | yes |
| BOLA | stall_count (sup) | +0.0087 | [+0.0043, +0.0132] | 0.0002 | yes |
| BOLA | longest_stall_s (sup) | +0.0327 | [+0.0191, +0.0483] | 0.0001 | yes |
| BOLA | stalled (sup) | +0.0077 | [+0.0037, +0.0117] | 0.0001 | yes |
| BOLA | startup_s (NI) | +0.0024 | [-0.0026, +0.0075] | 0.0001 | yes |
| BOLA | bitrate_mbps (NI) | +1.2558 | [+1.2169, +1.2953] | 0.0001 | yes |
| Pensieve-Puffer | qoe_lin (sup) | +0.5274 | [+0.4903, +0.5664] | 0.0001 | yes |
| Pensieve-Puffer | rebuffer_s (sup) | +0.2236 | [+0.1757, +0.2755] | 0.0001 | yes |
| Pensieve-Puffer | rebuffer_ratio (sup) | +0.0011 | [+0.0009, +0.0013] | 0.0001 | yes |
| Pensieve-Puffer | stall_count (sup) | +0.1953 | [+0.1534, +0.2418] | 0.0001 | yes |
| Pensieve-Puffer | longest_stall_s (sup) | +0.1152 | [+0.0902, +0.1432] | 0.0001 | yes |
| Pensieve-Puffer | stalled (sup) | +0.0573 | [+0.0481, +0.0668] | 0.0001 | yes |
| Pensieve-Puffer | startup_s (NI) | +0.0080 | [+0.0027, +0.0135] | 0.0001 | yes |
| Pensieve-Puffer | bitrate_mbps (NI) | +0.4167 | [+0.3939, +0.4402] | 0.0001 | yes |

**Real against simulated, all 3000 windows** (means per session; from `look3_descriptive.json`, descriptive):

| Policy | Real QoE | Simulated QoE | Real minus simulated | Sessions stalled | Stalls per session | Rebuffer (s) |
|---|---|---|---|---|---|---|
| ML (r10b) | 13.318 | 13.692 | -0.375 | 0.90% | 0.0170 | 0.030 |
| TTP-MPC | 13.305 | 13.643 | -0.338 | 5.43% | 0.0853 | 0.146 |
| TTP-MPC6 | 13.272 | 13.641 | -0.369 | 3.40% | 0.0507 | 0.124 |
| MPC | 12.377 | 13.408 | -1.031 | 7.13% | 0.1367 | 0.161 |
| RobustMPC | 11.270 | 12.833 | -1.562 | 1.77% | 0.0250 | 0.055 |
| BOLA | 12.106 | 12.957 | -0.851 | 1.67% | 0.0257 | 0.066 |
| Pensieve-Puffer | 12.790 | 13.257 | -0.467 | 6.63% | 0.2123 | 0.254 |

The real link costs the ML 0.375 QoE and TTP-MPC 0.338, so the ML loses about 0.04 more than TTP-MPC. That is about
the simulator's margin, and it turns the simulator's clear win into a statistical tie. On stalls the real player
confirms the ML's advantage, against every comparator:

| Policy | Sessions stalled (real player) |
|---|---|
| ML | 0.9% |
| BOLA | 1.7% |
| RobustMPC | 1.8% |
| TTP-MPC6 | 3.4% |
| TTP-MPC | 5.4% |
| Pensieve-Puffer | 6.6% |
| MPC | 7.1% |

**Descriptive checks promised in Amendments 1, 3, 4 and 5** (`look3_descriptive.json`):

| Part | Windows | ML minus TTP-MPC QoE | ML minus TTP-MPC6 QoE | ML real minus simulated QoE | Browser hiccups per session | cpu_busy |
|---|---|---|---|---|---|---|
| Windows 0-999 (original media, one host) | 1000 | +0.006 | +0.032 | -0.359 | 0.023 | 0.34 |
| Windows 1000-1999 (rebuilt media; machines 0-4) | 1000 | -0.010 | +0.024 | -0.382 | 0.319 | 0.43 |
| Windows 2000-2999 (rebuilt media; machines 0-9) | 1000 | +0.043 | +0.081 | -0.383 | 0.526 | 0.48 |
| Machine 0, single-machine windows 1000-1023 | 24 | +0.078 | +0.137 | -0.218 | 0.167 | 0.42 |
| Machine 0 | 283 | +0.039 | +0.065 | -0.371 | 0.632 | 0.49 |
| Machine 1 | 251 | -0.036 | +0.015 | -0.371 | 0.458 | 0.45 |
| Machine 2 | 251 | +0.031 | +0.075 | -0.354 | 0.474 | 0.42 |
| Machine 3 | 251 | -0.021 | +0.029 | -0.380 | 0.279 | 0.37 |
| Machine 4 | 252 | -0.016 | -0.001 | -0.406 | 0.607 | 0.42 |
| Machine 5 | 176 | -0.021 | +0.038 | -0.440 | 0.131 | 0.56 |
| Machine 6 | 152 | +0.081 | +0.079 | -0.349 | 0.480 | 0.46 |
| Machine 7 | 120 | -0.032 | -0.007 | -0.349 | 0.033 | 0.37 |
| Machine 8 | 160 | +0.082 | +0.086 | -0.429 | 0.275 | 0.57 |
| Machine 9 | 80 | +0.165 | +0.269 | -0.421 | 0.762 | 0.50 |

- **Media rebuild and the move to new hosts (Amendments 1 and 3):** the ML's real-minus-simulated gap is the same
  before and after (-0.36, -0.38, -0.38). Browser hiccups (not counted as stalls) and CPU load rose on the new hosts.
  The ML's QoE edge over TTP-MPC did not fall with them: it was +0.006, -0.010 and +0.043 in the three parts.
- **Machines:** the per-machine real-minus-simulated gaps lie between -0.35 and -0.44, with no machine standing out.
  The per-machine QoE differences against TTP-MPC (-0.04 to +0.17, on 80-283 windows each) are within what windows
  of this size vary by.
- **Amendment 5, the moved windows:** with the 160 moved windows left out (2840 windows; same tests, seed and level;
  `look3_without_moved.json`), the result is the same, 47 of 48. The only failure is again QoE against TTP-MPC
  (+0.0133, p 0.114). No row was set aside: machines 7 and 9 were restarted onto the branch's code by lane failures
  (12:44 and 12:23 UTC) before either completed a moved window.

**How RP9 was run: every deviation and interruption**

**Amendments.** All of them are execution changes. None changes the claim, the tests, the levels, the looks, the
windows, the comparators or the candidate. Each is in `LEDGER.jsonl` with its lock.

1. **Amendment 1 (`AMENDMENT_RP9_1.md`):** the original container was lost after look 1, and the media were rebuilt
   (digest 80af4d2a). The owner chose this option. Rows the original container played past window 1000, if any, were
   lost unseen and replayed.
2. **Amendment 2 (`AMENDMENT_RP9_2.md`):** the harness's trace writer streams to disk, after lanes were killed for
   running out of memory (about 6 GB per lane). Diagnosed with py-spy stack dumps. Results are unchanged.
3. **Amendment 3 (`AMENDMENT_RP9_3.md`):** from window 1024, five identical machines, owner-requested. Machine 0's
   Chromium 141 build was shipped to the others. A correction made the player-log reader robust to gzip members cut
   short by killed runs.
4. **Amendment 4 (`AMENDMENT_RP9_4.md`):** ten machines for windows 2000 on (40 each for machines 0-4, 160 each for
   machines 5-9), owner-requested. It was revised from an even split before use.
5. **Amendment 5 (`AMENDMENT_RP9_5.md`):** after look 2, owner-requested ("faster results"). 160 unplayed windows of
   machines 6, 7 and 9 moved to the machines that finished first. It was revised before use when machines 7-9 did not
   switch. The amendment discloses what was known when it was decided.

**Interruptions** (`p9_runs/rp9_ops/interruptions.log` and `rp9_ops/m0..m9/interruptions.log`; 127 lines). In every
case the windows in flight were lost unseen and replayed:
- **lane failures during play, restarted by the keeper:**
  - machine 0: 2 (at 1032 and 1239 rows);
  - machine 2: 3;
  - machines 4, 6, 7 and 9: 1 each;
  - the single machine: 2;
- **failed first starts, before the machine had played any window (1024 rows):**
  - machines 1-4, between 1 and 6 restarts each (2026-10-27 20:36-20:58 UTC). This was the workers' newer browser,
    which was then replaced by machine 0's Chromium 141 (Amendment 3).
  - machine 6: 20 restarts, after which its keeper gave up (2026-10-28 03:14-03:52 UTC). It played normally after
    its setup was fixed.
- **machine 0's crash reading its player-log file at its first push** (1069 rows; Amendment 3's correction);
- **container restarts that killed the run:**
  - on the single machine at 960 and 1000 rows (2026-10-26 19:48 and 2026-10-27 ~17:00 UTC);
  - on machine 0 at 1069 and 1193 rows (2026-10-27 22:29 and 2026-10-28 05:31 UTC);
  - the loss of the original container after look 1 (Amendment 1);
- **on the single machine:**
  - the resume-script restarts;
  - the OOM diagnosis (Amendment 2);
  - the hand stop at 1024 rows for the switch-over to several machines;
- **the Amendment 5 switches:**
  - machine 0 twice, the second losing 2 windows in flight;
  - machines 1-6 each once, at a push, with nothing in flight;
  - machine 9's old code started moved windows that never completed before its restart.

The first sessions for machines 7 and 9 played nothing (broken git checkout). Replacement sessions took over those
machine numbers. No machine number ever had two sessions playing.

**Disclosures:**
- **Two window results seen before look 2:** before look 2 (2026-10-28 04:10 UTC), an unfiltered tail of machine 0's
  gate log showed the coordinator two per-window result lines (windows 1740 and 1745). Nothing was decided or changed
  on them. From then on only filtered log lines were read.
- **Brief extra CPU on machine 0:** while live sessions were playing, machine 0 compressed the Chromium build for the
  workers at nice 19.
- **Look 2's descriptive numbers were known when Amendment 5 was decided.** The moves followed only which machines
  would finish first.

**Nothing sealed was read during development.** No look was rerun, and no claim was changed after a result.

## 11. Research step R11 and RP10: the ML in the real player, second sealed test (2026-10-28/31)

### 11a. R11 (development data only)

R11 explained RP9's one miss and chose RP10's candidate. The full account is `PREREG_RP10.md` section 0 and the
`LEDGER.jsonl` entries R11-start to R11-r11c-pilot-and-choice. In short:

- **Cause of the QoE gap:** in the real player about nine in ten of the ML's abandonments were false alarms. The
  real player's progress in a download's first seconds arrives in bursts, and the trigger, trained on the simulator's
  smooth progress, read them as a failing link. Each false alarm refetched the lowest rung.
- **What did not work:** a buffer guard, persistence, and a trigger retrained on the real player's measured noise.
- **Candidate r11c:** r10b with its learned trigger at 1.5 times each seed's threshold. In its real pilot, on the 160
  hard development windows, it gained QoE +0.21 (95% CI 0.08 to 0.35) against r10b, at a cost of 9 stalled sessions
  against 4.

### 11b. RP10: protocol

- **Protocol and lock:** `PREREG_RP10.md` and `RP10.lock` (18cbaebe6b80), frozen 2026-10-29 before the look was
  logged (`TEST_LOOKS.jsonl`, commit 3174e50).
- **Claim:** RP9's 48 tests (`claim_rp9.py`, unchanged), r11c against the same six comparators.
- **Week:** Puffer 2024-04-01..07, drawn by `draw_rp10.py` (seed 20261028), reading file metadata only. Its first 6000
  windows were taken, in hash order.
- **Sequential design:** looks at 2000, 4000 and 6000 windows, at RP9's nominal levels 0.00068, 0.01609 and 0.04518,
  with RP9's non-binding futility rule.
- **Execution:** ten machines from the start, each with 8 lanes; window i is played by machine i mod 10.

### 11c. Execution and deviations (operational only; the claim, tests, windows and harness are unchanged)

- **Machines.** Machine 0 is the coordinating session's container. Machines 1-9 are cloud sessions created
  2026-10-29 13:49-13:51 UTC from `lFalcoNl/fc-abr-ml` `main` (`p11_runs/rp10_ops/machines.json`), set up by
  `rp10_machine_setup.sh`. Their keepers started between 14:17 and 17:09 UTC. Machines 3 and 4 were last, because
  their PyTorch download from PyPI was slow.
- **Machine 0's Chromium** had the keys of four distrusted root certificates zeroed by the cloud platform's CA-store
  step on 2026-10-27, so its sha256 differed from the locked build. The locked build was restored before RP10 played
  anything (`p11_runs/rp10_ops/m0/chromium_restored.txt`). The player uses plain HTTP, so no certificate is used. The
  same altered binary was used by machine 0 in RP9 after 2026-10-27 22:29 UTC and in R11's development pilots.
- **Keeper fixes (`rp10_machine_keeper.sh`, not locked):**
  - **0ec876a:** the 45-minute stall rule had also counted the first build of the week, about an hour, so it
    restarted machines 1 and 9 once each mid-build. The limit is now 3 hours until the week exists.
  - **d9d50c2:** after the week is built, the 45 minutes count from the moment the week appears. Machine 3 had one
    needless restart before this fix.
  - **27fbded:** `rp10_kill.py` no longer stops a look being scored.
- **Machine 0's git remote.** A container restart on 2026-10-29 at about 15:00 UTC reset machine 0's `origin` to the
  old repository (ghostCODERWEB/fc-abr). Until 15:45 UTC machine 0 fetched that repository's own `main` (an older
  manuscript commit, 26aa45b) and pushed a merge (0ab021c) and the keeper fix there. Nothing of RP10 was affected:
  machine 0 had played nothing, the workers use their own `origin`, and the merge only adds a manuscript file. After
  every container restart machine 0 now resets `origin` first (`rp10_m0_restore.sh`).
- **Container restarts and lane failures** (`p11_runs/rp10_ops/m*/interruptions.log`, as pushed by the end):
  - 32 lane failures (machines 0-9: 5, 5, 1, 1, 4, 1, 5, 5, 5, 0);
  - 3 more lane failures, logged as "shard not running (exit 1)" because the gate exited before the keeper's check;
  - 3 restarts for no new window (two during the first week build, before the keeper fix, and one after it);
  - 31 keeper starts: 10 first starts, and the rest after container restarts or keeper swaps.
  Every one lost only the windows in flight, which replayed from scratch, unseen.
  - **Lane failures** were single sessions that the browser could not fetch ("TypeError: Failed to fetch"), or that
    passed the 1200 s session timeout. The failures inspected (machines 0, 1, 3, 7 and 8) were each in a different session, and none recurred when its window replayed.
  - **Container restarts** were the platform's. They were handled by restarting the keeper, after checking Chromium's
    sha256, mahimahi and the `rp` user.
- **Stop:** every machine stopped on its own once look 2 was final, between 22:51 and 23:12 UTC. Machine 0 pushed
  its stop line. Machines 1-9 did not commit, because their instructions forbid commits, and reported theirs by message
  (22:56:45-23:11:32 UTC). Those stop lines are the only log lines not in the repository.
- **Disk on machine 0:** leftover browser profiles in `/tmp` were deleted: those from before RP10, and later ones more
  than 3 hours old (a session lasts at most 20 minutes).

### 11d. Looks

| Look | Windows | Level | Registered (seed 10050) | Second seed (10051) | Simulator, same windows (not registered) |
|---|---|---|---|---|---|
| 1 (2026-10-30 06:49 UTC) | 2000 | 0.00068 | CONTINUE, 43 of 48 | CONTINUE, 43 | CONTINUE, 47 |
| 2 (2026-10-30 22:51 UTC) | 4000 | 0.01609 | **PASS, 48 of 48** | PASS, 48 | PASS, 48 |
| 3 | 6000 | 0.04518 | not run (look 2 is final) | | |

**At look 1, the five tests not yet passing were all stall tests, all with the ML ahead:**
- RobustMPC rebuffer time: +0.018 s, p 0.092.
- RobustMPC rebuffer ratio: +0.00009, p 0.078.
- RobustMPC stall count: +0.0075, p 0.034.
- RobustMPC longest stall: +0.033 s, p 0.0019.
- BOLA stall count: +0.0115, p 0.0015.

QoE passed against all six comparators, TTP-MPC included.

### 11e. Result

**Result: PASS, 48 of 48 tests** (look 2, 4000 windows, level 0.01609; scored 2026-10-30 22:51:06 UTC by
`gate_rp10.py look` on machine 0, commit e80428b). The second seed is also PASS, 48 of 48. Look 2 is final, so look 3
was not run. **In the real player, on a never-read week, the ML (r11c) beats every comparator on all of Part B's
tests.**

- **The largest p-value over the 48 tests** is 0.0025 with the deciding seed and 0.0018 with the second seed, against
  a level of 0.01609.
- **QoE against TTP-MPC**, RP9's one miss: ML minus TTP-MPC +0.068 (p 0.0001). In RP9 it was +0.013 (p 0.107).
- **The weakest margins were the stall tests against RobustMPC:**
  - rebuffer time: +0.035 s (p 0.0025);
  - rebuffer ratio: +0.00017 (p 0.0015);
  - stall count: +0.009 (p 0.0006);
  - longest stall: +0.042 s (p 0.0001);
  - stalled share: +0.0115 (p 0.0001).
- **Every other test passed at p 0.0001.**
- **Non-inferiority:**
  - **Bitrate** against TTP-MPC is 0.047 Mbps lower, inside the 2% margin. Against the other five, the ML's bitrate is
    higher.
  - **Startup** is shorter against all six.
- **The simulator on the same 4000 windows (not registered)** also passes 48 of 48.

Nothing sealed was read before a look, no look was rerun, the claim was not changed, and every lock checked OK
throughout. The deviations in 11c are operational only.
