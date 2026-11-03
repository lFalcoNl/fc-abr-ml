# R14 T1: real-browser recalibration of the ML's abandonment trigger: REJECT

Session session_01DiwyE4e6dnFJUcwPwZBN52, branch `claude/r14-t1`. Pre-registered rule: LEDGER `hypothesis` line,
commit 039efc2 on main (written before any evaluation). Development data only. Locked files untouched
(`lock_rp10.py`, `lock_s11.py`, `lock_r13.py check`: OK, run with `realplayer/media` extracted from its archive).

## Verdict

**REJECT. r11c stays.** The CV-selected candidate (`pipeline/p14_specs/cand_r14t1.json`: r11c's rule and nets,
learned-trigger threshold ×2.0 instead of ×1.5, steady-rate test only from second 3, steady margin 1 s) cuts false
abandonments by 39% on held-out real downloads. But it misses more downloads that stall, which the committed rule
does not allow:

| criterion (039efc2) | r11c | candidate | result |
|---|---|---|---|
| (1) held-out 5-fold window-grouped CV, r10b_obs (real per-second checks, real outcomes): false abandonments | 258 | **158 (-38.8%)** | ≥30% met |
| (1) same: stalled downloads missed | 2 | **3** | **fails** (must be ≤ r11c) |
| (1) same: first-order stall seconds averted | 142.4 | 140.0 (98.3%) | met (≥98%) |
| (2) r11c_pilot real checks (realplayer11): false abandonments | 259 | 133 | met |
| (2) same: stalled downloads missed | 2 | **19** | **fails** |
| (3) simulator v5, rp9 (2,092 windows), 5 seeds, claim13 vs the R13 pool: tests lost that r11c wins | 0 | **2** (BOLA stall_count, stalled) | **fails** |

The folds picked the same setting 4 of 5 times (fold 4 picked thr ×2.25). The same setting fitted on all of
r10b_obs, scored in-sample, misses 2: the one extra miss comes from cross-validation.

**Caveat on criterion 2. I designed it, and it is biased.** r11c_pilot is closed-loop, so a download that r11c
abandoned has no progress logged after the abandonment second. If the candidate has not fired by that second, the
committed scoring treats the download as played to the end. A stricter rule that would have fired one second later
is therefore scored as a miss, so the 19 is an upper bound. With persist 2 the bias is total: 0 fires and 45 misses
by construction. Criterion 1 does not depend on this censoring, and it fails on its own (3 vs 2 misses), so the
verdict stands without criterion 2.

## What the data is (step 2: counts)

* **RP13 (burned, 4900 windows)** never set `RP13_CHECKLOG`. Its logs hold per-download timing (request time,
  fetch_s, ttfb, buffer at request, whether and at which second the download was abandoned) and server TCP readings.
  They hold **no per-second progress and no trigger state**, so the trigger's inputs per check cannot be rebuilt from
  RP13. The download's TCP `bytes_acked` is not read again after the hang-up, so even the bytes received at the
  abandonment are unknown. RP13 is therefore used only descriptively: abandonments labelled with the trace
  counterfactual (`t1_rp13.py`, `results/rp13_summary.json`).
  ML: 240,100 downloads, **1,291 abandonments (0.263/window; simulator replay 0.195)**, abandonment second histogram
  {1: 40, 2: 507, 3: 327, 4: 208, 5: 124, 6: 60, 7: 18, 8: 7}. With the RP13 week's traces rebuilt (`build_rp13_windows.py`, sha256
  90dceff0… identical to the Fable session's independent build), **1,052 of the 1,291 abandonments (81%) would not
  have stalled if continued** by the trace counterfactual (1,030 with the session's real/trace speed ratio applied);
  abandoning itself stalled in 25. The trace label is conservative for stalls: on downloads that were continued
  (all arms), it flags 0-7 false stalls per arm but misses 12-27% of real stalls, so 81% is an upper bound on the
  false share, though not by much (the ML's continued downloads: 14 real stalls, trace finds 11).
* **r10b_obs** (observe-only real run, RP9 week): 26,028 checks, 10,207 downloads, 270 windows, 59 stalled if
  continued (148.5 s), 568 checks where abandoning helps. Rung mismatches against the replay: 0. This reproduces the
  audit's `real_trigger14` dataset exactly. r11c's rule on it: 315 fires / 258 false / 57 stalled caught / 2 missed,
  identical to `r11_obseval`.
* **r11c_pilot** (closed-loop real r11c pilot): 25,041 checks, 10,725 downloads, 289 windows, 302 real abandonments.
  The offline re-evaluation of r11c's rule reproduces all 302 exactly (sanity check). 45 downloads would have stalled
  if continued (counterfactual for the abandoned ones: real progress up to the abandonment, then the trace).

Files: `t1_data.py` (per-check raw inputs of `abandon11.condition11`, the r11c trigger's probability, and labels),
`results/checks_{r10b_obs,r11c_pilot}.npz`, `t1_eval.py` (exact vectorised re-evaluation of the learned11 rule
over the 540-point knob grid; CV; `results/eval.json`), `results/posthoc_frontier.txt`.

## Why it fails (descriptive, post hoc, not used for selection)

One knob at a time, the others kept at r11c's values (r10b_obs FA/miss | pilot FA/miss; r11c 258/2 | 259/2):

* threshold ×1.75: 226/2 | 226/3. ×2.0: 205/2 | 203/10. ×3.0: 156/7 | 137/18.
* steady test from second 3: 228/2 | 207/7. steady margin 1 s: 232/2 | 227/4.
* guard_s 0-3 s: no change on r10b_obs, at most -4 on the pilot. persist 2: 72/8 on r10b_obs.

No grid point removes ≥30% of the false abandonments while keeping r11c's misses on both sets. Of the points that
keep both miss counts, the best (guard_s 0) removes no false abandonment on r10b_obs and 4 on the pilot. The audit's finding holds on more data: in
the real browser's first seconds, an outage and the player's burst noise look the same to every input this rule has.
The lever that remains is a different refetch (above rung 0) or different inputs, not this trigger's
calibration. In R11's real pilot, r11a (×2 / steady from second 3) had already doubled the stalled share, which is
consistent with this result.

## Not done / limits

* Per-seed threshold calibration and a fine-tuned head (listed as options) were not run. The audit's fine-tuned head
  (`fix_real_trigger.md`) already lost to r11c at equal false alarms on r10b_obs.
* No browser noise model was built for RP13: without RP13's per-second progress there is nothing to validate it on.
* Simulator stage (criterion 3, `t1_sim.py`, `results/sim_score.json`): run after the verdict, for the record. Parity:
  our r11c replay matches D3's committed rows exactly. 5-seed means, candidate vs r11c: abandonments 0.120 -> 0.082
  (-32%), QoE 13.998 -> 14.020, P.1203 4.291 -> 4.296, but stalled share 0.0040 -> 0.0085 and stall count 0.0078 ->
  0.0129. The candidate loses BOLA's stall_count and stalled tests (ML margin 0.0065 -> 0.0014, p 0.27; 0.0055 ->
  0.0011, p 0.31). So criterion 3 also fails: fewer abandonments buy a little quality and cost stalls, as r11a showed.
