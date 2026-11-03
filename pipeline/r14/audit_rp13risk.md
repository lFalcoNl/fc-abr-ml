## 5. Why the ML could still fail RP13 (browser, new pool)

Auditor "rp13risk" (R14 audit, 2026-11-03). Scope: the 60 primary tests of `claim13.py` (10 metrics x 6 comparators) as
they will be run once on RP13's 6000 browser windows (week 2023-12-01..07, `p13_runs/draw_r13.json` `"rp13": "2023-12-01"`).
Data used: only the committed look files (`p13_runs/sealed_test13/look.json`, `sealed_confirm13/look.json`,
`p11_runs/sealed_rp10/look1.json`, `look2.json`, `p9_runs/sealed_rp9/look3.json`), the burned RP9 week's rows
(`p9_runs/sealed_rp9/rows_look3.jsonl`, 2024-07, development data since `LEDGER.jsonl:369` R11-start), the R11 simulator
runs on that week (`p11_runs/t15_rp9/rp9.jsonl` = r11c under physics v5, `p10_runs/comps_f0.5/rp9_0_3000.jsonl` =
the comparators under v5), the ML-only real pilots in `realplayer11/runs`, the gate's 40-window dry run
(`p13_runs/s13_dry/rows.jsonl`, RP9-week windows 0-39) and the LEDGER. No sealed row of RP10, S11, confirm13, test13 or
RP13 was opened; nothing of 2023-12, 2024-04, 2024-08, 2023-11 or 2023-02 was read. Every number below was recomputed by the
scripts `pipeline/r14/rp13risk_*.py` (outputs `rp13risk_*.out`; run with `python3 -I`, read-only on the main checkout).

**Verdict.** RP13 is more likely to fail than to pass, and the record already knows where: the registered protocol
itself names P.1203 against BBA as "the expected weakest browser test" and "accepts that risk" (`PREREG_R13.md:25-26`).
Quantified from development data, that test is near a coin flip (probability of passing about 0.35-0.70, central 0.64),
because the ML loses 0.06 P.1203 in the browser (its false abandonments refetch rung 0; -0.33 in the 8.6% of windows
where it abandons more than the simulator says) while BBA, which has no learned trigger, loses almost nothing. Next come
the mean-SSIM non-inferiority against BBA (headroom 0.05-0.09 dB before the 0.2 dB margin; about 0.80), the RobustMPC
stall-count and stall-share tests (projected browser margin +0.010 with SE 0.0024 and a between-week spread of 0.006;
about 0.80), and the BOLA stall tests (about 0.90). The remaining 50 tests are safe. Treating the comparator groups as
independent, the chance of 60 of 60 is about 0.3 (the tests are positively correlated, so this is a lower bound; the
upper bound is the weakest single test, 0.64). The browser-vs-simulator gap is largest not in the ML but in the
MPC-type and BOLA comparators, which lose 0.45-1.6 linear QoE and 0.5-1.4 Mb/s between physics v5 and Chromium; this
inflates the ML's QoE, bitrate and P.1203 margins against those four comparators by 0.45-1.2 QoE and is nowhere
explained in the record. The single most important problem for the paper, whatever RP13's outcome, is that the only
browser evidence for Fugu and BBA (20 of the 60 tests) is LEDGER prose about pilot files marked "(local)" that are not
in the repository and not on this machine.

### 5.1 P.1203 against BBA is a near coin flip in the browser (high)

**Claim.** The one test the protocol registered as its weakest has a projected browser margin of about +0.02 with a
predictive standard deviation of about 0.03; the probability of passing it is 0.35-0.70 depending on the size of the
ML's browser loss, 0.64 at the pilots' central value.

**Evidence.**
- Simulator margins (5-seed mean unit, deciding seed 13050; `rp13risk_risk.out`): test13 (2023-02, 3000 windows)
  `bba p1203 sup 0.0533 [0.0426, 0.0648] p 0.0001`; confirm13 (2023-11, 1500) `bba p1203 sup 0.0280 [0.0167, 0.0397]`;
  the gate's dry run on RP9-week windows 0-39 (`p13_runs/s13_dry/rows.jsonl`): `p1203 ML 4.2344 bba 4.1939 (d +0.0405)`.
  The margin already halves between two simulator weeks (between-week SD used below: 0.018).
- The ML's own browser loss of P.1203, measured on the whole RP9 week (3000 windows; browser = RP9's real r10b rows,
  simulator = r11c under v5, seed i mod 5 as the browser unit; `rp13risk_gap_v5.out`):
  `p1203 real 4.1900 | v4 4.2574 | v5 unit 4.2529`, i.e. -0.063 against v5;
  `ML P.1203 real-v5: all -0.0628; windows with extra real abandons -0.3322 (n 258); others -0.0375`;
  `windows where real abandons > v5 abandons: 258 (8.6%); mean real abandons there 2.57 vs v5 0.88`. On the ML-only r11c
  pilot of 293 hard-biased windows (`realplayer11/runs/r11c_pilot.jsonl`, `rp13risk_pilots.out`): `p1203 real 3.9035 sim
  4.0599 real-sim -0.1564 se 0.0128`, `abandons 1.0307 vs 0.4710`. The cause is the record's own: `LEDGER.jsonl:389`
  "Cause: refetch at rung 0 after an abandonment (deep dips), with 4x more abandonments in the real player than in the
  simulator".
- BBA's browser loss is small: `LEDGER.jsonl:387` (R13-pilot1, 40 RP9-week windows) "ML real-minus-sim P.1203 -0.054 vs
  BBA -0.009". BBA has no trigger; its only browser cost is A1's.
- The browser margins the record has: `LEDGER.jsonl:389` (81 windows) "P.1203 ML-BBA +0.024 (p 0.20)";
  `:391` (the same 81 windows, second run) "r11c-BBA P.1203 +0.024 (-0.018 to +0.072)"; `:387` (40 windows) "P.1203
  ML 4.329 vs BBA 4.358"; `:389` "Pooled with pilot1, P.1203 vs BBA about +0.006: the weakest browser test".
- Projection (`rp13risk_risk.py`, method in 5.7): browser shift -0.035 +- 0.020 (pilot1's -0.054 vs -0.009 = -0.045;
  pilots 2/3's +0.024 against a simulator margin of about +0.04 on that week = -0.02), browser SE at 6000 windows
  0.0052 (test13's 0.0057 at 3000, scaled, times 1.3 for browser noise), between-week SD 0.018:
  `bba p1203 sup test13 0.0533 confirm13 0.0280 shift -0.0350 se_sh 0.0200 mu_proj 0.0183 SE6000 0.0052 tau 0.0179
  P_nov 0.970 P 0.639`. Sensitivity (`rp13risk_sensitivity.out`): shift 0 -> 0.95-0.99; -0.020 -> 0.82; -0.045 -> 0.50;
  -0.054 (pilot1's ML loss with no BBA loss) -> 0.37; -0.063 (the whole-week ML loss) -> 0.25. On a confirm13-like week
  every row is 0.3-0.5 lower.

**Why it matters.** This is the most likely single cause of an RP13 FAIL, and it is the ML's own browser weakness
(false alarms of the trigger, rung-0 refetch), not a comparator artefact. The protocol accepted it knowingly
(`PREREG_R13.md:26`), which is honest; the paper must report the pre-run estimate and, if RP13 fails here, say that the
failure was forecast and why.

**Fix and test.** Nothing may change for RP13 (frozen). For R14 the development target is the ML's P.1203 loss in the
browser: (a) measure it on a committed full-pool browser pilot of r11c on RP9-week development windows (section 5.2);
(b) the two levers the record names, a trigger trained on real progress (`realplayer11/runs/r10b_obs.jsonl`, 10207
real downloads) and a refetch above rung 0 (r13a's graded refetch did not help in the browser, `LEDGER.jsonl:391`; the
clairvoyant bound and an outage-conditioned refetch rung are untried); acceptance: ML real-minus-v5 P.1203 on the pilot
windows within 0.02 of BBA's, with no stall test lost in the v5 simulator on dev6/devcheck/rp9. Test: rerun
`rp13risk_gap_v5.py` against the new pilot rows; the shift column for `bba p1203` must be within +-0.02.

### 5.2 The development evidence behind the freeze is not in the repository (high)

**Claim.** The R13 development score on RP9's week and the three real-player pilots that justified freezing r11c
against the new pool exist only as LEDGER prose; their files are marked "(local)" and are neither committed nor on this
machine. The browser behaviour of Fugu and BBA (20 of RP13's 60 tests) is therefore not reproducible and rests on 40-81
windows.

**Evidence.**
- `LEDGER.jsonl:385` `"file": "pipeline/p13_runs/rp9/score_r11c.json (local)"`; `:387` `"file":
  "realplayer13/runs/r11c_pool.jsonl (local)"`; `:390` `"file": "pipeline/p13_runs/rp9/score_r13a.json (local)"`.
- `ls realplayer13/runs pipeline/p13_runs/rp9` -> `No such file or directory` (both); `find / -xdev -name 'r11c_pool*'
  -o -name 'score_r11c.json' -o -name 'score_r13a.json'` -> nothing; `git log --all --oneline -- realplayer13/runs
  pipeline/p13_runs/rp9` -> empty. `realplayer13/` holds the harness and `pilot13.py` but no `runs/`.
- What those files held is the only browser evidence for the two new comparators: `LEDGER.jsonl:387` "ML QoE 14.39 vs
  Fugu 4.76, BBA 13.14" (40 windows); `:389`, `:391` (81 windows). For Fugu the record's own caveat applies: the
  simulator's TCP_INFO "can only flatter Fugu's predictor in the simulator" (`R13_DESIGN.md:79`), and in the browser an
  A1 abandonment gives Fugu "a fresh connection's (cwnd 10, no delivery-rate sample)" (`:86`): Fugu's browser behaviour
  can differ from the simulator's in either direction and was seen on 40 windows.
- Contrast: every other development comparison in this section could be recomputed from committed rows
  (`p9_runs/sealed_rp9/rows_look3.jsonl`, `p11_runs/t15_rp9/rp9.jsonl`, `p10_runs/comps_f0.5/rp9_0_3000.jsonl`,
  `realplayer11/runs/*.jsonl`).

**Why it matters.** Whatever RP13 shows, the paper's account of why r11c was frozen against Fugu and BBA, and the
pre-run risk estimate for the P.1203 and SSIM tests, cannot be audited. If RP13 fails on a BBA or Fugu test, there is
no development browser data on which to diagnose it.

**Fix and test.** (a) If machine 0's R13 container still has `realplayer13/runs/*.jsonl` and `p13_runs/rp9/*.json`,
commit them under `pipeline/r14/` (they are development data). (b) Otherwise rerun the pilot and commit its rows:
`cd abr_v2 && python ../realplayer13/pilot13.py --windows step10 --tag r14_pool_rp9 --lanes 8` (300 RP9-week windows,
all 7 slots; the ML-only run of 293 windows took 7696 s (`realplayer11/runs/r11c_pilot.log`), so about 15 h on one
machine or 2 h on 8); `step5` (600 windows) gives SEs of about 0.012 on P.1203 and 0.025 dB on SSIM for the BBA shift.
Test: `rp13risk_gap_v5.py` extended to the new rows must print a `bba p1203` and `bba ssim_db` shift with SE, and the
numbers must be quoted in the report instead of the LEDGER prose.

### 5.3 The RobustMPC stall-count and stall-share tests lose margin in the browser; about one chance in five of failing (high)

**Claim.** The browser erodes the ML's count-type stall margins against RobustMPC (shift -0.002 to -0.004 on two
weeks) while it widens the duration-type ones; test13's +0.0126 projects to about +0.010 in the browser with SE 0.0024
at 6000 windows and a between-week SD of 0.006, so P(pass) is about 0.80 (0.65-0.95 across the plausible inputs).

**Evidence.**
- Simulator margins: test13 `robustmpc stall_count sup 0.0126 [0.0040, 0.0213] p 0.0030` (per seed: `s3 0.0093 p
  0.0313`, the brief's known fact, verified); `stalled 0.0137 [0.0077, 0.0198]`; confirm13 `stall_count 0.0212`,
  `stalled 0.0172`; RP9 week under v5 (r11c unit i mod 5, `rp13risk_gap_v5.out`): `stall_count 0.0097`, `stalled 0.0093`.
- Browser shift, RP9 week, per window (browser r10b minus v5 r11c, clustered SE): `robustmpc stall_count ... shift
  -0.0017 se 0.0028`, `stalled shift -0.0007 se 0.0027`, but `rebuffer_s shift +0.0077 se 0.0058`, `longest_stall_s
  +0.0075`. RP10's week (look 2, 4000 windows, real minus the harness's simulator column): stall_count `0.0090` real vs
  `0.0125` sim (-0.0035), stalled `0.0115` vs `0.0123` (-0.0008), rebuffer_s `0.0348` vs `0.0296` (+0.0052), longest
  `0.0421` vs `0.0292` (+0.0129) (`p11_runs/sealed_rp10/look2.json`, keys `real` and `sim_not_registered`).
  The mechanism: the browser multiplies the ML's stall share more than RobustMPC's (RP9: ML `stalled real 0.0090 | v4
  0.0037`, 2.4x; RobustMPC `0.0177 | 0.0130`, 1.4x; RP10 from `FINAL_REPORT_2026.md:77,81`: ML 1.98% vs 0.63%, 3.1x;
  RobustMPC 3.13% vs 1.86%, 1.7x), while stall durations grow for both (RobustMPC `rebuffer_s real 0.0553 | v5 0.0412`).
- The browser's SE at 6000 windows: RP9 real clustered SE 0.0022 at 3000 -> 0.0016; RP10 real CI `[0.0020, 0.0160]` at
  alpha 0.01609 -> SE 0.0029 at 4000 -> 0.0024; the larger is used.
- RP10's +0.009 is itself biased upward by the early stop (section 3.1 of the statistics audit,
  `pipeline/r14/audit_statistics.md:27-75`); the analysis here uses test13's fixed-size margins, as that section asks.
- Result (`rp13risk_risk.out`): `robustmpc stall_count ... mu_proj 0.0100 SE6000 0.0024 tau 0.0060 P_nov 0.995 P 0.807`;
  `robustmpc stalled ... P 0.970`. Sensitivity: with test13's weakest seed as the truth (0.0093) and the shift, P 0.65;
  with confirm13's margin (0.0212), 0.98. A multiplicative model (browser stall count = a x simulator's, a = 1.13 for
  the ML and 1.01 for RobustMPC as on RP9's week) gives a browser margin of 0.011-0.012, z 4.6-5.1 at 6000 windows
  (`rp13risk_sensitivity.out`); the count-type margin is thin mainly because of the week, not the browser.

**Why it matters.** The five RobustMPC stall tests are the thinnest stall tests on every week seen (RP9 real p 0.0003,
RP10 real p 0.0025 on 4000 windows, test13 s3 p 0.031). They are one family (strongly correlated), so this is one
one-in-five risk, not five.

**Fix and test.** None is possible for RP13. For R14 the honest levers are more windows (SE falls as 1/sqrt(n): 9000
windows give SE 0.0020) and a candidate whose browser stall share does not grow 2.4-3.1x against the simulator's;
the trigger on real progress is the candidate for that. Test: on the committed pilot of 5.2, `ML stalled real/v5` must
be within 1.3x (RobustMPC's ratio), measured by `rp13risk_gap_v5.py`.

### 5.4 Mean-SSIM non-inferiority against BBA has 0.05-0.09 dB of headroom and the browser lowers the ML's bitrate (medium)

**Claim.** The ML's mean SSIM is 0.11-0.15 dB below BBA's in the simulator against a 0.2 dB margin; the browser costs the
ML bitrate (0.19 Mb/s on the whole RP9 week, 0.45 on hard windows) and the one browser measurement is -0.13 dB on 81
windows; P(pass) about 0.80 (0.47-0.95 across plausible shifts).

**Evidence.**
- test13 `bba ssim_db NI -0.1455 [-0.1557, -0.1355] margin 0.2`; confirm13 `-0.1069 [-0.1162, -0.0983]`; dry run on 40
  RP9 windows `ssim_db ML 20.7693 bba 20.8868 (d -0.1175)`. The test passes while the mean is above -0.2 and the
  bootstrap p_ni < 0.05 (`claim13.py:40-44`; `common.py:243` `p_ni = (1 + sum(means <= -ni_margin)) / (BOOT + 1)`).
- Browser: `LEDGER.jsonl:389` "mean SSIM ML-BBA -0.13 dB (NI p 0.001)" (81 RP9-week windows). The ML's browser bitrate
  loss against v5: `bitrate_mbps real 14.0728 | v5 unit 14.2665` (RP9 week), `12.3390 vs 12.7846` on the 293 hard-biased
  pilot windows (`rp13risk_pilots.out`); BBA's browser bitrate is unmeasured in committed data (BOLA, the other
  buffer-based rule, loses more than the ML: `bola bitrate_mbps real 12.8170 | v5 13.4784`).
- Projection: shift -0.012 +- 0.030 (pilot's -0.13 against the dry run's -0.1175 on different windows), SE6000 0.0047,
  between-week SD 0.027: `bba ssim_db NI ... mu_proj -0.1575 ... P 0.803`; shift -0.03 -> 0.66; -0.05 -> 0.47
  (`rp13risk_sensitivity.out`).

**Why it matters.** BBA's tie-break is the SSIM table itself (`R13_DESIGN.md` section 1: "the highest-SSIM chunk under a
size that grows linearly with the buffer"), so BBA is the SSIM-maximising comparator among those with a comparable
bitrate; the margin was set at 0.2 dB before the ML's deficit against BBA was measured in the browser. A fail here would
be a fail on picture quality against the classic buffer-only rule, hard to argue away.

**Fix and test.** For R14: measure the BBA shift on the committed pilot (5.2); if the ML's deficit is real and stable,
either lift mean SSIM (the planner's SSIM-aware objective at the smallest weights, `LEDGER.jsonl:386`, raised ssim_qoe
with no QoE loss at (4,4)) or register the margin with the browser deficit disclosed. Test: `bba ssim_db` shift and its
SE from `rp13risk_gap_v5.py` on the pilot rows; acceptance for a candidate: browser ML-minus-BBA mean SSIM > -0.10 dB.

### 5.5 The largest browser-vs-simulator gap is in the comparators, not the ML, and it is unexplained (medium)

**Claim.** Between physics v5 and Chromium, MPC, RobustMPC and BOLA lose 0.45-1.6 linear QoE and 0.5-1.4 Mb/s on RP9's
week (the ML loses 0.38 QoE and 0.19 Mb/s); this doubles the ML's QoE/bitrate/P.1203 margins against those comparators
in the browser (RobustMPC QoE: +0.91 v5 -> +2.05 browser; RP10: +0.98 sim -> +2.16 real). The record reports the
numbers but never explains them.

**Evidence** (`rp13risk_gap_v5.out`):
```
robustmpc qoe_lin      real 11.2704 | v4 12.8329 | v5 12.7810 | real/v5 0.88
robustmpc bitrate_mbps real 11.9411 | v4 13.3561 | v5 13.3040 | real/v5 0.90
mpc       qoe_lin      real 12.3768 | v4 13.4082 | v5 13.3773 | real/v5 0.93
bola      qoe_lin      real 12.1058 | v4 12.9573 | v5 12.9369 | real/v5 0.94
ml        qoe_lin      real 13.3175 | v4 13.6921 | v5 unit 13.6958 | real/v5 0.97
robustmpc qoe_lin  browser 2.0471  v5_unit 0.9148  shift 1.1323  se 0.0234  z 48.30
robustmpc p1203    browser 0.2583  v5_unit 0.0946  shift 0.1637  se 0.0053  z 30.70
bola      p1203    browser 0.1685  v5_unit 0.0603  shift 0.1082  se 0.0039  z 27.69
```
RP10's week agrees (`look2.json`: robustmpc qoe_lin real 2.1608 vs sim 0.9813; bola 1.3225 vs 0.8394; mpc 0.9943 vs
0.3356; bitrate robustmpc 2.2771 vs 1.0604). `look3_descriptive.json` records `"real_minus_sim_qoe": -1.4941` for
RobustMPC next to `-0.3587` for the ML and says nothing about it; `PARTB8_REPORT.md:905-908` discusses only the ML's gap
("-0.36, -0.38, -0.38"); `grep -n -i 'robustmpc.*real|throughput estimate' PARTB8_REPORT.md FINAL_REPORT_2026.md
PREREG_RP9.md PREREG_RP10.md` finds no explanation. The comparators' stall shares grow 1.2-1.6x in the browser too
(`bola rebuffer_s real 0.0656 | v5 0.0421`), with more A1 abandonments (`bola abandons real 0.3460 | v5 0.2833`), which
points at the browser's throughput measurement (per-request, including connection set-up) being lower and noisier
than the simulator's trace-derived one for the planners' harmonic-mean estimators.

**Why it matters.** For RP13 this gap is favourable: it makes the QoE, bitrate and P.1203 tests against MPC,
RobustMPC, BOLA and Pensieve-Puffer near-certain (P 1.000 in `rp13risk_risk.out`). For the paper it is a validity
question: a reviewer will ask whether the browser's comparators are the comparators, or a weaker port. Fugu, whose TTP
reads TCP_INFO in the browser, and BBA, which reads only the buffer, may not show the same loss, so the browser margins
against them cannot be read off the MPC-type ones.

**Fix and test.** Root-cause on development rows (new script): for one window class, log the planners' throughput
estimate in the browser (`realplayer13/decider.py`) and in the simulator at each decision, compare the distributions,
and report the per-comparator real-minus-v5 QoE in the paper's browser table with the cause. Test: the explained share of
RobustMPC's -1.5 QoE; if the browser estimator is the cause, a disclosed arm with the simulator's estimator in the
browser is the fairness check (cf. section 1.5 of the fairness audit on the comparator+trigger arm).

### 5.6 The reports' "simulator on the same windows" is physics v4, not the registered v5; the quoted browser gap overstates RP13's (medium)

**Claim.** The simulator column of the RP9 and RP10 browser rows, and therefore the "simulator on the same 4000 windows"
figures in the reports, come from physics v4 without the abandonment cost, while confirm13/test13 and RP13's own
simulator column are v5. The browser gap quoted for the ML (stalled 1.98% vs 0.63%) is a v4 gap; against v5 most of it
closes.

**Evidence.**
- `realplayer11/play.py:23` `"""The same policy on the same window in PREREG9's simulator (physics v4, its own
  abandonment rule)."""`; `pipeline/p4.py:76` `kw: dict[str, Any] = {"policy": Config().policy, "physics": "v4"}` (the
  `sim_config` it calls). RP10's harness is `realplayer11` (`PREREG_RP10.md` section 1), so `look2.json`'s
  `sim_not_registered` and `FINAL_REPORT_2026.md:94-95` "The simulator on the same 4000 windows ... gives the ML QoE
  13.32 and 0.63% stalled windows" are v4.
- `realplayer13/play.py:25` `"""The same policy on the same window in R13's simulator (physics v5, fill 0.5 ...)`,
  calling `r13.play_one` (`pipeline/r13.py:63-64` `with use(penalized(... fetch_a1, fill)): s = simulate(pol, w, lad,
  sim_config(True))`); `gate_r13.py:358-360` scores that column as `sim_not_registered` in RP13's `final.json`.
- The size of the difference on RP9's week (`rp13risk_gap_v5.out`): ML `stalled real 0.0090 | v4 0.0037 | v5 unit
  0.0083`; `rebuffer_s 0.0300 | 0.0154 | 0.0236`; BOLA `stalled 0.0167 | 0.0070 | 0.0133`. The ML-minus-BOLA stall-share
  margin: v4 0.0033, v5 0.0050, browser 0.0077. v5 removes half to two thirds of the v4-to-browser gap on stall metrics
  and none of the QoE/P.1203 gap (`qoe_lin 13.3175 | 13.6921 | 13.6958`), which comes from the trigger's false alarms
  that neither physics produces.

**Why it matters.** RP10's and RP13's "browser vs simulator" comparisons will not be on the same physics; a reader
comparing FINAL_REPORT_2026's 0.63% with RP13's simulator column would misjudge the gap, and the risk analysis in
this section had to be built from the v5 rows of `p11_runs/t15_rp9` rather than from the browser rows' own column.

**Fix and test.** In the R14 report label every simulator column with its physics; recompute RP10's descriptive
simulator comparison under v5 only if its sealed rows are opened for the paper (owner's decision); for RP14 the browser
rows' simulator column is v5 already (`realplayer13/play.py`). Test: `grep -n physics realplayer13/play.py
realplayer11/play.py pipeline/p4.py` in the report's reproducibility section.

### 5.7 The method, and the per-test table

Model (`rp13risk_risk.py`): the browser margin on RP13's week is normal with mean mu = (test13 5-seed-mean margin,
`seed_13050`, `units.mean`) + (browser-minus-v5 shift) and variance SE^2 + tau^2 + se_shift^2, where SE is the browser's
clustered SE at 6000 windows (RP9 real rows at 3000 and RP10 look-2 CIs at 4000, both scaled by sqrt(n/6000), the
larger taken; for Fugu and BBA, test13's SE scaled and inflated by the median browser/simulator SE ratio of the other
comparators, 0.9-1.4 by metric), tau is the between-week SD of the simulator margin over the weeks seen (test13,
confirm13 and, for the four old comparators, RP9 under v5; floor 10% of the margin), and se_shift is the shift's
clustered SE (RP9 per-window) widened by the RP9-RP10 disagreement. A superiority test passes when the one-sided
percentile-bootstrap p < 0.05, approximated as margin > 1.645 SE; a non-inferiority test when margin + NI margin >
1.645 SE (`claim13.py:38-45`). P(pass) = Phi((mu + NI - 1.645 SE) / sqrt(SE^2 + tau^2 + se_shift^2)). Shifts for Fugu and
BBA come from LEDGER pilot prose where it exists (P.1203 and SSIM against BBA; QoE against both) and are otherwise 0 with
an SD of 30% of the margin, marked ASSUMED. The normal approximation ignores the skew that makes the registered p the
most favourable variant on stall-duration tests (statistics audit 3.2), so the probabilities for those tests are, if
anything, slightly low. Two seeds (13050/13051) differ in the fourth decimal of every input and do not change a band.

Bands (P over the plausible inputs; `rp13risk_risk.out`, `rp13risk_sensitivity.out`):

| test | test13 margin [CI] | confirm13 | browser shift (source) | projected mu | SE at 6000 | tau | P(pass) | band |
|---|---|---|---|---|---|---|---|---|
| BBA P.1203 sup | +0.0533 [0.0426, 0.0648] | +0.0280 | -0.035 +- 0.020 (pilots, LEDGER) | +0.018 | 0.0052 | 0.018 | 0.64 | 0.35-0.70 |
| BBA mean SSIM NI 0.2 dB | -0.1455 [-0.1557, -0.1355] | -0.1069 | -0.012 +- 0.030 (pilot 2 vs dry run) | -0.158 | 0.0047 | 0.027 | 0.80 | 0.47-0.95 |
| RobustMPC stall count sup | +0.0126 [0.0040, 0.0213] | +0.0212 | -0.0026 +- 0.0028 (RP9 rows, RP10 look 2) | +0.0100 | 0.0024 | 0.0060 | 0.81 | 0.65-0.95 |
| RobustMPC stalled share sup | +0.0137 [0.0077, 0.0198] | +0.0172 | -0.0007 +- 0.0027 | +0.0130 | 0.0020 | 0.0039 | 0.97 | 0.90-0.99 |
| RobustMPC rebuffer time sup | +0.0807 [0.0454, 0.1221] | +0.0311 | +0.0065 +- 0.0058 | +0.087 | 0.0107 | 0.033 | 0.98 | 0.90-0.99 |
| RobustMPC rebuffer ratio, longest stall | +0.0004, +0.0870 | +0.0002, +0.0294 | ~0, +0.010 | | | | 0.98 | 0.90-0.99 |
| BOLA stall count sup | +0.0153 [0.0062, 0.0248] | +0.0185 | -0.0012 +- 0.0038 | +0.0141 | 0.0024 | 0.0065 | 0.90 | 0.80-0.97 |
| BOLA stalled share sup | +0.0111 [0.0055, 0.0167] | +0.0145 | +0.0001 +- 0.0026 | +0.0112 | 0.0020 | 0.0048 | 0.91 | 0.80-0.97 |
| BOLA rebuffer time, ratio, longest | +0.0945, +0.0004, +0.0867 | | +0.010, 0, +0.012 | | | | 0.98-0.99 | > 0.95 |
| Fugu and BBA stall tests (10) | Fugu +0.64 s, BBA +0.99 s rebuffer; stalled +0.094, +0.076 | 0.21, 0.39; 0.064, 0.044 | 0 +- 30% ASSUMED | | | large | 0.92-0.99 | > 0.9 (tau artefact; see below) |
| Fugu QoE, P.1203, bitrate, SSIM | +8.52, +1.24, +3.45, +0.49 dB | similar | pilot 1: Fugu browser QoE 4.76 vs sim 4.71 | | | | > 0.999 | > 0.99 |
| MPC, RobustMPC, BOLA, Pensieve: QoE, P.1203, bitrate | e.g. RobustMPC QoE +1.14 | | +0.45 to +1.2 (5.5) | | | | 1.000 | > 0.99 |
| all startup NI, MPC/Pensieve stall tests, other SSIM NI | | | | | | | > 0.997 | > 0.99 |

The Fugu/BBA stall rows sit at 0.92-0.98 only because tau is taken from two weeks whose margins differ 2-3x; a margin
of +0.21 s with an SE of 0.08 s cannot realistically fail, so their true band is > 0.97. Joint: product over the six
comparator groups, each group's five stall tests counted once by their minimum (they are one family): 0.31; the weakest
single test bounds it from above at 0.64. **The probability of 60 of 60 is about 0.3-0.6, most of the risk in two BBA
tests and the RobustMPC stall family.**

Where the browser-vs-simulator gap is largest, by metric and controller (RP9 week, browser minus v5, `rp13risk_gap_v5.out`):
QoE and bitrate of the MPC-type and BOLA comparators (-1.5 QoE, -1.4 Mb/s for RobustMPC); the ML's QoE (-0.38) and
P.1203 (-0.063), concentrated in 8.6% of windows; startup for every controller (+0.42 s, the browser's fixed latency;
the NI margin of 0.25 s absorbs it because it is common to all); Pensieve's startup advantage in the simulator
(+0.0995) vanishes in the browser (+0.008). Smallest gap: the ML's stall share against v5 (0.0083 -> 0.0090).

### What I checked and found sound

- The brief's known facts reproduce from the look files: RP10 `robustmpc rebuffer_s diff 0.0348 ci [0.0058, 0.0691] p
  0.0025` (`look2.json` real), `stall_count 0.0090 p 0.0006`; test13 `s3 robustmpc stall_count 0.0093 p 0.0313`; both
  R13 simulator looks `360 / 360` on both seeds; RP9 `47 / 48` with `ttp_mpc qoe_lin 0.0130 p 0.10679` the one miss.
- RP13 is one analysis at alpha 0.05 of exactly 6000 windows with no interim: `claim13.py:33-34` `RP_WINDOWS = 6000`,
  `ALPHA = 0.05`; `:69-72` `final` raises unless `len(rows) == RP_WINDOWS`; the browser unit is the slot "ml" with seed
  i mod 5 (`claim13.py:15`), whose expectation equals the simulator's 5-seed mean unit, so test13's `units.mean` is the
  right simulator input.
- The one-sided percentile bootstrap and the pass rule (`common.py:230-244`, `claim13.py:38-45`) are as the statistics
  audit describes; CI widths in the look files are (1 - alpha) intervals at the look's alpha (`common.py:241`), which the
  SE derivations here use (z 1.96 for alpha 0.05, 2.41 for 0.01609, 2.00 for 0.04518).
- RP13's `final.json` will carry a v5 simulator column for the same windows (`gate_r13.py:358-360`,
  `realplayer13/play.py:25-33`), so after RP13 every shift assumed here can be measured directly on the registered week.
- The RP9 development pairing is exact: 3000 of 3000 windows of `rows_look3.jsonl` join by name with `t15_rp9/rp9.jsonl`
  and `comps_f0.5/rp9_0_3000.jsonl` (`rp13risk_gap_v5.out` "joined windows 3000 of 3000"); the 293 r11c pilot windows
  all exist in RP9's rows (`rp13risk_pilots.out`).
- The drawn weeks are in the order the seeded shuffle gives and none is a burned month (`p13_runs/draw_r13.json`:
  `"order": ["2023-11", "2023-02", "2023-12", ...]`, `"confirm13": "2023-11-01"`, `"test13": "2023-02-01"`, `"rp13":
  "2023-12-01"`; `TEST_LOOKS.jsonl:36-40`).
- The simulator's R13 Fugu is as weak in the only browser pilot as in the simulator (QoE 4.76 vs 4.71, `LEDGER.jsonl:387`,
  `:385`), so the 10 Fugu tests are not where RP13 fails, with the caveat of 5.2.

### Not verified / open

- The three realplayer13 pilots and the R13-dev1 score (5.2): files absent; every number from them is LEDGER prose.
- test13's and confirm13's absolute per-controller means (the ML's and RobustMPC's stall shares on those weeks): sealed
  rows, not opened; the multiplicative model in 5.3 therefore spans 0.5-1.5% for the ML's simulator stall count.
- The browser shift for Fugu and BBA on every metric except those quoted from the pilots: assumed 0 +- 30%; BBA's
  browser bitrate and stall shares are unmeasured in committed data (pilot 3's "rebuffer -0.24 s" on 81 windows is the
  only stall figure).
- The RP13 week's hardness (2023-12): unknown by design; tau from two or three weeks is a rough prior.
- The r10b-vs-r11c mismatch in the RP9 browser rows (real r10b against simulated r11c): the pilots put r11c's browser
  stall share about +0.0017 above r10b's on a whole week (9 vs 4 stalled sessions on 160 hard windows,
  `LEDGER.jsonl:376`), which would move the RobustMPC count-type shift to about -0.003; included in the sensitivity, not
  in the central estimate.
- The percentile-bootstrap p against the normal approximation used here: not recomputed on browser rows for RP13-size
  samples; statistics audit 3.2 suggests the registered p is slightly more favourable than the approximation.
- The RP13 run itself: `p13_runs/sealed_rp13/` was not opened and `rp13_ops/coordinator.log` was read only for progress
  lines (last: 2026-11-03T00:02:43Z, container restart, final poller restarted); no result was looked at.
