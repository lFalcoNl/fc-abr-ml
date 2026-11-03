# R14F re-audit: fairness of the comparator pool

Date: 2026-11-03. Reviewer: independent re-audit (area "fairness", Opus findings fairness-1..10). Branch claude/r14-fable
(HEAD 14681047). Only open data read: tune8 dev6 rows (`pipeline/p8_runs/tune8*`), the rp9-week (burned) arms rows and the
trainsel v5 grid rows in `pipeline/r14/results_from_findings/full/*.tgz` (extracted to scratch only), the ladder manifest.
No sealed or registered rows were opened; no file outside this note was edited (scratch copies under
`/tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/fairness/`).

## Commands run (outputs quoted in the findings)

1. `cd abr_v2 && python3 -m pytest -q ../pipeline/r14/test_comparator14.py` -> `ModuleNotFoundError: No module named 'abr'`
   (collection error; `comparator14.py:35` hard-codes `/home/user/fc-abr`, which does not exist here).
2. Same tests on scratch copies with `MAIN` -> `/home/user/fc-abr-ml` (sed only): `7 passed in 1.93s`.
3. `test_from_findings14.repo_dashjs_rule_properties / repo_conservative_selection / repo_binned_ttp_and_sendbuf` (scratch
   copies): all three `PASS` (outputs quoted below).
4. `FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=src:../pipeline python3 -m pytest -q ../pipeline/r14/realplayer14/tests/test_control14_arms.py`
   -> `20 passed in 10.66s`.
5. `select_conservative` re-applied to the 160 tune8 dev6 points at QoE tolerances 0.25..2.0, and to the 46 v5 trainsel
   grid points (`grid_rows.tgz`, 1000 windows each).
6. `unit_check.py` (scratch): claim13.one tests (10 primary + p1203_14) of r11c vs 12 arms on D1's 1500 rp9 rows, in two
   units: 5-seed mean (D1's unit) and seed `i % 5` per window (the browser unit). Runtime 1m22s.
7. BOLA top-rung threshold (`classics.BOLAPolicy`, bt6 / bt12, infinite throughput); ladder real-size / nominal ratios.
8. Greps / seds of `from_findings14.py`, `comparator14.py`, `exp_from_findings.py`, `claim14.py`, `gate_r14.py`,
   `realplayer14/{control.py,player.html,tcpinfo.py}`, `abr_v2/src/abr/{eval/abandon.py,eval/simulator.py,policy/classics.py,policy/fugu13.py}`,
   `pipeline/{R13_DESIGN.md,FINAL_REPORT_2026.md,p13/tcp_stats.json,p8_runs/comparators8.json}`.

## What D1 (`pipeline/r14/results_from_findings/full/score.txt`) implies for the R14 pool

Re-derived with command 6 (5-seed mean; identical to score.txt to the printed digits, e.g. cons_robustmpc_h8 rebuffer_s
`+0.0115 p0.051`):

| arm (rp9 1500 windows, v5) | tests the ML loses (mean5) | extra losses in the browser unit (seed i%5) |
|---|---|---|
| a1 pool (fugu, robustmpc) | none | none |
| a1 bba / mpc / bola / pensieve | p1203_14 only (-0.076 / -0.007 / -0.021 / -0.023) | none |
| a1_ttp_mpc | p1203 +0.0056 p0.080; p1203_14 -0.020 | p1203 p0.054 |
| cons_robustmpc_h8 (A1) | rebuffer_s p0.051, rebuffer_ratio p0.052, stall_count p0.260, longest p0.050, stalled p0.243, p1203_14 | same, p 0.07-0.37 |
| cons_bola_bt12 (A1) | stalled p0.120 | + stall_count p0.087 |
| dj_robustmpc, dj_bola, dj_cons_robustmpc_h8, dj_cons_bola_bt12 | all 5 stall tests (diffs -0.005..+0.006 s, p 0.10-0.90) | same |

ML 5-seed means: rebuffer 0.0235 s, stalled 0.0095. dj_cons_bola_bt12: 0.0188 s, 0.0067; dj_cons_robustmpc_h8: 0.0256 s,
0.0067. So against the dash.js-rule conservative arms the ML is not even Pareto-dominant on stalls (it wins QoE by ~2.2).
A reviewer will ask for (a) a stall-conservative setting of each planner and (b) the dash.js rule. With either in the
primary pool as a superiority test, D1 says the stall claim is lost; at n = 3000/6000 the dash.js-rule gaps (some
negative) do not shrink into passes. The claim must be reworded (Pareto / non-inferiority on stalls) before the draw.

## Existing findings

### fairness-1: comparator settings QoE-max, stall-worst end of the grid
- Status: **needs_registration**. Severity for R14: **high** (Opus: medium).
- Evidence: `comparators8.json` "rule": "max pooled linear QoE on dev-select-6 positions 0..1499"; chosen
  `robustmpc|h3|mu16|lowest` 11.412, `mpc|h3|mu32|lowest` 12.039, `bola|bt6|lowest` 11.461. Re-derived dev6 grid means
  (command 5): robustmpc h3 mu16 lowest QoE 11.412 stalled 2.73% -> h8 mu16 own 10.818 / 1.20%; mpc 11.93% -> h8 mu24
  4.60%; bola 2.40% -> bt12 2.00%. Not addressed in code that registers anything: `claim14.py:46` `EXTRA_COMPARATORS = ()`,
  `gate_r14.py:225-229` "TODO(D2, D3): ... the stall-conservative settings join here", `realplayer14/control.py:42` TODO.
  D1 (table above): the ML loses 5 stall tests to cons_robustmpc_h8 (p 0.050-0.260) and stalled to cons_bola_bt12.
- Recommendation: register the conservative settings by spec (not by rule, see F-fairness-2) and change the stall claim
  against them to non-inferiority with a margin written before the draw, or a stated Pareto claim; the "beats both" default
  of PREREG_R14 D3 fails on dev.

### fairness-2: "A1" is not dash.js's AbandonRequestsRule
- Status: **needs_registration** (label still wrong; dash.js arm simulator-only). Severity: **high** (Opus: medium).
- Evidence: label unchanged at `abandon.py:1` "dash.js AbandonRequestsRule semantics at dash.js defaults",
  `FINAL_REPORT_2026.md:71,107`, and copied into the R14 page `realplayer14/player.html:17` "A1 (dash.js
  AbandonRequestsRule at its defaults)" and `:51`. Simulator transcription `from_findings14.make_fetch_dashjs` passes its
  property test (command 3: "16 Mb/s rung over 6 Mb/s with 12 s buffer: A1 keeps it, dash.js abandons to rung 4"). No
  browser variant: `grep -n dash realplayer14/player.html` -> only lines 17, 51 (labels). D1: ML loses all 5 stall tests vs
  dj_robustmpc / dj_bola. Checked sound: the refetch edge "0.9 x est >= current nominal" (where dash.js would not abandon and
  the transcription would) needs a chunk >= 2x nominal; max real/nominal on the ladder is 1.204 (rung 0), 1.081 (rung 7).
- Recommendation: relabel A1 "the study's abandonment rule (1.8 x duration and a projected stall; buffer-feasible refetch)"
  in player.html, abandon.py and the report; register the dash.js arms as secondary (simulator) and state in the claim
  that stall superiority is under A1; play them in the browser only if a page variant plus parity test is built before freeze.

### fairness-3: Fugu TTP beyond training sizes, optimistic on large chunks
- Status: **still_true** (no retrained TTP). Severity: **low** for R14 (Opus: medium).
- Evidence: `p13/tcp_stats.json` `size_pkts_q50_q99_max` [439.9, 2163.3, 6924.5]; ladder top rungs 10/16 Mb/s x 4.004 s.
  D1 full probe `fugu_bias.json` pred/actual per size bin, eval before -> after correction: 0.651->0.651, 0.823->0.820,
  0.810->1.002, 0.829->1.001, 0.829->0.986, 0.801->1.017 (bins 0-1 not corrected by design, `fit_bias` min_pred 0.5 s), so R4
  ("0.95-1.05 in every bin with n>=30") fails on bins 0-1. Fit on odd rp9 windows, eval on even windows of the same week
  (`exp_from_findings.py:51-56`). Effect: a1_fugu QoE 4.7231 vs a1_fugu_bc 4.7123, rebuffer 0.1909 -> 0.1445; the ML loses
  0 of 12 tests vs either. SimTCP gives Fugu the trace's capacity at the end of the previous download as delivery_rate
  (`fugu13.py:134-135`) and in_flight = 0 (`tcp_stats.json` inflight_over_cwnd 0.0, zero share 0.972).
- Recommendation: disclose; keep a1_fugu_bc as a descriptive arm; the bias does not explain Fugu's deficit (its objective
  does). A ladder-matched TTP retrain is the only real fix and is not needed for the claim.

### fairness-4: TTP-MPC dropped
- Status: **needs_registration**. Severity: **medium**.
- Evidence: `R13_DESIGN.md:14` "TTP-MPC and TTP-MPC6 leave the pool"; `claim14.py:46` `EXTRA_COMPARATORS = ()`,
  `:52` `NI_OVERRIDES = {}`; TTP-MPC playable in the browser only as an ablation arm (`control.py:59,71`). D1: ML minus
  a1_ttp_mpc QoE 13.698 vs 13.619 (passes), p1203 +0.0056 p0.080 (mean5) / +0.0067 p0.054 (seed i%5): lost.
- Recommendation: TTP-MPC (`comparators8.json` `ttp_mpc_p4|h5|mu16|lowest`) in the primary pool, P.1203 against it as
  non-inferiority with a margin in PREREG_R14 section 3 (fill `NI_OVERRIDES`).

### fairness-5: comparator + ML trigger arm unregistered; title omits the asymmetry
- Status: **needs_registration**. Severity: **low**.
- Evidence: title unchanged `FINAL_REPORT_2026.md:1` "The ML controller beats six ABR algorithms in simulation and in a real
  browser". Browser leg now built (AUDIT_R14 1.5 "browser variant specified, not built" is stale): `control.ablation_spec`
  resolves `trig:<comp>:s<k>`, `a1:<cand>:ml_s<k>`, `a1:ttp_mpc` (`control.py:77-104`); command 4: 20 passed.
- Recommendation: PREREG_R14 D6 descriptive arms; title clause "as they run in the study's player (rule A1)".

### fairness-6: BBA/BOLA decide on the decision-time buffer
- Status: **needs_registration** (disclosure only). Severity: **low**.
- Evidence: D1 a1_bba QoE 12.4956 / p1203 4.2075 vs sb_bba 8.4712 / 4.1973; rebuffer 0.3178 vs 0.3049 s: decision-time BBA
  is the stronger opponent (conservative for the ML). For BOLA the wrapper is a no-op (F-fairness-5).
- Recommendation: keep decision-time BBA/BOLA as primary; disclose in R13_DESIGN/PREREG section 2; report sb_bba only.

### fairness-7: Pensieve-Puffer is this study's A2C re-implementation, no A1 in training
- Status: **still_true** (wording). Severity: **low**.
- Evidence: `grep -c abandon abr_v2/src/abr/training/pensieve_rl.py` -> 0; `p4_models/pensieve_puffer.json` physics "v4",
  train_positions "0..8999"; `R13_DESIGN.md:21` still "the one Puffer itself deployed". D1: a1_pensieve stall_count 0.2100
  vs a1_mpc 0.1253 (1.7x), stalled 0.0593 vs 0.0653 (below MPC).
- Recommendation: rename "Pensieve (A2C re-implementation, Puffer 2022-01 traces, physics v4)"; drop the clause.

### fairness-8: BOLA safeguard and Lyapunov parameters differ from dash.js
- Status: **still_true** (wording). Severity: **low**.
- Evidence: `classics.py:151-154` `return min(best_r, self._throughput_cap(state))` unconditional; buffer target bt6
  (`comparators8.json`); `R13_DESIGN.md:16` "BOLA stays as dash.js runs it". No dash.js-faithful BOLA arm in pipeline/r14
  (grep for a BOLA variant: none; the dj_bola arm changes only the abandonment rule).
- Recommendation: reword to "BOLA (Lyapunov rule, dev-tuned 6 s target, unconditional throughput cap)".

### fairness-9: tcpinfo.py cites a test that does not exist
- Status: **still_true**. Severity: **low**.
- Evidence: `realplayer14/tcpinfo.py:4` "checked in tests/test_tcpinfo.py"; `find . -name "test_tcpinfo*"` -> nothing;
  `rp14_machine_setup.sh:69` asserts only `t['cwnd'] > 0` on a 100 kB loopback send.
- Recommendation: add the bytes_acked == bytes sent check to the machine setup (precondition of the TCP_INFO pilot) or fix
  the docstring.

### fairness-10: Fugu startup rule and the TCP_INFO sign settled on 30-60 windows
- Status: **still_true**. Severity: **low**.
- Evidence: `fugu_own` arm exists (`comparator14.py:263`) but was run only in the 20-window pilot
  (`results_comparator_hardening/pilot.out:71,78`: pool_fugu QoE 4.4881 vs fugu_own 4.2865); not in D1; no 2500-window run.
- Recommendation: immaterial to any test (Fugu ~4.5-4.7 vs ML 13.7); restate "can only flatter" as a limit of unknown sign.

## New findings

### F-fairness-1: the PREREG_R14 D7 default P.1203 input makes the ML lose P.1203 superiority to five comparators
- Status: **needs_registration**. Severity: **high**.
- Evidence: `from_findings14.py:362` `p1203_14` = 1080p display, study-ladder resolutions, audio O21 5.0 = PREREG_R14 D7
  default ("1080p display, study ladder resolutions, explicit constant audio"). Command 6, ML minus arm on p1203_14:
  a1_bba -0.0759, a1_bola -0.0208, a1_pensieve_puffer -0.0231, a1_mpc -0.0072, a1_ttp_mpc -0.0196, cons_robustmpc_h8 -0.0370
  (p 0.86-1.00, same in the seed i%5 unit). `exp_from_findings.py:165` tests it as superiority via claim13.one.
- Recommendation: D7 and D5 must be decided together: with the corrected input primary, P.1203 cannot stay a superiority
  test against BBA/BOLA/MPC/Pensieve/TTP-MPC; either NI with a stated margin (vs BBA it needs > 0.076 MOS) or the claim drops
  P.1203 superiority. Decide before the freeze, not after the confirm look.

### F-fairness-2: the stall-conservative "pre-stated rule" is post hoc and does not reproduce under v5
- Status: **needs_registration**. Severity: **medium**.
- Evidence: `audit_fairness.md:50,68` picked h8 mu16 own and computed r9i vs it before the rule was written (`:94` "e.g.
  minimum dev stalled share subject to QoE within 1.0"); `from_findings14.py:113` comment "frozen BEFORE any ML number is
  computed against them" is true for r11c, not for r9i. Rule on v5 trainsel grid (command 5, 1000 windows): robustmpc ->
  `h8|mu24|lowest` (stalled 0.008, QoE 10.851) not the frozen `h8|mu16|own` (0.009, 10.963); mpc -> `h8|mu32|lowest`
  (0.044) not `h8|mu24|lowest` (0.046); bola -> bt12 (same). The ranking turns on 1-2 stalled windows in 1000. On dev6 the
  rule is stable for tol >= 0.75 but h8 is the edge of the grid (stalled 2.73% h3 -> 1.47% h5 -> 1.20% h8), so the
  "stall-conservative" end is bounded by the grid, not found. AUDIT_R14 1.1 "a tune14.py replaying the grid under v5 is not
  written" is stale: `exp_from_findings.py:124-152` `--stage grid` did it, but its report is not in score.txt.
- Recommendation: register the conservative arms as fixed specs (name + physics + data of selection), disclose that the
  point was chosen after r9i-vs-comparator numbers were seen, and report the v5 replay table.

### F-fairness-3: the R14 browser harness and claim cannot play the arms the fairness fixes add
- Status: **still_true**. Severity: **high** (if D2/D3/D4 put any of them in the browser primary).
- Evidence: `realplayer14/control.py:42` COMPARATORS = R13's six, "TODO(D2): TTP-MPC and the conservative settings join
  here"; `gate_r14.py:225-229` pool_specs = `specs13.pool()` with the same TODO; `claim14.py:46,52` empty; player.html has
  only rule "a1"/"ml" (`:51`); no dash.js page rule, no parity test. TTP-MPC exists only as ablation arm `a1:ttp_mpc`.
- Recommendation: before freeze either wire the chosen arms into control.py, gate_r14.pool_specs, claim14 and the page (with
  a sim-vs-page parity test like `test_control14_arms.py`), or register them as simulator-only.

### F-fairness-4: D1's ML unit (5-seed mean) is stronger than the registered units; D1 loss counts are lower bounds
- Status: **needs_registration**. Severity: **medium**.
- Evidence: `exp_from_findings.py:187` `mlcol = np.mean([... for x in ml_labs], axis=0)`; browser unit is seed `i % 5`
  (PREREG_R14 section 3), simulator units include each seed alone. Command 6: seed i%5 adds a loss vs cons_bola_bt12
  (stall_count +0.0047 p0.087) and moves a1_ttp_mpc p1203 to p0.054; per-seed units not run here.
- Recommendation: any dev evidence used to set margins or pick the pool must be computed in the registered units.

### F-fairness-5: the send-time BOLA arm is a no-op at bt6, and send-time BOLA bt12 can never reach the top rung
- Status: **still_true**. Severity: **low**.
- Evidence: command 7: top rung reached at buffer 5.89 s (bt6) and 11.54 s (bt12); send-time limit cap - seg = 10.996 s
  (`repo_binned_ttp_and_sendbuf` output). D1: sb_bola and a1_bola are identical in all 9 printed columns (QoE 12.9344, ...).
  `test_from_findings14.py:328-340` tests SendTimeBuffer only with an Echo policy.
- Recommendation: drop sb_bola from reports (or note it equals BOLA); do not add a send-time wrapper to bt12.

### F-fairness-6: the dash.js arm's stable-buffer exemption can never fire in this player
- Status: **still_true** (disclosure). Severity: **low**.
- Evidence: `from_findings14.py:93` skip when buffer left > 12 s; a download starts at buffer <= cap - seg = 10.996 s while
  playing (`simulator.py:154-160`), so the skip is dead code; the test case with 14 s (`test_from_findings14.py:223`) is an
  unreachable state. D1 abandons/window: dj_robustmpc 1.52 vs a1 0.28, dj_bba 2.93 vs 1.10; QoE cost ~1.0-1.6.
- Recommendation: describe the arm as "dash.js's rule in a 15 s-buffer player" (dash.js keeps a larger buffer at top
  quality: not verified offline).

### F-fairness-7: the fairness tooling is pinned to a checkout path that does not exist here
- Status: **still_true**. Severity: **low**.
- Evidence: `comparator14.py:35`, `from_findings14.py:46`, `planner_ablation.py:49` `MAIN = Path("/home/user/fc-abr")`
  (comparator14 has no env override); command 1 fails at collection; with the path patched (command 2) 7 passed.
- Recommendation: take the repo root from an env var / `__file__` before these tests are cited as launch evidence.

## Not verified
- The dash.js v4.7.4 source itself (no copy on this machine): sample averaging (mean of per-progress cumulative rates vs the
  transcription's single cumulative rate), grace-time origin, and the top-quality buffer target are taken from AUDIT_R14 1.2.
- Per-seed simulator units against the D1 arms; any n > 1500 behaviour; D3/D4 results (other machine).
- Browser behaviour of any dash.js-rule, conservative or TTP-MPC primary arm (not built).
- Whether the v5 grid ordering on rp9 (rather than trainsel) matches; the mu/horizon range beyond h8.
- Fugu in the real browser; whether the in-week bias fit transfers to a new week.

## Decision proposals for PREREG_R14
1. D2: TTP-MPC (`ttp_mpc_p4|h5|mu16|lowest`) in the primary pool; P.1203 vs TTP-MPC non-inferiority (D1 p0.080 / p0.054).
2. D3: register RobustMPC h8 mu16 own, MPC h8 mu24 lowest, BOLA bt12 lowest as fixed specs (selected on dev6 v4), stall
   metrics against them as non-inferiority (margin fixed before the draw) or a stated Pareto claim; "beats both" fails on
   D1 (5 stall losses vs cons_robustmpc_h8).
3. D4: A1 primary, relabelled as the study's rule; dash.js-rule arms secondary in the simulator; the claim says "stall
   superiority under rule A1"; report that under the dash.js rule the ML is not stall-superior (D1: 5 of 5 lost vs
   dj_robustmpc and dj_bola) and not Pareto-dominant on stalled share vs dj_cons arms (0.0095 vs 0.0067).
4. D5+D7 together: if the study-ladder 1080p P.1203 is primary, P.1203 is not a superiority test vs BBA, BOLA, MPC,
   Pensieve, TTP-MPC (D1 deficits -0.007 to -0.076).
5. D6: keep decision-time BBA/BOLA primary; report sb_bba only; comparator + ML-trigger arms descriptive (browser leg built).
6. D12 limits list: A1 label, Pensieve provenance, BOLA wording, Fugu TTP bias (immaterial to tests), dash.js arm's dead
   stable-buffer skip, conservative point chosen after r9i numbers were seen.
7. Any dev number used for margins or pool choice is computed in the registered units (seed i%5 and per seed).
