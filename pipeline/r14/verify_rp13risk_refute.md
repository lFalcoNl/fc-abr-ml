# Verifier (refute lens) on audit_rp13risk.md (section 5) - working notes

Scratch scripts: /tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/verify_rp13risk_refute/v1.py, v2.py (run with python3 -I, read-only).
No sealed row was opened. Only look.json, rows_look3.jsonl of burned RP9, realplayer11/runs, s13_dry/rows.jsonl, code and md files.

## rp13risk-1 (P.1203 vs BBA) - HOLDS, severity high (kept)
- Re-derived from look.json seed_13050 'mean' unit: test13 bba p1203 diff 0.0533 CI [0.0426,0.0648]; confirm13 0.0280 CI [0.0167,0.0397].
  SE 0.0057 / 0.0059, difference z = -3.12, so the week-to-week spread (tau 0.018) is real, not sampling noise.
- PREREG_R13.md:25-26 already names it the expected weakest browser test and accepts the risk (so it is disclosed, not hidden).
- LEDGER.jsonl:387/389/391 quotes confirmed (pooled browser margin vs BBA "about +0.006", 81-window +0.024 p 0.20).
- s13_dry/rows.jsonl (40 RP9 windows): p1203 ML(s0) 4.2354 vs bba 4.1939 (+0.0415 with s0; +0.0405 with seed mean).
- Counter-evidence found: (a) the audit's "-0.063 ML loss" is r10b in the browser (RP9 real rows) against r11c under v5 (rp13risk_gap_v5.py header).
  On the same 293 windows, r11c real-minus-sim(v4) P.1203 = -0.156 vs r10b -0.219 (v1.py), i.e. r11c loses ~30% less; whole-week r11c loss is
  about -0.045, not -0.063. The central shift used (-0.035 incl. BBA's -0.009) is already of that size, so the P 0.64 stands; the 0.25-0.37 rows
  of the sensitivity (-0.054/-0.063) are overstated.
  (b) BBA's browser loss (-0.009) rests on 40 windows (file absent); every other comparator loses 0.11-0.23 P.1203 in the browser
  (rp13risk_gap_v5.out), BOLA (buffer-based like BBA) -0.17. If BBA loses like BOLA the margin grows; direction of this error is unknown.
- Net: risk real (0.35-0.70), disclosed in PREREG_R13, not fixable for RP13.

## rp13risk-2 (dev evidence absent) - HOLDS, severity medium (re-rated from high)
- LEDGER.jsonl:385,387,390 carry "(local)" file markers; `ls realplayer13/runs pipeline/p13_runs/rp9` -> No such file; find / for r11c_pool*,
  score_r11c.json, score_r13a.json -> nothing; git log --all -- those paths -> empty; no ghost/origin branch tree holds them. git check-ignore does not
  ignore them (they were simply never committed).
- The "(local)" tag is itself a disclosure and PREREG_R13.md:25 quotes the pilot numbers, so nothing is hidden; but the numbers cannot be re-derived.
- Why not high: it does not change RP13's outcome or any registered test; RP13 itself will produce the first committed browser rows for Fugu/BBA
  (final.json carries the v5 sim column). It is an auditability gap of development evidence. "Unreproducible" is true; "20 of 60 tests" is a count of
  tests, not of tests at risk (audit's own table puts the Fugu/BBA stall tests at >0.97 true band).

## rp13risk-3 (RobustMPC stall count/share) - DOES NOT HOLD as stated, severity low
- Numbers reproduce (test13 0.0126 p 0.0030, s3 0.0093 p 0.0313; confirm13 0.0212; RP10 look2 real stall_count 0.0090 CI [0.0020,0.0160] p 0.0006).
- "Erosion": the RP9 shift is -0.0017 with SE 0.0028 (z -0.6, rp13risk_gap_v5.out), not distinguishable from 0; RP10's -0.0035 is against the v4 column
  (the audit's own item 6 says that column is the wrong physics).
- "ML stall share grows 2.4-3.1x vs RobustMPC 1.4-1.7x" is a v4 ratio. Against v5 (rp13risk_gap_v5.out) ML stalled real/v5 = 0.0090/0.0083 = 1.08,
  RobustMPC 0.0177/0.0177 = 1.00. The fix target "does not grow 2.4-3.1x" is mis-aimed; and item 6 itself says v5 removes most of the stall gap.
- The 0.80 comes from tau = 0.006, but test13 vs confirm13 differences are inside sampling noise (v2.py: stall_count z 1.30, stalled 0.69, BOLA 0.47/0.77;
  inverse-variance heterogeneity Q = 4.57 on 2 df, p 0.10). Treating sampling noise as week-to-week variance double counts it. Using the pooled sim margin
  0.0118 and the audit's own shift -0.0026+-0.0028, no tau: P(pass) = 0.92 (0.95 with test13's 0.0126; 0.78 with -0.005 shift; 0.77 only if the
  weakest seed 0.0093 is taken as truth, which double counts seed noise because RP13 mixes the 5 seeds over its windows).
- Direct browser evidence with the same candidate: RP10 real margin 0.009 on 4000 windows (SE ~0.0029) -> z~3.1 and RP9 (r10b) 0.0080. At 6000 windows
  SE ~0.0024. Still the thinnest family, but "one in five" is overstated (about 5-10%).

## rp13risk-4 (mean-SSIM NI vs BBA) - DOES NOT HOLD as stated, severity low
- Numbers reproduce: test13 -0.1455 CI [-0.1557,-0.1355], confirm13 -0.1069 (z of week difference 5.6: real week effect); dry run ML 20.7748 vs bba 20.8868;
  claim13.py:40-44 pass rule (p < alpha and diff.mean() > -margin) as quoted. Bitrate: ML 14.08 vs BBA 13.59 Mb/s on the dry run (ML higher).
- The only browser measurement of this very test (LEDGER.jsonl:389, 81 RP9 windows): -0.13 dB, NI p 0.001 - i.e. the test already passed in the real
  player, and -0.13 vs the 40-window sim -0.1175 means a browser shift of about -0.01. The audit's P 0.80 / 0.47 comes from an ASSUMED shift SD 0.03 and
  a "-0.05 dB" scenario four times larger than the only observation. With week values -0.1455/-0.1069/-0.13 (browser) the headroom to -0.2 is 0.05-0.09 dB
  against an SE of ~0.005 at 6000 windows. Estimate ~0.9. "Margin set before the browser deficit was measured" is literally true (R13-dev1 draft
  already had 0.2 dB) but the pilot then measured -0.13 and the freeze accepted it (LEDGER.jsonl:392).
- Not verified: pilot file absent (see 2), so p 0.001 cannot be recomputed; scaling the clustered SE of test13 down to 81 windows would give a
  larger SE than p 0.001 implies.

## rp13risk-5 (comparator gap unexplained) - HOLDS, severity low
- rp13risk_gap_v5.out reproduces: robustmpc qoe_lin real 11.2704 vs v5 12.7810 (-1.51), bitrate 11.94 vs 13.30; mpc -1.00 QoE; bola -0.83 QoE
  (the claim's "0.45-1.6" lower end is Pensieve's -0.45, which is not in the list MPC/RobustMPC/BOLA). grep of PARTB8_REPORT.md, FINAL_REPORT_2026.md,
  PREREG_RP9/10: no explanation of comparators' browser loss (PARTB8_REPORT.md:905-908 is about the ML). So "never explained" is true.
- Mitigation already in code: realplayer11/decider.py docstring: "the exact Python controllers behind a Unix socket", fed by the player's measured
  fetch_s (control.Download), so the comparators are not a different port; the gap is the controllers meeting real fetch timings, which the
  simulator does not reproduce. It favours the ML, does not affect any pass/fail risk, hence low (paper-validity note only).
- Also: the "ML loses 0.38 QoE" reference is r10b-real vs r11c-v5 (candidate mismatch).

## rp13risk-6 (sim column is v4 in RP9/RP10 harness) - HOLDS, severity low
- realplayer11/play.py:23 docstring "physics v4"; _sim_metrics uses p4.sim_config -> pipeline/p4.py:76 {"physics": "v4"} with `use(pol.fetch_rule)`
  (no `penalized`). realplayer13/play.py:25 "physics v5, fill 0.5" via r13.play_one; pipeline/r13.py:63-64 `with use(penalized(..., fill))` around
  simulate(..., sim_config(True)). gate_r13.py:358-360 writes it as sim_not_registered. FINAL_REPORT_2026.md:94-95 does not label the physics of
  "the simulator on the same 4000 windows" (line 51 labels another table v4).
- Qualifier: in the audit's v4-vs-v5 columns the v4 column is r10b (RP9 rows) and the v5 column is r11c, so "v5 closes half to two thirds of the stall
  gap" mixes candidate and physics. The comparators (same policy in both columns) show the physics effect cleanly: robustmpc stalled 0.0130 -> 0.0177,
  bola 0.0070 -> 0.0133 (browser 0.0177 / 0.0167), so the point stands. Descriptive, not registered: cosmetic labelling issue.
