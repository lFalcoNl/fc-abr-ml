# R20 second simulator development round: rules and run ledger (/home/user/r20_work/cand20)

Written 2026-11-12 23:20 UTC (machine clock), BEFORE the first run of any new setting. Base criterion: plan section 4
(`/home/user/main-wt/pipeline/r20/R20_CANDIDATE_PLAN.md`, registered in DECISIONS.md 2026-11-12 10:00), unchanged. The rules below extend it for this round
and are not changed after a half-B result is seen; any later change is logged here as a deviation and the earlier result is kept.

## 0. Disclosure of what was looked at before these rules

- Round 1 (RUNS.md rows 1-17): all of half A and all of half B were already run for r20a, r20b_5, r20c_e (and half A for r20b_4, r20b_5h, r20c_s).
  Half B is therefore a check with known shrinkage risk, not untouched data.
- Before writing these rules I read, on HALF A only: per-capacity-bin means of the committed rows (R19n, R15, the four comparators) and of r20b_5_A;
  the rung of segments 0-5 per arm (normal and slow); and one mechanism probe: decision logs (buffer, chosen rung, scenario values) of the existing
  setting r20b_5 on 60 half-A slow windows (30 with mean capacity 6.6-20 Mbit/s and cv above the bin median, 30 under 700 kbit/s), tool
  `tools2/probe.py`, no session metric read. No half-B number of any new setting exists.
- What the reads showed (used to design the levers): (a) at buffer >= 10 s below the top rung, even the P80 scenario values the top rung below the
  chosen one; the first-step switch cost 5->7 (about 21 VMAF points) is larger than the VMAF gain of the top rung over a 6-step horizon, so the
  VMAF objective leaves the idle buffer unused (Yin QoE is bitrate-based); (b) under 500 kbit/s R19n has 10.5 stalls per session against 5.4 for
  ThroughputRule (rung 1 kept at 2-4 s of buffer); (c) in normal networks R19n stays at rung 2 at k = 1 in 1417 of 1463 half-A sessions
  (ThroughputRule goes to rung 7 in 1380) and jumps only at k = 2.

## 1. Rules of this round

1. **Tuning only on half A** (even window ids: 1537 slow, 1463 normal). Every setting is run on the FULL half A (both strata), 2 processes.
2. **At most 12 settings** in this round. A "setting" is any new overlay run on any half-A window, including probes. Identity overlays (levers
   present but set so that decisions must be bit-identical to an existing setting, checked row by row) are not settings and are listed separately.
3. **Each run is logged in this file (row appended by `go2.sh`) before its score is read.**
4. All new levers are in a new off-by-default module `variants/r20e.py` (family R20e, overlays `variants/configs/r20e/`), built on the unchanged
   `variants/r20.py` (sha256 a1a453ae...). R19n (tree 4c6f982e) and R15 (tree b92fedba) are not modified.
5. **Freeze rule (fixed now).** After the last half-A setting, for each setting compute on half A: every line of plan 4.2 (`tools/crit.py` applied to
   the half-A score files) and these extra conditions:
   - E1 (owner target, slow): stall share difference vs R19n <= 0 and stalls per session difference <= 0 (point estimates).
   - E2 (new line, half-A form): slow Yin QoE gain >= R20b's half-A gain (+8.25 %), OR (gain >= +7.75 % AND slow stall share difference
     <= R20b's half-A value - 0.5 points = -0.76 points).
   **Eligible** = all 4.2 lines pass on half A AND E1 AND E2. Among eligible settings: rank by slow Yin QoE gain on half A; if the top two are within
   one bootstrap standard error of that gain, the one with fewer levers ranks first. **Freeze #1** = rank 1. **Freeze #2** = the best-ranked eligible
   setting whose lever set differs from #1's (none if there is none).
   Fallback if no setting is eligible: drop E1; if still none, no half-B run is made and **R20b remains**.
6. **Half B**: one run per frozen setting (odd ids), scored once.
   **Pass** = every line of plan 4.2 against R19n on half B, the half-A sign condition of 4.1, AND the new line:
   **slow Yin QoE gain >= +7.79 % (R20b's half-B gain) OR (gain >= +7.29 % AND slow stall share difference <= +0.32 points (R20b's half-B +0.82 - 0.5))**
   ("equal QoE" = within 0.5 percentage points of R20b's gain).
   The base kill rule lines (plan R20a) are reported. If both frozen settings pass, plan 4.4 rule 2-3 chooses (stall share <= 0 first, then largest
   slow QoE gain, within one SE fewer levers). If none passes: **R20b remains**.
7. Half-B tables are also given on B-unseen (odd ids not in `design_forecast/out/ids_B_fc.txt` or `design_planner/ids_devB.txt`, as in round 1;
   descriptive, no pass/fail role), vs R19n, vs R15 (committed rows `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`),
   vs R20b (round-1 half-B rows) and vs the four comparators.
8. Estimator as plan 4.1: paired per window, recording-clustered bootstrap, B = 10,000, seed 20050 (`sc.sh`: score_variant.py + tools/tails.py).
9. Levers that the task allows only under conditions: the bitrate-linear term (`idle.alpha`) is a candidate only if VMAF p5 >= -0.5 and switches
   <= +1.0 (both are already 4.2 lines); a capacity-collapse rescue is not built in this round (reason in the result file).

## 2. Levers (module r20e.py) and planned first settings (all on top of r20b_5's bufw: b0 4, b1 10, w_lo [0.65,0.25,0.1,0], w_hi [0.1,0.2,0.3,0.4], P80 extra)

- `idle` {b, alpha, min_k 3}: bitrate bonus alpha x Mbit/s in the search utility only at decisions with buffer >= b (playback running, k >= 3).
- `lowcap` (r20 lever, unchanged): event price at low capacity, here with a narrower gate than r20c_e.
- `ramp1` {f}: at k = 1, R19n's fast-ramp settings if segment 0's transfer-phase rate > f x top bitrate.
First wave: e_i1 (idle b 9, alpha 1), e_i2 (idle b 9, alpha 2), e_l5 (lowcap level8 < 500, event 15), e_r1 (ramp1 f 1.5). Later settings
(combinations / one adjustment per lever) are chosen after the first wave and logged here before they run; total <= 12.

Module hashes at the time of writing: r20.py a1a453ae0554a456c2da14c7e564772ca27aab5ab1c3f0911706bdc7febd950d,
r20e.py ac558d3ae7271046c653599e8ef2941e96ceaebbc8973681fe81a9ad37808481, named.py (2 lines added for r20e) 1831e20ef5cadd011b6a9cf5e1756d369b69ef566aecb94568ff8263b324d323.

## 3. Ledger

| # | time (UTC) | config (tree hash) | ids | command | purpose |
|---|---|---|---|---|---|
| 1 | 2026-11-12 23:20:55 | ei_same5 (41de5d1c) | @ids_identA200.txt | `./run_variant.sh ei_same5 @ids_identA200.txt runs/ident_e_same5 2` | identity: r20e with r20 keys only must equal r20b_5 |
| 2 | 2026-11-12 23:22:16 | ei_idle0 (81bb77ec) | @ids_identA200.txt | `./run_variant.sh ei_idle0 @ids_identA200.txt runs/ident_e_idle0 2` | identity: idle alpha 0 + ramp1 f 1e9 must equal r20b_5 |
| 3 | 2026-11-12 23:23:54 | e_i1 (eb1888f6) | A | `./run_variant.sh e_i1 A runs2/e_i1_A 2` | wave 1: one lever on r20b_5 (setting) |
Identity rows 1-2 (not settings): 0 of 200 half-A rows differ from round-1 r20b_5_A rows for both overlays (tools2/cmp2.py). R19n tree hash after adding r20e: 4c6f982e; r20b_5 2b414315 (unchanged).

**Amendment to rule 5, written 2026-11-12 23:25:01 UTC, before any score of a new setting was read** (wave-1 run e_i1 is running; nothing of it read).
Checking the summary tool on round-1 r20b_5_A showed that R20b itself fails the half-A form of the p99 stall-time line (18.47 s vs 1.10 x 15.18 s; the
round-1 file already called this statistic unstable on half A). Applied literally, rule 5 would exclude settings for a line that the reference
candidate fails on the same half. Change: in the half-A eligibility check only, the p99 stall-time line is read as "p99 stall time <= R20b's half-A
p99 (18.469 s)"; every other 4.2 line is unchanged. On half B the line stays as registered (<= 1.10 x R19n's). E2 compares percentages rounded to
2 decimals (R20b's own half-A gain is 8.2499...%). Rule 6 is unchanged.

| # | time (UTC) | config (tree hash) | ids | command | purpose |
|---|---|---|---|---|---|
| 4 | 2026-11-12 23:44:58 | e_i2 (809c29e7) | A | `./run_variant.sh e_i2 A runs2/e_i2_A 2` | wave 1: one lever on r20b_5 (setting) |
| 5 | 2026-11-12 23:46:08 | e_l5 (ad37b850) | A | `./run_variant.sh e_l5 A runs2/e_l5_A 2` | wave 1: one lever on r20b_5 (setting) |

**Read-out after setting e_i1 (2026-11-12 23:46:54 UTC).** e_i1 half A: slow QoE +10.72 %, stall share +0.13 pt, stalls -0.044, VMAF +0.277, VMAF p5 -0.28,
switches +2.02 (fails the +1.0 line; +3.8 in the 3-6.6 Mbit/s bin: the stateless gate at 9 s makes the planner go up above 9 s and back down below it).
Row 4 (e_i2, alpha 2) was ABORTED about 1 minute after it started, no row of it was scored or read; it still counts as a setting (2 of 12 used:
e_i1, e_i2; e_l5 and e_r1 running = 4). Run tool: from row 6 on, go2.sh calls run_variant2.sh, a private copy (sha256 e3c56e74...) of run_variant.sh
made because another session edited run_variant.sh during row 3 (added a Pensieve job at 23:28; the edit broke only the final RUN_DONE echo of row 3
after its 3000 rows were merged). The ledger text still shows "run_variant.sh"; the command is otherwise identical.
Module change: r20e.py gets an optional idle "b_off" (hysteresis; without it the code path is unchanged) and a reset of the lever state
(new sha256 65cc402b...). Check before wave 2: e_i1 re-run on the 200 half-A identity ids must equal its row-3 rows.
Wave 2 (planned now, before any further score): e_i1h (idle b 9, b_off 5, alpha 1), e_i05h (idle b 9, b_off 5, alpha 0.5).

| # | time (UTC) | config (tree hash) | ids | command | purpose |
|---|---|---|---|---|---|
| 6 | 2026-11-13 00:07:22 | e_r1 (2a3a294e) | A | `./run_variant.sh e_r1 A runs2/e_r1_A 2` | wave 1: one lever on r20b_5 (setting) |
| 7 | 2026-11-13 00:26:16 | e_i1 (bbecf108) | @ids_identA200.txt | `./run_variant.sh e_i1 @ids_identA200.txt runs2/ident_e_i1 2` | identity (not a setting): e_i1 with module 65cc402b must equal row-3 rows |
| 8 | 2026-11-13 00:27:30 | e_i1h (4e7db054) | A | `./run_variant.sh e_i1h A runs2/e_i1h_A 2` | wave 2: idle with hysteresis (setting) |

**Restart note (2026-11-13 00:32:45 UTC).** A container restart at about 00:30 UTC killed all processes. Row 8 (e_i1h) had written partial chunk rows
only (no merged row, nothing scored or read). It is rerun as the SAME setting and the same command (FRESH=1: the partial chunk rows are discarded,
no new ledger row, still counts as one setting). Rows 3-6 and the identity row 7 were complete before the restart (row 7: 0 of 200 rows differ).
Settings used so far: e_i1, e_i2 (aborted), e_l5, e_r1, e_i1h = 5 of 12; e_i05h (planned at wave 2) will be the 6th.
| 9 | 2026-11-13 00:55:17 | e_i05h (e704a019) | A | `./run_variant.sh e_i05h A runs2/e_i05h_A 2` | wave 2: idle with hysteresis (setting) |

**Read-out after setting e_i1h (2026-11-13 00:56:30 UTC).** e_i1h half A: slow QoE +12.06 %, stall share +0.85 pt, stalls -0.032, switches +1.74;
fails 4 lines of 4.2 (share CI high +2.05, stall time CI high +0.106, over-5-s share +0.52, switches). Hysteresis down to 5 s keeps the top rung too long
(more stalls) and does not remove the switches. Half-A breakdown by mean capacity (e_i1 and e_i1h vs r20b_5_A): the extra switches are in the
3-4.5 and 4.5-6.6 Mbit/s bins (+3.0 per session each), i.e. the idle bonus lifts the planner to rungs 6-7 that the link cannot sustain and it comes
back down. lowcap (e_l5) vs r20b_5_A: the stall reduction is almost all in 300-400 kbit/s windows; its VMAF p5 cost is spread over bins where the
gate fires on transient dips (including > 20 Mbit/s windows).
Row 9 (e_i05h, hysteresis b_off 5) was ABORTED about 1 minute after it started, nothing of it scored or read; it counts as a setting (6 of 12 used).
Module change (planned now, before any further run): idle gets an optional "cap_s": the bitrate bonus is given only to rungs whose mean bitrate is
<= cap_s x the forecaster's capacity level (median of the last 8 transfer goodputs, the lowcap level8 read). Without cap_s the code path is unchanged;
an identity check (e_i1 on the 200 identity ids must equal its row-3 rows) runs before wave 3.
Wave 3 (planned now): e_ic1 = idle {b 9, alpha 1, cap_s 1.0} (stateless); e_ic1l4 = e_ic1 + lowcap {level8, 400 kbit/s, event, 15}.
| 10 | 2026-11-13 00:57:13 | e_i1 (5190eb1d) | @ids_identA200.txt | `./run_variant.sh e_i1 @ids_identA200.txt runs2/ident2_e_i1 2` | identity (not a setting): e_i1 with module fc8ae04c (idle cap_s added) must equal row-3 rows |
Row 10 refused at start (run manifest: the 200-id chunk files of row 7 belong to the old module's run key; no row written). Rerun below with FRESH=1.
| 11 | 2026-11-13 00:57:37 | e_i1 (5190eb1d) | @ids_identA200.txt | `./run_variant.sh e_i1 @ids_identA200.txt runs2/ident2_e_i1 2` | identity (not a setting): e_i1 with module fc8ae04c (idle cap_s added) must equal row-3 rows |
| 12 | 2026-11-13 00:59:16 | e_ic1 (2cc10227) | A | `./run_variant.sh e_ic1 A runs2/e_ic1_A 2` | wave 3: capacity-capped idle bonus (setting) |

**Module change during row 12 (01:00:15 UTC, no wave-3 score read).** r20e.py gets an optional ramp1 "r_max" (at k = 1 with the fast-ramp settings, the
search's utility of segment 1 above rung r_max is lowered by 1e6 for that decision only); without r_max the code path is unchanged (new sha256 624d0e84...).
Reason: e_r1's normal-stratum stall cost comes from jumps to rung 7 at k = 1 with about 2 s of buffer (13 new stalled normal sessions on half A, not
separable by segment 0's rate). Rows 12 (e_ic1) ran with module fc8ae04c; row 13 (e_ic1l4) runs with 624d0e84 (same code for its keys). Identity
check before wave 4: e_r1 on the 200 identity ids must equal its row-6 rows.
| 13 | 2026-11-13 01:20:36 | e_ic1l4 (505aa8a9) | A | `./run_variant.sh e_ic1l4 A runs2/e_ic1l4_A 2` | wave 3: capacity-capped idle bonus (setting) |

**Read-out after setting e_ic1 (2026-11-13 01:22:20 UTC).** e_ic1 half A: slow QoE +10.28 %, share +0.13 pt, stalls -0.046, VMAF +0.235, VMAF p5 -0.29,
switches +1.32 (fails +1.0; r20b_5 alone is +0.55 on half A). The capacity cap halves the extra switches in 3-6.6 Mbit/s windows but lowers the
QoE gain in 6.6-20 Mbit/s windows (+111 vs +199 per session for e_i1). Mechanism probe (not a setting: existing overlay e_ic1, 12 half-A slow windows
of the c0 list in 3-6.6 Mbit/s with the largest switch increase, tools2/probe.py, decisions only): the stateless gate oscillates, up one rung at 9-10 s
of buffer and back down at about 8 s, every 4-6 segments, on links between two rungs.
Wave 4, first setting (planned now): e_ih118 = idle {b 11, b_off 8, alpha 1}, no cap: on only when the buffer is close to the 12 s wait point, off
below 8 s (wider band, about 3 s of margin above e_i1h's 5 s exit that caused stalls). Queued after row 13; an identity check of the ramp1 path
(e_r1 on the 200 identity ids, module 624d0e84, FRESH) runs before it.
| 14 | 2026-11-13 01:42:42 | e_r1 (4cde6094) | @ids_identA200.txt | `./run_variant.sh e_r1 @ids_identA200.txt runs2/ident_e_r1 2` | identity (not a setting): e_r1 with module 624d0e84 (ramp1 r_max added) must equal row-6 rows |

**Read-out after setting e_ic1l4 (2026-11-13 01:42:59 UTC).** e_ic1l4 half A: slow QoE +10.40 %, share -0.39 pt, stalls -0.180, VMAF +0.184, VMAF p5 -0.415,
switches +1.37 (fails +1.0; the only failed line); E1 and E2 hold. Against e_ic1 (same idle lever) the lowcap 400 kbit/s add-on gives share -0.52 pt,
stalls -0.134, VMAF p5 -0.126, QoE +0.12 pt, p99 stall time unchanged; under 500 kbit/s 6.91 stalls per session (e_ic1 9.54, R19n 10.46, ThroughputRule 5.41).
Identity row for the ramp1 path (module 624d0e84): see logs/ident_e_r1.txt (result copied here when read).
| 15 | 2026-11-13 01:44:07 | e_ih118 (eb986fe7) | A | `./run_variant.sh e_ih118 A runs2/e_ih118_A 2` | wave 4: idle near the wait point with hysteresis 11/8 (setting) |
Identity row 14 result: 0 of 200 rows differ [].

**Read-out after setting e_ih118 (2026-11-13 02:05:43 UTC).** e_ih118 half A: slow QoE +11.97 %, share +0.20 pt, stalls -0.048, VMAF +0.285, VMAF p5 -0.29,
switches +1.23 (fails +1.0; the only failed line). Against e_i1 the 11/8 band removes the extra switches above 6.6 Mbit/s and below 3 Mbit/s and keeps
the QoE gain; the remaining extra switches are in 3-6.6 Mbit/s windows (+1.8 and +1.2 per session vs r20b_5).
Wave 5 (planned now, 2 settings, 10 and 11 of 12): e_ihc_l4 = idle {b 11, b_off 8, alpha 1, cap_s 1.0} + lowcap {level8, 400, event, 15};
e_ih05_l4 = idle {b 11, b_off 8, alpha 0.5} + the same lowcap. (lowcap 400 adds about -0.5 pt share, -0.13 stalls, -0.13 VMAF p5 and no switches, row 13.)
One setting stays in reserve.
| 16 | 2026-11-13 02:05:45 | e_ihc_l4 (6b7522f5) | A | `./run_variant.sh e_ihc_l4 A runs2/e_ihc_l4_A 2` | wave 5: idle 11/8 variant + lowcap 400 (setting) |
| 17 | 2026-11-13 02:27:57 | e_ih05_l4 (af3b5b98) | A | `./run_variant.sh e_ih05_l4 A runs2/e_ih05_l4_A 2` | wave 5: idle 11/8 variant + lowcap 400 (setting) |

**Read-out after setting e_ihc_l4 (2026-11-13 02:28:26 UTC).** e_ihc_l4 half A: all 4.2 lines pass (amended p99 form), E1 and E2 hold: eligible. Slow QoE +10.94 %,
share -0.52 pt, stalls -0.185, VMAF +0.194, VMAF p5 -0.366, switches +0.995 (limit +1.0) and p99 stall time 18.4690 s (limit 18.469 s): both at the limit.

**Read-out after setting e_ih05_l4 (2026-11-13 02:50:17 UTC).** e_ih05_l4 half A: slow QoE +11.02 %, share -0.39 pt, stalls -0.182, VMAF +0.226, VMAF p5 -0.375,
switches +1.025 (fails +1.0; only failed line); E1, E2 hold; not eligible.
Last setting (12 of 12, planned now): e_ihc_l4_r5 = e_ihc_l4 + ramp1 {f 1.5, r_max 5} (capped start ramp at k = 1: e_r1's normal stalls came from rung 7
at k = 1). Reason for this choice under rule 5: e_ihc_l4 is the only eligible setting; a further idle/lowcap variant has the same lever set and could only
replace it as freeze #1 with a larger QoE gain, while a setting with a different lever set can become freeze #2. After this run no further half-A setting
is made; the freeze rule of section 1.5 is applied as written.
| 18 | 2026-11-13 02:50:18 | e_ihc_l4_r5 (1bc6e0ca) | A | `./run_variant.sh e_ihc_l4_r5 A runs2/e_ihc_l4_r5_A 2` | wave 6 (last): e_ihc_l4 + capped start ramp (setting) |

**Read-out after setting e_ihc_l4_r5 (2026-11-13 03:12:44 UTC).** Fails 8 lines: the capped start ramp lowers normal segments 1-4 to 4247 kbit/s (R19n 5628): with
segment 1 held at rung <= 5 the later replacement that R19n gets does not happen; normal Yin QoE -1.56 %, mean VMAF CI low -0.15, switches +1.23. Dropped.

## 4. Freeze (rule 5 applied as written, 03:12:44 UTC; 12 of 12 settings used, no further half-A setting)

| setting | all 4.2 (half A, amended p99) | slow QoE | E1 | E2 | eligible |
|---|---|---|---|---|---|
| e_i1 | no (switches) | +10.72 % | no | yes | no |
| e_i2 | aborted, no rows | | | | no |
| e_l5 | no (p99 stall, VMAF p5) | +8.36 % | yes | yes | no |
| e_r1 | no (normal share, normal stalls) | +8.54 % | no | yes | no |
| e_i1h | no (4 lines) | +12.06 % | no | yes | no |
| e_i05h | aborted, no rows | | | | no |
| e_ic1 | no (switches) | +10.28 % | no | yes | no |
| e_ic1l4 | no (switches) | +10.40 % | yes | yes | no |
| e_ih118 | no (switches) | +11.97 % | no | yes | no |
| e_ihc_l4 | yes | +10.94 % | yes | yes | **yes** |
| e_ih05_l4 | no (switches +1.025) | +11.02 % | yes | yes | no |
| e_ihc_l4_r5 | no (8 lines) | +10.63 % | yes | yes | no |

**Freeze #1 = e_ihc_l4** (only eligible setting). **Freeze #2: none** (no other eligible setting). Half B: one run of e_ihc_l4 (row below), scored once with tools2/scoreB.sh.
Note before the half-B result: e_ihc_l4 sits at the limit on half A for switches (+0.995 vs +1.0) and p99 stall time (equal to R20b's half-A value), so a half-B
failure on the switch line is a real possibility.
| 19 | 2026-11-13 03:12:46 | e_ihc_l4 (6b7522f5) | B | `./run_variant.sh e_ihc_l4 B runs2/e_ihc_l4_B 2` | half B: frozen #1 (one run) |

**Half-B result of e_ihc_l4 (scored once, 03:36:03 UTC).** Fails one line of 4.2: slow switches per session +1.03 [+0.89, +1.17] (limit +1.0). Every other 4.2 line,
the half-A signs and the new line (slow Yin QoE +9.94 % >= +7.79 %) pass. Slow share with a stall +0.62 pt, stalls -0.062, VMAF +0.203, VMAF p5 -0.457.
Under rule 6 e_ihc_l4 does not pass; no other setting is frozen. **Outcome of round 2: R20b remains.**
Cleanup (03:36:13 UTC): the chunk work files of round-2 runs (runs/_chunks/rv_* written after 2026-11-12 23:00, 16 dirs, 94 MB) were deleted; the merged rows in runs2/ and runs/ident_* are kept.
