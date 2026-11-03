## 3. Statistics

Auditor: "statistics" (R14 audit, 2026-11-02). Scope: `pipeline/common.py` (the statistic), `ml8.py`, `claim_rp9.py`,
`claim_rp10.py`, `claim13.py`, `gate_rp10.py`, `gate_r13.py`, the registered look files, `TEST_LOOKS.jsonl`, `LEDGER.jsonl`.
Data used for re-derivation: only burned development data (`p9_runs/sealed_rp9/rows_look3.jsonl`, RP9's week 2024-07;
`p8_runs/sealed8/confirm8_rows.jsonl`) and the registered result files (`look*.json`, which hold only test summaries).
Every number below was recomputed; the scripts and their outputs are `pipeline/r14/statistics_*.py` / `*.out`
(run from any directory with `/usr/bin/python3 -I`; they read the main checkout read-only).

**Verdict.** The registered statistic is implemented correctly, deterministically and reproducibly: the verbatim port of
`common.clustered_bootstrap` (common.py:230-244) re-run on RP9's final-look rows reproduces all 48 registered (diff, CI,
p) triples with zero deviation; the clusters are Puffer `session_id`s, so every window cut from one recording is in one
cluster; the Lan-DeMets O'Brien-Fleming levels 0.00068 / 0.01609 / 0.04518 are right (recomputed 0.00069 / 0.01614 /
0.04506, total one-sided error 0.0501); the intersection-union rule is coded as registered (every test, every unit, the
same look), so no multiplicity correction is owed; RP13 is one analysis at 0.05 of exactly 6000 windows and no interim
look is reachable in code. Nothing found here invalidates RP10's PASS or confirm13/test13's PASS. The single most
important problem is that RP10's reported margins are not unbiased estimates of the ML's advantage: the design stops at
the first look where the weakest tests cross, so the weakest margins (RobustMPC stall tests: rebuffer time +0.035 s, p
0.0025) carry a conditional early-stopping bias of about +0.01 s at that effect size; the bias-corrected point estimate
is about +0.024 s, and RP13's single-look power for that test falls from ~96% (naive) to ~75% (corrected). The brief's
item 5 and the reports use these margins as if they were plain estimates. Second, the registered one-sided percentile
bootstrap p is, on the right-skewed stall-duration tests, the most favourable of the standard variants (2.6x smaller
than the basic bootstrap p near the boundary on RP9 data); it still holds its level under equal-mean nulls, so this is
a disclosure and sensitivity matter, not an invalidation. Third, the abandoned S11 registration (logged, started,
stopped unseen, week burned) is missing from every report's "full record of registered tests".

### 3.1 RP10's reported margins carry an early-stopping bias; RP13's risk is understated (high)

**Claim.** The margins quoted from RP10 look 2 (the weakest tests, used to size the risk of the next browser test) are
biased upward by the sequential stop, by roughly +0.01 s on the +0.035 s RobustMPC rebuffer-time margin.

**Evidence.**
- The design stops at the first look where all 48 tests pass: `pipeline/claim_rp10.py:21-26`
  `t = tests(rows[:n], seed, NOMINAL[k]) ... if all_pass: decision = "PASS"`; `pipeline/gate_rp10.py:255`
  `final = main["decision"] != "CONTINUE"`. RP10 stopped at look 2: `TEST_LOOKS.jsonl` line 34
  `"look": 2, "final": true, "n_windows": 4000, "decision": "PASS"`; look 3 (6000) never ran (PARTB8_REPORT.md:1043).
- The stop is decided by the weakest tests. Look 1 (`p11_runs/sealed_rp10/look1.json`, "real"): the five tests not yet
  passing were all RobustMPC/BOLA stall tests (`robustmpc rebuffer_s diff +0.01805 p 0.09239`, `rebuffer_ratio p
  0.07839`, `stall_count p 0.03420`, `longest_stall_s p 0.00190`, `bola stall_count p 0.00150`). Look 2 (`look2.json`):
  `robustmpc rebuffer_s diff +0.03481 p 0.00250 ci [+0.00582, +0.06912]`, `rebuffer_ratio +0.00017 p 0.0015`,
  `stall_count +0.00900 p 0.0006`. These are quoted as effect sizes without caveat in FINAL_REPORT_2026.md:87-88 ("Its
  smallest stall margins are against RobustMPC (rebuffer time +0.035 s, p 0.0025 ...)") and PARTB8_REPORT.md:1065-1070;
  `grep -ci bias pipeline/FINAL_REPORT_2026.md pipeline/PARTB8_REPORT.md` -> 0 and 0.
- Monte Carlo (`statistics_early_stop_bias.py`): one paired test, normal approximation; SE at 4000 windows implied by
  (diff 0.0348, one-sided p 0.0025) = 0.0124, per-window sd 0.784; looks at 1/3, 2/3, 1 with nominal levels
  0.00068/0.01609/0.04518; 400,000 runs per true effect:
```
true theta P(stop1) P(stop2)  P(pass) E[est|stop2] E[est|pass] bias|stop2 E[est|fail]
    0.0000   0.0007   0.0155   0.0498       0.0309      0.0242     0.0309     -0.0011
    0.0100   0.0043   0.0877   0.2522       0.0321      0.0258     0.0221      0.0058
    0.0200   0.0196   0.2819   0.6224       0.0339      0.0292     0.0139      0.0099
    0.0250   0.0370   0.4140   0.7884       0.0351      0.0317     0.0101      0.0112
    0.0300   0.0684   0.5420   0.9024       0.0366      0.0350     0.0066      0.0122
    0.0348   0.1109   0.6364   0.9613       0.0384      0.0388     0.0036      0.0130
theta whose E[est|stop at look 2] equals the observed 0.0348: ~0.0235 (conditional-bias-corrected point estimate)
```
  The estimate reported at a look-2 stop lies in 0.031-0.038 whatever the true effect between 0 and 0.035: it is almost
  uninformative about the effect size. Under the intersection-union rule the stop is triggered by the weakest tests, so
  the selection bias concentrates on exactly the margins that the risk analysis uses.

**Why it matters for the ML winning honestly.** The PASS stands: the O'Brien-Fleming boundary controls the type I
error of each test and hence of the IU claim. But PREREG_RP10.md:35-40 sized RP10 from RP9's margins, the brief's item 5
plans to size RP13's risk from "RP10's real margins", and the paper would print them as effects. With theta = 0.0235
and the same per-window sd, a single one-sided 0.05 test on 6000 windows has z = 0.0235 / (0.784 / sqrt(6000)) = 2.32,
power 0.75 (0.96 at the naive 0.0348). The five RobustMPC stall tests are strongly correlated with each other, but in
conjunction with the other thin RP13 tests (P.1203 vs BBA, mean SSIM vs BBA, section 3.4) a 60/60 PASS is materially
less likely than the reported margins suggest. The simulator margins of test13 come from one fixed-size look and are
unbiased; they, not RP10's look-2 values, are the right inputs for risk, with the browser-vs-simulator gap added.

**Fix (new files only) and test.** (a) In the R14 report give RP10's margins with the caveat and a conditional-bias
-corrected estimate (`pipeline/r14/statistics_early_stop_bias.py` is the reference: it returns the theta whose
conditional mean at the stop equals the observed value; a final-look stop has no correction). (b) Use corrected
margins, or test13's, in the RP13/RP14 risk analysis. (c) In PREREG_R14 keep one fixed-size look (as RP13) or
pre-register that early-stop estimates are reported with the correction and that the risk analysis uses them. Test: run
the script; the corrected estimate for a look-3 (final) stop equals the naive one, for a look-2 stop it is lower.

### 3.2 The registered percentile-bootstrap p is the most favourable variant on the thin stall tests (medium)

**Claim.** On the right-skewed stall-duration metrics the registered p (share of bootstrap means on the wrong side of
the null) is systematically smaller than the basic bootstrap, sign-flip and cluster-robust t p-values near the decision
boundary; it holds its level under equal-mean nulls, so results are valid but less robust than the reports imply.

**Evidence.**
- `pipeline/common.py:242` `p_sup = (1 + int(np.sum(means <= 0.0))) / (BOOT + 1)` and `:243`
  `p_ni = (1 + int(np.sum(means <= -ni_margin))) / (BOOT + 1)`: the one-sided p is the percentile-type p. The basic p
  uses the other tail of the same resampling distribution, P*(mean* - obs >= obs); a cluster sign-flip randomisation
  test and a cluster-robust t test are the usual references. The four agree for a symmetric distribution; stall
  differences are not symmetric (93-99% of windows have difference exactly 0, the rest a heavy right tail).
- Reproduction first (`statistics_rp9_reanalysis.py`, verbatim port, seed 9950, alpha 0.04518 on
  `p9_runs/sealed_rp9/rows_look3.jsonl`): `reproduction of look3.json (seed 9950): max abs deviation over 48 tests x
  (p,diff,ci) = 0.00e+00; mismatches 0`. Then all four p-values (p_pct registered, p_basic, p_t, p_flip; p_unc =
  unclustered bootstrap; deff = design effect; zero% = share of windows with difference 0):
```
comp            metric                diff   p_pct p_basic     p_t  p_flip   p_unc  deff   skew zero%
ttp_mpc         qoe_lin           +0.01302  0.1068  0.1172  0.1136  0.1119  0.1125  1.00   0.04   0.0
robustmpc       rebuffer_s        +0.02532  0.0001  0.0003  0.0000  0.0001  0.0001  1.01   0.22  98.0
robustmpc       longest_stall_s   +0.02530  0.0001  0.0005  0.0000  0.0001  0.0001  1.01   0.22  98.0
robustmpc       stall_count       +0.00800  0.0003  0.0003  0.0001  0.0001  0.0001  1.05   0.09  98.6
bola            stall_count       +0.00867  0.0002  0.0001  0.0001  0.0001  0.0001  1.00   0.06  98.7
basic/percentile p ratio: median 1.00 max 5.00 (robustmpc longest_stall_s);  design effect: median 1.03 max 1.36
```
  RP9's stall margins sat at the 1/10001 floor, so the variant did not matter for RP9's decision.
- Near the boundary it does (`statistics_rp9_subsample.py`: 300 cluster-wise subsamples of 800 recordings, about 1040
  windows each, B = 10,000, keeping subsamples whose registered p is in (0.002, 0.2)):
```
test                       n_sub med p_pct basic/pct flip/pct t/pct  pct<.05&basic>=.05  pct<.05&flip>=.05  pct<.05&t>=.05 reverse
robustmpc:rebuffer_s         177   0.0129     2.56     1.62   1.84          0.096             0.045            0.051    0.000
robustmpc:stall_count        217   0.0214     1.14     1.57   0.92          0.009             0.120            0.000    0.014
robustmpc:longest_stall_s    159   0.0108     2.60     1.54   1.85          0.138             0.057            0.050    0.000
bola:stall_count             200   0.0243     0.96     1.38   0.86          0.000             0.055            0.000    0.065
bola:rebuffer_s               62   0.0046     5.61     2.32   3.41          0.113             0.016            0.032    0.000
```
  On the duration metrics the registered p is 2.6x smaller than the basic p and 1.5-1.8x smaller than the sign-flip and
  t p at the median; in 5-14% of near-boundary subsamples the registered test passes at 0.05 while a reference test does
  not (the reverse happens for stall_count against the t test, 1-6%).
- Size (`statistics_null_sim.py`: 6000 iid windows, 2000 resamples, 1500 simulations per null; shapes matched to RP10's
  ML 0.027 stalls/window x 3.0 s and RobustMPC 0.036 x 3.2 s, FINAL_REPORT_2026.md:77,81):
```
null                                                     skew(d) pct@.05 basic@.05 t@.05 pct@.016 basic@.016 t@.016
A same shape (p .03, mu 2.7)                              -0.04  0.0500   0.0480  0.0493  0.0153   0.0153   0.0153
B comp more often/shorter (p .045 mu 1.8 vs p .027 mu 3)  -3.91  0.0520   0.0553  0.0540  0.0173   0.0153   0.0153
C comp rarer/longer (p .015 mu 5.4 vs p .027 mu 3.0)       5.70  0.0427   0.0367  0.0387  0.0120   0.0067   0.0067
```
  Under equal-mean nulls the registered p holds its level (0.043-0.052 at 0.05, Monte Carlo SE 0.006). The favourable
  behaviour is an asymmetry effect under the alternative, not a type I error inflation.

**Why it matters.** The decisive registered results are the thin stall tests, and on those the registered p is the
smallest of the standard variants. RP10's weakest p (0.0025 against 0.01609) survives a factor 2.6 (0.0065) and even 5
(0.0125). test13's weakest (`p13_runs/sealed_test13/look.json`, seed 13050: `s3 robustmpc stall_count diff +0.00933 p
0.03130 ci [-0.00033, +0.01868]`, the two-sided 95% interval includes 0) would sit near 0.049 at the sign-flip ratio
measured here (1.57): a coin flip under the reference test. I could not check test13's rows (sealed, forbidden). A
reviewer who recomputes these p-values with a bootstrap-t or a randomisation test will find larger values on precisely
the decisive tests, and the reports do not say which variant was registered or that it is the most favourable one.

**Fix (new file, written) and test.** `pipeline/r14/statistics_sensitivity.py`: for any look's rows it prints, per
registered test, the registered p (verbatim port) next to the basic bootstrap p, the cluster sign-flip p and the
cluster-robust t p, with `--check LOOK.json` asserting the registered column reproduces the look file. Verified:
`python3 -I pipeline/r14/statistics_sensitivity.py pipeline/p9_runs/sealed_rp9/rows_look3.jsonl --claim partb --seed
9950 --alpha 0.04518 --check pipeline/p9_runs/sealed_rp9/look3.json` -> `registered column vs ...look3.json: OK,
exact` (48 tests). For the paper: run it on RP10's `rows_look2.jsonl` and test13's rows (owner opens them) and report the
table as a non-decisive robustness analysis. For PREREG_R14: register the cluster sign-flip test (exact for the paired
design under the sharp null, tail-free) as the primary one-sided test or as a co-reported statistic for every test.

### 3.3 The abandoned S11 registration is missing from the record of registered tests (medium)

**Claim.** A registered, logged and started look (PREREG_S11) was abandoned unseen and its week burned; the reports'
"full record of registered tests, failures included" omits it, and nothing in code marks it closed.

**Evidence.**
- `pipeline/TEST_LOOKS.jsonl` line 35: `{"prereg": "PREREG_S11", "event": "logged", "kind": "s11", "candidate":
  "cand_r11c.json", ... "week": "2024-08-01", "windows": 3000, "utc": "2026-10-30T23:45:34+00:00"}`; no S11 result line.
- `pipeline/LEDGER.jsonl` line 382: `"event": "abandoned", "prereg": "PREREG_S11" ... "owner stopped the r11c simulator
  look before it finished; no result was computed or seen; partial rows in p11_runs/sealed_s11 were not inspected. The
  2024-08 week counts as read (burned). Work moves to R13"`.
- `ls -la pipeline/p11_runs/sealed_s11/` -> only `ml.jsonl` (1,683,669 bytes). `pipeline/gate_s11.py:83-84` plays the ML
  into `ml.jsonl` first and the comparators into `comps.jsonl` afterwards, so no ML-vs-comparator comparison could have
  existed: consistent with "no result was seen" (I did not open `ml.jsonl`).
- `pipeline/FINAL_REPORT_2026.md:33-47` "The full record of registered tests, failures included" lists PREREG4..RP10 and
  states "every sealed week was drawn at random after the candidate was frozen, and read once";
  `grep -n "S11" pipeline/FINAL_REPORT_2026.md pipeline/FINAL_REPORT.md pipeline/PARTB8_REPORT.md pipeline/R13_DESIGN.md`
  -> no match. `pipeline/PREREG_S11.md:53-54` promised "Whatever the result, PARTB8_REPORT.md and FINAL_REPORT_2026.md
  will describe r11c only through its registered results."
- `pipeline/gate_s11.py:68-72` `check_looks` refuses only when a `"result"` event exists, so `gate_s11.py run` would
  still start today on the burned week and record a "sealed" result.

**Why it matters.** The sequence S11 (r11c against the old pool, abandoned 2026-10-31 00:26) -> PREREG_R13 (r11c against
a new pool, locked 16:42 the same day, PASS) reads as forking paths unless the record shows the abandonment and that
nothing was seen. The LEDGER supports the latter; the registered record and the reports must carry it, and the burned
week must not be scoreable as if sealed.

**Fix (new lines/files only) and test.** Append (never edit) to `TEST_LOOKS.jsonl` a line `{"prereg": "PREREG_S11",
"event": "abandoned", "kind": "s11", "ledger_line": 382, ...}`; list S11 in the R14 report's and the paper's table of
registrations as "logged 2026-10-30, stopped unseen 2026-10-31, week 2024-08 burned, no result"; give the R14 gates a
shared `check_looks` (e.g. `pipeline/r14/statistics_check_looks.py`) that refuses any kind with an `abandoned` or
`result` event. Test: the check refuses `s11`; an audit of `TEST_LOOKS.jsonl` finds exactly one logged look without a
result or an abandonment, and it is `rp13` (running).

### 3.4 The non-inferiority tests add almost no evidence; the test counts overstate the claim (low)

**Claim.** The startup and bitrate non-inferiority margins are 8-106 standard errors wide (and the startup test is
degenerate in the simulator), so "48 of 48" and "360 of 360" count 12 and 108 tests that cannot fail at this precision;
the one NI test that binds is mean SSIM against BBA, where the ML loses 0.15 dB inside a 0.2 dB margin.

**Evidence** (margin against the SE implied by the registered interval; `ml8.py:36` `NI = {"startup_s": (0.10, 0.25),
"bitrate_mbps": (0.02, 0.0)}`, `claim13.py:28` adds `"ssim_db": (0.0, 0.2)`):
```
RP10 look2 vs ttp_mpc   startup_s    diff +0.0049 margin 0.2500  SE~0.0024  margin/SE~106
RP10 look2 vs ttp_mpc   bitrate_mbps diff -0.0467 margin 0.2762  SE~0.0060  margin/SE~46   (the only comparator with higher bitrate)
RP10 look2 vs robustmpc startup_s    diff +0.0053 margin 0.2500  SE~0.0024  margin/SE~103
RP10 look2 vs robustmpc bitrate_mbps diff +2.2771 margin 0.2297  SE~0.0289  margin/SE~8
test13 mean vs fugu     startup_s    diff -0.0000 margin 0.2500  CI -0.0000..+0.0000   (identical startup: degenerate test)
test13 mean vs mpc      startup_s    diff -0.0000 margin 0.2500  CI -0.0000..+0.0000
test13 mean vs fugu     ssim_db      diff +0.4931 margin 0.2000  SE~0.0067  margin/SE~30
test13 mean vs bba      ssim_db      diff -0.1455 margin 0.2000  CI -0.1557..-0.1355   (a real 0.15 dB loss, 0.05 dB from the margin)
```
Observed startups are 0.73-0.75 s for all seven browser policies (FINAL_REPORT_2026.md:77-83), so the 0.25 s floor is a
third of the quantity. LEDGER line 389 (real pilot, 81 windows): "mean SSIM ML-BBA -0.13 dB (NI p 0.001)".

**Why it matters.** "48 of 48" reads as 48 wins; 12 are "not worse by a wide margin", and one NI result is an actual
loss. For RP13 the binding NI risk is SSIM against BBA (not Fugu, against which the ML's mean SSIM is 0.49 dB higher):
the browser's extra abandonments and rung-0 refetches lower SSIM, and the headroom is 0.05 dB in the simulator.

**Fix and test.** In the R14 report and PREREG_R14 count superiority and non-inferiority separately ("36 superiority +
12 NI (margins ...)"), print the NI differences with intervals, and state the SSIM-vs-BBA loss; consider a startup margin
tied to precision (max(10%, 0.1 s)) so the test is falsifiable. Test: recompute the table above from the look files
(the snippet is in this audit's log; `statistics_sensitivity.py` prints diff, margin and p for every NI test).

### 3.5 Bootstrap resolution and interval labels (low)

**Evidence.** `common.py:36` `BOOT = 10000`; `:241` `lo, hi = np.quantile(means, [alpha / 2, 1 - alpha / 2])` with
`alpha` = the look's nominal level (`claim_rp9.py:45` passes it through), so the intervals in `look1.json` are 99.93%,
in `look2.json` 98.4%, and RP9 look 3's 95.48%; PARTB8_REPORT.md:785 calls the latter "95% CI [-0.0083, +0.0351]".
Recomputed from `rows_look3.jsonl` (seed 9950): alpha 0.04518 -> [-0.00825, +0.03513] (the registered values); alpha
0.05 -> [-0.00782, +0.03470]; one-sided 95% lower bound -0.00436. The smallest reportable p is 1/10001 = 0.0001 and is
printed as "p 0.0001" (PARTB8_REPORT.md:1071 "Every other test passed at p 0.0001") rather than "p < 0.0001". At the
look-1 level 0.00068 the Monte Carlo SE of a bootstrap p is sqrt(0.00068/10000) = 0.00026 (38% of the level), so a test
with true p near that level passes or fails by seed; RP10's look-1 p-values were >= 0.0015, so it did not bite, and the
second seed agreed at every registered look (TEST_LOOKS lines 33-34, 37, 39).

**Fix and test.** BOOT = 100,000 in the R14 claim module (seconds of compute); label every interval with its level or
always print a 95% interval beside the decision; print "p < 0.0001" at the floor. Test: `statistics_rp9_reanalysis.py`
with BOOT = 100000 reproduces look3.json's 48 decisions.

### 3.6 The ML seed is confounded with the machine in the browser (low)

**Evidence.** `gate_rp10.py:150` `slots = {"ml": lambda i: f"r11c_s{i % 5}", ...}` and `:157` `return i % MACHINES`
(MACHINES = 10); `gate_r13.py:278` `f"ml_s{i % 5}"` and `:253` `i % MACHINES` (MACHINES = 60, Amendment RP13-1). As 5
divides 10 and 60, machine K plays only seed K mod 5. The paired tests are unaffected (all slots of a window run on one
machine back to back, AMENDMENT_RP13_1.md:39-43), but per-seed browser statements are confounded with machine effects
(RP10 lane failures per machine 5,5,1,1,4,1,5,5,5,0, PARTB8_REPORT.md:1023).

**Fix.** RP14: seed = (i // MACHINES) % 5, or a machine count coprime to 5; report RP10/RP13 per-seed browser results
only with this caveat.

### 3.7 Per-window results of every policy are written to the workers' logs during the sealed run (low)

**Evidence.** `realplayer13/play.py:114-116` prints for each finished window `"{s} qoe {r['real'][s]['qoe_lin']:.2f}
(sim ...) rebuf ..."` for every slot; `pipeline/rp13_machine_keeper.sh:16,32-33` sends the shard's stdout to
`$OPS/gate_run.log` (same in `rp10_machine_keeper.sh:16,32-33`). `RP13_WORKER.md:4,23` forbids reading "the rows" but
not this log, which a worker debugging a lane failure opens. The code and claim are locked, so a peek has no
statistical consequence; the protocol sentence "No row is inspected before its analysis" (PREREG_R13.md:73) is not
enforced for this channel.

**Fix.** A quiet per-window line (index, lane, duration) in the R14 harness copy; forbid opening `gate_run.log` in the
worker instructions.

### 3.8 A session that fails or times out is replayed with no registered rule for repeated failure (low)

**Evidence.** `realplayer13/harness.py:65` `SESSION_TIMEOUT_S = 1200.0`, `:214` `subprocess.run(..., timeout=
SESSION_TIMEOUT_S)`, `:215-216,220-221` raise on a missing or erroneous result; `play.py:64-73` `_next_result` raises
when a lane dies and `:120-122` at the end, so the gate exits, the keeper restarts it, the attempt leaves no row and the
window replays from scratch with all policies (PREREG_RP9.md:132-133). RP10 had 35 such restarts (`p11_runs/rp10_ops/m*/
interruptions.log`, "restart k: lane failure"); PARTB8_REPORT.md:1028-1029 says the inspected ones were "Failed to
fetch" errors in different sessions that did not recur. The logs do not name the slot that failed.

**Why it matters.** If a failure were outcome-dependent (a policy stalling past the 1200 s wall clock, a trace that
breaks the browser under one policy), the replay would censor extreme outcomes; a window failing repeatedly would also
keep RP13 from ever reaching "all 6000 windows" (`gate_r13.py:351-354`). In RP10 nothing recurred, so no selection
occurred; the rule is missing, not violated.

**Fix and test.** PREREG_R14: a rule for a window failing N times (record the failed slot with the timeout as its stall
time, or exclude the window and disclose it) and a log line naming the slot of every failure. Test: after RP13, count
failures per slot from the logs and report them.

### What I checked and found sound

- **Statistic implementation** (`common.py:230-244`): `ids = sorted(set(clusters))` (deterministic order, so a seed
  reproduces across machines and Python hash seeds); ratio-of-sums resampled mean (right for unequal cluster sizes);
  `np.random.default_rng(seed)`; 10,000 resamples; exact reproduction of `look3.json` (48 tests, deviation 0.00e+00,
  `statistics_rp9_reanalysis.out`, and `statistics_sensitivity.py --check`).
- **Clustering**: `puffer.py:71-86` keys chunks by Puffer `session_id`; `puffer4.py:81` names windows
  `puffer/{sid}#{piece}.{k}`; `common.py:94-95` clusters on the part before `#`, so every window cut from one recording
  (all its gap-separated pieces) is one cluster. RP9's week: 3000 windows from 2309 recordings (max 9, 1814 singletons);
  hash-order prefixes keep the proportion (909/1674/2309 recordings at 1000/2000/3000 windows); design effects on RP9
  real differences 1.00-1.36 (stall metrics 1.00-1.19), on sealed8 simulator rows 1.00-1.12. Pairing across policies is
  handled by differencing within the window before resampling.
- **O'Brien-Fleming**: `claim_rp9.py:30` `NOMINAL = (0.00068, 0.01609, 0.04518)`; recomputed by exact multivariate-normal
  recursion (scipy): cumulative spend 0.000687/0.016375/0.05, z boundaries 3.2001/2.1408/1.6948, nominal
  0.00069/0.01614/0.04506; overall one-sided error with the registered levels 0.05008. Information fractions equal the
  look sizes (`claim_rp10.py:13` 2000/4000/6000; RP9 1000/2000/3000). `test_gate_rp9.py:42-53` checks the spending by
  simulation. PASS needs every test at the same look (`claim_rp10.py:22-23`); futility is non-binding
  (`claim_rp9.py:49,62,67-68`), so the IU claim's type I error is <= 0.05.
- **One-sidedness and directions**: `ml8.py:35` / `claim13.py:29` `HIGHER`; `diff = (a - b) if HIGHER else (b - a)`
  (`claim_rp9.py:43`, `claim13.py:39`); NI pass `p_ni < alpha and diff.mean() > -margin`; margins from the comparator's
  observed mean (`claim_rp9.py:44`, `claim13.py:40`); `ssim_db` margin 0.2 dB with HIGHER True; secondary SSIM-QoE and
  SSIM variation reported with one-sided p and not decisive (`claim13.py:31,48-52`).
- **Intersection-union counts**: `claim_rp9` 6 x 8 = 48; `claim13.final` 6 x 10 = 60 (`:75`); `claim13.sim_target`
  6 units x 6 comparators x 10 = 360 (`:103`); `PASS = passed == of`. The 5-seed-mean unit is nearly implied by the
  seeds (SE ratio mean/seed0 0.87-1.02 on sealed8: the trace, not the seed, drives the variance).
- **RP13 single look**: `claim13.py:33-34,69-77` ALPHA 0.05, `len(rows) != RP_WINDOWS` raises; `gate_r13.py:346-371`
  scores only when no window is missing, appends `final: true`, and `check_looks` (`:90-94`) refuses a second run;
  `rp13_final_poller.sh:13-18` runs only `gate_r13.py final` every 20 minutes; `cmd_sim test13` requires a committed
  confirm13 PASS (`:232-234`).
- **Seeds**: `gate_rp10.py:47` (10050, 10051); `gate_s11.py:37` (11050, 11051), never used (S11 abandoned before
  scoring); `claim13.py:35` (13050, 13051) for confirm13, test13 and rp13; `gate9.py:33` 9900/9901; `gate_rp9.py:49`
  9950/9951. The second seed is recorded in `TEST_LOOKS.jsonl` and every look file, and agreed with the deciding seed on
  every registered look; one seed for all tests of a look gives common random numbers across tests.
- **Lock coverage of the statistic**: `common.py`, `ml8.py`, `claim_rp9.py`, `claim_rp10.py` in `RP10.lock` and
  `S11.lock`; those plus `claim13.py` in `R13.lock` (grep of the lock files).
- **Within-lane order**: randomised per window (`realplayer13/play.py:96`
  `random.Random(order_seed * 1_000_003 + i).shuffle(pols)`), so position effects cannot favour a policy.
- **Resume logic cannot select on outcome**: `play.py:84-87` skips windows that have a row; `gate_r13.py:335-343`
  `merged_rows` refuses rows outside their owner's shard; `check_identity` (`:260-263`) ties rows to the week's names;
  looks are hash-order prefixes (random subsets of the week).

### Not verified / open

- Whether one Puffer client contributes several `session_id`s in a week (the ids are opaque hashes; the raw CSVs of the
  sealed months are off limits). If so, clusters are too fine and p-values slightly too small; with design effects near
  1.0 the exposure is small but unquantified. A sensitivity analysis with a coarser cluster (client id if Puffer's data
  allow it) is open for RP14.
- test13's and RP10's rows were not re-analysed (sealed/forbidden); the sensitivity ratios of 3.2 come from RP9's week
  and transfer by analogy.
- The early-stopping Monte Carlo is a normal approximation of one test; the joint selection over 48 tests is not modelled
  (it can only increase the bias on the weakest tests).
- Which slot failed in each RP10 lane failure (the interruptions logs do not name it); the report's statement that none
  recurred was not re-verified from the player logs.
- Whether the owner wants the sign-flip test as primary in RP14 (a protocol choice); this audit only shows the registered
  variant is the most favourable one on the decisive tests while remaining size-correct.
