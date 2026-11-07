# FC-ABR: final report. The ML controller beats six ABR algorithms in simulation and in a real browser (section 0: R15/R18 update)

Written 2026-10-31. It summarizes the pre-registered evidence. The detail is in `PARTB8_REPORT.md` (sections 8-11),
`TEST_LOOKS.jsonl` (every registered look) and `LEDGER.jsonl` (every iteration).

## 0. Update 2026-11-07: FC-ABR v15 (R15) and the R18 re-test

This section covers the later R15 line of work (4 comparators: dash.js ThroughputRule, BOLA, RobustMPC, Fugu). It is
separate from the six-comparator claims below. All numbers come from `pipeline/r15/R15_RESULT.md`,
`pipeline/r16/R16_RESULT.md`, `pipeline/r17/R17_RESULT.md`, `pipeline/r18/R18_RESULT.md` and `DECISIONS.md`.

**Verdict for R15: it does not qualify.** R15 won all 10 registered primaries in the real browser and in the simulator
on fresh data, but `gate_holds` fails on pooled startup time against ThroughputRule and BOLA (R15 is slower by about
70 ms in the browser and 40 ms in the simulator).

### 0.1 Registered looks, latest last

| Look | Data | Result |
|---|---|---|
| R15 simulator CONF (single look) | CONF, 600 windows | **PASS**, 10/10 primaries, min z 7.93 |
| R15 browser look 1 | reserve_fresh, 297 windows | **FAIL**, 9/10; rebuffer ratio vs ThroughputRule z 0.33 |
| R16 (four stall-fix variants) | burned windows, screen | **Negative.** C1a and C2a fail the screen; C1b and C4 killed by their simulator VMAF rules |
| R17 | Step 0 replay of 10 hard windows | **Stopped at Step 0.** The targeted excess does not reproduce (pooled R15 − Thr +0.0099, 20th percentile −0.0026) |
| R18 screen candidates | simulator, then burned strict-slow windows | A **killed** in the simulator (ΔVMAF −0.130, limit −0.05). F1 **failed the browser gate**: it lowered stalls (−0.00108) but cost VMAF (−0.081) and QoE (Yin p2.5 −22.7 vs margin −10.75) |
| **R18 (latest)** | 4,000 never-read windows, seed 18, one draw | **All 10 primaries pass; `gate_holds` fails.** R15 does not qualify |

R18's arm is frozen R15 unchanged (tree b92fedba), chosen by the registered do-no-harm screen. The pre-registration was
frozen at main b6f3f981 (2026-11-07T07:25:41Z).

### 0.2 R18 result

Browser: 5 arms, 20,000 sessions, 4,000 windows (2,000 slow + 2,000 normal), 3,625 recordings. One-sided,
recording-clustered paired bootstrap, B 10,000, seed 14050, bar z >= 2.81. **All 10 primaries are won; minimum z 6.22.**

| Comparator | Metric | R15 advantage | 95% CI | z (browser) | z (simulator) |
|---|---|---|---|---|---|
| ThroughputRule | Yin QoE | +241.6 | [221.5, 262.1] | 23.46 | 26.97 |
| ThroughputRule | rebuffer ratio | -0.00184 | [0.00125, 0.00240] | 6.22 | 7.13 |
| ThroughputRule | mean VMAF | +2.90 | [2.74, 3.07] | 33.88 | 33.32 |
| BOLA | Yin QoE | +297.3 | [275.0, 319.9] | 26.11 | 29.06 |
| BOLA | mean VMAF | +4.08 | [3.87, 4.30] | 37.28 | 40.81 |
| RobustMPC | Yin QoE | +536.9 | [517.5, 556.7] | 53.90 | 54.06 |
| RobustMPC | rebuffer ratio | -0.01936 | [0.01823, 0.02049] | 33.73 | 32.47 |
| RobustMPC | mean VMAF | +2.64 | [2.48, 2.80] | 32.68 | 34.44 |
| Fugu | Yin QoE | +407.0 | [385.6, 428.8] | 37.08 | 12.61 |
| Fugu | rebuffer ratio | -0.03500 | [0.03336, 0.03668] | 41.55 | 38.55 |

(Rebuffer: lower is better for R15. CIs are copied as printed in `R18_RESULT.md`.) The look-1 tie against ThroughputRule on stalls (z 0.33, N=297) did not recur: z 6.22 at N=4,000.

**The gate fails.** `gate_holds` also requires `secondary_ok`: no comparator significantly better than R15 in any of
the 80 secondary cells (Holm, family-wise 0.05). Two cells fail, both pooled startup time:

- ThroughputRule is faster by 0.070 s (p_holm 1.6e-05) and BOLA by 0.072 s (p_holm 2.5e-07) in the browser.
- In the simulator the same two cells fail (R15 slower by 0.040 s, Holm 8.8e-05); simulator minimum primary z is 7.13.
- The p90 and p99 startup tails against both are not Holm-rejected.

Sensitivities (symmetric worst-arm imputation, complete case, look-1 Fugu rule) give minimum z 6.22-7.46 and the same
`gate_holds = False`.

### 0.3 What may and may not be claimed

May be claimed:
- R15 won every one of the 10 registered primaries (QoE, VMAF and stalls, as registered) in the real browser and in the
  simulator on fresh data, including stalls against ThroughputRule (z 6.22).

Must be stated with it:
- R15 does **not** meet the registered qualification bar, because ThroughputRule and BOLA start playback about 40 ms
  (simulator) to 70 ms (browser) faster. Startup time was not a primary; it is one of the 80 secondary cells the gate
  protects.

May not be claimed:
- Any superiority on VMAF against Fugu, on stalls against BOLA, or on startup time. These cells were never registered
  primaries; the excluded cells are descriptive (`gate_ml.json`). In the browser R15's pooled delivered bitrate is
  61.7 kbps below Fugu's (descriptive).

### 0.4 Disclosures

- **Second look.** R18 is R15's second browser look and reverses the earlier registered default of no re-look (owner
  decision, R16 A12).
- **Exclusion set.** The draw used a 13,817-recording exclusion set instead of the original 28,202 (training lists lost
  with the previous account's machine). Disjointness rests on a month-level argument (DECISIONS 07:40Z), not on a
  recording-level re-check.
- **Operations.** A 2-hour tool cap on workers (jobs resumed from pushed rows); 281 duplicated window rows resolved by
  the verified-pair rule; 348 windows re-played on claude/r18H-K; kit commit 68a550b0.
- **ARM-failure imputation (denominator 4,000 windows).** 30 ARM-class sessions were imputed before analysis: R15 2
  (worst value), RobustMPC 1 and Fugu 27 (best value, i.e. against R15). HARNESS_PERSIST 0; 0 windows dropped.
- **Screen candidates.** A and F1 are reported with R16/R17 above. The screen used burned windows.
- **Independent recompute (DECISIONS 2026-11-07 18:50Z, main 4a739e8f).** Browser AGREE and simulator AGREE, max |dz| = 0 on all 10 primaries in both; `gate_holds` and `secondary_ok` identical (False); the same two startup violations with identical advantages and p_holm. It was built from the raw branches without reading the report or verdict scripts.

---

## 1. Verdict

Both claims pass. Each was pre-registered and frozen with a lock before its data were drawn, and each was tested on
Puffer weeks that no part of the study had read.

| | Simulation (PREREG9) | Real browser (RP10) |
|---|---|---|
| Candidate | final9 (r9i): RC-ABR 10 planner with a learned abandonment rule | r11c: final9 adapted to the real link (sections 3 and 4) |
| Comparators | TTP-MPC, TTP-MPC6, MPC, RobustMPC, BOLA, Pensieve-Puffer | the same six |
| Tests | 288 a look: 8 tests × 6 comparators × (5 seeds + mean) | 48: 8 tests × 6 comparators |
| Sealed data | confirm9: Puffer 2023-05-01..07 (1500 windows); test9: 2024-06-01..07 (3000 windows) | Puffer 2024-04-01..07 (4000 windows at look 2) |
| Result | **PASS, 288 of 288 on both looks** | **PASS, 48 of 48** at look 2 of 3 (level 0.01609) |
| Second bootstrap seed | PASS on both looks | PASS, 48 of 48 |
| Largest p | 0.007 (confirm9), 0.003 (test9) | 0.0025 |

**The 8 tests, for each comparator:**
- **Superiority** on linear QoE, rebuffer time, rebuffer ratio, stall count, longest stall, and the share of windows
  with a stall.
- **Non-inferiority** on startup (margin: max(10% of the comparator's mean, 0.25 s)) and on bitrate (2% of the
  comparator's mean).

**Statistics:**
- one-sided, recording-clustered, paired bootstrap with 10,000 resamples;
- intersection-union: the claim passes only if every test passes;
- RP10 adds a group-sequential design (Lan-DeMets O'Brien-Fleming spending of one-sided 0.05 over looks at 2000,
  4000 and 6000 windows, nominal levels 0.00068, 0.01609 and 0.04518), with non-binding futility.

## 2. The full record of registered tests, failures included

| Registration | Candidate | Data (sealed) | Claim | Result |
|---|---|---|---|---|
| PREREG4 / PREREG5 / PREREG6 / PREREG7 | c2, c2r, h1 | Puffer weeks of 2022-2023 | earlier, narrower or tiered claims against fewer comparators | PASS each |
| RP1 | h1 | 600 windows, real player | first real-player claim | **FAIL** |
| PREREG8C / PREREG8D | final8c | confirm8 (2023-10), test8 (2024-01) | Part B's full target | **FAIL** (165 of 192; 133 of 137) |
| PREREG9 | final9 | confirm9 (2023-05), test9 (2024-06) | Part B's full target, 288 tests | **PASS, 288 of 288 on both** |
| RP9 | r10b | 2024-07-01..07, 3000 windows, real player | 48 tests | **FAIL, 47 of 48** (QoE vs TTP-MPC, p 0.107) |
| RP10 | r11c | 2024-04-01..07, real player | 48 tests | **PASS, 48 of 48** |

**Each registration used its own never-read data, and the record was kept intact:**
- every sealed week was drawn at random after the candidate was frozen, and read once;
- no look was rerun, and no claim was changed after a result;
- the failures above are part of the record.

## 3. Simulation result (PREREG9)

Trace-driven simulator (physics v4), Puffer traces, five seeds of the ML. Mean per window:

| test9 (2024-06, 3000 windows) | QoE | rebuffer s | stall count | longest stall s | stalled windows | bitrate Mb/s |
|---|---|---|---|---|---|---|
| ML, seeds 0-4 | 13.345-13.354 | 0.012-0.014 | 0.014-0.015 | 0.005-0.007 | 0.30-0.43% | 13.94-13.95 |
| TTP-MPC | 13.312 | 0.078 | 0.065 | 0.064 | 4.23% | 13.98 |
| TTP-MPC6 | 13.306 | 0.053 | 0.037 | 0.041 | 2.20% | 13.96 |
| MPC | 13.082 | 0.108 | 0.131 | 0.079 | 6.87% | 13.74 |
| RobustMPC | 12.523 | 0.026 | 0.023 | 0.018 | 1.17% | 13.05 |
| BOLA | 12.615 | 0.027 | 0.021 | 0.019 | 0.97% | 13.16 |
| Pensieve-Puffer | 12.911 | 0.250 | 0.274 | 0.101 | 6.07% | 13.66 |

confirm9 (2023-05) shows the same pattern; its table is in `PARTB8_REPORT.md` 9g.

## 4. Real-browser result (RP10)

**The setup:**
- Chromium 141 plays DASH media from a local segment server.
- Each Puffer trace is replayed by mahimahi (mm-link and mm-delay).
- Each window is played by all seven controllers, back to back, on one of 80 lanes (10 machines × 8 lanes).
- The comparators run under dash.js's standard abandonment rule (A1). The ML runs its own rule.

Mean per window, 4000 windows of 2024-04-01..07:

| real browser | QoE | rebuffer s | stall count | longest stall s | stalled windows | startup s | bitrate Mb/s |
|---|---|---|---|---|---|---|---|
| **ML (r11c)** | **12.94** | **0.081** | **0.027** | **0.066** | **1.98%** | **0.734** | 13.76 |
| TTP-MPC | 12.88 | 0.280 | 0.120 | 0.235 | 7.98% | 0.739 | 13.81 |
| TTP-MPC6 | 12.84 | 0.255 | 0.079 | 0.219 | 6.20% | 0.739 | 13.77 |
| MPC | 11.95 | 0.297 | 0.179 | 0.232 | 10.32% | 0.738 | 12.84 |
| RobustMPC | 10.78 | 0.115 | 0.036 | 0.108 | 3.13% | 0.739 | 11.49 |
| BOLA | 11.62 | 0.137 | 0.039 | 0.123 | 3.13% | 0.739 | 12.39 |
| Pensieve-Puffer | 12.38 | 0.393 | 0.278 | 0.247 | 8.85% | 0.748 | 13.32 |

**Margins:**
- **QoE:** the ML is ahead of every comparator. Its smallest QoE margin is over TTP-MPC, +0.068 (p 0.0001).
- **Stalls:** it stalls least on every stall metric. Its smallest stall margins are against RobustMPC (rebuffer time
  +0.035 s, p 0.0025; stall count +0.009, p 0.0006).
- **Non-inferiority:** bitrate is 0.05 Mb/s below TTP-MPC, inside the 2% margin, and higher than the other five.
  Startup is shorter than all six.

**The simulator on the same 4000 windows** (descriptive, not registered) gives the ML QoE 13.32 and 0.63% stalled
windows. It also passes 48 of 48.

**How r11c was derived from final9 (development data only):**
- **r10b** made the abandonment rule aware of the cost of a refetch on a real link (physics v5: bytes already queued
  must drain, and the refetch waits two round trips). It also recalibrated the stall classifier and prices under v5.
- **r11c** raised the learned trigger's threshold 1.5 times. This removed false alarms that the real player's bursty
  early progress caused, which had cost r10b the QoE test against TTP-MPC in RP9.

## 5. What the results do and do not show

- **The ML is a system: planner plus its own abandonment rule.** In PREREG9's disclosed ablation, comparators given
  the ML's learned trigger close most of the stall gap. RobustMPC and BOLA with the trigger stall about as little as
  the ML, but keep their low QoE. **Most of the win comes from using in-download progress (abandonment)**, not from
  the planner alone. The ML keeps the highest QoE with or without the trigger on the comparators.
- **The comparators run as in dash.js (rule A1).** This is their standard player, not their best possible
  configuration.
- **The real-browser test emulates the network.** Real Puffer throughput traces are replayed through mahimahi on
  cloud machines, with one video's encoding ladder. It is not a field deployment.
- **One week per test.** Each sealed week is a sample of Puffer's network conditions in one period. The sequential
  design stopped at look 2 of 3, as pre-registered.
- **The candidates differ between the simulation and browser claims** (final9, then r11c). r11c's simulator results
  are on development data and on RP10's week, where they are descriptive.
- **Operational deviations in RP10** (section 11c of `PARTB8_REPORT.md`) were platform interruptions and fixes to the
  ops scripts. They changed neither the claim, nor the windows, nor the player.

## 6. Reproducibility

- **Protocols:** `PREREG9.md`, `PREREG_RP10.md`.
- **Locks:** `PREREG9.lock` (fb82e43c40ab), `RP10.lock` (18cbaebe6b80).
- **Gates:** `gate9.py`, `gate_rp10.py`.
- **Claims:** `claim_rp9.py`, `claim_rp10.py`.
- **Candidates:** `p9_specs/final9.json`, `p11_specs/cand_r11c.json`.
- **Real-player harness:** `realplayer11/`, with the Chromium build and media restored by digest.
- **Sealed rows and look files:** `p11_runs/sealed_rp10/` (rows_look2.jsonl, look2.json) and the PREREG9 equivalents.
