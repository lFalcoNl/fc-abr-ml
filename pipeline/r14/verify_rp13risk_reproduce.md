# Verification (lens: reproduce) of section 5, "Why the ML could still fail RP13"

Verifier notes. Scratch copies of the auditor's scripts (output redirected away from the worktree) are in
/tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/verify_rp13risk_reproduce/.
Nothing sealed was opened (only look.json files, rows_look3.jsonl of burned RP9, t15_rp9, comps_f0.5, realplayer11/runs,
s13_dry/rows.jsonl, LEDGER, code, md).

## What I ran
1. Re-ran rp13risk_gap_v5.py and rp13risk_risk.py from /home/user/fc-abr/abr_v2 with python3 -I (output paths redirected):
   `diff` against rp13risk_gap_v5.out and rp13risk_risk.out -> identical. Re-ran rp13risk_pilots.py -> identical.
2. Independent re-derivation (my own code, not the auditor's) from rows_look3.jsonl x t15_rp9/rp9.jsonl x comps_f0.5/rp9_0_3000.jsonl:
   3000/3000 windows join. ML P.1203 real 4.1900 vs v5 unit 4.2529 -> -0.0628; windows with real abandons > v5 abandons: 258 (8.6%),
   mean abandons 2.57 vs 0.88; P.1203 diff there -0.3322, elsewhere -0.0375; QoE -0.3783; bitrate 14.0728 vs 14.2665 (-0.194);
   ML stalled 0.0090 vs 0.0083 (v5), 0.0037 (v4).
   RobustMPC margins (ML minus RobustMPC, browser vs v5 unit): stall_count 0.0080 vs 0.0097 (-0.0017); stalled 0.0087 vs 0.0093 (-0.0007);
   qoe_lin 2.0471 vs 0.9148 (+1.1323); rebuffer_s 0.0253 vs 0.0176 (+0.0077).
   Comparator real-minus-v5 means: QoE mpc -1.00, robustmpc -1.51, bola -0.83 (pensieve -0.45); bitrate mpc -0.84, robustmpc -1.36, bola -0.66.
3. look.json (test13, confirm13; seeds 13050/13051, units mean and s3): bba p1203 0.0533 [0.0426,0.0648] / 0.0280; bba ssim_db NI -0.1455
   [-0.1557,-0.1355] / -0.1069 (margin 0.2); robustmpc stall_count 0.0126 [0.0040,0.0213] p 0.0030, s3 0.0093 p 0.0313 / confirm13 0.0212.
   look2.json (RP10): robustmpc real stall_count 0.0090 p 0.0006, stalled 0.0115, rebuffer_s 0.0348 p 0.0025, qoe 2.1608; sim_not_registered
   stall_count 0.0125, stalled 0.0123, rebuffer_s 0.0296, qoe 0.9813.
4. Normal-approximation formula re-implemented: P = Phi((mu+NI-1.645 SE)/sqrt(SE^2+tau^2+se_sh^2)). bba p1203 mu 0.0183 SE .0052 tau .0179 se_sh .02
   -> 0.639; ssim -> 0.803; robustmpc count -> 0.805 (auditor 0.807); shift -0.054 -> 0.37 (matches sensitivity file: -0.045 0.50, -0.063 0.25).
5. s13_dry/rows.jsonl (40 windows): ssim_db ML 5-seed mean 20.7693 vs bba 20.8868, d -0.1175; p1203 d +0.0405 (unit seed i mod 5: -0.1165, +0.0267).
6. LEDGER.jsonl lines 376, 385-391 read: quotes match (-0.054 vs -0.009; +0.024 p 0.20; -0.13 dB NI p 0.001; "(local)" on 385, 387, 390 only).
7. Finding 2: `ls realplayer13/runs pipeline/p13_runs/rp9` -> No such file; `find / -xdev -name r11c_pool* -o score_r11c.json -o score_r13a.json` -> nothing;
   `git log --all --oneline -- realplayer13/runs pipeline/p13_runs/rp9` (main and worktree) -> empty; `git ls-files | grep` -> nothing;
   pilot13.py has --windows stepN, --tag, --lanes (fix is runnable as stated). R13_DESIGN.md:79 and :86 quotes match.
8. Finding 6: realplayer11/play.py:23 "physics v4, its own abandonment rule", body uses `use(pol.fetch_rule)` with p4.sim_config (p4.py:76 physics "v4"),
   no physics5.penalized wrapper; realplayer13/play.py:25 "physics v5, fill 0.5" via r13.play_one; r13.py:63 `use(penalized(... fill))`;
   gate_r13.py:358-360 sim_not_registered. FINAL_REPORT_2026.md: 1.98% (l.77), RobustMPC 3.13% (l.81), "same 4000 windows ... 13.32 and 0.63%" (l.92-93).
9. Finding 5: look3_descriptive.json real_minus_sim_qoe robustmpc -1.4941, ml -0.3587 (first block); grep of the PARTB8/FINAL/PREREG md and wider *.md
   for an explanation of the comparators' browser loss found none; PARTB8_REPORT.md:905-906 discusses only the ML gap.

## Verdicts
- rp13risk-1 HOLDS (high). All numbers reproduce. Caveat: the central shift -0.035 is a judgement between the 40-window pilot (-0.045) and
  the 81-window pilots (-0.02); the whole-week ML loss (-0.063) is of r10b (browser rows) vs r11c (sim), not the frozen r11c. Auditor's own
  sensitivity shows 0.25-0.95; "near coin flip" is fair.
- rp13risk-2 HOLDS (high). Files absent, never in git, 3 LEDGER entries marked (local).
- rp13risk-3 HOLDS (high). 0.807 vs my 0.805 by the closed form; look values match. Magnitude of tau (0.006) and shift SD are modelling choices.
- rp13risk-4 HOLDS (medium). All numbers reproduce; -0.13 dB and 81 windows are LEDGER prose only (not reproducible, file missing).
- rp13risk-5 HOLDS (medium) with a range slip: for MPC/RobustMPC/BOLA the real-minus-v5 losses are 0.83-1.51 QoE and 0.66-1.36 Mb/s; the
  quoted lower ends 0.45 and 0.5 belong to Pensieve-Puffer (QoE) or are rounded. The doubling of RobustMPC's margin (0.91 -> 2.05; RP10 0.98 -> 2.16) reproduces.
- rp13risk-6 HOLDS (medium) with two small slips: FINAL_REPORT_2026.md cite is lines 92-93 not 94-95; "v5 closes half to two thirds of the stall gap" is
  56% (rebuffer_s), 61% (longest), 71% (count), 87% (ML stalled) on RP9's week, and only 39% for the ML-minus-BOLA stalled margin.
