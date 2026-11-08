# R16 result: no candidate closes the browser stall gap (negative)

Date: 2026-11-06 (UTC). Decision log: `DECISIONS.md` entries from 09:00Z ("R16 start") through 18:25Z ("C4 KILLED; screen verdict UNBLOCKED") and the verdict entry below.

## Bottom line

R16 set out to close R15's browser stall gap against ThroughputRule (Thr). Under its registered rules, R16 ends as a **negative result**:

- None of the four R15 variants lowered stalls against R15 in the real browser.
- The two live candidates, C1a and C2a, both FAIL the registered screen.
- C1b and C4 were killed beforehand by their own registered simulator picture-quality rules.

Nothing advances to confirmation, and R15 (frozen N3c-B3) stays the project's final controller. Two independent computations agree on the verdict: W1's frozen kit and R16-V2's blind re-implementation.

## What R16 did

1. **Diagnosis** (`realdash14/results/r16/STALL_DIAG.md`, W1):
   - R15's browser stall excess against Thr is ML-specific closed-loop fragility.
   - The ML runs its buffer thin, and Chrome stalls with about 0.11 s still buffered.
   - The ML also starves on low rungs.
   - The excess is concentrated in about 10 windows.
2. **Browser-faithful simulator** (W3):
   - The final profile (per-request gaps ×1, fitted on half A) fixes the comparators on half B.
   - It does not reproduce the ML's excess: rho moved away from the browser, 1.12 → 1.18.
   - So, as registered, the sim is not trusted for ranking stalls (DECISIONS 14:20Z).
3. **Candidates.** Each is an off-by-default variant of the frozen R15 base, tree b92fedba:

   | Variant | What it changes | Fate |
   |---|---|---|
   | C1a | planner buffer margin 0.3 | screened |
   | C1b | planner buffer margin 0.6 | killed by C1_kill: sim ΔVMAF −0.107 |
   | C2a | 19 ms browser per-request overhead | screened |
   | C4 | refill rule m=0.2 | killed by LEDGER_C4 (ii): sim ΔVMAF −0.166, verified by R16-V2 |
   | C3 | startup cap | withdrawn, below the noise floor |

   Both kills were decided before any screen row was read.
4. **Browser screen on burned windows** (registered 14:40Z, amended 14:50Z, plus the pre-verdict rules A1–A12):
   - Arms: R15, C1a, C1b, C2a, C4, Thr and BOLA, all on the same windows.
   - PRIMARY: 610 windows (416 strict-slow). SECONDARY: 200 calib300 slow windows.
   - Sessions: 4,270/4,270 and 1,400/1,400 played. 0 missing, 0 errors, 0 duplicates.
   - Kit: e575f4ec. The 15 stuck slices were reassigned to `screenR-*` branches; no window mixes sources.

## Screen verdict

Kit 931be120. W1's run is at claude/r14-w1 ff0c5b94; R16-V2's independent run is at claude/r16-v2 c39a04dc, and its formal comparison (AGREE, 78/78 checks within the pre-registered tolerance) is at 8447807e. The table shows candidate − R15 rebuffer ratio on PRIMARY (n = 610; negative = fewer stalls):

| Candidate | Δ rebuffer [95% CI] | ΔVMAF | (a) CI<0 | (b) loss ≤ 0.1 | (c) vs Thr not worse | (d) half-B ≤ 0 | Result |
|---|---|---|---|---|---|---|---|
| C1a (margin 0.3) | +0.00042 [−0.00032, +0.00113] | −0.075 | F | T | F | F | **FAIL** |
| C2a (overhead 19 ms) | +0.00005 [−0.00056, +0.00074] | −0.029 | F | T | F | F | **FAIL** |
| C1b (desc.) | +0.00073 [−0.00031, +0.00175] | −0.162 | – | – | – | – | would fail |
| C4 (desc.) | −0.00062 [−0.00149, +0.00019] | −0.208 | – | – | – | – | would fail (a), (b) |

- **Failures:** ARM failures are 0 in every arm.
- **Winner:** none. **Advance:** no.
- **Sensitivities:** all agree, none fragile. They cover:
  - complete-case analysis
  - excluding the 15 reassigned slices (427 windows)
  - keeping or dropping the windows with all-arm first-rung mismatches
- **Per source:** rp_218 and w4dev_392 give no gain for either candidate, and the two sources do not differ (heterogeneity z about −0.5).
- **Replay noise:** R15 replay vs its earlier browser run on the same 200 windows gives −0.00004 [−0.00086, +0.00089]. That noise level matches the candidate effects.

### Descriptive: ML − ThroughputRule on strict-slow windows (n = 416)

| Arm | Mean | z | ub80 | N_req (90% power, z ≥ 2.5) |
|---|---|---|---|---|
| R15 | −0.00301 | −2.91 | −0.00210 | 1,444 |
| C1a | −0.00255 | −2.49 | −0.00168 | 2,209 |
| C2a | −0.00292 | −2.64 | −0.00198 | 1,862 |
| C4 (killed) | −0.00388 | −4.23 | −0.00309 | 525 |

On these burned windows R15 already beats Thr. Its confirmation size (1,444) is over the registered cap of 1,200. C4 had the largest stall margin, but it pays for it with about 0.2 VMAF in the browser and 0.17 in the simulator, and its registered rule killed it.

Browser/sim rho (descriptive, final profile): R15 1.19 [1.07, 1.37], C1a 1.12, C2a 1.18.

## Limitations (disclosed)

- **Arm order:** arms were not interleaved. R15, Thr and BOLA played first; each candidate played in a later pass, so candidates are confounded with play time and host.
  - The non-outcome diagnostic: start offset rises from 17 min (R15) to 72 min (C4). Decision latency is 31–33 ms. cpu_busy is 0.25–0.28.
  - There is no consistent trend by play-position tercile.
  - The confirmation kit must interleave arms.
- **Burned windows:** the screen used them, and multiple candidates were screened.
- **Hygiene incidents:** all disclosed in DECISIONS.
  - 12:25Z: sealed stage files in a C4 scratch copy.
  - 15:35Z: R16-V's scratch pulled CONF rows, not parsed.
  - 17:31–17:35Z: R16-V read interim screen aggregates. It was replaced by the blind checker R16-V2; the A-rules were written without those values.
  - Worker scratch copies were byte-identical committed trace inputs.
  - Screen workers had sealed-set trace inputs on disk through the sparse paths.
- **Model level:** R16 makes no model-level change (tree b92fedba).

## What follows (registered A10)

R16 closes as a negative result. The diagnosed failure is the ML's thin buffer in Chrome, about 0.11 s buffered at stall. That is not fixed by planner margins, overhead modelling or refill tweaks, and the simulator cannot see it. A future release would target it directly, for example:

- a chance constraint on P(buffer < 0.11 s), or
- a buffer-target term in the planner,

trained or validated in the browser. Any confirmation must be one adequately sized, slow-stratified, interleaved, blind browser look on never-read data (A11). Whether R15 itself may be re-tested on never-read data is an owner decision; the default is no (A12).
