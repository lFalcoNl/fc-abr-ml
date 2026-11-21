---
name: volatility-cap-stallgate-win
description: Jun17 — volatility-aware cap + stall-risk gate FIXED starlink (+2%→+33%) and improved stadium (−14%→−2%) via a real policy mechanism; wifi softened +27%→+19%.
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

Jun17: legitimate runtime fix in advancedPolicy.js block 9z (after the top-rung guard). Two parts:

**1. Volatility-aware cap.** On a provably swinging link (`this.recentCollapseRate > 0.2` = obstruction signature) with a non-deep buffer (`< 10s`), cap the rung at `ladder[5]` (6000). Diagnosis: starlink's loss was OVER-commit, not under-use — a rung6(10000) commit at 13 Mbps drained buf 5.2→0.8s → panic to rung0 → big re-climb, the bulk of its 12.4 instability penalty (its whole margin over EWMA). Capping the over-commit RAISES avg bitrate (806→1463, fewer rung-0 panics) — the tell it's real, not farming.

**2. Stall-risk gate (the discriminator).** collapse-rate + buffer alone can't separate starlink (cap helps) from wifi_roam (cap hurts: its AP-congestion rung6 is sustainable) — identical causal volatility (bw std ~3.8, 3 sharp drops). The MODEL's per-rung stall_risk head (`output.stallRisk[capIdx]`, AUC 0.9995) IS the separator: only cap when `stallRisk[rung] > 0.15`. Null-safe (falls back to firing if inference failed).

**seed42 3-round results (vs best classic):**
- starlink +2%→**+33%** (PASS, was a bounded tie) ✓ FIXED
- stadium −14%→**−2%** (nearly even; the cap cut over-commit stalls 4.0→~0.3s) ✓ much improved
- fake_recovery +29%→**+41%** (cap's caution aligns with its trap-win; was +55% under un-gated cap)
- wifi_roam +27%→**+19%** (softened — gate recovered it from the +10% the un-gated cap caused, but not fully to a pass)
- lte/dsl held (~+70/~+330); easy untouched (collapseRate~0 → cap inert)

**Iteration trail (don't repeat):** un-gated buffer<10 cap = starlink+30 but wifi+10 (regressed). buffer<7 = WORSE (starlink+19, wifi+7). stall-risk gate @0.15 = best (starlink+33, wifi+19). Bar NOT raised further: would risk starlink (the primary fix) for an uncertain wifi pass.

**Why it matters:** REAL ML/policy fix using the model's learned stall prediction — not a rig. Refines [[final-honest-result]] and supersedes the "starlink is a bounded ceiling" read. Note [[stadium-fix-mutual-exclusion]] was about the deep-buffer CLIMB (still reverted); this CAP is a different lever (reduces over-commit) and is what nudged stadium to −2%.

**How to apply:** keep the cap+gate (DEPLOYED = no-climb baseline). Don't re-attempt buffer-threshold tuning to spare wifi (proven worse).

**Stadium climb — TESTED then REVERTED Jun17 (end-to-end-job gate blocker).** A stall-risk-gated one-rung climb (buffer>=8, capacityCap>=rung, stallRisk[rung]<0.10) lifted stadium −2%→**+9%** (capture 46%→57%) AND spared fake_recovery (+41%, deceptive burst scores high stall-risk) — making 9/10 scenarios positive with stadium ≥+5%. BUT it over-commits **starlink**'s obstruction gaps (+33%→**−13%**, stall 0.7→4.6s). stadium (climb-safe) and starlink (climb-unsafe) are CAUSALLY INDISTINGUISHABLE at decision time: throughput CV (0.21 vs 0.26), recent-min-tp (med 2996 vs 1871, both ~50% <2000 kbps), and recentCollapseRate (stall-driven → trips stadium too) ALL overlap/fail. Only the unobservable FUTURE differs. → **stadium≥+5% and starlink≥0 are MUTUALLY EXCLUSIVE under causal runtime.** GATE outcome: 9/10 positive either way, exactly one of {stadium, starlink} negative. Resolution = MODEL RETRAIN (teach stall-risk head starlink's obstruction precursor so it early-downgrades there). User chose to LEAVE AS-IS (no retrain, no paper). Full revert rationale in advancedPolicy.js block (3b)/(3c) comment. [[scopus-publishing-goal]] all-12-positive still bounded by this.
