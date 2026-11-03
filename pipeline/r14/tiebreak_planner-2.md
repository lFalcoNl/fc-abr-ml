# Tiebreak planner-2 (verdict: does not hold as stated; residual low-severity wording point)

Checked in /home/user/fc-abr (read only):
- pipeline/FINAL_REPORT_2026.md:103 "The ML is a system: planner plus its own abandonment rule." ; :104-106 "Most of the win comes from using in-download progress (abandonment), not from the planner alone."; :110-111 "What it does not cover: whether the planner alone, under A1, beats them. It does not (PREREG8C/8D)." Same in PREREG9.md:162-170 and PARTB8_REPORT.md:685-689. So the system-not-planner wording the fix asks for is already in place; no sentence credits the planner without an ablation (the finding's own test passes).
- p9_runs/fb_p0_a1/screen_dev6.json (python): pass False, 31/48; ttp_mpc qoe_lin diff -0.0012 p 0.564 (7/8 tests pass, all stall tests pass p<=0.0084); ttp_mpc6 2/8 (QoE +0.0071 p 0.108, stalls not passed). Finding's numbers reproduce.
- TEST_LOOKS.jsonl:21,23 PASS false, 165/192 and 133/137; LEDGER.jsonl:337 "TTP-MPC6 with the trigger ties the ML on every stall metric and nearly on QoE (+0.009, n.s. ...)".
- Mislabel in the finding: the stall tie is with TTP-MPC6+trigger, not TTP-MPC+trigger (PARTB8_REPORT.md:667-678: TTP-MPC+trigger stalled 2.00% vs ML 0.87-0.93%). The refuter is right on this.
- Smoke (pipeline/r14/planner_ablation_smoke.out:358-371, 20 windows): shares qoe 0.01, stalls 0.00, p1203 -0.03 reproduce, but one stalled window only; descriptive and weak (both verifiers agree).
- Residual: FINAL_REPORT_2026.md:106 "The ML keeps the highest QoE ... with or without the trigger" is a point-estimate statement; vs TTP-MPC (A1) it is -0.0012 n.s. and vs TTP-MPC6+trigger +0.009 n.s., so "highest" should be qualified as "not significantly above TTP-MPC/TTP-MPC6". Wording only.

Verdict: finding as stated (paper must change claim, medium) does not hold; report already claims the system. Low-severity wording tweak on :106 only.
