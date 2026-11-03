# Verify "3. Statistics" (lens: reproduce). Working notes

Scratch scripts: /tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/vrep/{mc.py,rep2.py,sub.py,null.py}. Nothing under forbidden paths opened (only look*.json, rows_look3.jsonl of burned RP9 week, ledgers, code, md).

## statistics-1 (high) HOLDS
- Cited lines re-read: claim_rp10.py:21-26 (stop at first look with all 48 pass), gate_rp10.py:255, TEST_LOOKS.jsonl:34 (look 2, final, 4000, PASS). `grep -ci bias` FINAL_REPORT_2026.md / PARTB8_REPORT.md -> 0 / 0.
- look1.json real: robustmpc rebuffer_s +0.01805 p 0.09239, rebuffer_ratio p 0.07839, stall_count p 0.0342, longest_stall_s p 0.0019, bola stall_count p 0.0015 (43/48, CONTINUE, alpha 0.00068). look2.json: robustmpc rebuffer_s +0.03481 p 0.0025, stall_count +0.009 p 0.0006 (48/48 PASS, alpha 0.01609).
- Own Monte Carlo (mc.py, 2M runs/theta, single-test normal model, looks 2000/4000/6000, alphas 0.00068/0.01609/0.04518, SE 0.01240 = 0.03481/z(0.0025), sd/window 0.784): E[est | first crossing at look 2] = 0.0309 (theta 0), 0.0321 (0.01), 0.0347 (0.0235), 0.0384 (0.0348); theta with conditional mean 0.03481 = 0.0238 (auditor 0.0235). Power at 6000 windows: SE 0.01012; theta 0.0235 -> z 2.32, power 0.75; naive 0.0348 -> z 3.44, power 0.96. All reproduced.
- Caveat: single-test model (stop is really decided by the joint of all 48); direction and size of the bias are robust, exact figures model-dependent.

## statistics-2 (medium) HOLDS
- common.py:242 `p_sup = (1 + int(np.sum(means <= 0.0))) / (BOOT + 1)` confirmed (BOOT=10000 at :36).
- Repo claim_rp9.tests on rows_look3.jsonl (first 3000, seed 9950, alpha 0.04518) vs look3.json: 0 mismatches over 48 tests (p, diff, ci).
- Own alternative p's on full 3000 windows: robustmpc longest_stall_s pct 0.0001 vs basic 0.0005; rebuffer_s 0.0001 vs 0.0003.
- Own subsample (200 subsamples of 800 of 2309 recordings, B=10000, registered p in (0.002,0.2)): robustmpc rebuffer_s basic/pct 2.39, flip/pct 1.62, t/pct 1.80; longest_stall_s 2.55 / 1.62 / 1.81; stall_count 1.06 / 1.49 / 0.88; bola rebuffer_s 4.65 / 2.18 / 2.94. Registered passes at .05 while basic fails: 15.7% (rebuffer_s), 12.0% (longest_stall), reverse 0 for duration metrics (auditor: 9.6%, 13.8%; different subsample draw, same direction; auditor ratios 2.56/1.62/1.84 reproduced within 7%).
- Type I (own null.py, 6000 iid windows, B=2000, 500 sims, identical-distribution stall-shaped nulls): see null.out below, pct ~0.05 / ~0.04 (level held). Auditor 0.043-0.052 consistent.
- Not verified: the 1.5-1.6x flip ratio on the near-boundary tests of test13 (rows forbidden); "test13 near 0.049 under sign-flip" is an extrapolation.

## statistics-3 (medium) HOLDS
- TEST_LOOKS.jsonl:35 PREREG_S11 logged (week 2024-08-01, 3000 windows), no later S11 line; LEDGER.jsonl:382 abandoned 2026-10-31T00:26:19Z "no result was computed or seen ... 2024-08 week counts as read (burned)"; LEDGER:393 PREREG_R13 lock 2026-10-31T16:42:50.
- p11_runs/sealed_s11 contains only ml.jsonl (1,683,669 B). gate_s11.py:83 ML played before :84 comparators; check_looks :68-72 refuses only on a "result" event (no abandoned check; grep abandon/LEDGER in gate_s11.py: only line 54 hit about candidate key).
- grep -n S11 in FINAL_REPORT_2026.md, FINAL_REPORT.md, PARTB8_REPORT.md, R13_DESIGN.md -> no match (PREREG_R13.md:16-17 mentions S11 only as "as PREREG_S11"). Per-(prereg,kind) event table: only PREREG_S11/s11 and PREREG_R13/rp13 are logged without result.

## statistics-4 (low) HOLDS
- ml8.py:36 and claim13.py:28 as cited. look2.json (RP10) startup margin 0.25 vs SE ~0.0023-0.0028 (margin/SE 91-107), bitrate margin/SE 7.9-54.8 (SE from CI width, normal approx) -> "8-106" ok. 12 NI tests of 48 in RP10; 108 of 360 in test13 (counted from look.json seed_13050: 108/360, all 360 pass).
- test13 mean unit: fugu startup diff -4.5e-19 CI [-3.6e-18, 2.0e-18]; bba ssim_db -0.14545 CI [-0.15568,-0.13555] margin 0.2; fugu ssim_db +0.4931. LEDGER.jsonl:389 "mean SSIM ML-BBA -0.13 dB". All reproduced. "cannot fail at this precision" is interpretation.

## statistics-5 (low) HOLDS
- sqrt(p(1-p)/B) at p=0.00068, B=10000: 0.000261 (38%). Floor 1/10001 = 9.999e-5. common.py:241 quantile at [alpha/2, 1-alpha/2]. RP9 look3 ttp_mpc qoe_lin CI from look3.json [-0.008253, +0.035131], diff 0.013018, p 0.10679; PARTB8_REPORT.md:785 "95% CI [-0.0083, +0.0351]" (alpha 0.04518 -> 95.48% level); :1071 "Every other test passed at p 0.0001". Not re-run: the alpha 0.05 CI [-0.00782,+0.03470], and BOOT=100000 re-decision (not verified).

## statistics-6 (low) HOLDS
- gate_rp10.py:150 `f"r11c_s{i % 5}"`, :157 `return i % MACHINES`, MACHINES=10 (:46); gate_r13.py:278 `ml_s{i % 5}`, :253, MACHINES=60 (:56). Enumerated: for M in (10,60) every machine k plays exactly one seed (assertion passes); (i//M)%5 gives 5 seeds per machine. PARTB8_REPORT.md:1023 lane failures 5,5,1,1,4,1,5,5,5,0 (grep -c over interruptions.log gives the same).

## statistics-7 (low) HOLDS
- realplayer13/play.py:114-116 prints per window `{s} qoe ... rebuf ...` for every slot of r["real"] (flush=True); rp13_machine_keeper.sh:16 LOG=$OPS/gate_run.log, :32-33 `>> "$LOG" 2>&1` (same lines in rp10_machine_keeper.sh). RP13_WORKER.md:4 "never inspect rows", :21-23 forbids opening/reading rows only, not gate_run.log (grep "log" in the file found no restriction). PREREG_R13.md:73 quote confirmed.

## statistics-8 (low) HOLDS
- realplayer13/harness.py:65 SESSION_TIMEOUT_S=1200.0, :214 subprocess.run(..., timeout=SESSION_TIMEOUT_S), :216 and :221 raise RuntimeError; play.py:64-73 _next_result raises on dead lane, :120-121 raises at end; PREREG_RP9.md:132-133 as quoted; gate_r13.py:351-354 prints "nothing scored" when any window missing. interruptions.log: 32 lines "lane failure" + 3 "shard not running (=== exit 1)" = 35 restarts (finding's "35 lane failure restarts" lumps the two; PARTB8_REPORT.md:1023-1025 distinguishes). No registered rule for repeated failure: not found in PREREG_R13.md (grep not exhaustive; "not verified" beyond cited text).
--- null.out
A type I pct 0.050 basic 0.050
B type I pct 0.042 basic 0.044
C type I pct 0.054 basic 0.044
