# dashjs14 parity vs W1 browser logs (development only)

Source: dash.js 4.7.4 npm tarball sha256 62a9c283837fc4600e35d54cac7dfd73361e779ea657e894f8d7cae5d3ba78ed (= W1 MANIFEST); every src file
read has its sha256 in SOURCES.sha256.

## Window rule (fixed before any outcome was looked at)
All RP13 windows of the branches origin/claude/r14-w1-pilot-K that had their full 8 RP13 rows when fetched: K = 8, 9, 10, 11, 12 -> 40
windows (positions 400, 450, 500, 550, 600, 1100, ... in file order), both dash.js slots present. No rp9 row was read (holdout hygiene).
Log files (git show origin/claude/r14-w1-pilot-K:realdash14/runs/pilot/pilot_rp13_K.jsonl[.logs.jsonl.gz]) sha256:
  K=8  7f60c560dec7cc94fe0b624beba30925c718c9542fee3bbee06b135a87ebe88e / f64323061a1444525dcf25e2b85fab8ee432deb9d4a4a3476a15c9221015a31c
  K=9  8cd163a85a9051254f68ec5aaf2755d2e3d0ce51417d981c843cba31f1674cbe / 24d7345253c6262ef36beb7a1ffc5f4a7b1dc2f8937caf09a17151dd948b4b78
  K=10 214de60059ee7c2a8dac41ce9c0781f1179bdcf064036a22faaf76dcf70ff218 / 15fc869de045233b12e7ae3c64addb7e03c14fdb12acac378514e443e9fc7b74
  K=11 70a9dfc9775a5bc6ad93a46335dd4249e40e13e6b634a923e6aa2c0cfeec91f4 / adcc74240c4e40acba1939a2dfdf5421a5796d00710d37f006238452fd0ebf93
  K=12 02ef9662b937954164c1a0f491036fcfe245b4a9599054d98792dbbd47d278ce / b811c3003252d8759c445c65d4ec47bb373f0a1468a7b8413ac8cd528e363615
Browser logs truncated at segment index 49 (first 50 segments); sim scored on the same n.

## Fixed tolerance (LEDGER main 84651c72) vs result (results/parity_freerun.json; code of this commit, no tuning on these logs)
| arm | first rung | decision agreement (free-running) | Yin QoE sim [browser 95% CI] | rebuffer ratio | mean VMAF |
| dashjs_throughput | 40/40 = 100% | 90.6% (1775/1960) PASS (>= 90%) | 4624.5 [4122.3, 4886.9] in | 0.0 [-0.0004, 0.0014] in | 96.14 [94.06, 97.66] in |
| dashjs_bola | 40/40 = 100% | 87.3% (1712/1960) FAIL (< 90%) | 4572.3 [4055.5, 4866.6] in | 0.0 [-0.00002, 0.0002] in | 95.77 [93.54, 97.26] in |
dashjs_dynamic (the 4.7.4 default) has NO browser counterpart in W1's harness (arms.js runs abrThroughput / abrBola only): not checkable.
Delivered-rung agreement: throughput 92.8%, bola 90.6%. Startup (not in the tolerance): sim 0.20 s vs browser 0.72 s [0.54, 0.90], outside.

## Why free-running agreement is limited (physics, not rule logic)
28/40 windows diverge already at decision 1: the browser's first-segment throughput is lower than the simulator's (TCP slow start /
ttfb on a 180 kB transfer; median browser first-segment sample 4.7 Mb/s after first byte, 3.6 Mb/s incl. ttfb), so dash.js picks e.g. rung 5
where the simulator, with the link's raw bandwidth, picks 7; later decisions then differ by +1/+2 (sim higher) until the buffer rules agree.
## Replay (teacher forcing: browser-observed sizes, times, first-byte times, idle gaps, buffers, browser's own previous quality), results/parity_replay.json
dashjs_throughput 98.3% (1685/1715; 35 windows, 5 skipped for an abandonment: the partial transfer is not logged);
dashjs_bola 92.5% (1722/1862; 38 windows, 2 skipped) -- ports of the rules agree with the browser when the physics input is the browser's.
Replay buffer = completion-time buffer_s (+2 s unless the download is a fast-switch re-download), which is an estimate; replay hooks
(state.wait_override, state.force_quality) were added AFTER the free-running numbers and do not change the free-running path.
## Known unmodelled differences
fast-switch segment replacement (re-downloads of buffered segments on up-switches, W1 README); init-segment requests after a quality change
(adds ~0.4 s gaps); the 500-ms buffer-metric granularity; DroppedFramesRule (browser `dropped` is logged per session by W1, not inspected here).
