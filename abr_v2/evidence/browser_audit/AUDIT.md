# Real-player (browser) campaign audit

Campaign: 10 GPS scenarios (eb0711a) x 8 controllers, Chromium + HLS.js, real encoded segments over
real HTTP, network REPLAYED from the measured recordings (bandwidth only), real-time playback.

## Gates (checked by scripts_browser_campaign_gps.sh before every run)
| check | evidence | result |
|---|---|---|
| EWMA / BOLA (11 s) / RobustMPC: JS ports vs Python, 6,174 recorded decisions | classics_parity.json | PASS, 0 mismatches |
| Pensieve-family input builder (JS) vs Python PensieveObs, 784 decisions | learned_inputs_parity.json | PASS, max diff 0 |
| Pensieve v12 / v11 / Comyco v12: ONNX vs PyTorch, 64 inputs each | export log (max logit diff <= 1.4e-6, 0 argmax disagreements) | PASS |
| FC-ABR (v12 DAgger seed 7): ONNX vs PyTorch | export (max diff 3.6e-6) | PASS |
| FC-ABR decision layer: certified stall / safe set / conformal bound / veto / cap vs the REAL Python code, 400 states | fcabr_decision_layer_parity.json | PASS, 0 differences |
| 34 features: generated JS == schema; served file == generated | tests/unit/test_codegen_js.py | PASS |
| staged traces == loader windows (sha256 per series) | staged_traces.json | PASS |
| served files hashed per run | <tag>/served_files_sha256.json | recorded |
| player buffer cap 15 s == simulator; encoded ladder == simulator 8 rungs (200 kbps..16 Mb/s) | frontend/public/js/core/state.js, backend/hls/master.m3u8 | match |

## Findings recorded during the audit
* The earlier cross-check script compared the JS conformal bound against a STALE Python re-derivation
  (min 3 residuals, no +1 finite-sample term) and reported a 14,685 kbps mismatch; against the real
  code (conformal_margin, min_calibration) the JS is exact. The checker now calls the real code.
* The browser's own BOLA/EWMA/MPC files were different rules from the Python classics; the campaign
  uses exact ports (simPortPolicies.js) instead, so browser and simulation run the same algorithms.
* The simulator gives every controller's FIRST decision the true current bandwidth
  (build_state falls back to the trace sample before any measurement); a real player cannot. One
  decision per session, all controllers alike; noted, not changed (changing it moves every result).
* The testbed excludes startup by design (buffers, then restarts the trace at second 0), so browser
  QoE has no startup term while the simulation prices it: compare rankings, not absolute values.
* Not in this campaign: the v12 competitor switch (would need six controllers ported to the player).

## Smoke run (scenario 1 only, all 8 controllers): 8/8 completed, 0 HLS fatal errors (smoke/score.md)
