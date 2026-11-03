# Work package T3: claim14 and the comparator/metric helpers (Sonnet implementer)
Read pipeline/r14f/briefs/fix/COMMON_B.md first. Files you own: pipeline/claim14.py, pipeline/prereg14_check.py, pipeline/from_findings14.py
(comparator specs, CONSERVATIVE, p1203 helpers, failure_row, impute/tipping-point) and a new pipeline/test_claim14.py.
Report: pipeline/r14f/fix_T3_claim.md. claim13.py and common.py are locked: never edit them; claim14 wraps or re-implements.

Draft decisions to implement (all marked DRAFT in code comments; the owner freezes them later):
- Pool: comparators() = R13's six (fugu, bba, mpc, robustmpc, bola, pensieve_puffer) + ttp_mpc (PREREG9 frozen 'ttp_mpc_p4|h5|mu16|lowest')
  + three stall-conservative fixed specs from from_findings14.CONSERVATIVE (robustmpc_h8 = 'robustmpc|h8|mu16|own', mpc_h8 =
  'mpc|h8|mu24|lowest', bola_bt12 = 'bola|bt12|lowest'), labels cons_robustmpc_h8, cons_mpc_h8, cons_bola_bt12. EXTRA_COMPARATORS lists
  the four. The harness COMPARATORS must equal this list (gate checks it; T2 reads it from claim14).
- Tests per comparator (TESTS): superiority on qoe_lin, rebuffer_s, rebuffer_ratio, stall_count, longest_stall_s, stalled; non-inferiority
  on startup_s (max(10% of comparator mean, 0.25 s)), bitrate_mbps (2%), ssim_db (0.2 dB). P.1203 leaves the primary family (F-metrics-1,
  metrics-1, RP13 result): SECONDARY carries p1203 (registered 4K input), p1203_14 and p1203_1080 reported with CI under both seeds, no
  pass/fail. Make the primary family a module constant PRIMARY_P1203 = None with a documented alternative ('ni', margin) so the owner can
  switch before the freeze; prereg14_check must assert the PREREG text matches the code.
- Against the three conservative comparators the stall tests are NON-INFERIORITY with margins NI_STALL = {rebuffer_s: 0.02 s,
  rebuffer_ratio: 0.0001, stall_count: 0.01 per window, longest_stall_s: 0.02 s, stalled: 0.005}; against the other comparators they stay
  superiority. QoE stays superiority against everyone. Write the margins as DRAFT constants and in the docstring say they were set after
  D1 (disclosed) and must be fixed before the draw.
- Units: simulator = 5-seed mean and each seed; browser = the ML slot. Intersection-union; alpha 0.05; bootstrap common.clustered_bootstrap
  B = 10,000 (locked); SEED_DECIDE 14050, SEED_REPORT 14051; every CI printed with its level (95%); format_p as now.
- Report superiority and non-inferiority counts separately (statistics-4): final() returns {'passed','of','sup_passed','sup_of','ni_passed','ni_of'}.
- Failed windows (D11 draft): MAX_EXCLUDED = 30 (0.5% of 6000); final(rows, failed) excludes them from every slot, lists them, and adds a
  per-slot failure table from each failed row's tries; sensitivity = a tipping-point report (how many ML-worst imputations flip each
  primary test), replacing the degenerate 1200 s imputation (F-statistics-3); impute the ML's worst PLAYED value per metric.
- Robustness co-report (statistics-2, non-decisive): for each primary test also report a cluster sign-flip p (own implementation on the
  same clusters, same seed) next to the percentile-bootstrap p.
- Lost machines (F-statistics-2 / F-rp13risk-6 draft rule, in claim14.LOST_MACHINE_RULE text + a function): the analysed sample may exclude
  whole machines that never pushed a first segment by a count-based deadline (set by the gate from launch time), never partial machines;
  minimum analysed n = 4800 (40 machines); owner14 keeps the seeds balanced under any whole-machine exclusion; the rule is applied by the
  gate before any result is seen and recorded as an amendment-free registered rule.
- Power table (F-statistics-6): a function power_table(dev_rows) that, from D1's score.json diff/p per test, gives the plug-in power at
  n = 4900/6000/12000; prereg14_check does not need it; write it so the PREREG writer can paste its output.
Tests (pipeline/test_claim14.py): claim14.tests equals claim13.tests on the same rows/seed when EXTRA_COMPARATORS is empty and the P.1203
switch is 'r13' (parity); the NI stall tests pass/fail as designed on synthetic rows; counts separate; MAX_EXCLUDED and the per-slot table;
tipping point on synthetic rows; sign-flip p is in [0,1] and equals the percentile p's direction; comparators() length 10; `python3
pipeline/claim14.py --self-test` OK; `python3 pipeline/prereg14_check.py pipeline/PREREG_R14.md` runs (it will still list open markers).
Record every command and output in your report.
