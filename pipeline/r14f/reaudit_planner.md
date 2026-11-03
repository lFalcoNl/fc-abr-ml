# R14F re-audit: planner area (planner-1..5 + new)

Date: 2026-11-03. Branch claude/r14-fable (HEAD 71639b61 at time of review). Reviewer: Fable finder (planner).
Scope: Opus findings planner-1..5 (AUDIT_R14.md section 6, lines 870-958), pipeline/r14/planner_ablation.py,
planner_runs_dry/, the in-progress full run planner_runs/ (R14F-dev-1), realplayer14/{control.py,pilot14.py,play.py,
tests/test_control14_arms.py}, exp_ssim_bounded.py and results_ssim_bounded/full/*, realplayer11/runs/r11c_pilot.jsonl.
No sealed or registered rows were opened; existence of p13 files was checked with `git ls-files` only.

Commands run (all short; outputs quoted in the findings):
- `sed -n 870,960p pipeline/AUDIT_R14.md`; `sed -n 1,436p pipeline/r14/planner_ablation.py`; `sed -n 1,304p pipeline/r14/realplayer14/control.py`
- `cd abr_v2; FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=src:../pipeline python3 -m pytest -q ../pipeline/r14/realplayer14/tests/test_control14_arms.py -x` -> `20 passed in 15.07s`;
  same from repo root as the brief writes it -> `20 passed in 13.48s` (torch 2.14.1, scipy 1.18.1, numpy 2.5.3, pytest 9.2.0)
- same test with a scratch conftest printing the module's COUNT (scratchpad r14f/planner/conftest_count.py) ->
  `{'ml_s0': [294, 2], 'trig:ttp_mpc:s1': [294, 4], 'trig:robustmpc:s2': [294, 2], 'trig:bba:s3': [294, 3], 'trig:fugu:s4': [294, 11]}`
- python one-liners over results_ssim_bounded/full/{selection.json,frontier_trainsel.json}, planner_runs_dry/rp9/{timing.jsonl,score_all.json,*.spec.json}, realplayer11/runs/r11c_pilot.jsonl
- `git log` on the r14 files; `git ls-files pipeline/p13_runs`; `grep` in LEDGER.jsonl, PIPELINE_R14.md, PREREG_R14.md, FINAL_REPORT_2026.md
- `ps aux --sort=-%cpu` (read only): the R14F-dev-1 full run (planner_ablation.py play --split rp9 --arms all --workers 3) started 14:34Z;
  `wc -l planner_runs/rp9/timing.jsonl` -> 68 at 14:39Z, 111 a few minutes later (of 3000).

## Existing findings

### planner-1: planner share never measured for r11c / v5 / R13 pool -- still_true (in progress), severity medium
Evidence: no committed full-run rows: `git ls-files pipeline/r14 | grep planner_runs/` -> nothing (only planner_runs_dry, 20 windows);
the full run is running now (LEDGER.jsonl:404 R14F-dev-1, hypothesis logged 14:32:58Z before the run; rows ignored by commit 71639b61).
Re-derived run time from planner_runs_dry/rp9/timing.jsonl: 34 arms, 12.11 s per window -> 3.36 h wall at 3 workers (smoke file says 3.4 h);
observed rate under contention 68 windows in ~5 min -> ~3.7 h. Smoke decomposition (score_all.json, n=20): qoe_lin total +0.1710,
trigger-first +0.1588, planner-first -0.0081, planner Shapley share 0.012; every stall metric share 0.0 (one stalled window).
Severity for R14: medium, because PREREG_R14 D6 (PREREG_R14.md:25) names this run as the evidence for its descriptive arms and the
system-vs-planner wording depends on it; it cannot make R14 unregistrable.
Recommendation: let R14F-dev-1 finish, run `score --split rp9 --arms all`, commit rows (tgz) + score_all.json + LEDGER dev_result
before the freeze; quote the decomposition only as descriptive.

### planner-2: "the paper must claim the system, not the planner" -- refuted (residual still open), severity low
Evidence: FINAL_REPORT_2026.md:103-106 still says "The ML is a system: planner plus its own abandonment rule ... Most of the win comes
from using in-download progress (abandonment), not from the planner alone", so the demanded change exists. The tiebreak residual
(qualify line 106 "The ML keeps the highest QoE with or without the trigger on the comparators") is NOT applied: `sed -n 106p` shows the
unqualified sentence. Smoke shares (above) have 1 stalled window in 20 -> noise, as the refutation said.
Recommendation: R14 report: add "not significantly above TTP-MPC under A1 or TTP-MPC6 + trigger" to that sentence, or replace it with
the R14F-dev-1 numbers.

### planner-3: no browser ablation; realplayer13 cannot run one -- needs_registration, severity medium
Evidence: the code half is done: realplayer14/control.py:77-103 `ablation_spec` resolves `trig:<comp>:s<k>` (pool names, ttp_mpc,
ttp_mpc6), `a1:<cand>:ml_s<k>`, `a1:ttp_mpc|ttp_mpc6`; make_policy wraps fugu13/bba13 in Tracked13 (:145-161), other comparators get
r9.Tracked via specs13.build -> r11.build -> r10.build -> r9.build (r9.py:101-132). test_control14_arms.py: 20 passed (specs equal
planner_ablation.arms("all"); step port abandons at the same second as the simulator in 294 downloads per arm with 2-11 abandons).
Not done: the browser pilot itself (PIPELINE_R14.md:115 "[drafted, fake-tested; never run in a browser]"; PIPELINE_R14.md:785-790).
Power: of pilot14's 238 windows, 163 were played by r11c in realplayer11/runs/r11c_pilot.jsonl and r11c stalled in 9 of them (real)
vs 4 (sim); whole pilot real stalled 0.0341 vs sim 0.0171, abandons 1.031 vs 0.471 (re-derived), so stall contrasts rest on ~10 windows
and the trigger fires ~2x more in the browser than in the simulator.
Recommendation: decide in PREREG_R14 (D6 / section 7 limits): either run pilot14 on a non-coordinator 8-lane dev machine before freeze
(~12.4 h at 25 min/window/lane, PIPELINE_R14.md:115) and commit rows, or list "no browser ablation; simulator share only" as a limit.
Never quote the simulator share as the browser share.

### planner-4: brief names wrong trigger files (= leakage-6) -- fixed, severity low
Evidence: `PYTHONPATH=../pipeline:src python3 -c "import cand13;print({k:v['abandon_net'] for k,v in cand13.specs('r11c').items()})"` ->
abandon9c_s0..s4.pt for ml_s0..ml_s4; thresholds from the dry specs 0.24/0.20/0.19/0.22/0.19; stall nets stall10_s0..4. The R14 drafts
name the right files: PIPELINE_R14.md:19 and PREREG_R14.md:45 ("trigger p9_models/abandon9c_s0-4.pt, stall classifier
p10_models/stall10_s0-4.pt"). The wrong names lived only in the audit brief.
Recommendation: none beyond keeping PREREG_R14's D1 model list (with sha256) as written.

### planner-5: R13 dev and browser-pilot rows cited in LEDGER are not in the repo -- still_true, severity low
Evidence: `git ls-files pipeline/p13_runs` (names only) -> draw_r13.json, rp13_ops/m*, s13_dry/rows.jsonl, sealed_confirm13 (2),
sealed_test13 (2), sealed_rp13/shards (98; not opened); no R13-dev1 rows and no realplayer13 pilot rows (`git ls-files | grep
realplayer13/runs` -> nothing). LEDGER.jsonl:385 (R13-dev1 "384 of 396"), :387/:389/:391 (pilots 1-3) cannot be re-derived.
Recommendation: disclose in PREREG_R14 section 0 that R13's dev/pilot figures are ledger-only; R14's own dev runs (D1, D2, R14F-dev-1)
must commit rows (they do: results_*/full/rows.tgz).

## New findings

### F-planner-1: D2's stall guard F2 is below the resolution of its own sample, but the level-term arms do stall more -- still_true, medium
Evidence: exp_ssim_bounded.py:25-26, :341-349: F2 requires the one-sided 95% upper bound of mean(arm - r11c) <= 0.25 x r11c's gap to the
nearest pool comparator. selection.json: gaps rebuffer_s +0.00585, stalled +0.0030, stall_count +0.0055 (nearest = BOLA/RobustMPC:
ctrl 0.1272 s / 0.013 / 0.0675 vs bola 0.1331 / 0.016 / 0.073) -> thresholds 0.00146 s, 0.00075, 0.00137 on n = 1000 trainsel windows x
seeds {0,1}; 0.00075 stalled is < 1 extra stalled seed-window in 2000. Bounded arms b_s8_d1 / b_s16_d1: stalled diff +0.0000, hi +0.0020
(se 0.00122) -> an arm with zero true effect passes this one metric with P = Phi(0.00075/0.00122 - 1.645) = 0.151 (rebuffer 0.088,
stall_count 0.108). So for the small-delta arms F2 failed for strictness/noise, not demonstrated harm. But the effect is also real for
the stronger arms: every SSIM-level/both arm (20 of 20) has a positive mean rebuffer increase (+0.0014..+0.0217 s), monotone in the
weight (u_s1 +0.0062 -> u_s16 +0.0217), and 9 of 22 arms have the rebuffer lower bound > 0 (u_s16, u_b2, u_b4, u_b8, u_b12, b_b12_d2,
b_s8_d4, b_s16_d2, b_s16_d4). 12 arms (u_s1, u_s2, u_s4, u_b2, b_b12_d0.5..d2, b_s8_d0.5..d2, b_s16_d1, b_s16_d2) passed F1, F3 and the SSIM
lower bound and were blocked by F2 alone. Gains at stake are small: +0.0108..+0.0258 dB SSIM.
Verdict: the guard is too strict to be informative for delta <= 1 (noise), and correctly rejects the larger weights (real stall cost).
Since the rule was committed (eebdaf7f 05:21Z) before D2's full run (LEDGER:399 05:24Z, result 13:37Z), it must not be relaxed post hoc
for R14's candidate.
Recommendation: keep r11c (D1 default); in the report say "SSIM terms cost stalls at weights >= 2-4; at small weights the stall cost
is not resolvable at n = 1000". Any future SSIM fix needs an absolute non-inferiority stall margin and a sample sized for it.

### F-planner-2: LEDGER:401 misstates D2 as "all 22 arms fail F2" -- still_true, low
Evidence: selection.json per_arm: 20 of 22 fail F2; u_v2 and u_v4 pass F2 (stall diffs negative: u_v2 rebuffer -0.0044, hi -0.0006)
and fail F1/F3 with negative SSIM gain (-0.0871, -0.5783 dB). summary.txt shows `u_v2 F1 0 F2 1 F3 0`, `u_v4 F1 0 F2 1 F3 0`.
Recommendation: append a LEDGER correction ("20 of 22 fail F2; the two variation-only arms pass F2 and fail F1/F3; none feasible");
the verdict (r11c stays) is unchanged.

### F-planner-3: the browser ablation has no analysis code -- still_true, medium
Evidence: AUDIT_R14.md:935-936 states "analysis fixed: paired clustered bootstrap of ml - a1, ml - ttpt, ttpt - ttpa, rmpct - rmpc";
`grep -rln "rmpct\|ttpt" --include=*.py .` -> only pipeline/r14/realplayer14/pilot14.py (the slot names). No scorer reads
runs/p14_ablation.jsonl; play.py row keys "i" are indices into pilot14's list (mapping in <tag>.indices.json), so a scorer must remap.
Recommendation: before the pilot is played, commit a scorer (reuse planner_ablation.contrast over the slots, cluster =
claim13.recording_of, seed fixed) and a LEDGER hypothesis line, so the analysis is stated before the rows exist.

### F-planner-4: test_control14_arms.py has assertions weaker than its docstring -- still_true, low
Evidence: test_control14_arms.py:58 `assert hasattr(pol, "_hist") or hasattr(getattr(pol, "inner", pol), "_hist") or True` (always
true); docstring item 4 (:12) says the A1 arms "decide the same rungs as the simulator", but test_a_fake_measured_session_runs_every_arm
only checks 0 <= rung < n_rungs on fake downloads; the parity test never asserts that any abandonment happened (observed 2-11 per arm,
so it is not vacuous today, but nothing guards that).
Recommendation: replace `or True` with a real _hist check, add `assert COUNT[name][1] > 0`, and add an A1-arm rung parity test
(MeasuredSession.decide vs simulate on the same deliveries) before the browser pilot.

### F-planner-5: pilot14.py defaults to a missing checkout and lifts the seal guard -- still_true, low
Evidence: pilot14.py:23 `ROOT = Path(os.environ.get("FCABR_REPO") or "/home/user/fc-abr")`; `ls -d /home/user/fc-abr` -> No such file.
pilot14.py:57 `puffer6.SEALED_OK = True`, while puffer6.py:37 says "set only by gate6.py, after its checks"; the script then loads only
"rp9" (open), so no sealed data is reachable through it today, but the process runs with the guard off.
Recommendation: require FCABR_REPO (fail if unset), and add rp9 to the open set via FIRST_DAY/KEEP6 without setting SEALED_OK.

### F-planner-6: the planner ablation omits the stall-conservative comparators that D1 found the ML cannot beat on stalls -- still_true, medium
Evidence: planner_ablation.py:102-123 arms = r11c seeds, TTP-MPC(6) +/- trigger, R13 pool +/- seed-0 trigger; `grep -n cons_
planner_ablation.py` -> nothing. D1 (results_from_findings/full/score.txt:49) "vs cons_robustmpc_h8 lost 7 of 12: rebuffer_s +0.011
p0.051 ... p1203_1080 -0.027 p1.000" (cons_robustmpc_h8 QoE 12.4109, rebuffer 0.0350 vs ML seeds 13.69-13.70, 0.019-0.027). The question
"is the planner worth anything against a stall-conservative planner given the same trigger" is not asked by any arm.
Recommendation: add descriptive arms `trig:cons_robustmpc_h8:s<k>` and `cons_robustmpc_h8` (from_findings14.CONSERVATIVE,
from_findings14.py:114) to the simulator ablation (~0.3 s/window/arm), or state in D6 that the decomposition is measured only from
TTP-MPC+A1.

### F-planner-7: the planner share is a bare ratio with no uncertainty; R14F-dev-1's "mainly" has no threshold -- still_true, low
Evidence: planner_ablation.py:389 share = 0.5(p_after + p_first)/total, no bootstrap; smoke score_all.json gives startup_s share nan
(total 0) and rebuffer_ratio share -7.9e-17. LEDGER:404 hypothesis: "stall gains come mainly from the learned trigger" with no
numeric criterion.
Recommendation: report the two orderings' differences with their contrast CIs (already computed by `contrast`) rather than the share,
or bootstrap the share; define "mainly" (e.g. trigger-first share >= 0.5 with CI) before reading the score, or drop the word.

### F-planner-8: r11c's freeze over R13 variants rests on small, single-seed, uncommitted runs; R14 re-tested only the SSIM family -- still_true, low
Evidence: LEDGER:392 (R13-freeze) cites R13-ssimobj (:386, rp9 first 40 windows, seed 0), R13-maxup (:388, windows 0-599, seed 0),
R13-refetch/pilot3 (:390-391, 81 windows); none of these rows is committed (planner-5). R14's D2 replaces the SSIM evidence (1000
trainsel windows, 2 seeds, committed rows.tgz); `grep -ln "max_up\|refetch_frac\|r13a" pipeline/r14/*.py` -> nothing, so max_up and
refetch were not re-run. r11c's spec hash is intact: `sha256sum p11_specs/cand_r11c.json` -> 12e335a706aa8abc... = PREREG_R14.md:20.
Recommendation: disclose in PREREG_R14 D1 that the max_up/refetch rejections are ledger-only; this does not threaten validity (r11c is
the unchanged default) only the claim that "no variant beats it".

## Checked and found sound
- planner_ablation arms: planner_a1 = full_ml spec minus exactly the three abandon keys (dry spec files compared); the planner keeps
  stall10 in its objective (planner_a1_s0.spec.json "stall_net"), so "planner" includes a learned stall model: wording, not a defect.
- physics v5 on every arm including A1: r13.py:63 `use(penalized(getattr(pol,"fetch_rule",None) or abandon.fetch_a1, fill))`.
- dev-only guard: planner_ablation.play refuses splits outside r13.DEV_SPLITS = ("rp9","dev6","devcheck","trainsel") (r13.py:31).
- realplayer14 browser arm specs == simulator arm specs (test 1 passes); pilot14 window count 160 + 81 - 3 = 238 (re-derived).
- D2 rule committed before its full run: eebdaf7f 05:21:30Z < LEDGER:399 05:24:10Z < results commit 81d0d44f 13:37:19Z.

## Not verified
- The planner share for r11c under v5 on 3000 rp9 windows (R14F-dev-1 running, ~111/3000 windows when last checked).
- Whether D2's F2 rule was written before the pilot20 result was seen: pilot20 rows and the rule are in the same commit eebdaf7f
  (16 pilot20 files in that commit), so git cannot order them; file mtimes are not evidence.
- The browser pilot itself (never run); whether play.py/session.py/harness.py handle ":" arm names end to end in a real lane
  (only the fake MeasuredSession path was tested).
- dev6 under v5 (window cache absent; not checked further).
- D3/D4 (running elsewhere).

## Decision proposals for PREREG_R14
1. D1: keep r11c (sha256 12e335a7...) as the candidate; D2's selection found no feasible SSIM arm (selection.json feasible []), and the
   pre-stated F2 must not be relaxed post hoc (F-planner-1).
2. D6: register "comparator + ML trigger" and "ML planner + A1" as descriptive (no tests, no claim), with the numbers taken from the
   committed R14F-dev-1 score_all.json; report contrasts with CIs, not a bare Shapley share (planner-1, F-planner-7).
3. D6: either add the stall-conservative RobustMPC h8 (+/- trigger) to the descriptive arms or state that the decomposition is from
   TTP-MPC+A1 only (F-planner-6).
4. Limits (section 7): if pilot14 is not played and committed before the freeze, state "no browser ablation; simulator decomposition
   only; the trigger fired 2.2x more in the r11c browser pilot than in the simulator (1.031 vs 0.471 abandons/window)" (planner-3).
5. If the browser pilot is played: commit its scorer and a LEDGER hypothesis first, run it on a non-coordinator machine, require
   FCABR_REPO, and do not set SEALED_OK (F-planner-3, F-planner-5).
6. Section 0 / report: R13 dev/pilot figures and the max_up/refetch rejections are ledger-only (planner-5, F-planner-8); qualify
   FINAL_REPORT_2026.md:106 (planner-2 residual); append a LEDGER correction for LEDGER:401's "all 22 fail F2" (F-planner-2).
