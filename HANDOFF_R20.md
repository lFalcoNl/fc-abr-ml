# HANDOFF R20 (paused before freeze, 2026-11-13 ~13:30 UTC+2)

Read this, then the R20 entries of DECISIONS.md (2026-11-12 02:55 onward). All times UTC+2.

## 1. Status in one paragraph

R20 is paused by the owner **before freeze and before the draw**. Nothing of the 8 never-read months has been read (listings only). The confirmatory design is fixed in prereg V4.1 (7 arms, R19n the only ML arm). The kit is at freeze candidate 2/3 on `claude/r20-kit` and must pass a second independent pre-freeze review before FROZEN/REGISTERED/draw. The new candidate R20b won clearly in slow networks in two browser pilots but failed the normal-network do-no-harm line both times, so by the pre-fixed rule it is not an arm.

## 2. What happened (chronological)

| Step | Result | Record |
|---|---|---|
| Scoping (headroom, simrun, conditions, history) | slow networks have large headroom (+27 % QoE with a perfect 10 s forecast); normal networks almost none on the 6 Mbit/s ladder (+1.1 %) | pipeline/r20/scoping/, R20_CANDIDATE_PLAN.md |
| Development criterion registered | plan section 4 | DECISIONS 2026-11-12 10:00 |
| Dev round 1 (R20a/b/c) | R20b (buffer-aware scenario weights + P80) passes: slow QoE +7.8 %, VMAF +0.22 vs R19n (sim, half B) | pipeline/r20/dev/ |
| Pensieve port | PyTorch port of released code, forward pass identical (142/142); retrained on our ladder on train6 (2022-01); fastSwitch modelled in training; sim slow QoE ~-6 % vs R19n, stalls 4-6x; normal +25..+29 | pipeline/r20/pensieve/, branch claude/r20-pensieve |
| Dev round 2 (12 settings) | e_ihc_l4: slow QoE +9.9 %, stalls -0.06, but switches +1.03 > +1.0: fails; R20b stays | pipeline/r20/dev2/ |
| Pilot 2 (browser, 260+40 already-used windows) | slow R20b +9.4 % QoE, stalls -0.24; FAIL: decision p99 53 ms (R19n 51 ms too), 2 normal stalls (1 lever effect, 1 noise) | pipeline/r20/pilot2/ |
| Diagnoses | Pensieve: no port defect (browser segment 0 1.56x slower -> rung-0 trap); normal stall: lever spends full buffer on near-capacity rung | pilot2/*_DIAG.md |
| G1 fix (fetch-time guard 0.9) | fails sim criterion (VMAF +0.088 < 0.15); R20b stays | pipeline/r20/g1/ |
| Latency fix | numba bit-identical kernel; p99 R19n 47->36 ms, R20b 54->31 ms | claude/r20-kit pipeline/r20/selfcheck/LATENCY.md |
| Pilot 3 (300 disjoint windows) | slow R20b +10.2 % QoE, stalls -0.12, VMAF +0.12; FAIL P7: ~5/120 normal sessions stalled vs 0 for R19n | pipeline/r20/pilot3/ |
| Rule fixed before pilot 3 | any failed line -> R19n only (plan 4.5) | DECISIONS 2026-11-13 |
| Prereg V4.1 | 7 arms: ml (R19n), r15, dashjs_throughput, dashjs_bola, robustmpc, fugu, pensieve; F-slow 46 cells (superiority vs 5 comparators, NI vs R15), F-normal 48 NI cells; sizes browser 3500 slow + 3250 normal (47,250 sessions), sim 4000+4000 | claude/r20-prereg 767f480b |
| Pre-freeze review 1 of 86ab51ae | NOT READY (draw self-test fails, registered guard too narrow, pool not pinned to 8, verdict and run-path defects) | pipeline/r20/freeze/REVIEW_FREEZE_1.md |
| Fixes | in progress / done by the kit builder session (see FIXES_1.md on claude/r20-kit when present) | claude/r20-kit |

## 3. Branches

- `main`: DECISIONS.md, pipeline/r20/* (plan, dev, dev2, g1, pensieve docs, pilot2, pilot3, scoping, freeze review, ops briefs).
- `claude/r20-kit`: the confirmatory kit (7 arms, warm-up, latency kernel, draw20.py, r20_run.sh, conf_r20.py, verdict, freeze manifest). Freeze candidate 2 = fc5f1f09; candidate 3 pending fixes.
- `claude/r20-prereg`: prereg V4.1 (767f480b) and power scripts; verdict selftest.
- `claude/r20-pensieve`: Pensieve browser + simulator arm and training code (41da7bcd).
- `claude/r20-pilot-kit`, `claude/r20p2-0..18`, `claude/r20p3-0..18`: pilot kits and rows.
- `claude/r20-sim-timeout` (partial, uncommitted local work in /home/user/r20_sim_to), `claude/r20-dev-rows` (mistaken branch, see DECISIONS correction).

## 4. Sessions (cloud)

- Kit builder v2: session_01DiwyE1wc1SHxWNoSG67cNm (Opus). Prereg builder: session_01DiwyE5rkAcpyz9ZbGfiqUp (Opus).
- Browser workers (Sonnet, set up, idle): 0-19 (R20P, map in /home/user/r20_work/ops/pilot_workers.json; worker 5 failed setup) and 20-43 (R20W; all map in /home/user/r20_work/ops/workers_all.json). Workers only act on job messages sent directly by the coordinator session (not via sub-agents).
- Account limit: 50 sessions.

## 5. To resume R20

1. Get "R20 FREEZE CANDIDATE 3" from the kit builder (or finish the fixes from REVIEW_FREEZE_1.md).
2. Second independent pre-freeze review (three lenses: draw, verdict, run path) of candidate 3; fix until READY.
3. Commit FROZEN marker / freeze commit, push tag `r20-registered`, write pipeline/r20/REGISTERED naming the freeze commit (draw20.py checks it), DECISIONS entry.
4. Run draw20.py once (kit builder container has disk); record shas.
5. Send "R20 GO <kitsha> <jsonsha> <npzsha>" directly to the 43 workers (slices W=44; doc pipeline/r20/ops/RUN_WORKER.md), simulator shards via SIM_SHARD_R20.md.
6. Blind completeness, replays/reassign as in R19, then unseal once with r20_verdict.py, independent check of the verdict.

## 6. Possible R21 (only on owner command)

Keep R20b's buffer-aware lever in slow networks and fall back to R19n behaviour in normal networks, using a network-class signal from recent downloads fixed without looking at pilot data; develop in the simulator, then a browser pilot on new already-used windows, then its own confirmatory round.

## 7. Rules that stay in force

Never read sealed paths (reserve_fresh, holdout500, holdout14b, stageB500, stageB14, windows4_test, stagedata, results/stage, runs/stage); never touch the 8 never-read months before REGISTERED; never change a claim, bar, size or rule after seeing data; R15 (b92fedba) and R19n (4c6f982e) frozen; append-only DECISIONS.md in UTC+2 with clock times; no force-push; no model names in commits/papers.

## 8. Update 2026-11-13 13:49: freeze candidate 3

- `claude/r20-kit` 5bee6b04: all 33 items of REVIEW_FREEZE_1 fixed (table: pipeline/r20/freeze/FIXES_1.md on that branch). Self-tests all PASS (draw test, verdict selftest 62, report builders, sim scorer, completeness, kernel bitwise, exact-input replay, warm-up identity, e2e 1 window x 7 arms, manifest 641 files MATCH). New single-look unseal guard pipeline/r20/r20_unseal.py.
- numba changed to 0.68.1 + llvmlite 0.50.0 on numpy 2.5.3 (no numpy downgrade).
- Before freeze the prereg needs these amendments (FIXES_1.md §2): numba version; the R19-reproduction part of the verdict selftest must be re-run after the fixes; finiteness rule (verdict refuses non-finite registered metrics); cells carry failure rates; no re-arm after an aborted unseal; output name r20_verdict_<run>.json; an all-failed window refuses; simulator missing rows refuse (no imputation); Pensieve weights mismatch = IDENTITY_FAIL, warm-up required; re-play = MISSING or HARNESS < 3 attempts.
- Next when resumed: prereg session amends (V4.2) -> kit copies prereg -> second independent pre-freeze review -> freeze/register/draw.
