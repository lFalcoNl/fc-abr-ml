# R19n vs R15 in the browser, same 40 windows (descriptive, no test)

Run: same 40 windows, only the ml slot = R19n (tree 4c6f982e..., identity check passed with the frozen R15 base b92fedba), slot ml_r15 = frozen R15; harness = R18 kit, unchanged; play-s 60; 1852 s; 0 harness errors, 0 retries, 0 scoring failures, replay of all 40 ml sessions reproduces every recorded rung (0 mismatches). Descriptive only.
In the 28 windows with no trigger (all slow windows) R19n and R15 take identical decisions, so their differences there (e.g. stall_count +0.2 in the slow groups, VMAF +/-0.3) are browser run-to-run noise, a floor for reading the trigger windows.

k=2 trigger firing (replayed from the recorded calls; replay rung mismatches: 0), simulator reference 12/40 (normal 12/15): all 12/40; abandon_slow 0/10; other_slow 0/15; normal 12/15

## all (n=40, trigger windows 12)

| metric | R19n mean | R15 mean | diff mean | R19n median | R15 median |
|---|---|---|---|---|---|
| startup_time_s | 4.2027 | 4.1772 | 0.0255 | 1.6227 | 1.4906 |
| stall_count | 1.625 | 1.5 | 0.125 | 0.0 | 0.0 |
| stall_duration_s | 3.3682 | 3.2402 | 0.128 | 0.0 | 0.0 |
| vmaf_mean | 83.4339 | 83.193 | 0.2409 | 92.6995 | 92.8736 |
| delivered_bitrate_kbps | 3230.122 | 3180.9525 | 49.1695 | 3104.2016 | 3132.0481 |

In the trigger windows: mean VMAF diff 0.3987, mean delivered-bitrate diff 208.65 kbps.

## abandon_slow (n=10, trigger windows 0)

| metric | R19n mean | R15 mean | diff mean | R19n median | R15 median |
|---|---|---|---|---|---|
| startup_time_s | 12.7766 | 12.7603 | 0.0163 | 7.0715 | 7.0361 |
| stall_count | 4.5 | 4.3 | 0.2 | 1.5 | 1.0 |
| stall_duration_s | 11.1058 | 10.9399 | 0.1659 | 2.2282 | 2.5172 |
| vmaf_mean | 59.4255 | 59.4643 | -0.0388 | 62.2675 | 62.9709 |
| delivered_bitrate_kbps | 586.367 | 588.5641 | -2.197 | 370.1932 | 390.3479 |

## other_slow (n=15, trigger windows 0)

| metric | R19n mean | R15 mean | diff mean | R19n median | R15 median |
|---|---|---|---|---|---|
| startup_time_s | 1.9841 | 1.9764 | 0.0076 | 1.9661 | 1.9724 |
| stall_count | 1.3333 | 1.1333 | 0.2 | 0.0 | 0.0 |
| stall_duration_s | 1.578 | 1.3473 | 0.2307 | 0 | 0 |
| vmaf_mean | 86.5344 | 86.185 | 0.3494 | 91.242 | 91.1471 |
| delivered_bitrate_kbps | 2501.9123 | 2536.2494 | -34.3371 | 2504.5992 | 2470.9272 |

## normal (n=15, trigger windows 12)

| metric | R19n mean | R15 mean | diff mean | R19n median | R15 median |
|---|---|---|---|---|---|
| startup_time_s | 0.7054 | 0.656 | 0.0495 | 0.4918 | 0.5026 |
| stall_count | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| stall_duration_s | 0.0 | 0.0 | 0.0 | 0 | 0 |
| vmaf_mean | 96.339 | 96.02 | 0.3189 | 96.6329 | 96.2392 |
| delivered_bitrate_kbps | 5720.8349 | 5553.9145 | 166.9204 | 5841.9946 | 5652.8781 |

In the trigger windows: mean VMAF diff 0.3987, mean delivered-bitrate diff 208.65 kbps.

