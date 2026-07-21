# Where and why `advanced_full` loses aggregate QoE to the trained Pensieve — diagnosis

Date: 2026-07-21. Scope: Scopus track, targeting a legitimate ML/policy improvement.
**READ-ONLY analysis.** Nothing was retrained, no policy/model was modified, the running
5-controller campaign was not touched. All inputs are the completed campaign cells
(4 headline held-out seeds {8,29,47,61}, `_work/scopus/campaign/results/`), the committed
scorer's output (`_work/scopus/campaign/scores.json`, μ=R_max=16), the Ф4 ablation
(`_work/scopus/ablation/ablation_findings.md`), the exact-DP oracle
(`_work/feasibility/exact_dp_report.json`), and the paper-era policy
(`paper_artifacts/isolated_image_snapshot/abr/advancedPolicy.js`, 2398 lines — the exact
stack the campaign runs).

Ladder (8 rungs, kbps): `[200, 400, 800, 1500, 3000, 6000, 10000, 16000]`.
`top` = 16000 (index 7), `highRung` = 10000 (index 6).

---

## 0. TL;DR / verdict summary

| # | lost scenario | tier | adv QoE | pens QoE | Δ | verdict | mechanism |
|---|---|---|---:|---:|---:|---|---|
| 1 | office_wifi_easy | easy | 10.00 | 16.00 | −6.00 | **RECOVERABLE-SAFELY** | up-move hysteresis pins at highRung(10000); caps + model both want top(16000) |
| 2 | stable_wifi_easy | easy | 10.00 | 15.93 | −5.93 | **RECOVERABLE-SAFELY** (cleanest) | same; capacity strictly exceeds top rung |
| 3 | home_evening_mild_congestion | medium | 6.29 | 8.04 | −1.75 | **PARTIALLY RECOVERABLE** (anticipation-limited) | (3) utilization bump gated off by benign precursorRisk; 11.5 self-flagged missed safe upgrades |
| 4 | stadium_congestion_collapse | hard | 4.06 | 6.16 | −2.09 | **RISKY-TRADE / AT-CEILING** | already best zero-stall option; Pensieve's 6.16 costs 9.25 s stall |
| 5 | fake_recovery_mobile | medium | 2.33 | 2.99 | −0.67 | **RISKY-TRADE** (the paper's trap) | fake burst indistinguishable causally; safety layer already adds +3.03 here |

**The entire aggregate gap is the easy tier, and it is a pure policy artifact.**
advanced_full 4.30 vs Pensieve 5.18 (gap +0.879). The two easy traces alone contribute
+11.93 of Pensieve's +16.44 gross lead. Recovering just those two (the model already wants
it, the caps already permit it) gives:

```
advanced_full 4.301 -> 5.494   >   Pensieve 5.180   (advanced_full WINS aggregate by +0.313)
stalls stay ~0.3 s/session      vs   Pensieve 11.80 s   (40x advantage preserved)
```

This is **policy-only, no retrain**. The recommended fix is a tightly-gated top-rung release
on genuinely-abundant, steady links (section 6).

---

## 1. Rung-choice decomposition (the 5 lost scenarios)

Per-tick chosen rung of advanced_full vs (a) Pensieve and (b) the *sustainable* rung
(the highest ladder rung certified deliverable by the policy's own capacity model
`capacityCappedRung`, recomputed here from the per-tick telemetry — it uses only
throughput/buffer/rtt/congestion, no future bandwidth).

### 1.1 Easy tier — the smoking gun

| trace | traceBw (capacity) kbps | adv chosen | adv top-rung % | Pensieve chosen | Pensieve top-rung % | adv stall | Pensieve stall |
|---|---|---|---:|---|---:|---:|---:|
| office_wifi_easy (seed8) | min 14815 / med 15960 / max 16355 | med 10000, **max 10000** | **0 %** | med 16000 | 92.1 % | 0 s | 0 s |
| stable_wifi_easy (seed8) | min 16934 / med 17198 / max 17472 | med 10000, **max 10000** | **0 %** | med 16000 | 90.6 % | 0 s | 0 s |

advanced_full **never once selects the top rung** across 120 ticks on either trace
(`switches = 1` on office_wifi — it climbs to 10000 once at startup, then sits flat for the
entire session). Pensieve holds 16000 for 90–92 % of ticks. Both stall 0 s.

**Safe under-delivery, quantified (4 seeds, 480 ticks/trace).** Ticks where the policy's own
`capacityCappedRung` already certifies the top rung (16000) deliverable AND the buffer is
deep (≥ 9 s) AND advanced_full is nonetheless sitting at ≤ 10000:

- **office_wifi_easy: 419 / 480 ticks (87 %)** of pure, zero-stall-risk under-delivery.
- **stable_wifi_easy: 458 / 480 ticks (95 %)**.

This is not justified caution — it is the top rung being left on the table while the policy's
own capacity model says it is safe and the buffer is full.

### 1.2 Medium / hard losses — under-delivery vs justified caution

| trace | adv bitrate | adv top% | adv missed-safe-upg (own instrument) | adv capture-rate | Pensieve bitrate | Pensieve stall | adv stall |
|---|---:|---:|---:|---:|---:|---:|---:|
| home_evening | 5730 | 15.4 % | **11.5** | 0.25 | 8332 | 11.75 s | 0 s |
| stadium | 3904 | 0 % | **21.0** | 0.11 | 7196 | 9.25 s | 0 s |
| fake_recovery | 1494 | 0 % | **23.8** | 0.13 | 2507 | 3.00 s | 0 s |

The project's own per-session instrument (`missed_safe_upgrade_count`,
`safe_upgrade_capture_rate`) flags 11–24 uncaptured "safe" upgrades on these three — but on
stadium and fake_recovery those upgrades sit in the pre-collapse / fake-burst windows and
capturing them causes the stall the safety layer exists to prevent (section 3). Only
home_evening carries genuinely-safe residual headroom (section 4).

Note the easy-tier `missed_safe_upgrade_count ≈ 0`: the instrument is *blind* to the
10000→16000 gap because the policy's internal "safe rung" notion is itself capped at
highRung. The real gap (bitrate 9150 vs 14750) is invisible to the policy's self-audit.

---

## 2. Attribution: model vs safety layer

**Definitive attribution comes from the Ф4 ablation** (same baked model `968f1aa8…`, same
inputs, gate stack ON vs bypassed, paired on identical trace-hashes, 8 seeds):

| easy trace | advanced_full (gates ON) | model_only (gates OFF) | Δ |
|---|---:|---:|---:|
| stable_wifi_easy | 9.27 Mb/s | **15.84 Mb/s** | −6.57 |
| office_wifi_easy | 8.70 Mb/s | **15.74 Mb/s** | −7.04 |
| easy tier (16 sessions) | 9.81 | **15.93** | **−6.12** (q < 0.01) |

The **model itself wants the top rung** on the easy tier (ungated → 15.7–15.8 Mb/s ≈ rung
16000, at 0.12–0.88 s residual stall). The gap is created entirely by the hand-specified
gate stack. **No retrain is needed to want the top rung — the model already does.**

### 2.1 Which gate caps it — ruling out the caps, isolating the up-move layer

I recomputed `capacityCappedRung` (advancedPolicy.js:2323) per-tick from the telemetry and
compared to the chosen rung:

| easy trace (seed8) | capacityCap = 16000 | chosen = 16000 | ticks where cap ALLOWS 16000 but chosen < 16000 |
|---|---:|---:|---:|
| office_wifi | 99/120 | 0/120 | **99** |
| stable_wifi | 117/120 | 0/120 | **117** |

- **The capacity cap is NOT the binding gate** — it admits 16000 on 83–98 % of ticks.
- **The buffer-reserve cap is NOT the binding gate** — `reqTop = 5.0 + 4.0·precursorRisk`
  (advancedPolicy.js:1533); easy-tier buffer (8.8–15 s) clears it on essentially every tick.
- Both caps allow the top rung, yet advanced_full sits flat at 10000 across a 16-tick clean
  window (office t29–t44, cap=16000 throughout, buffer 10.8–15 s) without ever attempting
  16000. So the block is **downstream of the caps**, in the up-move / upgrade-hysteresis
  layer.

### 2.2 The exact mechanism

`cleanDecisiveClimb` (advancedPolicy.js:1948) is the cooldown-bypass that lets a clean link
climb decisively. It **structurally excludes the top rung on non-cliff windows** and is
**killed by benign throughput variance** on the easy tier:

```js
const cleanDecisiveClimb =
    (buffer >= 6.0 && precursorRisk < 0.15 &&                 // (A) benign easy dip -> precursorRisk ~0.5 -> FAILS
        (congestionDelta < 0.10 || (buffer >= 6.0 && capacityCap >= decision)) &&
        (recentCliff || decision < top)) ||                    // (B) decision===top on a NON-cliff -> FALSE
    (this.decisionCount < 5 && buffer >= 4.0 && precursorRisk < 0.05) ||   // startup only
    rebounded;                                                 // needs a real rebound
```

- Clause **(B)** `(recentCliff || decision < top)`: the top-rung fast-climb is allowed *only*
  when recovering from a real cliff. The code comment (line 1931–1935) states this explicitly
  — it was added to "stop fcc-style variance from rushing to [top] on a transient peak and
  stalling on the next dip." The easy traces have no cliff, so `recentCliff = false`, so the
  top-rung climb can never be decisive.
- Clause **(A)** `precursorRisk < 0.15`: the code's own comment (line 1564–1567) records that
  the benign 6 % office_wifi dip drives `precursorRisk ~0.5`. So even the sub-top clean climb
  bypass is dead on the easy tier.
- The "(3) gentle utilization bump" (line 2022) that could nudge one rung up is gated on
  `precursorRisk < 0.10` — also dead for the same reason.

Net: the only surviving path to 16000 is the normal one-step / 1.2 s cooldown, and that is
repeatedly reset to highRung(10000) by the up-move ratchet (line 1500–1504: cap to previous
target unless `_ticksSinceDown ≥ 2`) each time the oscillating buffer/capacity briefly dips a
cap. The result is a **stable limit cycle pinned at highRung(10000), one rung below top, for
the whole session** — exactly what `switches = 1` and top-rung% = 0 show.

**Attribution verdict: policy-only.** The model wants top (ablation-proven), the capacity and
reserve caps permit top (per-tick simulation), and the *up-move / upgrade-hysteresis* layer —
tuned conservatively against fcc-style transient-peak variance — is the sole reason the easy
tier is capped at 10000. Collateral damage of an anti-variance guard on genuinely-abundant,
steady links.

---

## 3. Ceiling per scenario (is beating Pensieve physically possible?)

Exact-DP clairvoyant optimum (μ=R_max, near-zero stall) is available for two of the five;
the easy tier and stadium are estimated from the capacity profile.

| scenario | adv | Pensieve | DP-opt (clairvoyant, ~0 stall) | ceiling source | read |
|---|---:|---:|---:|---|---|
| office_wifi_easy | 10.00 | 16.00 | **≈16.0** | capacity 14.8–16.4 Mbps; Pensieve & model_only both hit ~16 at 0 stall | top rung is 0-stall-achievable; adv is ~6 below its own reachable ceiling |
| stable_wifi_easy | 10.00 | 15.93 | **≈16.0** | capacity 16.9–17.5 Mbps > top rung, always sustainable | cleanest; top rung strictly sustainable |
| home_evening | 6.29 | 8.04 | **9.65** | exact DP (mean_util 10.0 Mbps, stall 0.04 s) | large clairvoyant headroom, but see §4 |
| stadium | 4.06 | 6.16 | not in DP set; est. ~4 (0-stall) | capacity collapses mid-session; adv already best 0-stall | at the zero-stall ceiling |
| fake_recovery | 2.33 | 2.99 | **4.68** | exact DP (stall ~0) | both causal policies far below the clairvoyant ceiling |

Key: on **fake_recovery** the DP optimum (4.68) towers over *both* causal controllers
(adv 2.33, Pensieve 2.99) — the gap is pure anticipation (the fake vs real recovery burst is
indistinguishable in real time). On **home_evening** the DP optimum (9.65) is far above adv
(6.29) and above Pensieve's stall-laden 8.04, so real headroom exists but is anticipation-
gated.

---

## 4. Medium/benign losses — "safe gain" vs "Pensieve won a gamble"

- **home_evening (PARTIALLY RECOVERABLE, anticipation-limited).** advanced_full at 6.29 is
  already the **best zero-stall option** (BOLA 6.17 @ 0 s; RobustMPC 7.21 but @ 1.25 s;
  advanced_full 6.29 @ 0 s). Pensieve's 8.04 is **a gamble that paid off** — it costs 11.75 s
  of stall (buffer < 3 s for 41.9 % of the session) and would collapse under a stricter stall
  weighting. BUT the DP ceiling (9.65 at ~0 stall) and advanced_full's own instrument (11.5
  missed safe upgrades, capture 0.25) both say genuine safe headroom is being left unused —
  the (3) utilization bump is simply gated off by the benign-congestion `precursorRisk` floor.
  A partial, safe gain (toward ~7 without Pensieve's stall) is available; it is secondary to
  the easy tier.
- **stadium (RISKY-TRADE / AT-CEILING).** advanced_full 4.06 is the **best zero-stall option**
  (all four classics stall here). The 21 "missed safe upgrades" are in the crowd-warning
  window *before* the congestion collapse; capturing them drains the buffer into the fade and
  stalls (the seed42 forensic in the code comment, line 1550). Memory `stadium-fix-mutual-
  exclusion`: the only mechanism that lifts stadium also breaks fake_recovery, and the "+3 %"
  was a high-variance draw. Pensieve's 6.16 is a **9.25 s-stall gamble**. Not safely gainable.
- **fake_recovery (RISKY-TRADE — the paper's own trap).** advanced_full 2.33 is again the
  **best zero-stall option** (all classics stall). The safety layer *adds* +3.03 QoE here vs
  the ungated model (ablation) — this is the archetype the anticipation claim rests on. The
  23.8 "missed safe upgrades" ARE the fake recovery burst; capturing = climbing into the trap.
  Pensieve's 2.99 is a **3.0 s-stall gamble**. Not safely gainable; advanced_full is correctly
  conservative.

So of the three medium/benign losses, **two are gambles advanced_full should not take**
(stadium, fake_recovery — Pensieve bought them with 9.25 s and 3.0 s of stall) and **one has
partial safe headroom** (home_evening).

---

## 5. Where the recoverable loss lives, and how much it is worth

| recovery scenario | adv now | adv after | Pensieve | aggregate effect | stall |
|---|---:|---:|---:|---|---:|
| easy tier only (office+stable → top) | 4.301 | **5.494** | 5.180 | **advanced_full WINS by +0.31** | ~0.3 s (vs Pensieve 11.80 s) |
| conservative (easy → model_only 15.9) | 4.301 | 5.482 | 5.180 | advanced_full WINS by +0.30 | ~0.3 s |
| + home_evening partial | 5.494 | ~5.6 | 5.180 | larger margin | ~0.3 s |

The easy tier alone flips the aggregate QoE headline **and** preserves the ~40x rebuffering
advantage — the single most defensible claim in the paper. That is the target.

---

## 6. Recommended improvement — policy-only, minimal, capacity-aware

**No retrain.** The model already selects the top rung on abundant links (ablation-proven);
the fix is to stop the up-move hysteresis from suppressing it on genuinely-abundant, steady
links, without re-opening the fcc-variance / cliff failure mode the guard was built to stop.

**Where:** extend the up-move layer in `advancedPolicy.js` — either add a top-rung release
clause to `cleanDecisiveClimb` (line 1948) or lift the ratchet (line 1500–1504) — gated by a
single new predicate `abundantSteadyTop`.

**Exact guard condition (all must hold):**

1. `capacityCap >= top` — the policy's OWN capacity model certifies the top rung deliverable.
   (Uses smoothed `clampTp` + the sustainability test, so a transient peak does not qualify.)
2. `buffer >= reqTop + 2.0` — deep buffer, a margin above the top-rung reserve requirement
   (`reqTop = 5.0 + 4.0·precursorRisk`), i.e. ≥ 7–11 s.
3. `genuineCongestion === false` — raw `queueDelay ≤ 30 ms`, `jitter ≤ 25`,
   `loss ≤ 0.0022`, `cross ≤ 0.30` (the existing magnitude gate, line 1583). Excludes
   stadium, fake_recovery, starlink, and every real cliff.
4. **Short-horizon throughput volatility low** — e.g. coefficient of variation of the last ~5
   throughput samples `< 0.10`. **This is the discriminator vs fcc-style transient peaks**
   (fcc is high-variance and spiky; office/stable wifi throughput is rock-steady, std a few
   %). This directly answers the anti-variance rationale that motivated clause (B).
5. `stall_risk_head < 0.05` — the learned per-rung veto (AUC 0.9995) as the final backstop.

When `abundantSteadyTop` holds, allow the 10000→16000 climb to bypass the cooldown and not be
reset by the up-move ratchet. The `genuineCongestion` re-clamp (line 1586) and the reserve cap
stay active, so the release retracts the instant real congestion telemetry appears.

**Expected aggregate effect:** office_wifi + stable_wifi 10.0 → ~16.0 (worst case ~13 if
office oscillates 16000↔10000 as its buffer sawtooths, since capacity ≈ top rung there);
aggregate QoE 4.30 → ~5.5, overtaking Pensieve's 5.18, with session stalls staying ~0.3 s.

**Secondary (optional, higher-risk):** regate the "(3) utilization bump" (line 2022) on
`genuineCongestion === false` instead of `precursorRisk < 0.10`, to capture part of
home_evening's 11.5 safe upgrades (toward ~7 without Pensieve's 11.75 s stall). Do this only
after the easy-tier fix is validated; home_evening has real dips.

---

## 7. Honest risk note

**Precedent against this.** The project has reverted easy-tier climbing before: memory
`easy-tier-is-instability-not-underutilization` (Jun 13) — an easy-tier "capacity bonus"
caused oscillation to the *floor* for 20–34 % of the session and was disabled; a
`capture-climb` A/B was reverted (Jun 23). Easy-tier quality-seeking has backfired here.

**Why this proposal is different, on current evidence:**

- The Jun-13 oscillation was a property of the *old* capacity-bonus heuristic. The **current**
  model, ungated (ablation `model_only`), holds the top rung *stably* on the easy tier at
  0.12 s (office) / 0.88 s (stable) residual stall — it does **not** oscillate to the floor.
- **Pensieve independently** holds 16000 for 90–92 % of easy-tier ticks at **0 stall**.
- Two independent controllers therefore demonstrate the top rung is stably holdable at ~0
  stall on these specific traces. The failure mode is not intrinsic to the current model on
  abundant links.

**Residual risk that remains real.** office_wifi capacity (15.96 Mbps median) is marginally
*below* the top rung (16000), so holding top thins the buffer (Pensieve's dropped < 3 s for
37 % of the session). A coincident dip on a thin buffer could stall. Mitigations already in
the guard: (i) fire only with a deep buffer and *low volatility* — office/stable have
traceBw min 14815 / 16934, i.e. no real dips, and a 15 s startup buffer; (ii) unlike
`model_only`, the fix keeps the `genuineCongestion` re-clamp and reserve cap **active**, so it
is strictly safer than the ablated arm's 0.12–0.88 s; (iii) the learned stall-risk veto is the
final gate.

**How the held-out gate catches it if the guard is too loose.** The campaign already runs 8
seeds {8,29,47,61,13,37,71,91}; the four non-headline seeds are the held-out check. Acceptance
criteria for the fix:

- `total_stall_duration_s ≈ 0` on **all 8 seeds × both easy traces**. A single new easy-tier
  stall means the guard is too loose → tighten the volatility (4) and buffer (2) thresholds.
- **No firing on medium/hard** — verified by `total_stall_duration_s` and
  `percent_time_buffer_below_3s` staying at current levels there. Conditions (1)+(3)+(4)
  structurally exclude those tiers (capacity below top, real congestion, or high volatility),
  so a regression there would signal a coding error, not a tuning gap.
- Early-warning instruments already logged per session: `percent_time_buffer_below_3s`,
  `unsustainable_high_quality_exposure_percent`, `total_stall_duration_s`.

If any held-out seed regresses, the correct fallback is to tighten toward the conservative
`model_only` envelope (which itself was ≤ 0.88 s on easy), not to abandon the fix — the
recoverable win is real and the model already wants it.
