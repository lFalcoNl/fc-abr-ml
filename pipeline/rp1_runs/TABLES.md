# RP1: real-player test of h1 against TTP-MPC (Fugu approximation)

Windows: 600, recordings (clusters): 548, bootstrap seed 9700. Claim: claim_rp1 (PREREG_RP1.md section 3).

**Primary PASS: False.** Confirm bootstrap seed PASS: False. Secondary (strict) PASS: False.

## Primary (registered), real player

| metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| qoe_lin | NI | +0.0672 | -0.2602 | [+0.0318, +0.1041] | 1e-4 (floor) | PASS |
| stall_count | sup | +0.0217 | +0.0000 | [+0.0000, +0.0439] | 0.0275 | PASS |
| stalled | sup | +0.0167 | +0.0000 | [+0.0016, +0.0326] | 0.0235 | PASS |
| rebuffer_s | NI | -0.0044 | -0.0500 | [-0.0401, +0.0276] | 0.0074 | PASS |
| rebuffer_ratio | NI | -0.0000 | -0.0000 | [-0.0002, +0.0001] | 0.3668 | FAIL |
| longest_stall_s | NI | -0.0023 | -0.0500 | [-0.0329, +0.0249] | 0.0015 | PASS |
| startup_s | NI | -0.0079 | -0.2500 | [-0.0190, +0.0027] | 1e-4 (floor) | PASS |

## Secondary (registered, decides nothing): strict superiority, real player

| metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| qoe_lin | sup | +0.0672 | +0.0000 | [+0.0322, +0.1046] | 0.0003 | PASS |
| rebuffer_s | sup | -0.0044 | +0.0000 | [-0.0404, +0.0270] | 0.5906 | FAIL |
| rebuffer_ratio | sup | -0.0000 | +0.0000 | [-0.0002, +0.0001] | 0.5729 | FAIL |
| stall_count | sup | +0.0217 | +0.0000 | [+0.0000, +0.0438] | 0.0285 | PASS |
| longest_stall_s | sup | -0.0023 | +0.0000 | [-0.0334, +0.0248] | 0.5383 | FAIL |
| stalled | sup | +0.0167 | +0.0000 | [+0.0017, +0.0330] | 0.0214 | PASS |
| startup_s | NI | -0.0079 | -0.2500 | [-0.0190, +0.0029] | 1e-4 (floor) | PASS |

## Not registered: the primary claim scored by the simulator on the same windows

Simulated PASS: True.

| metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| qoe_lin | NI | +0.0169 | -0.2677 | [-0.0014, +0.0349] | 1e-4 (floor) | PASS |
| stall_count | sup | +0.0467 | +0.0000 | [+0.0201, +0.0768] | 1e-4 (floor) | PASS |
| stalled | sup | +0.0233 | +0.0000 | [+0.0067, +0.0403] | 0.0025 | PASS |
| rebuffer_s | NI | +0.0337 | -0.0500 | [+0.0097, +0.0646] | 1e-4 (floor) | PASS |
| rebuffer_ratio | NI | +0.0002 | -0.0000 | [+0.0000, +0.0003] | 1e-4 (floor) | PASS |
| longest_stall_s | NI | +0.0273 | -0.0500 | [+0.0055, +0.0557] | 1e-4 (floor) | PASS |
| startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |

## Descriptive means per window

| source | policy | qoe_lin | rebuffer_s | rebuffer_ratio | stall_count | longest_stall_s | stalled | startup_s | bitrate_mbps | switches |
|---|---|---|---|---|---|---|---|---|---|---|
| real | ML (h1, seed i mod 5) | 13.0784 | 0.0932 | 0.0005 | 0.0433 | 0.0865 | 0.0383 | 0.7264 | 13.9068 | 4.0117 |
| real | TTP-MPC | 13.0112 | 0.0888 | 0.0004 | 0.0650 | 0.0842 | 0.0550 | 0.7185 | 13.8319 | 3.7850 |
| sim | ML (h1, seed i mod 5) | 13.4010 | 0.0299 | 0.0002 | 0.0233 | 0.0284 | 0.0217 | 0.3097 | 14.0481 | 3.3883 |
| sim | TTP-MPC | 13.3841 | 0.0636 | 0.0003 | 0.0700 | 0.0556 | 0.0450 | 0.3097 | 14.0586 | 3.3517 |

Browser hiccups per session: ML 0.015, TTP-MPC 0.013. Machine CPU per session: mean 0.26, max 0.35.
