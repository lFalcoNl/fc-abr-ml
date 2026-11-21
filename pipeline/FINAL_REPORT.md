# FC-ABR research loop: final report

## PREREG3 status (Puffer, 2026-10-16): dev gate met, not frozen, no test look taken

Under PREREG3 (Puffer, 14 metrics, a significant win on all 13 plus startup non-inferiority, against the single
best baseline, tuned MPC) the candidate `P21_pf4_sb8` (5 seeds) **passes the dev gate**, but it **cannot be
frozen** under the strict reading of section 3, so the single sealed test run has **not** been made and no test
data has been read. Every number is in `LEDGER.jsonl` and `dev_runs/p3/P20/{rows,gate}.json`.

| metric (ML minus tuned MPC, better direction, 1500 dev windows, 5 seeds) | difference | 95% CI | adjusted p |
|---|---|---|---|
| QoE linear | +0.356 | 0.306 to 0.407 | 0.00013 |
| QoE log | +0.039 | 0.031 to 0.047 | 0.00013 |
| QoE HD | +0.090 | 0.059 to 0.121 | 0.00013 |
| P.1203 | +0.065 | 0.055 to 0.075 | 0.00013 |
| top-quality share | +0.0053 | 0.0028 to 0.0077 | 0.00065 |
| rebuffer time, s | +0.901 | 0.752 to 1.055 | 0.00013 |
| rebuffer ratio | +0.0042 | 0.0036 to 0.0049 | 0.00013 |
| stall count | +0.446 | 0.383 to 0.511 | 0.00013 |
| longest stall, s | +0.318 | 0.245 to 0.399 | 0.00013 |
| stalled-session share | +0.027 | 0.013 to 0.040 | 0.00059 |
| bitrate, Mb/s | +0.058 | 0.036 to 0.080 | 0.00013 |
| switch count | +0.162 | 0.047 to 0.279 | 0.0109 |
| mean switch size, Mb/s | +0.368 | 0.230 to 0.505 | 0.00013 |
| startup, s (non-inferiority, margin 0.25) | +0.048 better | | passes |

Why it is not frozen. Section 3 also requires a candidate to beat the previous best candidate on QoE linear
(p < 0.05). Mean QoE linear: tuned MPC 10.669; P6 11.017; P17 11.045 (12 of 13 metrics, did not pass the gate);
P19 11.030; P20 (P21_pf4_sb8) 11.025. Against P17 the difference is -0.020 (CI -0.044 to +0.002, p 0.93). The
check was run against P6 for P17 and P19 and against P17 from P20 on (strict reading, recorded in the ledger
before P20 was scored). The project owner was asked whether to read "previous best candidate" as the best
gate-passing candidate; the answer was to keep the strict reading, and later that results must withstand review
on all 5 seeds and publication. No amendment was made.

What was tried to raise QoE above P17 without losing a metric, all negative: controller settings by
cross-entropy search (T3 to T8; the final search found no setting better than its start in 96 samples);
sharper forecasters (pf4: 12,000 train windows, DAgger on the deployed parity planner); channel RTT as a
forecast input (R2 gain 0.002); planner settings never searched before (stall discount, horizon, tree branches,
z cap: every one lowers QoE, alpha and eta have no effect in this mode); a decision-focused forecaster loss
(earlier, c14: no change). The design sits at about +0.36 to +0.38 QoE over MPC.

How the result was built, for review. The audit of 2026-10-15 (workflow wf_1f53ee79-2f7, 8 confirmed findings
of 20) showed that the learned-policy and earlier planner candidates used the real next-segment sizes and the
session progress, which the MPC baseline does not use, so P1 to P11 and the PREREG2 candidate c9 are excluded
and the PREREG2 result carries a note. From P16 on, the planner plans with nominal sizes and its first
decision (before any measurement) is MPC's own, so it gains nothing from the simulator's initial bandwidth
hint. Switch control (the last metric to win) is two narrow hysteresis rules, an oscillation hold on up-switches
(4 of the last 9 decisions) and a hold of one-rung down-switches while the buffer is at least 8 s (chosen on two
held-out train slices). The learned policy network (NN1 to NN7) did not generalise: its best parity result was
7 of 13 on one seed. `pipeline/preflight3.py` is run before every dev scoring and, for the sealed run, covers
the P.1203 dependency, the working directory, the single confirm, and leftover partial files; it passes for
P21_pf4_sb8.

Against every working competitor, not only the best (secondary, dev, 5 seeds, `vs_competitors.py`, paired
recording-clustered bootstrap, one-sided, BH over all tests in each direction, `dev_runs/p3/P20/vs_competitors.json`).
A competitor is working when its mean bitrate is at least half of the best baseline's, a rule fixed on bitrate
alone: it excludes FESTIVE only, which Puffer leaves at the lowest rung (0.84 Mb/s, QoE 0.30; 2.3% of its
sessions stall against 23.4% for the ML, so no controller with a usable bitrate can tie it on stalls or
switches). The other nine, including both dash.js rules, BOLA, the MPC pair, HLS.js, BBA-0 and both Pensieve
agents, are kept: 77 significant wins, 6 ties, 34 significant losses over 117 comparisons.

| working competitor | wins | ties | losses | metrics lost |
|---|---|---|---|---|
| dashjs_throughput | 5 | 0 | 8 | p1203, rebuffer_s, rebuffer_ratio, stall_count, longest_stall_s, stalled, switches, switch_size_mbps |
| bola | 8 | 0 | 5 | rebuffer_s, rebuffer_ratio, stall_count, longest_stall_s, stalled |
| dashjs_dynamic | 5 | 0 | 8 | p1203, rebuffer_s, rebuffer_ratio, stall_count, longest_stall_s, stalled, switches, switch_size_mbps |
| bba0 | 11 | 1 | 1 | stalled |
| hlsjs | 10 | 0 | 3 | longest_stall_s, stalled, switches |
| robustmpc | 7 | 0 | 6 | rebuffer_s, rebuffer_ratio, stall_count, longest_stall_s, stalled, switch_size_mbps |
| mpc | 13 | 0 | 0 | none |
| pensieve_v12 | 8 | 3 | 2 | longest_stall_s, stalled |
| pensieve_ctrl13 | 10 | 2 | 1 | stalled |

Quality metrics: the ML wins QoE linear, log and HD, top-quality share and bitrate against all nine, and loses
P.1203 only to the two dash.js rules (4.016 against 4.084 and 4.062; they switch less, 2.5 and 2.9 times per session
against 4.3). Every remaining loss is a stall or switch metric against a controller that stalls less because it
streams at lower quality (dash.js throughput 11.9 and BOLA 11.1 Mb/s against the ML's 12.5). The ML's tuned MPC
margin does not cover these: win-or-tie on every metric against every working competitor is not met, and the
stall metrics are where it is furthest.

Fugu-style competitor and the dominance question (dev, secondary; `fugu.py`, `train_fugu.py`, `score_fugu.py`,
`bound_*.py`, `dev_runs/bounds/`). Fugu, Puffer's own algorithm, is reproduced as a learned transmission-time
predictor plus a stochastic MPC with this study's QoE as the objective, nominal planned sizes and MPC's first
decision (the real Fugu also reads TCP statistics, which the simulator does not carry). It scores QoE linear
10.894, above every baseline of the locked set (MPC 10.669), so it would be the best baseline if it were in the
gate; it is not, so the gate is unchanged and Fugu-style is reported only on dev (the locked test runner does not
score it). The ML (11.025) against it: 8 wins (QoE linear +0.131, QoE log, rebuffer time, ratio, stall count,
longest stall, switches, switch size), 3 ties (QoE HD, P.1203, stalled share), 2 losses (bitrate 12.46 against
12.69 Mb/s, top-quality share).

Can the ML significantly dominate all competitors on all 13 metrics? Not with this design, and bound checks say
not with any causal one. The competitors sit at different corners: BOLA stalls least (3.7% of sessions on a
held-out train slice), the dash.js throughput rule switches least (1.8 per session), MPC and Fugu-style stream
the highest bitrate. A planner with the TRUE mean future capacity as its forecast still stalls in 8% of sessions
(BOLA 7%) because a requested chunk cannot be abandoned when capacity collapses during its download, and still
switches more than the throughput rule. The real ML at default settings reaches 13.2 Mb/s with 18% of sessions
stalling; tilting it to safety (stall weight 100 to 300) reaches 4.0 to 6.8% stalling at 12.7 to 12.9 Mb/s, never
below BOLA's stalls, and loses bitrate to MPC and the throughput rule as soon as the stalls fall. What is
reachable: QoE linear, log and HD above every competitor, and win-or-tie on most of the remaining metrics.

Open decision. Whether P21_pf4_sb8 may be frozen is the project owner's: it needs a logged amendment of the
previous-best check (before any test data is read), or a new idea that raises QoE linear significantly above
P17. The time cap is 2026-10-30.

Earlier status (PREREG2, Lumos5G): **stopped, no win.** The frozen best candidate (c9) was tested once on the sealed Lumos5G set under
PREREG2 and **failed its primary endpoint**: pooled QoE was a significant win over the best baseline, but
P.1203 was a significant loss. The Lumos5G set is now spent. The Malaysian reserve (Mendeley 8vvn3k3hmz) is
untouched and is the only remaining fresh data. Every number below comes from committed files
(`LEDGER.jsonl`, `TEST_LOOKS.jsonl`, `dev_runs/*/gate.json`, `dev_runs/final_tables.md`, generated by
`final_tables.py` for all 14 dev candidates).

## Timeline

1. 2026-10-09 to 10-12, PREREG + Amendment 1: iterations 1 to 9, candidates c1 and c2 scored in full; the
   futility stop fired on 2026-10-12 (section "Before the override" below).
2. 2026-10-13: the project owner overrode the futility stop (logged). Iterations 10 to 20 retrained the
   forecasters on the 95 train recordings only (DAgger rounds 2 to 7 with the deployed controller, larger
   nets, quantile-averaged ensembles, a decision-focused loss) and re-tuned settings on full dev runs:
   candidates c3 to c14. Best: c9 (pooled QoE +0.508 over tuned BOLA, all of Amendment 1, 6/10 scenarios,
   vs c1 p 0.022). No candidate passed the PREREG dev gate, so no PREREG look was taken.
3. 2026-10-13: the owner chose to keep simulator physics frozen (no post hoc mid-segment abandonment), then
   to freeze c9 and pre-register one confirmatory run (`PREREG2.md`, locked in `PREREG2.lock` before the
   run was logged and before the test data was fetched; primary endpoint: pooled QoE AND Amendment 1 at
   alpha 0.05; the full 10-scenario gate secondary).

## PREREG2 test result (c9, Lumos5G, 660 windows, 272 recordings, 5 seeds)

Best baseline on test (highest pool mean QoE): dash.js Throughput, 12.865 (BOLA 12.731, dash.js Dynamic
12.819, MPC 12.818).

| endpoint | ML minus best baseline | 95% CI | pass |
|---|---|---|---|
| pooled QoE | +0.160 (p 0.0021) | [+0.064, +0.255] | yes |
| P.1203 (O46) | -0.198 | [-0.211, -0.186] | **no** |
| rebuffer s, pooled (lower better) | 2.68 s better | [2.45, 2.91] | yes |
| rebuffer s, hard L6 to L10 | 2.73 s better | [2.10, 3.40] | yes |
| bitrate Mb/s (non-inferior, margin 0.72) | -0.49 | [-0.52, -0.46] | yes |
| switches (non-inferior, margin 1.0) | +0.14 | [0.00, 0.27] | yes |
| **primary (pooled QoE AND Amendment 1)** | | | **FAIL** |

Confirm run (bootstrap seed 2001, same data, not a new look): pooled QoE +0.160 [+0.066, +0.256], P.1203
-0.198 [-0.211, -0.186], primary FAIL.

Secondary, all 10 scenarios at alpha 0.05 (BH): 4/10 pass. L1 -0.293 [-0.400, -0.174]; L2 +0.281;
L3 +0.369; L4 +0.332; L5 -0.006; L6 -0.337; L7 -0.041; L8 +0.042; L9 +0.093; L10 +0.676 (wins: L2, L3, L4,
L10).

Reading: on Lumos5G's fast links (about 14 Mb/s mean bitrate) the controller trades bitrate for safety. It
cuts rebuffering by about 2.7 s per session, enough for a significant pooled QoE win, but gives up about
0.5 Mb/s, which P.1203 weighs heavily at these rates, and it loses the easiest scenario (L1). The medium
scenarios that never reached significance on dev (L3, L4) do win on test. The ML is not shown to beat the
best baseline under the registered criteria.

Audit note (2026-10-15). A later read-only audit of the learned-policy pipeline (LEDGER, PREREG3 audit note)
found that this repository's ML controllers, c9 included, planned with each segment's real (VBR) size from
the encode manifest, while the baselines used nominal bitrates (MPC plans download times as bitrate times
segment length); the simulator charges real sizes. A real player can read segment sizes from a manifest,
but here only the ML used them, so part of c9's pooled QoE and rebuffering gains may come from that
information rather than from forecasting. The PREREG2 primary endpoint failed either way. Under PREREG3,
candidates from P12 on use a parity feature set that carries no such information.

## Before the override (report of 2026-10-12, kept as written)

## Frozen design

| file | sha256 (from `PREREG.lock`) |
|---|---|
| PREREG.md | e49d63648de1fdc358033d9982f20468aa39e5a912b0a0e902e36210a4d3c894 |
| AMENDMENT_1.md | 95cc228c369a4e6a90488450b8b4620a5721a170e55a917cd7b490c94343be4b |
| common.py | 1e9bd37ecd30aeed12e2ece600760fda21380a9672b52941937755af527de359 |
| sealed_eval.py | f96df6756aed25ac7955c3a0d4836b02ec48c8f1db6a8eaffc77fe7b2c9ccaed |
| SPLITS.json | 5ed500f49864e7f1563b7f8f44d4f08fd439fd0608f24adf04f88299a1b52523 |

None of these files changed during the loop. Best baseline on dev (highest pool mean QoE, PREREG section 4):
tuned BOLA (target 6 s), pool mean QoE 3.985. Runner-up: tuned RobustMPC (horizon 3), 3.718.

## Test looks

None. `TEST_LOOKS.jsonl` is unchanged. alpha_look 0.0125 was never spent.

## Everything tried

Full dev evaluations use all 1014 dev windows and 5 seeds. Screens use 1 in 5 dev windows (203), forecaster
seed 0, against tuned BOLA on the same windows; a screen never decides a look.

| iter | idea | evidence | outcome |
|---|---|---|---|
| 1 | c1: v4 d18 recipe ow05_ff12 with the 5 train-only forecaster ensembles | full dev | pool QoE +0.432 (significant), 5/10 scenarios; P.1203 tie, switches not shown non-inferior; gate fail. Previous-best rows. |
| 2 | few-switch long smooth plans (h8s2, h10s2) | screen `fewswitch` | refuted: realized switches rise by about 2.4 per session over c1 (the per-plan cap does not bind a receding-horizon sequence), stalls and hard QoE worse |
| 3 | higher switch cost / up-switch hold (sw_w, up_hold, low_sw_w) | screen `switchcost` | falsified: no variant cut switches by 1.0 at a QoE cost of 0.05 or less; sw_w 3 or more collapses to the low rungs; low_sw_w 5 cuts 0.8 switches for free |
| 4 | fall back to BOLA when the ML is unsure | bound (oracle selector, feature AUC) | dropped: oracle ceiling is large (L9 from -0.21 to +0.54) but bandwidth features predict the better controller with AUC 0.66 to 0.67, below the 0.80 bar, even using the whole window |
| 5 | looser risk setting (alpha, clean_z, terminal_rel) | screen `risk` | falsified for P.1203 (best +0.005 over c1); alpha has no effect (the z caps bind); clean_z 2 is the best QoE seen (+0.044 over c1) |
| 6 | less post-stall conservatism (recover_buf, stall_z) | screen `poststall`, P.1203 ceiling bound | falsified (best +0.010 P.1203 over c1). Bound: a clairvoyant QoE-optimal schedule beats BOLA by +0.32 P.1203 and +2.4 QoE, so metric 2 is reachable in principle; the limit is forecast quality |
| 7 | concave quality term in the plan value (q_log_w, new) | screens `qlog`, `qlog2`; c2 full dev | supported for P.1203. c2 passes all of Amendment 1 on dev for the first time, but 5/10 scenarios and 0.057 QoE below c1 (not an improvement) |
| 8 | stall-onset cost / higher end-buffer value on c2 | screen `onset` | falsified: L3+L4+L9 gain over c2 at most +0.010 |
| 9 | CVaR blend of the forecast scenario weights (new) | screen `cvar` | falsified: stalls fall sharply (stalled share 0.32 to 0.14 to 0.22) and L9 improves, but medium L3/L4 and P.1203 get worse |

## The two full dev candidates (5-seed mean minus tuned BOLA)

| metric | c1 | c2 | Amendment 1 requirement |
|---|---|---|---|
| QoE, pool | +0.432 [+0.304, +0.588] pass | +0.375 [+0.256, +0.527] pass | PREREG gate |
| QoE, scenarios passed | 5/10 (fail L3 L4 L6 L7 L9) | 5/10 (fail L3 L4 L6 L7 L9) | all 10 |
| P.1203 (O46) | +0.009 [-0.009, +0.027] fail | +0.043 [+0.027, +0.060] pass | significant win |
| rebuffer s, pooled (lower better) | 0.86 s better, pass | 0.70 s better, pass | non-inferior, margin 0.60 s |
| rebuffer s, hard L6 to L10 | 2.65 s better, pass | 2.21 s better, pass | non-inferior, margin 1.35 s |
| bitrate Mb/s | +0.169, pass | +0.107, pass | non-inferior, margin 0.32 |
| switches per session (lower better) | +1.38, p_bh 0.10, fail | +1.02, p_bh 0.0003, pass | non-inferior, margin 1.64 |
| versus previous best (QoE) | reference | -0.057 [-0.115, -0.006] | p < 0.01 better |

Per-scenario QoE (c2): L1 +0.616, L2 +0.385, L3 +0.053, L4 +0.070, L5 +0.514, L6 +0.237, L7 +0.451,
L8 +1.013, L9 -0.167, L10 +1.865. Stalled share, longest stall and startup delay for every policy and seed
are in `dev_runs/final_tables.md`.

## Where the ML wins on dev, and where it structurally cannot

Wins (significant on dev for both full candidates): easy L1/L2 (more bitrate on stable links), L5, and the
hard L8/L10 tails, where the forecaster-driven planner cuts rebuffering by 2 to 7 s per session. Rebuffer
and bitrate are non-inferior or better pooled, and on hard levels together.

Losses or ties:
* **Medium L3/L4 (40% of dev windows, 1.5 to 5 Mb/s).** Effects of +0.05 to +0.12 QoE, never significant at
  alpha 0.01. Stall-free windows are small wins (about +0.12 to +0.15); windows with a stall are losses
  where the ML both stalls more and plays lower bitrate than BOLA (c2 L3: +0.15 s rebuffer, -0.12 Mb/s).
  Every planner lever tried (9 iterations, about 40 settings) moves bitrate and stall time against each
  other roughly one for one there. This matches v4's own finding (evidence/real10/v4/DEVELOPMENT.md d20):
  in this regime BOLA's buffer rule is about as good as this planner gets from causal signals.
* **Hard L9.** Negative in both candidates; the CVaR blend improves it but costs medium levels more.
* **P.1203 versus QoE.** On dev, P.1203 differences track bitrate (least squares over windows: +0.116 per
  Mb/s; rebuffer and switches near zero), while QoE prices stalls at mu 16. Settings that win P.1203 (c2)
  lose QoE in medium and hard scenarios, and the reverse.

Why this looks structural rather than a tuning gap: the clairvoyant QoE-optimal schedule beats BOLA by
+2.4 QoE and +0.32 P.1203 on the screen windows, so the objective allows a win; c1 captures about 18% of
that QoE headroom and almost none of the P.1203 headroom. The limit is the forecasts. The admissible
training data is fixed by PREREG at the 95 real10 train recordings, which are the data the current
forecasters already use and which hold little volatile 1.5 to 5 Mb/s mobile 4G. The one change that moved
this regime in v4 (d21, forecasters trained on half of the development pool) is inadmissible here.

## Observations recorded during the loop

* The dev pool holds 1014 windows but 939 distinct names: 75 Irish 5G driving windows enter twice (the v4
  pool and the eb0711a pool, identical traces), so those recordings carry double weight in dev scoring.
  This is frozen by the PREREG splits; nothing was dropped. It does not touch the test set.
* Code added (all train/dev side, unit tested, controller defaults unchanged): `screen.py` resumable per
  window; `dev_eval.py score` resumable in chunks (rows keyed by window position, so all 1014 are kept);
  `riskctl4.SessionConfig.q_log_w`; `riskctl.scenario_weights` with `cvar_w` and `cvar_beta`;
  `pipeline/bound_p1203.py`; `pipeline/final_tables.py`.

## What a next round could try (a new pre-registration, not this one)

* More admissible training data in the 1.5 to 5 Mb/s mobile regime, which is where the gap is. The
  Malaysian reserve (Mendeley 8vvn3k3hmz) is held back as the next test set per PREREG and must not be used
  for training.
* A forecaster trained for the planner's decision (loss weighted on the quantiles that bind the chance
  constraint) rather than pinball loss over all quantiles. This needs retraining 25 models and was not
  bound-checked here.
* Before any real-player claim, the browser campaign in Docker on the owner's Mac would still be required.
