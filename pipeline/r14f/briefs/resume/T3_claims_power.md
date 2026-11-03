# T3: small primary claim set + power analysis for PREREG_R14 (DRAFT; nothing is frozen)

Read pipeline/r14f/briefs/resume/COMMON_R.md first. Tag: t3claims. Files you may change: pipeline/claim14.py,
pipeline/test_claim14.py, pipeline/prereg14_check.py, pipeline/PREREG_R14.md (section 3 Claim and section 8 Constants only),
new pipeline/r14/power14.py and pipeline/r14/results_power/. Keep DRAFT=True markers. Do not touch gate_r14.py or claim13.py.

Owner's decision (DECISIONS.md 20:10Z, T3): PRIMARY claim set = linear QoE (qoe_lin) and rebuffer_s vs EACH comparator of the
registered pool, multiplicity-corrected (Holm) at alpha 0.05 over the 2 x K primary tests; P.1203 and every other test
(rebuffer_ratio, stall_count, longest_stall_s, stalled, startup, bitrate, ssim*) SECONDARY, reported with the same bootstrap but
not part of the pass/fail. Units: keep claim14's units (5-seed mean and each seed) but state the rule for "passes": ALL primary
tests pass after Holm in the 5-seed-mean unit AND (decide and document) the per-seed rule. Sample size from a power analysis on the
development margins discounted by RP13's measured browser-vs-simulator shrinkage, target >= 90% power for the WEAKEST primary
test; three looks confirm14 (sim) -> test14 (sim) -> rp14 (browser, M=50 machines x 120 windows = 6000) as drafted.
The pool is being redesigned (T2: released-code comparators); write everything in terms of claim14.comparators() so the names can
change; use today's 10 names for the numbers.

Do:
1. claim14.py: PRIMARY = {qoe_lin, rebuffer_s} x comparators with Holm (implement holm(pvalues) and the decision), SECONDARY
   = the rest; keep the NI machinery available but OUT of the primary decision (the owner's set is superiority only); update
   test_list/TESTS, the final verdict function, power_table; update test_claim14.py (new tests: Holm ordering, a secondary never
   decides, the per-seed rule); prereg14_check constants.
2. Shrinkage from RP13 (burned, readable): rows_final.jsonl has per window 'real' and 'sim' metrics for ml and each of 6
   comparators. For each comparator and metric compute the paired per-window difference (comparator - ml for lower-is-better,
   ml - comparator for higher) in real and in sim, and the shrinkage = mean real diff / mean sim diff with a clustered-bootstrap CI
   (recording clusters as claim13: see common.clustered_bootstrap; windows carry their recording id in the rows or via the
   draw tables pipeline/p13_runs/... — find it, cite file:line). Also the variance ratio real/sim. Write pipeline/r14/power14.py
   to compute this and a table pipeline/r14/results_power/shrinkage_rp13.md.
3. Dev margins: from pipeline/r14/results_comparator_hardening/full/score.txt and score.json (D3, r11c 5-seed mean vs every
   comparator arm, 2500 rp9 windows) take mean diff and SD per primary test and comparator; apply the shrinkage of the matching R13
   comparator (for ttp_mpc / cons_* use the nearest: mpc / robustmpc / bola; say so); power per test at n = 1500, 3000, 4800, 6000
   with the clustered-bootstrap SE scaled by sqrt(n_ref / n) (state the ICC assumption); Holm-adjusted alpha for the weakest test;
   n needed for 90% power per test; joint power lower bound. Table pipeline/r14/results_power/power_r14.md; extend
   claim14.power_table if that is where it belongs.
4. PREREG_R14.md section 3: rewrite the claim as above (primary/secondary, Holm, units, looks, the power table and the chosen n
   with its justification; note that n is a DRAFT until T2's margins replace D3's); section 8 constants; prereg14_check must pass
   (`cd pipeline && python3 prereg14_check.py PREREG_R14.md`) and `python3 -m pytest -q -p no:cacheprovider test_claim14.py` must pass.
5. Report with the two tables inline and every open decision listed for the owner.
