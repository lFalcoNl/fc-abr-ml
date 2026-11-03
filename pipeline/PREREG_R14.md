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

**Primary tests per comparator. DRAFT decision (D3, D5), evidence: fairness-1, F-statistics-5, F-statistics-6, rp13risk-3,
rp13risk-1, F-metrics-1.** Nine tests per comparator (`claim14.test_list()` with `PRIMARY_P1203 = None`):
- **vs the seven** (`fugu`, `bba`, `mpc`, `robustmpc`, `bola`, `pensieve_puffer`, `ttp_mpc`): **superiority** on linear QoE,
  rebuffer time, rebuffer ratio, stall count, longest stall, stalled share;
- **vs the three conservative specs** (`cons_robustmpc_h8`, `cons_mpc_h8`, `cons_bola_bt12`): **superiority** on linear QoE;
  **non-inferiority** on the five stall metrics with the fixed margins `claim14.NI_STALL`: rebuffer_s 0.02 s, rebuffer_ratio
  0.0001, stall_count 0.01 per window, longest_stall_s 0.02 s, stalled 0.005. **Disclosed:** these margins were set after the
  development run D1 (`pipeline/r14/results_from_findings/full/score.txt`) had shown that the ML does not beat the conservative
  specs on stalls (vs cons_robustmpc_h8: rebuffer +0.011 p 0.051, longest +0.012 p 0.050, stall_count +0.0017 p 0.260, stalled
  +0.0019 p 0.243); they are not blind. The claim against these three is "better QoE at no worse stalls", not "beats both".
- **vs all ten, non-inferiority** (quality and startup guards, R13 margins): startup (max(10% of the comparator's mean, 0.25 s)),
  bitrate (2% of the comparator's mean), mean SSIM dB (0.2 dB).
- **P.1203 is not a primary test** (D5/D7 below). `claim14.NI_OVERRIDES` is empty.

Per look: 10 comparators x 9 tests = 90 primary tests per unit: 45 superiority (7 x 6 + 3 x 1) and 45 non-inferiority
(3 x 5 + 10 x 3). Superiority and non-inferiority counts are reported separately (`claim14.final`: `sup_passed/sup_of`,
`ni_passed/ni_of`).

**P.1203. DRAFT decision (D5/D7), evidence: rp13risk-1, F-rp13risk-1, F-rp13risk-2, F-metrics-1, F-fairness-1,
F-statistics-5, metrics-2, metrics-4, F-metrics-4.** P.1203 leaves the primary family (`claim14.PRIMARY_P1203 = None`):
- the registered 4K input lost in the browser in RP13 with the ML ahead (+0.0032, p 0.209), a coin flip that more windows do
  not rescue (closed-form P(pass) about 0.64 at 6000; F-rp13risk-2);
- the study-ladder input (`p1203_14`: 1080p display, study ladder, audio MOS 5) is blind above 6 Mb/s (it scores 6 Mb/s 4.6077
  above 10 and 16 Mb/s 4.5947, an outcome-independent validity defect, F-metrics-1) and the ML loses on it in the simulator
  (vs BBA -0.076, p 1.000; also vs BOLA, Pensieve, MPC, TTP-MPC, cons_robustmpc_h8, cons_mpc_h8; F-fairness-1, F-statistics-5).

The primary quality guards are therefore the mean SSIM dB non-inferiority (0.2 dB) and the bitrate non-inferiority (2%).
**P.1203 is reported as a secondary**, with its 95% CI under both bootstrap seeds and no pass/fail, under three inputs
(`claim14.SECONDARY`): `p1203` (the registered 4K input, R13's), `p1203_14` (1080p display + study ladder + audio MOS 5) and
`p1203_1080` (1080p display). The metric is named exactly as "ITU-T P.1203 mode 0, video-only, audio fixed at MOS 5"
(metrics-2). Disclosed: the encoding is modelled as h264 at 30 fps with nominal ladder bitrates (metrics-4); the window cut is
treated as the session end (F-metrics-4); **this decision was made after D1 and after RP13's result.** The three inputs come from
the browser rows (and the development arms, `play_one14`); the registered simulator looks (`gate_r14.py sim`, R13's `play_one`)
carry the registered input `p1203` only, and `claim14.sim_target` lists the secondary metrics the rows lack under
`secondary_missing` instead of dropping them silently (phase B review L6).

**Secondary (reported in full, not decisive). DRAFT decision (D6), evidence: planner-1, F-planner-6, F-planner-7, F-planner-3,
fairness-6, F-fairness-5, fairness-3, F-rp13risk-4.**
- Puffer's SSIM-QoE and SSIM variation (as R13), and P.1203 under the three inputs above.
- Descriptive arms from **R14F-dev-1** (`LEDGER.jsonl:404`, planner ablation on rp9, 3000 windows, physics v5; its rows and
  `score_all.json` are to be committed before the freeze): "ML planner + A1", "comparator + ML trigger" (TTP-MPC and the
  pool comparators), "TTP-MPC + A1". Reported as **contrasts with 95% CIs** (full ML minus ML planner + A1; full ML minus
  TTP-MPC + ML trigger; TTP-MPC + ML trigger minus TTP-MPC + A1), no pass/fail and no bare Shapley share; the word "mainly"
  is not used unless defined numerically before the score is read (F-planner-7). The decomposition is stated as being from
  TTP-MPC + A1 and the R13 pool only unless cons_robustmpc_h8 +/- trigger arms are added before the freeze (F-planner-6).
- Send-time-buffer arms: `sb_bba` only (`sb_bola` equals BOLA, F-fairness-5). `a1_fugu_bc` (bias-corrected Fugu) descriptive.
- The dash.js-rule arms (D4), simulator only.
- **Browser ablation and full-pool browser pilot: none has run.** The freeze will say **"no browser ablation; simulator
  decomposition only"** unless the owner funds the pilots before the freeze. If funded, both run on a non-coordinator 8-lane
  machine on rp9 (development data), with a LEDGER hypothesis and a scorer committed first, `FCABR_REPO` set and no blanket
  `SEALED_OK`: (a) the ablation pilot `cd abr_v2 && python ../realplayer14/pilot14.py --windows ablation --tag p14_ablation`
  (238 windows, six slots; outcome-selected windows, decomposition only); (b) the full-pool pilot `cd abr_v2 && python
  ../realplayer14/pilot14.py --windows pool --slots pool --tag p14_pool` (preset `pool`: rp9 positions step 5, 600 windows,
  the ML and every comparator of `control.COMPARATORS`), with the acceptance "ML-minus-BBA browser P.1203 shift within 0.02 of
  the simulator" written before it runs (F-rp13risk-4).

**Statistic. DRAFT decision (D8), evidence: statistics-2, statistics-5, statistics-4.** One-sided recording-clustered paired
bootstrap (`common.clustered_bootstrap`, B = 10,000 = `common.BOOT`, locked; Monte Carlo SE of p about 0.0022 at p 0.05),
intersection-union (every primary test must pass), alpha 0.05. Bootstrap seed `claim14.SEED_DECIDE` = 14050 decides,
`claim14.SEED_REPORT` = 14051 is reported. Every CI is printed with its level (95%). A p at the bootstrap floor is shown as
"p < 1/10001" (`claim14.format_p`). Each test also carries `p_signflip`, a cluster sign-flip randomisation p on the same
clusters and seed: co-reported, **not decisive**.
- **Simulator:** units = the 5-seed mean and each seed (6 units), each against each of the 10 comparators: 6 x 90 = 540
  primary tests per look.
- **Browser:** the ML slot (window i plays seed `i % 5`) against each comparator, one analysis of all analysed windows:
  90 primary tests.

**Power. DRAFT decision (D9), evidence: F-statistics-6.** Plug-in power (`claim14.power_table` on D1's `score.json`, 1500 rp9
windows, 5-seed mean unit, simulator; the D1 point estimate taken as the truth), computed 2026-11-03. Of the primary tests
that D1 scores in the registered form, 65 have p at the bootstrap floor (power at least 0.9999998 at 4900); the others:

| comparator (D1 arm) | test | D1 diff | D1 p | power n=4900 | n=6000 | n=12000 |
|---|---|---|---|---|---|---|
| robustmpc (a1_robustmpc) | rebuffer_s | +0.0148 | 0.0097 | 0.995 | 0.999 | 1.000 |
| robustmpc | rebuffer_ratio | +0.0001 | 0.0095 | 0.995 | 0.999 | 1.000 |
| robustmpc | stall_count | +0.0071 | 0.0112 | 0.993 | 0.998 | 1.000 |
| robustmpc | longest_stall_s | +0.0148 | 0.0096 | 0.995 | 0.999 | 1.000 |
| robustmpc | stalled | +0.0065 | 0.0122 | 0.992 | 0.998 | 1.000 |
| bola (a1_bola) | rebuffer_s | +0.0244 | 0.0004 | 1.000 | 1.000 | 1.000 |
| bola | rebuffer_ratio | +0.0001 | 0.0004 | 1.000 | 1.000 | 1.000 |
| bola | stall_count | +0.0097 | 0.0007 | 1.000 | 1.000 | 1.000 |
| bola | longest_stall_s | +0.0233 | 0.0004 | 1.000 | 1.000 | 1.000 |
| bola | stalled | +0.0079 | 0.0016 | 1.000 | 1.000 | 1.000 |

Joint power, lower bound 1 - sum(1 - power) over these 75 tests: 0.971 (4900), 0.993 (6000), 1.000 (12000). **Still to be
filled before the freeze:** the 15 stall NI tests against the three conservative specs (D1 scored them as superiority, so
their NI power needs NI p values on D1 rows), the five per-seed units, and the browser. The simulator power overstates the
browser: RP13 failed stall count vs RobustMPC (p 0.074) where the simulator passed it; the pre-run browser P(pass) of the thin
tests is disclosed in section 7.

## 4. Data (`draw_r14.py`)

Three weeks drawn after the lock, from the never-read months only; file metadata only. `draw_r14.py` rebuilds the excluded
list from the repository on every run. Run on 2026-11-03 (HEAD `c9041a26`, metadata only, no network):
`cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml python3 ../pipeline/draw_r14.py --list-excluded` printed: universe 2022-01..2024-12,
36 months; **22 excluded, 14 never read** (2022-05 2022-08 2022-10 2022-12 2023-04 2023-06 2023-07 2024-02 2024-03 2024-05
2024-09 2024-10 2024-11 2024-12); sha256 of the excluded list `63757e788cffd372` (the 16-hex prefix the tool prints; full
value `63757e788cffd372ff553e940fc6b26c9a7ee2832a710a020a06bf7cac0027b7`, recomputed from the printed list with the tool's own
formula `sha256(json.dumps(sorted(excluded)))`). The excluded months include 2023-02 (test13), 2023-11 (confirm13), 2023-12
(rp13), 2024-04 (rp10), 2024-07 (rp9) and 2024-08 (s11, burned). The list is re-run and re-pasted in the freeze commit.

The first three complete months in the shuffled order give `confirm14` (1500 windows), `test14` (3000) and `rp14` (6000).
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
(`claim14.py`, DRAFT): SEED_DECIDE 14050, SEED_REPORT 14051, ALPHA 0.05, CI_LEVEL 0.95, B = `common.BOOT` 10,000.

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
```
