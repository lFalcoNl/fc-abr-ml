# R20 harness warm-up: browser before/after (already-used R19 windows 0 and 1; development data, never the R20 draw)

- Run 2026-11-13 on this builder machine (Intel(R) Xeon(R) Processor @ 2.10GHz 4 cores 16086 MB Ubuntu 24.04.5 LTS), 2 lanes, 7 arms (pensieve pending), play 100 s, the kit's own run script in self-test mode:
  - before: `R20_LOCALTEST=1 R20_IDS=[1,0] R20_WARMUP=0 R20_NOPUSH=1 R20_BRANCH=claude/r20-kit-localtest-nowarm R20_LANES=2 sh pipeline/realdash14/r20_run.sh 0 1` (kit 738d6b35);
  - after: the same with the warm-up on (default), rows pushed to `claude/r20-kit-localtest` (tip 1103eaf3; kit 648fafde).
- "first decision ms" = the decider-side duration of the session's first /decide call (row per-decision log, column decide_ms). Native dash.js arms make no service call. "warm-up ms" = throwaway session build + dummy decision, before the page opens (inside the 20 s unshaped link warm-up, not in measured time). Start-up = first_frame - play_request from the session event log (context only; one play each).
- Result: the first synchronous decision of RobustMPC and Fugu fell from 214-243 ms to 15-44 ms (the adapter process is already running), and their start-up is now within 0.01-0.03 s of the other arms (before: about 0.2 s slower). The ML arms' first decision fell by 5-26 ms. Offline, decisions are identical with and without the warm-up (warmup_identity.txt).

| window | arm | first decision ms, before | first decision ms, after | warm-up ms (after) | start-up s, before | start-up s, after |
|---|---|---|---|---|---|---|
| 0 | dashjs_bola |  |  | 0.46 | 0.719 | 0.706 |
| 0 | dashjs_throughput |  |  | 3.34 | 0.726 | 0.703 |
| 0 | fugu | 214.37 | 23.64 | 214.97 | 0.921 | 0.729 |
| 0 | ml | 29.1 | 21.62 | 56.84 | 0.747 | 0.737 |
| 0 | r15 | 30.84 | 25.04 | 51.15 | 0.736 | 0.745 |
| 0 | r20 | 35.98 | 10.13 | 46.86 | 0.761 | 0.717 |
| 0 | robustmpc | 242.88 | 14.76 | 170.01 | 0.968 | 0.744 |
| 1 | dashjs_bola |  |  | 0.45 | 1.173 | 1.169 |
| 1 | dashjs_throughput |  |  | 0.48 | 1.178 | 1.169 |
| 1 | fugu | 222.21 | 32.73 | 208.47 | 1.385 | 1.198 |
| 1 | ml | 26.08 | 18.55 | 37.75 | 1.196 | 1.18 |
| 1 | r15 | 24.21 | 16.97 | 33.83 | 1.196 | 1.186 |
| 1 | r20 | 23.67 | 18.1 | 39.8 | 1.185 | 1.18 |
| 1 | robustmpc | 224.92 | 43.75 | 172.36 | 1.394 | 1.197 |
