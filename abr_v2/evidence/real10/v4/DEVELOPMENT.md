# RC-ABR v4 development log (development pool only; the v4 test set is never loaded here)

Every run and every variant tried is listed, including those that lost. Each run's report is in
dev/<run>/summary.md, the spec in real10_specs/<run>.json.

**Development pool (879 windows, 24 scenarios).** The v3 pool (v1 validation 73, v2 external 126,
v1 test 90) plus the 590 Irish 4G windows scored once by the v3 test. All were seen by earlier reports.

**Goal (from the v3 verdicts).** Keep v3's QoE wins and remove its stall weak spot: on Irish 4G 54% of
v3 sessions had a stall (BOLA 27%, RobustMPC 28%), although the per-segment budget held (2.2% of
segments). The per-segment budget alpha = 3% allows about two stalled segments in a 60-segment session,
and every cell starts at level 14 (the 0.9 forecast quantile).

**Controls (src/abr/policy/riskctl4.py, all off = v3 exactly, unit-tested).** clean_z: a level cap until
the session's first stall; event_w / clean_event_w: a planning cost per stall onset; recourse_min_buf:
recourse only above a buffer floor; clean_open_loop (from d2): no recourse until the first stall.

## d1: first sweep

| variant | QoE all | QoE Irish | sessions with a stall, Irish | QoE fails (all) |
|---|---|---|---|---|
| E (v3) | 3.785 | 4.001 | 0.539 | 3 |
| E without recourse | 3.703 | 3.933 | 0.315 | 21 |
| clean_z 10 / 7 / 5 | 3.785 / 3.787 / 3.808 | 4.001 / 4.004 / 4.024 | 0.539 / 0.525 / 0.493 | 3 / 4 / 3 |
| event_w 4 / 16 | 3.815 / 3.803 | 4.034 / 4.044 | 0.527 / 0.485 | 4 / 3 |
| clean_z 7 + event_w 8 | 3.811 | 4.044 | 0.508 | 4 |
| recourse only at buffer >= 10 s | 3.725 | 3.953 | 0.405 | 11 |

Competitors on Irish 4G: BOLA 0.269, RobustMPC 0.283, FESTIVE 0.195 sessions with a stall.
The level cap does not bind at the 0.5 quantile (identical to v3): the stalls do not come from the
chance constraint but from the planning objective and the recourse. The onset cost lowers stalled
sessions slightly and raises QoE. Every variant is still significantly worse than BOLA, FESTIVE and
RobustMPC on sessions with a stall, stall events, rebuffering and longest stall.

## d2: stronger levers

| variant | QoE all | QoE Irish | stalled sessions, Irish | QoE fails (all) | secondary worse (all) |
|---|---|---|---|---|---|
| E (v3) | 3.785 | 4.001 | 0.539 | 3 | 30 |
| clean_z 0 (1% quantile) | 3.423 | 3.714 | 0.275 | 23 | 21 |
| clean_z -4 | 0.835 | 0.874 | 0.076 | 133 | 43 |
| event_w 48 | 3.801 | 4.069 | 0.446 | 4 | 27 |
| terminal_rel 0.5 / 1.0 | 3.789 / 3.816 | 3.997 / 4.076 | 0.478 / 0.415 | 4 / 7 | 26 / 25 |
| no recourse until the first stall | 3.660 | 3.872 | 0.315 | 24 | 22 |
| same + event_w 16 | 3.538 | 3.734 | 0.231 | 28 | 23 |
| clean_z 2 + event_w 16 | 3.637 | 3.878 | 0.371 | 8 | 27 |
| clean_z 0 + event_w 16 + terminal_rel 0.5 | 3.423 | 3.710 | 0.249 | 25 | 20 |

clean_z 0 removes nearly every stall weak spot (left: sessions with a stall and longest stall vs FESTIVE,
small) but loses QoE where stalls are unlikely anyway: 5G static and driving, Belgian 4G (bitrate lower
than dash.js Throughput and BBA-0). A single cap is too blunt; the cap should bind only in the risky
states. terminal_rel 1 and event_w 48 raise QoE and cut stalls a little.

## d3: caps per cell of the player state

| variant | QoE all | QoE Irish | QoE v3 pool | stalled sessions, Irish | QoE fails (all) | secondary worse (all) |
|---|---|---|---|---|---|---|
| E (v3) | 3.785 | 4.001 | 3.344 | 0.539 | 3 | 30 |
| clean_z 1 + terminal_rel 1 | 3.678 | 3.958 | 3.106 | 0.292 | 10 | 17 |
| caps 0 except calm 10 / 5 | 3.598 / 3.614 | 3.884 / 3.916 | 3.014 / 2.998 | 0.497 / 0.469 | 9 / 11 | 30 / 28 |
| same + terminal_rel 1 (calm 10 / 5 / 3) | 3.657 / 3.655 / 3.663 | 3.979 / 3.984 / 4.006 | 2.999 / 2.982 / 2.963 | 0.393 / 0.386 / 0.353 | 12 / 12 / 13 | 26 / 25 / 21 |
| calm 5 + terminal_rel 1 + event_w 48 | 3.721 | 4.075 | 2.998 | 0.368 | 12 | 23 |
| low level 3, calm 7 + terminal_rel 1 | 3.649 | 3.975 | 2.984 | 0.395 | 12 | 26 |
| terminal_rel 1 + event_w 48 | 3.809 | 4.110 | 3.194 | 0.373 | 8 | 23 |

Capping the volatile, low-buffer and low-level cells while leaving the calm cell bolder does little for
Irish stalls (most of them start in the calm cell) and loses 3G QoE (the low-level cell is the 3G link).
The best balance so far is a global cap 1 with terminal_rel 1: Irish stalled sessions 29.2% (BOLA 26.9%),
Irish hard QoE 1.318 (v3 1.119); left: 3G and fast-link scenario medians, longest stall vs BOLA and
FESTIVE, and lower bitrate than dash.js Throughput and BBA-0.

## Diagnosis of the remaining losses (d3 rows, no new run)

Sessions split by who stalls; QoE difference = bitrate term - stall term - switch term.

1. **3G links, switching without payoff.** On Norwegian 3G, 106 of 175 sessions have no stall for
   either cz1_tr1 or BOLA. There both reach the same bitrate (+0.003 Mb/s) but cz1_tr1 switches 4.1 more
   times, so it loses 68% of them by about 0.03. These small losses make the per-session medians negative
   although the mean is ahead (+0.22, all of it from fewer stalls). Under v3 the extra switches bought
   +0.11 Mb/s; with the cap they buy nothing.
2. **Fast stable links, the cap costs bitrate.** On Irish 5G sessions without a stall, cz1_tr1 has 0.29
   Mb/s lower bitrate than dash.js Throughput and 2.7 more switches; only the faster startup (-1.9 s)
   keeps it level (won 49%). Same pattern against BBA-0 on Belgian 4G.
3. **After the first stall the cap lifts.** In the 129 Irish 4G sessions where both stall, cz1_tr1 goes
   back to v3's bold planning: rebuffer 19.7 s vs BOLA 17.3 s at 4.21 vs 3.69 Mb/s, and loses 39% of them.

Fixes to test next: keep the session cap after the first stall (or a separate post-stall cap); lift it
when the link level is far above the top rung (16 Mb/s); damp switches in the low-level cell, where they
no longer buy bitrate.

## d4: global cap, onset cost, cap levels (run locally, 2026-10-08; Actions unavailable)

| variant | QoE all | QoE Irish | stalled sessions, Irish | scenarios won | QoE fails (all) | secondary worse (all) |
|---|---|---|---|---|---|---|
| cz1_tr1 (d3 best) | 3.678 | 3.958 | 0.292 | 20/24 | 10 | 17 |
| cz1_tr1_ev48 | 3.675 | 3.971 | 0.288 | 21/24 | 11 | 17 |
| cz2_tr1_ev48 | 3.741 | 4.044 | 0.319 | 21/24 | 10 | 17 |
| cz05_tr1_ev48 | 3.600 | 3.917 | 0.256 | 20/24 | 14 | 16 |
| cx1_tr15_ev48 | 3.486 | 3.731 | 0.222 | 15/24 | 27 | 20 |
| tr1_ev96 | 3.743 | 4.053 | 0.347 | 21/24 | 10 | 18 |
| cx1_tr1_ev48_rb8 | 3.694 | 3.997 | 0.286 | 21/24 | 11 | 16 |

The stall weak spots are almost gone. For cx1_tr1_ev48_rb8 on all 879 sessions, the only stall
metric significantly worse than any competitor is sessions with a stall vs FESTIVE (+0.033,
p 0.023); rebuffer and longest stall vs BOLA, RobustMPC and FESTIVE are worse in the mean but not
significantly. What remains:
1. Switching, the dominant weak spot: switches +3.6 to +8.5 per session vs dash.js Throughput,
   hls.js, FESTIVE and RobustMPC, with matching oscillations and smoothness penalty (all p < 1e-80).
2. Bitrate on fast links: -0.25 Mb/s vs dash.js Throughput, -0.71 vs BBA-0.
3. Per-session medians: 3G (train, metro, tram) vs BOLA, Irish 5G static vs dash.js Throughput and
   hls.js, 5G driving and Irish pedestrian_B vs BBA-0; scenario means below the best competitor on
   norway_3g:car, belgium_4g:train and ireland_4g:train_B.
The cap levels change little; the planner's switching is now what stands between v4 and the goal.
The switch dead band of riskctl3 (hold_bonus, hold_rel) has never been tried in v4.

## d5: post-stall cap, caps lifted on fast links, damped 3G switching (local, 2026-10-08)

| variant | QoE all | QoE Irish | stalled sessions, Irish | scenarios won | QoE fails (all) | secondary worse (all) |
|---|---|---|---|---|---|---|
| E (v3) | 3.785 | 4.001 | 0.539 | 21/24 | 3 | 30 |
| cz1_tr1 | 3.678 | 3.958 | 0.292 | 20/24 | 10 | 17 |
| s1 (stall_z 1) | 3.668 | 3.955 | 0.292 | 20/24 | 10 | 17 |
| s1_ff2 | 3.681 | 3.965 | 0.292 | 21/24 | 8 | 17 |
| s1_ff15 | 3.688 | 3.967 | 0.293 | 21/24 | 8 | 17 |
| s1_ff2_low3 / low6 | 3.686 / 3.680 | 3.967 / 3.959 | 0.288 | 21/24 | 9 | 17 |
| s1_ff2_low3_ev48 | 3.675 | 3.971 | 0.281 | 21/24 | 13 | 14 |
| s3_ff2_low3 | 3.696 | 3.970 | 0.288 | 20/24 | 10 | 16 |
| s0_ff2_low3 | 3.737 | 4.052 | 0.288 | 21/24 | 9 | 16 |

Each fix helps a little; none clears the checks. The post-stall cap (stall_z) did NOT remove the
longest-stall gap (s1_ff15: longest stall +0.39 s vs BOLA, p 0.0015). Lifting the caps on fast links
(fast_free 1.5) halves the Irish 5G static per-session loss (median -0.38 to -0.10) but does not remove
it. Damping 3G switches (low_sw_w 3 or 6) does not win the 3G sessions back from BOLA (tram 31/107).

The decisive comparison: the uncapped v3 recipe E passes every per-session check on 3G (metro, tram)
and Irish 5G static, and the Belgian train and Norwegian car means; it fails only on stalls. Every
check that the capped variants fail beyond E's is a place where the session cap lowers bitrate on a
link that rarely stalls: steady low-level 3G and fast links. Next (d6): cap only where the risk is,
i.e. leave the low-level cell uncapped (clean_z_cells with low_level open), lift the caps from 1x the
top rung, and keep the post-stall cap.

Weak spots that look structural rather than fixable (to report, not hide):
* bitrate vs BBA-0 (-0.65 to -0.71 Mb/s): BBA-0 reaches it by stalling 20 to 83 s per session.
* sessions with a stall vs FESTIVE (+0.036 to +0.044): FESTIVE has the worst QoE of all 7 (-0.99).
* raw switches vs hls.js, FESTIVE, RobustMPC: v3's d7/d8 found no dead band that keeps the QoE wins.

## d6: caps only in the risky cells (local, 2026-10-08), read under CRITERION.md

All variants keep A2 (QoE variants) and nearly all of B (stalls vs the good-QoE competitor, RobustMPC)
but none passes A1: 7 to 9 failed per-scenario QoE checks (criterion.md). Leaving the low-level cell
uncapped changes nothing on 3G (metro and tram still lost to BOLA per session), so the 3G losses do not
come from the cap in that cell. lo_ff1_s0 and lo_ff1_calm2 get to 7.

The pattern across d3 to d6: every A1 check that a capped variant fails, except ireland_4g:train_B and
bus_A (which E fails too), is passed by the uncapped v3 recipe E, while E fails B. The capped recipe is
the right controller only for sessions that are actually at risk. Next (d7): sessions start as E and arm
the caps when the player observes risk: buffer below arm_buf s during playback, a segment rate below
arm_drop x the previous one, or the first stall (riskctl4 arm_buf, arm_drop, armed_terminal_rel; tests
in test_riskctl4.py: unarmed = the uncapped planner, no trigger = armed from the start).

## d7: arm the caps on observed risk (local, 2026-10-08), read under CRITERION.md

| variant | A1 fails all / irish4g / v3pool | B worse all / irish4g | Irish stalled sessions |
|---|---|---|---|
| E | 3 / 4 / 0 | 4 / 7 | 0.539 |
| s1_ff15 | 8 / 4 / 7 | 0 / 3 | 0.293 |
| ab4 (arm at buffer < 4 s) | 2 / 3 / **0** | 4 / 7 | 0.539 |
| ab6 | 6 / 2 / 4 | 4 / 8 | 0.432 |
| ab8 | 8 / 3 / 5 | 1 / 7 | 0.322 |
| ad3 (arm at a 0.3x rate drop) | 4 / 3 / 2 | 4 / 7 | 0.520 |
| ab8_ad5 | 9 / 3 / 6 | 1 / 4 | 0.312 |

ab4 and E pass EVERY check on the v3 pool (289 sessions); arming separates the two regimes in principle.
But a buffer trigger fires too late on Irish 4G, where stalls start from the calm cell. Early link
volatility barely predicts which sessions will stall (median CoV over the first 40 s: 0.38 stalled vs
0.32 clean on Irish 4G), consistent with the v10 finding that collapses from a healthy link carry
little causal warning. The v3 test ablation points elsewhere: the scenario-tree recourse doubled
Irish stalled sessions (open loop 31.5% vs 53.9%) at no significant QoE gain, and it is enabled in the
calm cell. d8: recourse only in the low-level cell, alone and with arming, and from d8 on with both
Pensieve models as competitors.

## d8: recourse only on low-level links; first run with Pensieve (local, 2026-10-08)

| variant | A1 fails all / irish4g / v3pool | A2 all | B all / irish4g / v3pool |
|---|---|---|---|
| E | 5 / 4 / 2 | 1 | 6 / 7 / 2 |
| ab4 | 4 / 3 / 2 | 1 | 6 / 7 / 2 |
| open (no recourse) | 30 / 10 / 22 | 4 | 0 / 5 / 0 |
| rl (recourse low-level only) | 31 / 10 / 23 | 4 | 0 / 6 / 0 |
| rl + arming variants | 32 to 54 | 4 to 8 | 0 to 1 |

The calm-cell recourse carries much of the QoE win (removing it: 30+ failed checks); closed.
Pensieve (v12 / ctrl13): pooled QoE 2.05 / 2.01 vs RobustMPC 2.88 and E 3.79, negative on the hard level
(-0.31 / -0.42 vs E +1.12); but it stalls in fewer sessions on the v3 pool (0.19 to 0.29) and counts as a
good-QoE competitor for B on the whole pool (its median paired difference to RobustMPC is small). With
Pensieve, E fails on all: any_stall vs robustmpc and both Pensieves; v3pool E now has 2 A1 fails
(norway_3g:train and belgium_4g:train means) and 2 B fails (any_stall vs the Pensieves).

## d9: caps only in a measured mid-rate band (local, 2026-10-08)

| variant | A1 all / irish4g / v3pool | A2 all | B all / irish4g / v3pool |
|---|---|---|---|
| E | 5 / 4 / 2 | 1 | 6 / 7 / 2 |
| sf2 (caps between 2 Mb/s and 1.5x top) | 6 / 2 / 8 | 0 | 1 / 7 / 0 |
| sf3 | 6 / 1 / 7 | 0 | 2 / 8 / 0 |
| sf2_ff1 | 5 / 1 / 6 | 0 | 3 / 8 / 0 |
| sf2_ev48 | 8 / 3 / 12 | 0 | 0 / 3 / 0 |

The band fixes B on the whole pool, but Irish 4G still stalls in more sessions and longer than
RobustMPC and BOLA (its hard scenarios run at 2.5 to 5 Mb/s, at the band's lower edge), and the v3 pool
still loses 5G static per session, the 3G train mean (Pensieve v12 wins it at 0.5 Mb/s), and the Belgian
train and bicycle means. Two v3-pool failures are POWER, not weakness: the v3-pool easy level has 11
sessions; against pensieve_ctrl13 the variants win 10/11 with median +0.35 but p 0.051.

Note for the test rule: the Malaysian easy level has 5 windows. The smallest two-sided exact Wilcoxon
p-value with 5 pairs is 0.0625, so a per-session significance check at that level cannot pass whatever
the controller does. The test RULE.md must handle this explicitly, BEFORE the lock (it does not change
what is required pooled and on the hard level).

## d10: more buffer value in the band (local, 2026-10-08)

| variant | A1 all / irish4g / v3pool | B all / irish4g / v3pool |
|---|---|---|
| E | 5 / 4 / 2 | 6 / 7 / 2 |
| t1 (band 2 Mb/s to 0.75x top, terminal_rel 1) | 5 / 2 / 3 | 4 / 8 / 0 |
| t15 | 11 / 10 / 6 | 4 / 8 / 0 |
| t2 | 23 / 18 / 10 | 3 / 6 / 0 |
| t15_ff1 | 12 / 9 / 7 | 1 / 4 / 0 |

More buffer value costs QoE faster than it saves stalls: closed. Re-reading d5 under the criterion:
s1_ff15 (caps everywhere) is close on Irish 4G (B: rebuffer +0.6 s vs RobustMPC and BOLA, longest
stall +0.66 s vs BOLA; the share of stalled sessions is NOT worse), while the band variants of d9/d10 are
worse there. Cause: the band was measured on the median of the last 5 segments, so on Irish links the
caps were released during fades, the riskiest moments. d11 measures the band on the session's median
rate so far (riskctl4 band_window 0).

## d11: the band measured on the session median (local, 2026-10-08)

| variant | A1 all / irish4g / v3pool | B all / irish4g / v3pool |
|---|---|---|
| E | 5 / 4 / 2 | 6 / 7 / 2 |
| s1_ff15 | 11 / 4 / 12 | 0 / 3 / 0 |
| w_sf2_ff15 (session-median band) | 5 / **1** / 6 | 2 / 7 / 0 |
| w_sf2_ff075 | 4 / 1 / 3 | 5 / 8 / 1 |
| w_sf2_ff1_fas | 4 / 1 / 4 | 4 / 8 / 1 |

The session-median band wins Irish QoE checks (1 failure, ireland_4g:train_B) but stalls more there than
s1_ff15: whenever a link counts as free, the end-buffer value falls back to E's 0.2, including on fast,
volatile Irish 4G links (car_B, static_B run at 17 to 37 Mb/s). d12: terminal_rel 1 everywhere except
on slow links (slow_terminal_rel 0.2).

## d12: buffer value 1 except on slow links (local, 2026-10-08)

| variant | A1 all / irish4g / v3pool | B all / irish4g / v3pool |
|---|---|---|
| E | 5 / 4 / 2 | 6 / 7 / 2 |
| x_sf2_ff15 (terminal_rel 1 everywhere) | 8 / 2 / 10 | 0 / 3 / 0 |
| x_sf2_ff15_st02 (0.2 on slow links) | 5 / 1 / 7 | 1 / 4 / 0 |
| x_sf2_ff15_st02_s0 | 4 / 3 / 6 | 1 / 4 / 0 |
| x_sf2_st02 (no fast release) | 7 / 3 / 15 | 1 / 4 / 0 |

Best balance so far: x_sf2_ff15_st02, with on all 879 sessions only 5 failed QoE checks and 1 stall
check (rebuffer vs RobustMPC, -0.57 s). Left: ireland_5g:static per session vs hls.js; norway_3g:train,
belgium_4g:bicycle and belgium_4g:train means; ireland_4g:train_B mean; Irish 4G stall length vs BOLA /
RobustMPC. Session medians per scenario (first 2 min): 3G 0.9 to 2.0 Mb/s, Irish 4G 2.9 to 19.2, Belgian
4G 22.7 to 34.5, Irish 4G static_B 39, 5G static 67. Note for the test: the Malaysian windows run at about
2.2 to 2.5 Mb/s, the Irish-hard regime; settings should not sit on a knife edge there.

## d13: fast release at 1.3x the top rung, low buffer value on fast links (local, 2026-10-08)

| variant | A1 all / irish4g / v3pool | B all / irish4g / v3pool |
|---|---|---|
| x_sf2_ff15_st02 (d12 best) | 5 / 1 / 7 | 1 / 4 / 0 |
| ff13_ft02 | 4 / 1 / 5 | 2 / 7 / 0 |
| ff13_ft02_s0 | **4** / 1 / 5 | **1** / 6 / 0 |
| ff13_ft02_ev48 | 8 / 3 / 10 | 0 / 4 / 0 |

ff13_ft02_s0 on all 879 sessions: only 4 QoE checks (5G static per session vs hls.js; norway_3g:train,
belgium_4g:train and ireland_4g:train_B means) and 1 stall check (rebuffer vs RobustMPC, -0.40 s) fail.
On Irish 4G the stall checks are about LENGTH (rebuffer, longest stall vs BOLA) and a 4 to 6 point share;
on 3G train, Pensieve v12 wins the mean by stalling less. Common cause: after a stall the planner resumes
bold plans into a link that has just failed; BOLA refills at a low rung. d14: post-stall recovery
(riskctl4 recover_buf: lowest rung after a stalled segment until the buffer is back to X s).

## d14: post-stall recovery (local, 2026-10-08)

| variant | A1 all / irish4g / v3pool | B all / irish4g / v3pool |
|---|---|---|
| ff13_ft02_s0 (d13 best) | 4 / 1 / 5 | 1 / 6 / 0 |
| b_rb4 / b_rb8 / b_rb12 (+ recovery to 4 / 8 / 12 s) | 4 / 1 / 5, 4 / 1 / 5, 5 / 1 / 6 | 1 / 6 / 0, 1 / 5 / 0, 1 / 5 / 0 |
| x_rb8 / x_rb12 | 4 / 2 / 6 | 1 / 4 / 0 |
| E_rb8 / E_rb12 | 5 / 3 / 3 | 6 / 7 / 2 |

Recovery changes little. A measurement artifact found instead: E passes 5G static per session vs hls.js,
the band variants do not, although 5G static runs at about 67 Mb/s. The measured rate is size / (rtt +
transfer): at the lowest rung (800 kbit) a 67 Mb/s link with 45 ms RTT measures 14 Mb/s, below the 21 Mb/s
fast threshold, so the capped controller keeps fetching small segments and the link keeps looking slow.
d15: the band is measured on round-trip-corrected link rates (riskctl4 band_rtt_correct; unit test).

## d15: band on round-trip-corrected rates (local, 2026-10-08)

All band variants: 4 QoE + 1 stall check failed on all (c_rb8: Irish 1 / 5, v3 pool 5 / 0). The fails left:
* ireland_5g:static per session vs hls.js (median -0.11; E passes, +0.06). Mean QoE is far above hls.js
  (11.9 vs 9.8); hls.js wins many calm sessions by a hair with fewer switches. c_rb8 switches 0.7 more
  than E there and reaches the top rung less (0.82 vs 0.86): the caps still bind early in the session.
* Three train scenarios that NO variant, E included, has ever won: norway_3g:train (Pensieve v12 -1.24 vs
  about -1.50), ireland_4g:train_B (RobustMPC 0.60 vs at best 0.40), belgium_4g:train (6 sessions,
  Pensieve ctrl13 8.81 vs E 8.76 and c_rb8 7.44). Long tunnel outages, where caution wins, but the band
  releases slow (3G) and fast (Belgian) links.
* rebuffer vs RobustMPC (-0.46 s).
d16: outage arming (riskctl4 outage_kbps / outage_z / outage_terminal_rel) and a free start
(band_start_free); unit tests for both.

## d16: outage arming and a free start (local, 2026-10-08)

| variant | A1 all / irish4g / v3pool | A2 all | B all / irish4g / v3pool |
|---|---|---|---|
| c_rb8 | 4 / 1 / 5 | 0 | 1 / 5 / 0 |
| o3 (outage < 300 kbit/s arms the caps) | 4 / 1 / 5 | 0 | 1 / 5 / 0 |
| **o3_t2** (+ buffer value 2 once outage-prone) | 4 / 1 / 5 | 1 | **0** / 3 / 0 |
| o3_z0_t2 | 5 / 3 / 6 | 1 | 0 / 3 / 0 |
| o5_z0_t2 | 11 / 5 / 10 | 2 | 0 / 1 / 0 |
| bsf5 | 4 / 1 / 5 | 0 | 1 / 5 / 0 |
| E_o3_z0_t2 | 6 / 2 / 4 | 0 | 6 / 7 / 1 |

o3_t2 passes EVERY stall check on all 879 sessions for the first time and wins the ireland_4g:train_B mean
(left there: per session vs BOLA, median -0.09); norway_3g:train improves (-1.44 vs Pensieve v12 -1.24).
Left on all: 5G static per session vs hls.js, Irish train_B per session vs BOLA, 3G train and Belgian train
means, P.1203 vs dash.js Throughput (-0.03).

Instrumented the 5G static loss: the band median was taken over the state's throughput window (the last
10 measurements), not the session, so fast 5G links were capped on up to half their decisions. riskctl4
now keeps its own per-session record of link rates, round-trip corrected with the sizes of its own
segments (tests: the record covers the whole session; a 14 Mb/s measurement of an 800 kbit segment at
45 ms RTT is a 66 Mb/s link). Earlier runs are unchanged under their committed code.

## d17: band on the true per-session record, outage thresholds (local, 2026-10-08)

| variant | A1 all / irish4g / v3pool | A2 all | B all / irish4g / v3pool |
|---|---|---|---|
| c_rb8 | 4 / 3 / 5 | 0 | 3 / 6 / 0 |
| **o3_t2** | **3** / 2 / 5 | 1 | **0** / 5 / 0 |
| o1_t2 | 3 / 2 / 5 | 0 | 2 / 6 / 0 |
| o3_t2_ff2 | 4 / 2 / 7 | 1 | 0 / 2 / 0 |

o3_t2 on all 879 sessions: 3 QoE checks (5G static per session vs hls.js, median -0.05; norway_3g:train
mean vs Pensieve v12; belgium_4g:train mean, 6 sessions, vs Pensieve ctrl13) + P.1203 vs dash.js
Throughput; every stall check passes. Diagnosis by link rate (session median): on Irish 4G at 16 to
21 Mb/s E stalls in 41% of sessions vs BOLA 6% (o3_t2 25%), so the caps are needed up to about 21 Mb/s;
the Belgian train (17 to 27 Mb/s) lives in the same range, and E also loses it (8.76 vs 8.81). On 3G
train, outage arming fires (61 to 98% of decisions in 5 of 8 sessions) but the buffer value is relative
to the link, so it vanishes at 1 Mb/s. d18: an absolute buffer value once outage-prone, a relative outage
definition, fast release at 1.2 / 1.4x.

## d18: absolute buffer value after outages, relative outage, fast release (local, 2026-10-08)

| variant | A1 all / irish4g / v3pool | A2 all / irish4g | B all / irish4g / v3pool |
|---|---|---|---|
| o3_t2 | 3 / 2 / 5 | 1 / 2 | 0 / 5 / 0 |
| ow05 (+ 0.5 Mb/s per s of buffer once outage-prone) | 3 / 2 / 5 | 1 / 2 | 0 / 5 / 0 |
| **ow05_ff12** (+ fast release at 1.2x) | **2** / 1 / 3 | 1 / 2 | 0 / 5 / 0 |
| or3_ow05 (outage also below 0.3x the session median) | 10 / 4 / 10 | 2 / 3 | 0 / **0** / 0 |

ow05_ff12 on all 879 sessions: only norway_3g:train (-1.41 vs Pensieve v12 -1.24) and belgium_4g:train
(7.36 vs Pensieve ctrl13 8.81, 6 sessions; E 8.76) means and P.1203 vs dash.js Throughput (-0.03) fail;
every stall check passes. The 5G static per-session check now passes. On the Irish part alone it still
stalls in more sessions than BOLA / RobustMPC (any_stall +0.07 / +0.08) and longer than BOLA. The relative
outage rule clears every Irish stall check but fires on 3G and fast links too (QoE lost there). d19: the
relative rule only inside the band, and a lowest-quantile cap on slow links once outage-prone.

## d19: relative outage rule inside the band only (local, 2026-10-08)

No variant improves on ow05_ff12 (all 2 / 1 / 0; Irish B 5). The relative rule inside the band still
trades Irish stall checks for Irish QoE checks. Across all 19 sweeps (about 180 variants) no variant
reaches, on Irish 4G, both a stalled-session share within 0.01 of BOLA (0.269) and P.1203 within 0.01 of
dash.js Throughput (3.051); the d5 recipes come closest (0.288 / 3.045). At 16 to 35 Mb/s, Irish and
Belgian 4G sessions look alike to the player (session CoV 0.35 vs 0.29 over the first 10 segments) but
Irish ones stall far more (E: 33% vs 12%); the difference is not observable early, so the Belgian-train
vs Irish-stall conflict is a causal limit of this design.

Decisive for the test instead: by link rate, in 1.5 to 5 Mb/s (the Malaysian test windows run at 2.2 to
2.5 Mb/s), ow05_ff12 beats 8 of 9 competitors significantly but ties BOLA (2 to 5 Mb/s: -0.12 / -0.01);
the deficit is in sessions with a stall (-0.28), from stall length (rebuffer 2.87 vs 2.54 s, same events
and buffer). d20: a worst-case drain guard (riskctl4 floor_q, floor_margin_s) and a by-rate-band report
(scripts_real10_v4_rateband.py).

## d20: worst-case drain guard (local, 2026-10-08)

| variant | A1 all / irish4g / v3pool | B all / irish4g | 2 to 5 Mb/s vs BOLA (mean / median) | stalled 2 to 5 Mb/s |
|---|---|---|---|---|
| ow05_ff12 | 2 / 1 / 3 | 0 / 5 | -0.12 / -0.01 | 0.35 |
| fq05 / fq10 / fq20 | 27 / 18 / 11 | 0 / 2-3 | -0.24* / -0.11*, -0.23* / -0.07*, -0.22* / -0.05* | 0.30 to 0.32 |
| fq05_m2 | 32 / 14 / 42 | 0 / 0 | -0.30* / -0.13* | 0.29 |
| E_fq10 / E_fq20 | 14 / 4 / 22, 12 / 7 / 5 | 4-6 / 8 | -0.40* / -0.10*, -0.48* / -0.04* | 0.47 / 0.51 |

Closed: the guard cuts stalled sessions only a little and costs more bitrate than it saves; in the 2 to 5
Mb/s band it turns the tie with BOLA into a significant loss (rateband.md). After 20 sweeps, every planner
lever trades bitrate against stall length about one for one in the 1.5 to 5 Mb/s regime, where BOLA's
buffer-based choice is as good as this planner gets from causal signals.

Next lever, the ML component itself: the forecasters learned only from the v1 TRAIN windows, which hold
almost no volatile 2 to 5 Mb/s mobile 4G. scripts_real10_v4_xfit.py trains the onpbig recipe on the v1
TRAIN windows plus half of the development pool, split by recording (2 folds, 254 recordings, 431 / 448
windows; no v1 TRAIN recording is in the pool), and scores every development window only with the
forecasters that never saw its recording. (v3's d2 found more data of the SAME types did not help; this
adds the regime that was missing.)

## d21: forecasters trained on more data, cross-fitted (local, 2026-10-08)

Forecasters with the onpbig recipe on the v1 TRAIN windows plus the OTHER half of the development pool
(2 folds by recording; scripts_real10_v4_xfit.py; models xfA_s0..4, xfB_s0..4); every window scored only
by forecasters that never saw its recording (merged columns *_xf).

| variant | A1 all / irish4g / v3pool | A2 all | B all / irish4g / v3pool | 2 to 5 Mb/s vs BOLA | stalled 2 to 5 |
|---|---|---|---|---|---|
| E (onpbig) | 5 / 4 / 2 | 1 | 6 / 7 / 2 | -0.51* / +0.10 | 0.59 |
| ow05_ff12 (onpbig) | 2 / 1 / 3 | 1 | 0 / 5 / 0 | -0.12 / -0.01 | 0.35 |
| E_xf | 5 / 1 / 4 | 0 | 5 / 8 / 2 | -0.14 / +0.16* | 0.47 |
| ow_xf | 9 / 4 / 9 | 2 | **0 / 0 / 0** | **+0.11** / -0.01 | **0.28** (BOLA 0.32) |

The ML lever moves the test regime: with the cross-fitted forecasters the capped recipe passes every stall
check on all three parts for the first time and edges past BOLA in 2 to 5 Mb/s with fewer stalled
sessions. But it now over-restricts on 3G and Belgian scenarios. The retrained forecaster already carries
much of the caution the caps were added for. (A merge bug was caught and fixed before reading: the first
merge recomputed the QoE checks without registering Pensieve, so its A1 counts compared against the 7
classics only; the table above is from the corrected merge.)

## d22: recipe re-tuned for the cross-fitted forecasters (local, 2026-10-08)

| variant (all *_xf) | A1 all / irish4g / v3pool | A2 all | B all / irish4g / v3pool | 2 to 5 Mb/s vs BOLA | stalled 2 to 5 |
|---|---|---|---|---|---|
| ow | 9 / 4 / 9 | 2 | 0 / 0 / 0 | +0.11 / -0.01 | 0.28 |
| **cz2** (clean_z 2) | **6** / 3 / 5 | 2 | **0** / 1 / 0 | **+0.15 / +0.03** | 0.29 |
| cz3 | 6 / 1 / 6 | 2 | 0 / 5 / 0 | +0.16 / +0.04 | 0.33 |
| noow (no absolute outage value) | 6 / 4 / 7 | 1 | 0 / 1 / 0 | +0.13 / -0.01 | 0.29 |
| tr05 (terminal_rel 0.5) | 8 / 5 / 8 | 1 | 0 / 1 / 0 | +0.07 / +0.02 | 0.31 |
| oonly (outage arming only, no caps) | 6 / 1 / 5 | 0 | 5 / 8 / 1 | -0.02 / +0.12 | 0.46 |

Left for cz2_xf: norway_3g:metro (per session and mean, vs BOLA), norway_3g:train mean (Pensieve v12),
belgium_4g:bicycle and train means, ireland_4g:bus_A mean (-0.06), P.1203 vs dash.js Throughput / Dynamic.
In the test regime it leads BOLA but not significantly. Next: more training data. The expanded Norway
release overlaps the pool (149 of its 248 windows are development windows, the v2 external pool came from
it); generation-2 forecasters (xf2) add only the 99 windows whose recordings have no window in the pool
(scripts_real10_v4_xfit.py extra_norway_outside_dev; banks 153k / 150k situations).

## d23: generation-2 forecasters (more outside-pool data) (local, 2026-10-08)

| variant (*_xf) | A1 all / irish4g / v3pool | A2 all | B all / irish4g / v3pool | 2 to 5 Mb/s vs BOLA | stalled 2 to 5 |
|---|---|---|---|---|---|
| cz2 gen 1 | 6 / 3 / 5 | 2 | 0 / 1 / 0 | +0.15 / +0.03 | 0.29 |
| cz2 gen 2 | 6 / 3 / 6 | 2 | 0 / 1 / 0 | +0.09 / +0.00 | 0.29 |
| cz1.5 gen 2 | 6 / 3 / 7 | 2 | 0 / 0 / 0 | +0.07 / -0.01 | 0.28 |
| cz2 gen 2, no absolute outage value | 6 / 3 / 5 | 1 | 0 / 2 / 0 | +0.15 / +0.01 | 0.30 |

The extra 99 outside-pool windows buy nothing measurable: the data lever has levelled off too.

## Ceiling and power in the test regime (scripts_real10_v4_ceiling.py, evidence/real10/v4/ceiling_2to5.json)

On the 162 development windows at 2 to 5 Mb/s (the Malaysian test windows run at 2.2 to 2.5 Mb/s):
clairvoyant beam 2.826, BOLA 0.642, best ML (cz2 gen 1, cross-fitted) 0.796. Headroom over BOLA +2.18
exists only with foresight; the ML captures 7% of it. The per-session difference ML - BOLA has a standard
deviation of 1.46, so a two-sided test at 0.05 needs about 700 sessions to detect +0.15. The Malaysian
test has 40 windows: a significant win there against BOLA needs an effect of about 0.65 (4x today's).
Running the one-shot test now would almost surely end in a tie with BOLA and spend the unseen set, so it is
NOT run until development shows an effect of that size.

## Toward beating BOLA at 2 to 5 Mb/s (FalcoN, 2026-10-08: "continue working until ML beats BOLA")

Decomposition of cz2 gen 1 (cross-fitted) vs BOLA on the 162 development windows at 2 to 5 Mb/s:
neither stalls (101): +0.02 (bitrate +0.06, smoothness -0.04 from 1.8 more switches); only ML stalls (9):
-1.21; only BOLA stalls (14): +0.24; both stall (38): +0.80 (stalls 2.5 s shorter). The stall-heavy
sessions dominate the per-session spread; in stall-free sessions it is only 0.24 to 0.29, so on 40
mostly stall-free test windows an edge of about +0.08 to +0.09 would be significant. The stall-free edge
is a planning problem, not a foresight one: the controller gets more bitrate but switches more. A
5-segment plan cannot see the low-switch cycle of holding a high rung while the buffer drains and a low
one while it refills. d24: riskctl4 few_switch, plans over 8 to 12 segments with at most 1 or 2 rung
changes (3,482 plans for 10 / 2, vs 2,986 for today's 5-segment family; unit test).
