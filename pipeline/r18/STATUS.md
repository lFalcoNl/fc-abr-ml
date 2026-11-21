# R18 status (update at every milestone; times UTC, report to the owner in UTC+2)

| Time (UTC) | Milestone | State |
|---|---|---|
| 2026-11-06 20:50 | Owner decision: R15 re-test, long and full; then final report + paper | done |
| 2026-11-06 20:42 | Draft pre-registration (ef454716) | done, NOT frozen |
| 2026-11-06 21:17 | Reviews: R16-V2 CHECKS2 §R18-0/1/2 + 41-agent review; all findings accepted (HANDOFF_R18 §4) | done, not yet folded in |
| 2026-11-06 21:24 | W3 PRE-FREEZE draw18.py / conf_r18.py pushed (claude/r14-w3 30da1848) | code only, never run |
| 2026-11-06 21:28 | W1 PRE-FREEZE kit WIP pushed (claude/r18-kit-wip 593da638; TODOs in README_R18_WIP.md) | code only, not end-to-end tested |
| 2026-11-06 21:30 | Handoff to a fresh coordinator (START_HERE_FRESH.md, PROMPT_FRESH_PRO.md) | done |
| 2026-11-06 21:47 | New coordinator (session_01HMsBgYuswjLukds4YzJnZA); do-no-harm screen registered (DECISIONS 49f5561e) | done |
| 2026-11-06 21:50 | Owner candidate policy (21:50Z): candidates A (browser-calibrated map) + B (buffer floor F1) | A being built; B sim gate running (S0, S1) |
| now | Capacity check: coordinator setup OK (9 min), 4-window x 5-arm burned smoke; 10 worker sessions setting up | running |
| next | Revise prereg, independent review, FREEZE | pending |
| next | Kit, draw (seed 18), launch, blind verdict, R18_RESULT.md | pending |
| next | Final report + paper (Ukrainian first) | pending |

Nothing has been drawn, downloaded or played for R18.

| 2026-11-07 07:25 | R18 FREEZE (main b6f3f981): arm = frozen R15 unchanged (screen: A killed in sim, F1 failed browser gate) | done |
| 2026-11-07 09:27 | Single draw (seed 18) done: 4,000 windows (2,000 slow + 2,000 normal); kit 948001a9 | done |
| 2026-11-07 09:35 | Browser run launched: 40 slices x 500 sessions (5 arms, 20,000), workers 0-39 | RUNNING |
| 2026-11-07 09:31 | Simulator CONF handed to a Sonnet lead (rows only, blind) | RUNNING |
| 2026-11-07 14:32 | Single 5-hour check (scheduled) | pending |

| 2026-11-07 18:50Z | Browser verdict, replays, simulator scoring (afe3fcdf), independent recompute | DONE: R15 wins 10/10 primaries in both (browser min z 6.22, sim 7.13); registered bar FAILS on pooled startup time vs ThroughputRule and BOLA; recompute AGREE (max dz 0) |
