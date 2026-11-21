---
name: advanced-ml-is-heuristic-heavy
description: RESOLVED 2026-06-07 — advancedPolicy.js rewritten lean+LSTM-centric (was a ~24K-line gate system).
metadata:
  node_type: memory
  type: project
  originSessionId: 606c452d-c71d-4758-aaa0-baef7e7143b3
---

ORIGINAL CONCERN (now addressed): `frontend/public/abr/advancedPolicy.js` was a
23,923-line hand-tuned gate system in which the LSTM only seeded an early choice that
~197 override points (`predictedBitrate`×32 → `decision`×61 → `finalDecision`×104)
then overwrote; the dedicated stall-risk head's decision was computed and discarded;
the LSTM carried only ~14% weight in the real candidate scorer.

REWRITE (2026-06-07): replaced with a **1,077-line, LSTM-centric** policy. The model
picks the target (argmax of 0.35·actorProb + 0.65·actionValue), vetoed by its own
stall-risk head, plus a minimal causal safety layer (panic floor, capacity clamp on
observed throughput, startup guard, hysteresis). The stall-risk head now actually acts.
Old file preserved verbatim as `frontend/public/abr/advancedPolicy.legacy.js` for
benchmark A/B. Feature pipeline (`recordPublicationWindowState`, 44 features,
abr_lstm_v7, window=10) preserved byte-exact. Also fixed a real bug: `this.lastSwitchTime`
mixed `Date.now()` (1 site, line 13642 of legacy) with `performance.now()` (everywhere
else) → upgrades froze after any safety downgrade (the "stuck-at-707-after-recovery"
symptom).

Still to prove via benchmark + ablation: that the LSTM nets a win. See
[[ml-loses-by-underutilization]].
