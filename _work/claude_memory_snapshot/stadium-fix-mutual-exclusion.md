---
name: stadium-fix-mutual-exclusion
description: "Jun17 — stadium \"fix\" REVERTED; stadium ceiling and fake_recovery integrity proven mutually exclusive via 9-round seed42 study."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

Jun17: attempted a stadium fix (deep-buffer climb in advancedPolicy.js block (3b): when buffer>=8 & decision<midRung & capacity available, climb). 9-round seed42 study = 3 rounds x 3 variants:

- **stadium**: no-climb −14% | broad(→highRung) +3% | gated(precursorRisk<0.30,→midRung) −28%. Span −28..+3%, mean ~−13%. The broad "+3%" was a HIGH VARIANCE DRAW, not a fix.
- **fake_recovery**: no-climb +29% | broad +7% | gated +44%. Mean ~+27%, robustly positive WITHOUT any climb.

**Mechanism (the key finding):** stadium lifts ONLY when the climb is aggressive + un-gated (broad→highRung) — the *identical* mechanism that makes fake_recovery ride its DECEPTIVE burst into the real collapse (broad: fake_recovery stalls 1→3s, +29%→+7%). Any guard tight enough to spare fake_recovery (gated) also neuters the stadium climb. **The stadium win and fake_recovery integrity are MUTUALLY EXCLUSIVE.**

**Decision:** REVERTED block (3b) entirely (documented in-code at the (3b) comment). Stadium = honest sustained-congestion ceiling (standing qd 172ms + xtr 0.82; classic captures the same quality at the same stall floor — not a telemetry-blind cliff ML can exploit). fake_recovery stays a robust +29% win.

**Why:** integrity constraint — the broad fix traded a real fake_recovery PASS for a variance-driven stadium pseudo-win. Confirms [[final-honest-result]] and [[all-3-fail-mechanism-ceiling]]: stadium is a ceiling, reported honestly, not rigged.

**How to apply:** do NOT re-attempt the deep-buffer climb for stadium. Stadium stays a reported ceiling in the paper. If pushing stadium again, the only honest lever is the MODEL (retrain to hold sustainable rungs through stable high-congestion), not a runtime climb — and even then fake_recovery must be re-checked for the same bait. Run-to-run variance on stadium/fake_recovery is large (±20%+); 3 rounds barely denoises — see [[final-honest-result]].

**Jun23 RE-CONFIRMED (linear-QoE era):** a *surgical* one-rung safe-capture climb gated on ALL of buffer>=11 ∧ precursorRisk<0.08 ∧ congestionDelta<0.03 ∧ recentCollapseRate<0.05 ∧ stall-risk-head<0.04 ∧ capacity STILL added rebuffering (fake_recovery +2.67s, wifi +1.64s, starlink +0.33s) and did NOT help the targets (stadium 3.94→3.80, home_evening 6.28→6.00 — extra rung's switching penalty > bitrate gain). Reverted. The safe-looking pre-collapse window is causally indistinguishable from a genuinely-safe one; no runtime gate separates them. Final policy = honest no-climb baseline. See [[linear-qoe-isolated-reproducible]].
