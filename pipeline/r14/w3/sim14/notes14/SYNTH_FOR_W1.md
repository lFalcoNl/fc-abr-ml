# Synthetic outage traces for W1 (development only)

Generator: `sim14/synth_traces.py` (deterministic; 200 s, 1 s ticks, rtt 60 ms, outage = bandwidth_kbps 0.0). Hashes: `sim14/synth_traces.json`.

| trace | base | outages | sha256 of `sim14/traces/<file>` |
|---|---|---|---|
| synth_a_5s_at40 | 8 Mb/s | 5 s at t=40 | 13986966ebc01e73268ce60b11c14d988180c07de66fc5ef156951aca69388f9 |
| synth_b_15s_at40 | 8 Mb/s | 15 s at t=40 | 301b5595c3b1f74619b576be46e05d10eb3f9ddfa3dfbcafcf9558e0fdfadb5b |
| synth_c_10s_at0 | 8 Mb/s | 10 s at t=0 | e4fc7e18f04d6d561ae7b2f2d5414aa551dea273233552cb50cdc6076a110195 |
| synth_d_5s_at30_and_70 | 8 Mb/s | 5 s at t=30 and t=70 | 4711b1bae248bd5087bf8aebbfe7b0a2f261d0240703052ceed263aac2f1a5f5 |
| synth_e_15s_at40_2mbps | 2 Mb/s | 15 s at t=40 | ec5b1037ac25b858bacf2ce08f095b3480d1a3ba50d3b15fd2aef126bc062495 |

JSON: `{name, tick_s, duration_s, bandwidth_kbps[200], rtt_ms[200]}`. The simulator wraps a trace at its end; sessions (K=50 segments) stay within 200 s except possibly after a long stall.

## Expected values: `sim14/expected_synth.json`
`traces[<name>][<seed 0-4>]` = `{rungs[50], decisions[49], downloads[50], fires, stalls, total_rebuffer_s}` from candidate14 n2 (`ml_s<seed>`, frozen/n2_variant.json) run through sim14.
- `rungs`: chosen rung per segment, index 0 = first chunk (rung 0, not consulted).
- `decisions`: k=1..49, `state` (candidate14.state_to_json input) and the `rung` decide() returns.
- `downloads`: per fetch in order: `t0` (s), `rung`, `active` (abandon rule armed), `fired`, `fire_second` (seconds after request start, null if no fire).

Simulator fire counts (seed 0..4): a 0,0,0,0,0; b 0 each; c 0 each; d 2,1,2,2,2 (t0~28.9 rung 7 at 4-5 s; t0~69.9 rung 7 at 5 s); e 0,1,0,0,1 (rung 4, t0~38.3/39.1, 4 s). Stall events (segments with rebuffer): a 0, b 1 each, c 0, d 0, e 1 each.

## What W1 should compare
Run each trace (as a mahimahi/shaped link, same rtt) through the browser decider path for each seed and compare to expected: (1) rung per decision k=1..49 when fed the same state (state-level parity, exact), and the rung sequence in the live run (will drift once timing differs; report where first divergence occurs); (2) per download, abandonment fire/no-fire and fire second (integer seconds after request start >= MIN_ELAPSED_S); (3) stalls. Simulator-side parity (Learned11 stepwise vs fetch rule) has 0 mismatches on all 5 traces x 5 seeds (test_sim14.py::test_synth_abandon_parity).
Caveat: only d and e exercise abandonment at all (a/b/c have 0 fires, so they test no-fire parity only; b has a stall without any fire).
