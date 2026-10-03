---
name: scopus-publishing-goal
description: "The publication goal + the honest \"ML wins all traces\" interpretation and targets"
metadata: 
  node_type: memory
  type: project
  originSessionId: 1f6d04fc-f11e-4474-bf40-a8376d372743
---

Headline goal: a Scopus-ready comparison where the learned LSTM ABR (advanced_full)
beats the best classic baseline (max(EWMA, BOLA)) on ALL 12 v6 traces.

"ML must win all of them" is interpreted (and agreed) as: **strictly positive QoE
margin vs best classic on every trace** (achievable; the diagnosis projects all 12
positive after the 4 causal fixes). The **stretch bar** is easy ≥ +1%, medium/hard
≥ +25% — met where an anticipation advantage physically exists. Traces with a real
physical ceiling (pure-jitter starlink ~+14%; fake_recovery ~+22% capped by an
unavoidable relapse stall; lte_5g borderline ~+22%) still WIN but by less, and the
paper SHOWS AND EXPLAINS that magnitude story — they are reported with real numbers,
never rigged.

**Why:** a "ML wins +25% everywhere" claim is less credible to a reviewer than
"ML wins everywhere, big on cliffs/congestion, bounded on unpredictable variance with
the reason." Protects PhD/Scopus integrity (no retraction risk).

**How to apply:** maximize ML legitimately (causal levers only, no leakage, faithful
baselines, fixed v9 QoE, no test-set tuning); headline on FRESH held-out seeds
(8/29/47/61) — tuning seeds 7/42/123/999 and train seeds 2/11/13/17/23 are burned.
Deliverables: per-trace absolute-QoE table (mean±sd) + margins + rung distribution
(camping rebuttal), CSV/JSON, methodology note, timeline charts. See
[[ml-loses-by-underutilization]] and [[qoe-metric-dependence]].
