# PREREG_R14 (DRAFT, not frozen): the r11c candidate against the R14 pool, in the simulator and the real browser

**Status: DRAFT, not frozen. This file registers nothing.** It was written 2026-11-03 on branch `claude/r14-fable` (HEAD
`c9041a26` when written) from the audit of record `pipeline/AUDIT_R14F.md`. It becomes binding only in the freeze commit,
the commit that writes `pipeline/R14.lock`, and that commit needs the owner's yes. Until then every decision below is a
**DRAFT decision**: a proposal with its evidence, which the owner may change before the freeze. No R14 week has been drawn,
no R14 look has been logged and no sealed row was opened to write it. Structure follows `PREREG_R13.md` (sections 0-6) plus
sections 7-8; the decision list is D1-D12 of `PIPELINE_R14.md` section 2.1. Finding ids (`fairness-1`, `F-metrics-1`, ...)
are those of `AUDIT_R14F.md` section 2.

**Sign convention** (`AUDIT_R14F.md` section 0, `claim13.py:40`, kept by `claim14.py`): a paired diff is ML minus comparator
for a higher-is-better metric (QoE, P.1203, SSIM, bitrate) and **comparator minus ML** for a lower-is-better metric
(rebuffer, stall count, longest stall, stalled share, startup). A positive diff always favours the ML.

The freeze is refused while `python3 pipeline/prereg14_check.py pipeline/PREREG_R14.md --freeze` reports anything: an open
decision marker, a missing D1-D12 row, a section-8 constant that differs from `gate_r14.py` / `claim14.py`, or
`DRAFT = True` in the gate.

## Decision register (D1-D12)

| # | DRAFT decision | evidence (AUDIT_R14F ids) | owner's yes needed for |
|---|---|---|---|
| D1 | candidate r11c (`p11_specs/cand_r11c.json`, sha256 `12e335a7...8868`), unless R14F-dev-2 meets its committed rule | F-planner-1, F-planner-8; LEDGER:406 (R14F-dev-2) | the freeze itself |
| D2 | pool = R13's six + TTP-MPC + three stall-conservative fixed specs (10 comparators) | fairness-4, F-fairness-4, fairness-1, F-fairness-2 | the pool |
| D3 | vs the three conservative specs: QoE superiority, stall NI (`NI_STALL`); vs the other seven: superiority on QoE and the five stall metrics | fairness-1, F-statistics-5, F-statistics-6, rp13risk-3 | the NI form and the margins |
| D4 | rule A1 = the study's own rule; dash.js-rule arms simulator-only descriptive secondaries | fairness-2, F-fairness-6, F-fairness-3 | (none beyond the freeze) |
| D5 | primary list per comparator: QoE + 5 stall metrics (superiority or, vs the conservative specs, stall NI) + startup, bitrate, mean SSIM dB (NI); P.1203 not primary | rp13risk-1, F-rp13risk-1, F-rp13risk-2, F-metrics-1, F-fairness-1 | the P.1203 claim form |
| D6 | descriptive arms from R14F-dev-1 as contrasts with CIs; sb_bba only; a1_fugu_bc descriptive; no browser ablation unless funded | planner-1, F-planner-3, F-planner-6, F-planner-7, F-rp13risk-4, fairness-6, fairness-3 | funding the browser pilots |
| D7 | P.1203 (mode 0, video-only, audio fixed at MOS 5) secondary under three inputs, CIs, no pass/fail (`PRIMARY_P1203 = None`) | F-metrics-1, F-metrics-2, F-metrics-3, F-metrics-4, metrics-2, metrics-4 | the P.1203 claim form |
| D8 | recording-clustered paired bootstrap, B = 10,000, one-sided, intersection-union, alpha 0.05, seeds 14050 / 14051, sign-flip p co-reported | statistics-2, statistics-5, statistics-4 | B |
| D9 | confirm14 1500 -> test14 3000 -> rp14 6000, one fixed-size look each, power table | statistics-1, F-statistics-6 | (none beyond the freeze) |
| D10 | M = 50, coordinator plays machine 0, owner `(i // 5) % 50`, SEGMENT 60, PUSH_EVERY 3000, 8 lanes, ORDER_SEED 14052 | F-statistics-1, F-leakage-2, F-operations-1, F-operations-2, F-operations-5, operations-1, operations-6 | the coordinator role |
| D11 | 3 window retries with backoff; machine-level failures replay unseen; MAX_EXCLUDED 30; tipping-point sensitivity; lost-segment rule with MIN_ANALYSED 4800 and SEGMENT_DEADLINE_H 18 / 30 h (changed after the phase B review, 2026-11-03) | statistics-8, F-statistics-2, F-statistics-3, F-statistics-4, F-operations-3, F-operations-5, F-rp13risk-6, phase B review H2 and M1 | MIN_ANALYSED, SEGMENT_DEADLINE_H |
| D12 | standing rules, amendment binding, lock contents, S11 closed, R13.lock base, disclosure list | F-leakage-1, leakage-1, leakage-2, leakage-5, F-leakage-3..7, statistics-3 | (none beyond the freeze) |

## 0. Why

R13 left one registered test open at the start of R14 and it is now closed: RP13, the R13 browser test, has its committed final
analysis (`TEST_LOOKS.jsonl` last line, `LEDGER.jsonl:405`, `p13_runs/sealed_rp13/final.json`): **FAIL, 58 of 60** on 4900
windows of 2023-12-01..07 under Amendment RP13-2 (second seed also FAIL 58 of 60). The two failed tests were P.1203 vs BBA
(diff +0.0032, 95% CI [-0.0044, 0.0108], p 0.209: the ML ahead by 0.0032 MOS, a coin flip) and stall count vs RobustMPC
(diff +0.0033, 95% CI [-0.0010, 0.0075], p 0.074: by the sign convention above the ML stalls 0.0033 times per window **less**
than RobustMPC; `LEDGER.jsonl:405`'s wording "against the ML" is a wording error, AUDIT_R14F section 0). The simulator replay of
the same windows passed 60 of 60 and is not decisive. The re-audit (`AUDIT_R14F.md`, 98 findings, each judged by two
verifiers) found that both failures were forecast (rp13risk-1, rp13risk-3), that the registered P.1203 test has no robust
form (F-metrics-1, F-rp13risk-1, F-rp13risk-2), that the comparators sat at QoE-max settings, not their strongest stall
settings (fairness-1), that TTP-MPC was out of the pool (fairness-4), and that the drafts lacked rules RP13 needed (missing
machines, repeated window failures, amendment binding). R14 therefore changes the protocol (pool, test forms, P.1203's
role, failure rules, layout), not the direction of the claim: the ML is claimed to beat each comparator on linear QoE and on
stalls without losing startup, bitrate or SSIM.

The owner's requirement is unchanged from `PREREG_R13.md` section 0: one clean winning algorithm, approved by long tests
against a professional pool that includes the real Fugu, in a trace-driven simulator and in a real browser.

**Open for the owner** (each must be answered before the freeze; the draft values below stand until then):
1. D5/D7: P.1203 out of the primary family (this draft), or the registered 4K input as NI with an externally justified margin
   (`PRIMARY_P1203 = ('ni', m)`), or superiority (`'sup'`, which repeats the RP13 failure mode).
2. D3: the stall claim form against the conservative specs (NI with `NI_STALL`, this draft; or a Pareto/descriptive claim) and
   the margin values, which were set after D1.
3. D2: the pool, in particular TTP-MPC in it and the three conservative specs as separate comparators.
4. D6: fund the browser pilots (ablation pilot and full-pool pilot, about 10-12 h of an 8-lane non-coordinator machine), or
   register "no browser ablation; simulator decomposition only".
5. D10: the coordinator plays machine 0 (owner's layout of 2026-11-03, this draft) with the m0 keeper-restore path.
6. D8: B = 10,000 (this draft, `common.BOOT`, locked) or 100,000 through a chunked bootstrap.
7. D11: MIN_ANALYSED = 4800 and SEGMENT_DEADLINE_H = (18, 30) h.
8. D9: whether a near-tie comparator should be primary at 12,000 windows (this draft: no; 6000).
9. Section 4: the draw seed in `draw_r14.py` (`SEED = None` today), committed before the draw.
10. The report title "under rule A1" (fairness-5).

## 1. Candidate

**DRAFT decision (D1), evidence: F-planner-8, F-planner-1, LEDGER:404-406.** The candidate is **r11c**, unchanged from R13:
`pipeline/p11_specs/cand_r11c.json`, sha256 `12e335a706aa8abc43acd984cded33955889279af8a42e1b901a6625244d8868` (computed
2026-11-03 with `sha256sum`; equals `R13.lock:158` and the RP13 result line's `candidate_file_sha256`). Five seeds `ml_s0`..`ml_s4`
(`cand13.specs("r11c")`). Model files it loads (per the `PIPELINE_R14.md` header; sha256 computed 2026-11-03):

| file | sha256 |
|---|---|
| `p9_models/abandon9c_s0.pt` .. `s4.pt` (trigger) | `9460f065d5dc172b...`, `f60447df0ca6329c...`, `83075defe182036d...`, `eaaf35bf8ce1bb80...`, `817fa66fcf1afb5a...` |
| `p10_models/stall10_s0.pt` .. `s4.pt` (stall classifier) | `0188940bdafeeb59...`, `fd669fe12eaf43d9...`, `010c3c264440e7b4...`, `caf83d04066f1465...`, `ec23db1fdb996bd3...` |
| `p8_models/rc8_g8c_s0.pt` .. `s4.pt` (planner) | `8c0ea8685a0e18a3...`, `82817bbbc148e5e0...`, `f981a25fd5a962f9...`, `2c1815f33f834eba...`, `2e021cc7b8618536...` |
| `p8_models/ttp8_parity_s5.npz` .. `s9.npz` (TTP) | `76c96f61ff21e674...`, `df9e807a10529682...`, `24ad7915eda49826...`, `ecffca1c65535277...`, `b306d130a9cbecdf...` |

The full hashes are written by `lock_r14.py write` into `R14.lock` at the freeze; all of these files are already in `R13.lock`.
The same frozen candidate plays the simulator looks and the browser test.

Why r11c: no successor passed its own committed gate (D2's `selection.json` has feasible []; its rule F2 was committed before
the run, so it is not relaxed post hoc, F-planner-1). Disclosed: the max_up and refetch rejections exist only in the LEDGER
(F-planner-8). **R14F-dev-2 is running** (`LEDGER.jsonl:406`, hypothesis committed 2026-11-03T15:11:54Z, rule written before
the run): four r11c variants (v_thr20, v_pers2, v_sw32, v_sp15) on 1500 rp9 windows with a disjoint trainsel confirmation. A
variant replaces r11c **only if it meets that committed rule** (A1 no lost primary test in any unit vs any of the 10
comparators; A2 stall z vs cons_robustmpc_h8 +0.5 and QoE z vs a1_ttp_mpc at most -0.25; A3 abandons at most 1.10 x r11c's; A4
A1 again on trainsel 1000). If one does, this section is replaced before the freeze with the variant's spec path, hashes and
the `dev_result` lines; if none does, the sentence "r11c stays the candidate because no fix was accepted" stands.

## 2. Pool, comparators and players

- **Pool. DRAFT decision (D2), evidence: fairness-4, F-fairness-4, fairness-1, F-fairness-2.** Ten comparators, labels as
  `claim14.comparators()`: R13's six (`fugu`, `bba`, `mpc`, `robustmpc`, `bola`, `pensieve_puffer`; `specs13.POOL`), plus
  `ttp_mpc` (PREREG9's frozen `ttp_mpc_p4|h5|mu16|lowest`, the closest linear-QoE competitor: D1 QoE diff +0.079), plus three
  stall-conservative fixed specs (`from_findings14.CONSERVATIVE`): `cons_robustmpc_h8` = `robustmpc|h8|mu16|own`,
  `cons_mpc_h8` = `mpc|h8|mu24|lowest`, `cons_bola_bt12` = `bola|bt12|lowest`. The harness `realplayer14/control.py`
  `COMPARATORS` must equal `claim14.COMPARATORS`; the gate refuses otherwise. **Disclosed (F-fairness-2):** the conservative
  points were chosen after the r9i development numbers were seen, and the same pre-stated rule (lowest stalled share within
  1.0 QoE of the QoE-max point) re-applied under physics v5 picks other points (`robustmpc|h8|mu24|lowest`,
  `mpc|h8|mu32|lowest`). They are registered as fixed specs, not as "the comparator's best".
- **Abandonment. DRAFT decision (D4), evidence: fairness-2, F-fairness-6, F-fairness-3.** Every comparator plays with rule A1.
  A1 is **the study's own rule, not dash.js's**, and is described so in every table and in the report title ("under rule A1").
  The dash.js-rule arms (`dj_*`) are **simulator-only descriptive secondaries**, labelled "dash.js's rule in a 15 s-buffer
  player"; they are not played in the browser (no page variant or parity test exists, F-fairness-3). Disclosed from D1:
  under the dash.js rule the ML passes none of the 5 stall tests vs dj_robustmpc and dj_bola (fairness-2).
- **Simulator:** physics v5 (fill 0.5), Fugu on the trace-estimated TCP_INFO (`fugu13.SimTCP`), as R13.
- **Browser:** `realplayer14` (R13's harness plus the R14 operations fixes), Chromium 141.0.7390.37 pinned by sha256
  `85918a9937192b78da8edb51c38a7af4920ac6bd9ba19939ecb0bb724d5a1a95` (`keeper_r14.sh` `CHROME_SHA`), mahimahi f1346c3, the
  locked media.

## 3. Claim (`claim14.py`)

**DRAFT; rewritten 2026-11-03 for the owner's decision of 20:10Z (`DECISIONS.md`, T3) and the addendum of 20:34Z. The numbers
below are from D3 and RP13 and change when T2's comparator margins replace D3's.** The pool is whatever `claim14.comparators()`
returns (10 names today, K = 10; T2 is redesigning it); nothing below names a comparator except as a worked example.

**Primary tests (superiority only).** Linear QoE (`qoe_lin`) and rebuffer time (`rebuffer_s`) against EACH comparator of the
registered pool: 2K one-sided superiority tests (20 today), **Holm-corrected at familywise alpha 0.05** (`claim14.holm`,
`claim14.PRIMARY_METRICS`, `MULTIPLICITY = holm`). Each test carries its bootstrap p, its Holm-adjusted p and `pass` = Holm
rejection with a positive estimate. The non-inferiority machinery (`NI`, `NI_STALL`, `NI_OVERRIDES`) stays in the code and
is out of the decision. **Secondary tests** (`claim14.SECONDARY_TESTS`): rebuffer ratio, stall count, longest stall, stalled
share, P.1203, startup, bitrate, mean SSIM dB: the same bootstrap and the same output (diff, 95% CI, p, sign-flip p), reported
for every comparator, **never part of pass/fail** (startup, bitrate, SSIM keep their R13 margins and the stall metrics their
`NI_STALL` margins against the conservative specs as reporting forms; P.1203 is superiority, `PRIMARY_P1203 = None`). CI-only
secondaries: SSIM-QoE, SSIM variation, P.1203 under the 1080p inputs. Disclosed: the choice of the primary family was made after D1/D3
and after RP13's result; the old 9-test family with stall NI tests (D3/D5 of the register) is superseded.

**Statistic.** One-sided recording-clustered paired bootstrap (`common.clustered_bootstrap`, B = 10,000), alpha 0.05,
seeds 14050 (decides) / 14051 (reported), 95% CIs labelled, p at the bootstrap floor shown as "p < 1/10001", sign-flip p
co-reported, not decisive.

**Units and the pass rule.** Simulator looks (confirm14, test14): units = the 5-seed mean and each seed; per unit Holm over the 2K
tests. A simulator look PASSES iff **(i) the 5-seed-mean unit rejects all 2K primary tests after Holm AND (ii) the per-seed rule
`PER_SEED_RULE = direction`: every one of the five seed units has a positive estimate (ML better) on every primary test.** Why
direction and not "every seed passes Holm": the mean unit carries the significance; a seed rule that demands significance per seed
has joint power 0.29 at 1500 windows and 0.64 at 3000 against 0.53 / 0.88 for the mean unit alone (table below), while the direction
rule costs nothing (0.52 / 0.88). 'holm' and 'none' remain selectable (`claim14.sim_target(per_seed_rule=...)`) and are the owner's
alternatives. Browser look (rp14): the ML slot (window i plays seed `i % 5`) against each comparator, one analysis, PASS iff all 2K
primary tests are rejected after Holm; no seed unit exists in the browser. Looks run in order confirm14 -> test14 -> rp14, each on a new week,
each gating the next; no alpha is spent across looks (each is its own pass/fail on fresh data); the chain probability is the product of the look powers.

**Shrinkage (RP13, burned; `pipeline/r14/results_power/shrinkage_rp13.md`).** For the same 4900 windows RP13 has the browser (`real`) and
simulator (`sim`) metrics of the ML slot and six comparators. shrink = mean real diff / mean sim diff (positive = ML better), 95% CI over 10,000
recording-clusters resamples (`pipeline/r14/power14.py`; rows `pipeline/p13_runs/sealed_rp13/rows_final.jsonl`, clusters = `common.recording_of`, as `claim13.tests`):

| comparator | qoe_lin shrink [95% CI] | rebuffer_s shrink [95% CI] | rebuffer_s SE ratio real/sim |
|---|---|---|---|
| fugu | 1.01 [1.01, 1.01] | 1.21 [0.97, 1.59] | 0.85 |
| bba | 1.01 [0.99, 1.04] | 1.01 [0.86, 1.25] | 0.78 |
| mpc | 3.00 [2.84, 3.18] | 1.07 [0.93, 1.23] | 0.92 |
| robustmpc | 2.23 [2.15, 2.31] | 0.83 [0.22, 1.62] | 1.22 |
| bola | 1.58 [1.53, 1.62] | 1.15 [0.74, 1.71] | 1.26 |
| pensieve_puffer | 1.31 [1.24, 1.38] | 0.80 [0.68, 0.93] | 0.71 |

Shrinkage above 1 (the browser favours the ML more than the simulator does, mostly on QoE vs the MPC family) is **not credited** (the power uses min(shrink, 1)); the rebuffer_s shrinkages are noisy because the simulator differences are tiny
(RobustMPC: CI 0.2 to 1.6). For `ttp_mpc` and `cons_mpc_h8` the `mpc` shrinkage is used, `cons_robustmpc_h8` uses `robustmpc`, `cons_bola_bt12` uses `bola`.

**Power (`pipeline/r14/results_power/power_r14.md`).** Dev margins: D3 (`results_comparator_hardening/full/rows_rp9.tgz`: 2500 rp9 windows, r11c 5 seeds vs every arm; ttp_mpc = `ttpmpc_a1`).
Browser effect = D3 diff x min(shrink, 1); browser SE = D3 recording-clustered SE of the single-seed-per-window difference x RP13 real/sim SE ratio x sqrt(2500/n)
(ICC assumption: the design effect of the reference sample is held fixed as n grows). Point estimates are taken as truth. Per-test power at Holm's smallest threshold alpha/2K = 0.0025; joint power by Monte Carlo (200,000 draws
from the clustered covariance, actual Holm step-down).

| weakest tests (today's pool) | D3 diff | shrink used | power n=3000 | n=4800 | n=6000 | n for 90% (alpha/20) | n for 90% at alpha 0.05 |
|---|---|---|---|---|---|---|---|
| cons_robustmpc_h8 rebuffer_s | +0.0198 | 0.83 | 0.281 | 0.503 | 0.633 | 10,122 | 5,185 |
| cons_bola_bt12 rebuffer_s | +0.0150 | 1.00 | 0.354 | 0.606 | 0.737 | 8,474 | 4,341 |
| robustmpc rebuffer_s | +0.0221 | 0.83 | 0.527 | 0.797 | 0.896 | 6,067 | 3,108 |
| bola rebuffer_s | +0.0231 | 1.00 | 0.571 | 0.834 | 0.921 | 5,628 | 2,883 |
| the other 16 tests | | | >= 0.999 | 1.000 | 1.000 | <= 1,428 | <= 732 |

Joint power of the browser look (all 20 reject, Holm): n=3000 0.609, n=4800 0.830, n=6000 **0.908**; without the three `cons_*` specs 0.840 / 0.965 / 0.988; with the LOWER 95% limit of the shrinkage (RP13's rebuffer_s evidence is thin) only 0.134 at 6000.
Simulator looks (D3 effect, no shrinkage): joint power of the mean unit 0.526 at confirm14's 1500 and 0.879 at test14's 3000; mean unit + direction rule 0.524 / 0.878; with per-seed Holm 0.295 / 0.637; without the cons_* specs (mean + direction) 0.747 / 0.976.
Probability that all three looks pass (mean + direction at 1500 and 3000, then the browser): 0.42 at rp14 n = 6000 (0.72 without cons_*).

**Sample size and the 8-hour cap (owner's addendum, binding).** Target: 90% power. N is the power-needed size CAPPED so that the browser look fits in about 8 hours on 50 machines. Cost: a window plays 1 ML slot (seed i mod 5) + K comparator slots = K+1 slots
(the drafted gate design; the addendum's "5 ML seeds + K" would be K+5 slots and is not what the gate plays). Lane-time per slot-window = 6.7 h x 3600 x 8 lanes / (120 windows x 7 slots) = **230 s** (RP13's ~6.7 h for 120 windows x 7 slots;
`audit_operations.md` section 7.3 plans ~5.5 h for 100 windows, the same 226 s; the RP13 browser logs, `shards/m*.logs.jsonl.gz` field `t_end`, give a median playback of 183 s per slot over 34,300 sessions, the other ~45 s is init, teardown and lane waiting).
W(K) = floor(8 h x 3600 x 8 / (230 s x (K+1))) windows per machine, N = 50 x W rounded down to a multiple of 250 (equal seeds per machine under `(i // 5) % 50`):

| K | slots / window | windows / machine | N | weakest primary test | its power at alpha/2K (at alpha 0.05) | joint power (Holm MC) | joint, pess. shrinkage |
|---|---|---|---|---|---|---|---|
| 10 | 11 | 91 | 4,500 | cons_robustmpc_h8 rebuffer_s | 0.47 (0.86) | 0.804 | 0.107 |
| 9 | 10 | 100 | 5,000 | cons_robustmpc_h8 rebuffer_s | 0.54 (0.89) | 0.878 | 0.117 |
| 8 | 9 | 111 | 5,500 | cons_robustmpc_h8 rebuffer_s | 0.61 (0.91) | 0.907 | 0.127 |
| 7 | 8 | 125 | 6,250 | robustmpc rebuffer_s | 0.93 (0.99) | 0.990 | 0.288 |
| 6 | 7 | 143 | 7,000 | robustmpc rebuffer_s | 0.96 (1.00) | 0.995 | 0.311 |
| 5 | 6 | 167 | 8,250 | robustmpc rebuffer_s | 0.99 (1.00) | 0.999 | 0.345 |
| 4 | 5 | 200 | 10,000 | robustmpc rebuffer_s | 1.00 (1.00) | 1.000 | 0.393 |

Reading: **at today's K = 10 the cap gives N = 4,500 and joint power 0.80; the weakest test (rebuffer_s vs `cons_robustmpc_h8`) has 0.47 at its worst-case Holm level and 0.86 once the other tests have rejected.** 90% joint power needs N about 6,000 (7 hours more than the cap allows for K = 10) or K <= 8 (N = 5,500, 0.907). The cap is binding on K = 10. Fewer upstream comparators qualify -> fewer slots -> larger N and more power (K = 7: 6,250, 0.99).
**DRAFT status of N:** (a) the pool (K) is T2's output and N follows from it by the table; (b) the gate still carries RP_WINDOWS = 6000 / SIM_WEEKS and `claim14.RP_WINDOWS = 6000`, `MIN_ANALYSED = 4800` (> 4,500!): the constants of section 8 are **not** changed here and must be set together with `gate_r14.py` once K is known (`claim14.MIN_ANALYSED` must be below N); (c) simulator looks: a joint power of 0.53 at confirm14's 1500 is low for a look that gates the others; 3,500 windows would give 90% (2,500 without cons_*), simulator time is cheap, so the owner may raise confirm14/test14.

**Failed windows, lost segments (unchanged from the earlier draft; DRAFT).** At most `MAX_EXCLUDED` = 30 windows that failed after the registered retries leave every slot, are listed with a per-slot failure table; `claim14.tipping_point` reports how many ML-worst-played imputations (replacing the degenerate 1200 s failure imputation) flip each primary test, with Holm re-run at each k. The lost-segment rule, `MIN_ANALYSED` and the seed-balance rule are `claim14.LOST_MACHINE_RULE`.

**P.1203 (secondary).** Not primary (`PRIMARY_P1203 = None`): RP13 lost it with the ML ahead (+0.0032, p 0.209); the study-ladder input is blind above 6 Mb/s. Reported as a secondary under three inputs (`p1203` registered 4K input, `p1203_14`, `p1203_1080`) with 95% CIs under both seeds; metric named "ITU-T P.1203 mode 0, video-only, audio fixed at MOS 5"; encoding modelled as h264 at 30 fps with nominal ladder bitrates and the window cut treated as the session end (decided after D1 and RP13's result).

**Secondary descriptive arms (D6) and browser ablation: unchanged from the earlier draft** (R14F-dev-1 contrasts with CIs and no pass/fail; `sb_bba` only; "no browser ablation; simulator decomposition only" unless the owner funds the pilots).

## 4. Data (`draw_r14.py`)

Three weeks drawn after the lock, from the never-read months only; file metadata only. `draw_r14.py` rebuilds the excluded
list from the repository on every run. Run on 2026-11-03 (HEAD `c9041a26`, metadata only, no network):
`cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml python3 ../pipeline/draw_r14.py --list-excluded` printed: universe 2022-01..2024-12,
36 months; **22 excluded, 14 never read** (2022-05 2022-08 2022-10 2022-12 2023-04 2023-06 2023-07 2024-02 2024-03 2024-05
2024-09 2024-10 2024-11 2024-12); sha256 of the excluded list `63757e788cffd372` (the 16-hex prefix the tool prints; full
value `63757e788cffd372ff553e940fc6b26c9a7ee2832a710a020a06bf7cac0027b7`, recomputed from the printed list with the tool's own
formula `sha256(json.dumps(sorted(excluded)))`). The excluded months include 2023-02 (test13), 2023-11 (confirm13), 2023-12
(rp13), 2024-04 (rp10), 2024-07 (rp9) and 2024-08 (s11, burned). The list is re-run and re-pasted in the freeze commit.

The first three complete months in the shuffled order give `confirm14` (1500 windows), `test14` (3000) and `rp14` (6000 in the draft constants). **DRAFT, owner's addendum 20:34Z:** the size of `rp14` is N(K) of section 3, the power-needed size capped so that the browser look fits in about 8 hours on 50 machines (K = 10: N = 4,500 = 90 windows per machine, joint power 0.80; K = 7: 6,250, 0.99); it is fixed when T2's pool is known, together with `gate_r14.py` RP_WINDOWS and `claim14.RP_WINDOWS` / `MIN_ANALYSED`.
**Draw seed:** `draw_r14.SEED` is `None` today; a seed is set in `draw_r14.py` and committed **before** the draw, with the
owner's yes (the draw refuses without it). Windows in hash order (PREREG4's trace rule, `puffer6`). Only `gate_r14.py` builds
or reads them.

## 5. Execution (`gate_r14.py`)

- **Looks. DRAFT decision (D9), evidence: statistics-1, F-statistics-6.** `sim confirm14` (1500 windows), then `sim test14`
  (3000) only after a committed confirm14 PASS, then the browser look `rp14` (6000). One fixed-size look each; no interim
  look, no early stopping. Each look is logged (once) and committed before it runs, played once, scored and committed at once,
  bound to the lock hash and the constants.
- **Browser layout. DRAFT decision (D10), evidence: F-statistics-1, F-leakage-2, F-operations-1, F-operations-2,
  F-operations-5, operations-1, operations-6.** M = 50 machines: **the coordinator plays machine 0** and 49 Haiku worker
  sessions play K = 1..49. Window i is played by machine `owner(i) = (i // 5) % 50`, so every machine plays all five ML seeds:
  120 windows per machine, 24 per machine-seed cell. Two segments of SEGMENT = 60 windows per machine (PUSH_EVERY = 3000; 12
  per machine-seed per segment), 8 lanes per machine, play order ORDER_SEED 14052. Each segment's rows, player logs,
  `interruptions.log` and `heartbeat` are pushed to `p14_runs/sealed_rp14/shards/mK.*`. Every slot of a window is played back
  to back on one machine, so every paired difference is within-machine. A window in flight at an interruption replays from
  scratch. Chromium pinned by sha256 (`keeper_r14.sh` `CHROME_SHA`; operations-6: the harness stages only the pinned build and sha256-checks the RAM copy it plays, refusing on a mismatch (realplayer14/harness.py, TESTS.md); the hash is recorded with each shard), mahimahi f1346c3, the locked media.
  The coordinator runs nothing CPU-heavy while it plays (no development job, a /proc guard) and keeps a run_in_background wait
  armed; machine 0 has the keeper-restore path `rp14_m0_restore.sh`.
- **Launch protocol** (`launch_checklist_r14.md`): archive every other session first; create the workers in batches of 10
  (5 batches, the last of 9), K = 1..49 in order; any session still pending or classifier-blocked 15 minutes after its batch is
  archived and recreated (same K, same prompt, once); the opening prompt holds the whole brief and peer messages are one-line
  status only; each worker is archived as it finishes. The launch line `launch <ISO utc>` in `coordinator.log` starts the
  lost-machine clock.
- **Failed windows. DRAFT decision (D11), evidence: statistics-8, F-statistics-3, F-statistics-4, F-operations-3.** A window
  that fails is retried 3 times with backoff. **Machine-level failure classes** (`quiet_hang`, `conn_refused`,
  `decider_dead`) stop the shard instead of writing a failed row, so its windows replay unseen after the machine is restored.
  *Changed after the phase B review (M1), 2026-11-03:* `timeout` (a session that kept reporting but hit the hard limit) is a
  **window-level** class (a failed row after the retries), because replaying it unseen would censor the worst draws of the
  slot that stalls most; a sick machine is caught instead by an **escalation**: two or more lanes recording any failure within
  10 minutes (`lane_failures.log`, lines since the shard started) stop the shard.
  A **window-level failure** that survives the retries produces a failed row holding every attempt's slot and class. A failed
  window **leaves every slot** (ML and every comparator) and is listed; at most `MAX_EXCLUDED` = 30 windows (0.5% of 6000);
  more is no analysis without an amendment. Sensitivity (reported next to the decision, not decisive): a **tipping-point
  report** (`claim14.tipping_point`: how many ML-worst-played imputations of the failed windows flip each passing primary
  test) and a **failure-by-slot table** (windows, tries, classes per slot); if failures concentrate in the ML slot (above its
  share and at least 3) that is stated beside the decision (`final.json` `failures.ml_concentration`, implemented after the phase B review, L9).
- **Lost segments. DRAFT decision (D11), evidence: F-statistics-2, F-rp13risk-6, F-operations-5, phase B review H2. Changed after
  the review, 2026-11-03** (the first draft excluded only machines with no pushed row and left a machine that had pushed segment
  1 and was then lost with 60 unpushed windows that neither waited nor could be scored: 60 > MAX_EXCLUDED). Outcome-blind,
  count-based and written before the draw (`claim14.LOST_MACHINE_RULE`, `claim14.exclude_lost`): take-over first (a replacement
  session for the same K pulls, restores its pushed rows and replays only unpushed windows); `SEGMENT_DEADLINE_H` = (18, 30)
  hours after the launch line are the times by which segment 1 and segment 2 of EVERY machine must be on origin/main. A
  (machine, segment) window set that is not there when its deadline has passed is **excluded whole** (60 windows, 12 per ML
  seed, so the seeds stay balanced) and listed in `final.json` under `lost_segments`; the machine's other segment is kept. A
  machine that lost both segments is a lost machine (`lost_machines`). The analysed n must be at least `MIN_ANALYSED` = 4800
  windows; fewer is no analysis. `MAX_EXCLUDED` counts failed windows only. The final analysis runs once, when every
  non-excluded window is accounted for (pushed or failed); before a segment's deadline it still waits for that segment. A
  segment that is on origin when the final runs is kept, whenever it was pushed. The final is run by the poller in a separate
  worktree and never pulls into the playing clone.
- **Operations:** setup `rp14_machine_setup.sh`, keeper `keeper_r14.sh K` (before every shard start: HEAD must contain the LAUNCH commit of pipeline/p14_runs/rp14_ops/LAUNCH (`git merge-base --is-ancestor`) and `lock_r14.py check` must print OK, else 'restart refused: HEAD does not contain LAUNCH' / 'lock_r14 check failed' / 'R14.lock is missing'; changed after the phase B review (H1), 2026-11-03; self-tested, TESTS.md), kill `rp14_kill.py`,
  machine-0 restore `rp14_m0_restore.sh`, status `rp14_status.sh`, final poller `rp14_final_poller.sh` (writes only
  `coordinator.log`), worker instructions `RP14_WORKER.md`, launch checklist `launch_checklist_r14.md`. None changes a
  registered quantity. Each shard carries an environment record (pip freeze hash, Python version, Chromium hash).

## 6. Rules

**DRAFT decision (D12), evidence: F-leakage-1, leakage-1, leakage-2, F-leakage-3, F-leakage-4, F-leakage-5, F-leakage-6,
F-leakage-7, leakage-5, statistics-3.**
- No row is inspected before its analysis; no look is rerun; no claim is changed after any result.
- Locked files are never edited: `python3 pipeline/lock_r14.py check` (which includes the import-graph test and prints an
  environment WARNING when the environment differs from the lock's record) must print OK before every look. The lock covers
  the R14 modules, their import closure (incl. `abr_v2/src/abr`), `video_sizes.json`, the harness directory, the ops scripts and
  `RP14_WORKER.md`, with a justified dynamic-import exemption. The RP13-2 `R13.lock` (sha256
  `5906ef80217aad1ccab19c852d9de428f0f066a3480a227c9d10c34b868316c4`) is part of the locked base.
- Every deviation is an amendment (`AMENDMENT_RP14_n.md`) written and committed **before it takes effect**, with a LEDGER
  `amendment` event and, for a constant, a committed `amendment` line in `TEST_LOOKS.jsonl` naming the new values and the lock
  hash.
- A gate run is valid only if its constants equal those of the latest committed amendment (else the look's) and the lock hash
  matches; the gate refuses an abandoned look; the gate restarts itself after a pull that changes its own file; the keeper
  checks that HEAD contains LAUNCH and that the lock check passes before every start (built and self-tested, section 5), and
  the gate exits 4 after a pull that changes ANY file of the locked set (phase B review H3).
- **S11 is declared closed:** burned (2024-08), never run; an abandoned line is in the record (`LEDGER.jsonl:382`).
- Each shard records its environment (pip freeze hash, Python version, Chromium hash).
- Failures are reported honestly in the LEDGER and in the report.

## 7. What this registration does not claim (limits the report must carry)

From `AUDIT_R14F.md` section 4 D12 "Limits to disclose":
- A1 is the study's rule, not dash.js's; the claim is "under rule A1" and the report title says so; the dash.js exemption that
  never fires is disclosed.
- Pensieve is an A2C re-implementation (Pensieve-Puffer), not the original; the BOLA wording follows the implementation.
- Fugu's TTP bias (immaterial on D1: `a1_fugu_bc` is reported).
- The stall-conservative points were chosen after r9i numbers were seen; the rule re-applied under v5 picks other points; the
  NI stall margins were set after D1.
- RP10's early-stop caveat, with the corrected figure of about 0.0235 s.
- Superiority and non-inferiority are counted separately.
- The P.1203 decision timeline: made after D1 and after RP13; h264/30 fps and nominal bitrates; the window cut treated as the
  session end.
- The physics label of every simulator column.
- RP13-2's seed weights and the per-seed machine confounding of RP13.
- R13 development and pilot figures that exist only in the LEDGER.
- The comparators' unexplained simulator-to-browser gap.
- Pre-run P(pass) of the thin tests, as estimated by the audit: BBA P.1203 (registered input) about 0.64; BBA SSIM NI about
  0.80; RobustMPC stall count 0.85-0.87.
- "No browser ablation; simulator decomposition only", if pilot14 is not played.
- The design used committed look summaries of test13, confirm13, rp10 and rp9 only, never sealed rows; R14 development data is
  rp9, dev6, devcheck and train6; the draw excludes 22 months and 14 remain never read (excluded-list sha256 `63757e788cffd372`).
- Report corrections: qualify `FINAL_REPORT_2026.md:106` (planner-2); title "under rule A1" (fairness-5); a LEDGER correction
  for `LEDGER.jsonl:401` (F-planner-2); a correction of `LEDGER.jsonl:405`'s "against the ML" wording (section 0).

## 8. Constants (checked against the code by `prereg14_check.py`)

Gate values (`gate_r14.py`, DRAFT): MACHINES 50, PUSH_EVERY 3000, SEGMENT = PUSH_EVERY // MACHINES = 60, ORDER_SEED 14052,
SEGMENT_DEADLINE_H (18, 30), LANES 8, RP_WINDOWS 6000, SIM_WEEKS confirm14 1500 / test14 3000, CAND_NAME r11c, DRAFT True. Claim values
(`claim14.py`, DRAFT): SEED_DECIDE 14050, SEED_REPORT 14051, ALPHA 0.05, CI_LEVEL 0.95, B = `common.BOOT` 10,000, PRIMARY_METRICS, MULTIPLICITY, PER_SEED_RULE, SECONDARY_TESTS (section 3). `ni_*` constants are the secondary non-inferiority margins (reporting only). `rp_windows` stays the gate's 6000 until N(K) is fixed (section 3).

```
PREREG_CONSTANTS
machines = 50
push_every = 3000
order_seed = 14052
lanes = 8
rp_windows = 6000
confirm_windows = 1500
test_windows = 3000
bootstrap_seed_decide = 14050
bootstrap_seed_report = 14051
alpha = 0.05
candidate = r11c
pool = fugu,bba,mpc,robustmpc,bola,pensieve_puffer,ttp_mpc,cons_robustmpc_h8,cons_mpc_h8,cons_bola_bt12
primary_p1203 = none
max_excluded = 30
min_analysed = 4800
ni_stall_rebuffer_s = 0.02
ni_stall_rebuffer_ratio = 0.0001
ni_stall_stall_count = 0.01
ni_stall_longest_stall_s = 0.02
ni_stall_stalled = 0.005
segment_deadline_h = 18,30
retries = 3
backoff_s = 10,30,60
machine_classes = conn_refused,decider_dead,quiet_hang
session_timeout_s = 1200
quiet_s = 180
ni_startup_s = 0.10,0.25
ni_bitrate_mbps = 0.02,0
ni_ssim_db = 0,0.2
ni_overrides = none
primary_metrics = qoe_lin,rebuffer_s
multiplicity = holm
per_seed_rule = direction
secondary_tests = rebuffer_ratio,stall_count,longest_stall_s,stalled,p1203,startup_s,bitrate_mbps,ssim_db
```
