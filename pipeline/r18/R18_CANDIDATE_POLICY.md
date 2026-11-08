# R18 candidate policy: inherit the best design (R15) and add only fixes that are proven not to hurt

Owner request (2026-11-06 ~21:45Z, verbatim): "r18 should inherint the best design with small fixer that will only
imrive it". Written by the previous coordinator. This AMENDS the DRAFT R18 pre-registration (not frozen, no R18 data
exists, so this is a pre-data design change). It must be registered in DECISIONS.md before any screen runs.

## 1. Which design is the base, and why

| Design | Best evidence | Why it is not the base |
|---|---|---|
| r11c (R11: quantile forecaster + RC-ABR 10 planner + learned abandonment, trigger tuned on real browser data) | RP10 real browser PASS 48/48 vs 6 ported algorithms (4,000 windows); final9 sim 288/288 | Failed the replication RP13 (58/60 vs a wider set with Fugu and BBA); thin margins; bitrate-based QoE only, no VMAF; comparators were ports, not native dash.js rules |
| **R15** (fcabr: scenario-search planner over P05/P20/P50 forecasts, dash.js rollout model, J = VMAF − stall penalty + buffer term, K=76, forecaster R15-0, never abandons; tree b92fedba) | Sim CONF 10/10 (min z 7.93) vs native dash.js ThroughputRule and BOLA, RobustMPC and Fugu, on real video with VMAF; browser look 1: 9/10, QoE and VMAF z 6.9–16.1 | Its only gap is browser rebuffer vs ThroughputRule (tie, z 0.33, N=297). On 416 burned slow windows it was ahead (z −2.91), so the gap may be mostly power |

**Base = frozen R15, unchanged code and weights.** Every fix is an off-by-default fcabr config flag that is
bit-identical to R15 when off (the R16/R17 variant convention; see claude/r17-variants and claude/r14-w6).

## 2. "Only improve" is a rule, not a hope

R16 tried four small fixes (planner margin 0.3 and 0.6, 19 ms overhead model, refill rule) and none improved browser
stalls; one cost 0.2 VMAF. R17's targeted excess was replay noise. So a fix enters R18 only if it passes the
**do-no-harm screen** (§4). **If no fix passes, R18 confirms frozen R15 unchanged** (the current draft). Nothing is
lost by trying, as long as the screen is registered first and uses only burned data.

## 3. Candidate fixes (at most 2; pick before screening, in this priority order)

Target: browser stalls on slow links (the ML keeps its buffer thin; Chrome stalls with ~0.11 s still buffered; it
starves on low rungs; first decisions are slow, ~680 ms at k=1). Constraint: no VMAF/QoE loss.

1. **Browser-calibrated stall model (in-situ refit on burned browser logs).** Refit the stall/rq calibration that the
   planner uses from burned real-browser rows (calib300, the R16 screen sets, R17 Step 0). This is the one lever with
   a track record: tuning on real observe-only data is the only change that ever turned a browser FAIL into a PASS
   (r10b 47/48 → r11c 48/48). Source: R15_RESULT "What R16 needs" 1; R16_RESULT A10.
2. **Buffer floor / chance constraint on P(buffer < ~0.11 s)** when the forecaster's slow quantile is low. Ready-made:
   F1 (b_f 0.15, g 1.5) and F2 (b_f 0.30, g 2.0), claude/r17-variants 7a0b510a (identity note eeb959f4), never
   screened because R17 stopped at Step 0. Must pass the VMAF guard (R16's C4 refill rule failed it).
3. **Capacity-dependent byte price** (AUDIT_R15_MOST_ADVANCED §4 upgrade 2): cheaper bytes where VMAF headroom is
   ~0 (≥ 20 Mb/s). Aims to recover VMAF that fix 1 or 2 may cost; only as a companion, not alone.

**Do not retry** (measured negative or failed in the browser): planner margins 0.3/0.6, 19 ms overhead model, refill
m=0.2, startup cap, abandonment of any kind, confidence-aware fallback, five-seed ensemble, RL/LLM policies, GRU/TCN
forecasters, hysteresis/regime logic, static startup rq refit.

## 4. Do-no-harm screen (register in DECISIONS before it runs; burned data only)

- **Data:** only burned windows: SEL/D300 (sim), calib300 + R16 screen lists + R17 Step 0 (browser). Never Option A
  months, never sealed sets (START_HERE_FRESH §7).
- **Sim gate (cheap, first):** on SEL (as R16's C1_kill / G6), candidate − R15 paired: pooled ΔVMAF ≥ −0.05 and no
  primary cell's z lower than R15's by more than 0.5; rebuffer on slow windows not worse (point estimate ≤ 0).
- **Browser gate:** arms R15, candidate, Thr **interleaved per window** (seeded order; R16's non-interleaving was a
  confound), blind, on the burned strict-slow windows, **2 replays** (R17 showed single replays of hard windows are
  noise). PASS needs all of: candidate − R15 rebuffer point estimate < 0 AND its one-sided 80% bound < 0; ΔVMAF
  ≥ −0.05 (point) AND its 95% lower bound ≥ −0.10; Yin QoE not worse (95% lower bound of candidate − R15 ≥ −0.5% of
  R15's mean); ML first-rung and identity checks as in R16 A8.
- **Choice:** if both candidates pass, take the larger rebuffer gain; ties go to the simpler fix. If none passes,
  frozen R15 goes to R18 unchanged. The screen result is never used to change the R18 bar, size or data.
- **Budget (Pro plan):** sim gate first; browser gate only for candidates that pass it. Size the browser gate to
  what the account can run (e.g. 200 burned strict-slow windows × 3 arms × 2 replays = 1,200 sessions) and state its
  power honestly: it can catch harm, but only large improvements.

## 5. What changes in R18

- The R18 arm is "R18c" = R15 + the passing fix(es) with its own frozen tree hash, or frozen R15 if none passed.
  The identity table (config, tree_sha256) is fixed at the freeze.
- If R18c ≠ R15: add frozen R15 as a **descriptive sixth arm** in the confirmation if capacity allows (direct
  never-read evidence that the fix did not hurt), otherwise report the screen as the only evidence. The 10 primaries,
  bar (z ≥ 2.81 on all 10 + gate_holds, sim z ≥ 4), data, seed 18 and failure rules stay exactly as in
  HANDOFF_R18.md §4 / START_HERE_FRESH §5.
- Disclosure: R18c was selected on burned data after R15's failed look 1 and R16/R17; the paper lists every
  candidate screened and every registered look.
