# Verification (lens: refute) of audit "3. Statistics"

Method: opened cited files/lines in /home/user/fc-abr, re-ran scripts, looked for counter-evidence. Only allowed data touched
(look.json files, rows_look3.jsonl of the burned RP9 week, md/code, LEDGER, TEST_LOOKS).

## statistics-1 (auditor: high) -> holds, re-rated medium
- Re-read look1/look2.json (RP10): look 1 robustmpc rebuffer_s +0.01805 p 0.09239 not passing; look 2 +0.03481 p 0.0025. Reproduced.
- claim_rp10.py:21-26 and gate_rp10.py:255 as quoted. TEST_LOOKS line 34 final at look 2. FINAL_REPORT_2026.md:87-88 quotes the margin
  without caveat (grep bias -> no hits).
- Independent Monte Carlo (own code, seed 777, 400k runs, scratch mc.py): E[est at look 2 | stop at 2] = 0.0308 (theta 0), 0.0321 (0.01),
  0.0339 (0.02), 0.0347 (0.0235), 0.0367 (0.03). Matches the auditor's table; the look-2 boundary in estimate units is 0.0266, so the
  estimate is truncated from below. A theta of 0.0235 reproduces 0.0348.
- Counter-evidence looked for: independent RP9 week (r10b) gives robustmpc rebuffer_s +0.0253, close to the corrected 0.0235, so the
  correction is plausible. Against: (a) the PASS and type I error are untouched (auditor says so too); (b) the SE of the estimate is
  0.012, so the 0.011 correction is inside the noise and the "power 0.75" is a point value, not an interval; (c) audit_rp13risk.md
  section 5.3 already notes the bias (line 130) and sizes risk from test13 simulator margins plus a browser shift, not from the
  RP10 margin alone (rebuffer time P 0.98 there). (d) conditioning on the observed look-1 estimate (0.018) gives a smaller correction
  (E[est] 0.032 at theta 0.0235), so the exact corrected value depends on the estimator chosen.
- Verdict: real, but a forecasting/reporting caveat; no effect on any registered decision. Medium.

## statistics-2 (medium) -> holds as fact, re-rated low
- common.py:242 as quoted. Re-ran statistics_sensitivity.py on p9_runs/sealed_rp9/rows_look3.jsonl with --check look3.json:
  "registered column ... OK, exact" (1m34s). Ratios basic/pct up to 5 only at the 1/10001 floor (decision irrelevant).
- statistics_null_sim.out: registered p holds level under equal-mean nulls (0.0500, 0.0520, 0.0427 at 0.05). In null C the percentile p
  is the better-calibrated one (basic 0.0367), i.e. "most favourable" is a power/asymmetry property under the alternative, not a
  liberal test. The reverse (registered fails, other passes) occurs for stall_count vs t (1-6%), so it is not one-directional.
- The statistic is registered in PREREG_RP9.md:102, PREREG_RP10.md:63, PREREG_R13.md:46 as a one-sided clustered paired bootstrap and
  the code is locked and public; the "variant not disclosed" point is true only at the level of the exact p-value definition.
- The extrapolation to test13's weakest (p 0.0313 -> ~0.049 under sign-flip) is a ratio from RP9 stall metrics applied to another
  week; not verified (test13 rows are forbidden). Also the sign-flip null (symmetry) is a different null than mean-zero.
- Verdict: reasonable robustness-table suggestion, not a defect. Low.

## statistics-3 (medium) -> holds partly, re-rated low
- TEST_LOOKS.jsonl line 35 (PREREG_S11 logged 2026-10-30T23:45:34Z, no result) and LEDGER.jsonl line 382 (abandoned, unseen, 2024-08
  burned) confirmed. ls p11_runs/sealed_s11 -> only ml.jsonl (1,683,669 B). gate_s11.py:68-72 check_looks refuses only on a result.
- Counter-evidence: FINAL_REPORT_2026.md mtime 2026-10-30 23:33:12 and PARTB8_REPORT.md 23:30:12, i.e. BEFORE S11 was logged (23:45) and
  before R13; the "full record" table also lacks confirm13/test13/RP13. So the omission is staleness of a report that predates S11 and
  R13, not concealment; the abandonment is in the LEDGER (the project's append-only record of iterations and decisions) and
  PREREG_R13.md:55 excludes 2024-08 explicitly ("draw_s11's set minus 2024-08") and PREREG_R13.md:17 references PREREG_S11. R13 report
  does not exist yet. The auditor's "claims a full record" cites a document that could not contain S11.
- Still true: TEST_LOOKS.jsonl has no abandonment line and gate_s11.py would still run on the burned week. Cheap fix, owner-only risk.
- Verdict: low.

## statistics-4 (low) -> holds, low
- Re-derived from p13_runs/sealed_test13/look.json (seed 13050, mean unit): fugu/mpc/robustmpc/bola startup diff -0.0 CI [-0,0]; bba ssim_db
  -0.1455 CI [-0.1557,-0.1355] margin 0.2; fugu ssim_db +0.4931; robustmpc ssim_db +0.2215 (CI low 0.205, 0.005 from the margin: a
  second thin NI test the auditor did not name); mpc ssim_db +0.0027.
- Mitigation found: FINAL_REPORT_2026.md:85-86 already reports NI separately and states bitrate vs TTP-MPC is 0.05 Mb/s lower; PREREG_R13.md
  :41,:60 states the NI margins. The counting issue is presentation only.

## statistics-5 (low) -> holds, cosmetic (none/low)
- common.py:36 BOOT=10000, :241 quantile at alpha/2; claim_rp9.py:40-47 passes alpha=nominal; PARTB8_REPORT.md:785 "95% CI" for a 95.48%
  interval. MC SE of p at 0.00068 = sqrt(0.00068*0.99932/1e4) = 0.00026. RP10 look-1 p-values on non-passing tests were 0.0015-0.092,
  none within MC error of 0.00068; passing tests sit at the 1/10001 floor where MC noise is nil. No decision affected.

## statistics-6 (low) -> holds, low
- gate_rp10.py:150,157 and gate_r13.py:253,278 as quoted (MACHINES 10 / 60, both multiples of 5). But the registered browser unit is the
  pooled ML slot (PREREG_R13.md:50, claim13.final: 6 comparators x 10 = 60), paired within window on one machine; no per-seed browser
  statement is registered anywhere. Only exploratory per-seed statements are affected.

## statistics-7 (low) -> holds, low
- realplayer13/play.py:114-116 prints per-slot qoe/rebuffer; rp13_machine_keeper.sh:16,32-33 appends to gate_run.log; RP13_WORKER.md
  forbids opening/reading "the rows" (line 4, 22) but does not name gate_run.log. Counter: each machine's log covers only its own 100 of
  6000 windows, is git-excluded (rp13_machine_setup.sh:14), nothing locked can be changed in response; the auditor concedes no statistical
  consequence. Discipline gap only.

## statistics-8 (low) -> holds, low
- harness.py:65 SESSION_TIMEOUT_S = 1200.0; :214-221 raise. The replay rule IS registered: PREREG_RP9.md:132-133 and PREREG_RP10.md:89
  ("windows in flight replay from scratch, unseen"), inherited by R13 (PREREG_R13.md:62-66 / AMENDMENT_RP13_1.md:63). What is missing is
  only a rule for repeated failure of the same window. Counted 32 "lane failure" restart lines in rp10_ops logs (+3 "exit 1" per
  PARTB8_REPORT.md:1024-1025 = 35); lines do not name the slot. PARTB8_REPORT.md:1028-1029: none recurred on replay.
  No observed selection; hygiene gap.
