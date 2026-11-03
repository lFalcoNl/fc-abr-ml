# Verify "7. Operations" (lens: refute), 2026-11-03 ~01:40Z

Method: opened the cited files/lines, re-ran the cited commands on the coordinator (main checkout read-only, HEAD 1db849d),
read worker 0's transcript (list_events, saved tool-result file; only counted/quoted turn metadata), listed sessions.

## operations-1 (usage limit; worker sessions burn capacity) -> HOLDS, high (kept)
Confirmed: list_sessions shows workers 0-48 IDLE/FAILED, updated_at 20:15:01Z (w32) .. 21:01:23Z (w23); 49-59 ARCHIVED.
Worker 0 transcript: 20:40:12Z two `worker_restart` task notifications ("Wait 55 minutes before next status check"), then
20:40:13Z `api_error usage_limit_reached`, `rateLimitType five_hour`, `resetsAt 1793664000`, text "You've hit your 5-hour limit".
Worker 0 modelUsage (model claude-fable-5-1): cacheReadInputTokens 1,557,849 / costUSD 1.2420 at the 20:01:07Z result
(4 turns), 1,638,384 / 1.268 final. 49 x ~1.25 USD ~ 60 USD of Fable re-reads in ~2 h: the periodic 55-minute status turns are real spend.
`git ls-tree -r origin/main | grep -c sealed_rp13` -> 0 (fetched at 01:30Z); `git ls-remote origin` shows no other branch with RP13 shards.
Timing: RP10 shard commits (git log --grep "RP10 machine 6") are ~96 min apart for 25 windows (4 rounds, ~24 min each), so
RP13's 50-window first segment (7 rounds) is due ~3 h after play starts (~19:05-19:15Z) = ~22:10-23:30Z; at 00:35Z/01:30Z a push is >1-3 h overdue.
Counter-evidence considered: (a) keepers are detached (rp13_machine_keeper.sh:11 setsid nohup) so the limit alone does not stop them; only
a container restart does; STATE.json "keeper state on their containers unknown" - the auditor's "keeper dead" is an inference, not verified.
(b) The same account also ran the coordinator (Opus), the audit workflow and the publication workflow (STATE.json: publication workflow
"failed on the usage limit"), so "worker sessions burn the capacity" is the dominant, not proven sole, cause. (c) Since 00:10Z the zero progress
is also by owner decision (DECISIONS.md 00:10Z: RP13 worker wakes paused until the audit finishes); before 00:10Z it is not.
(d) LEDGER R13-ops-1 + coordinator.log:3-4 already record the never-started sessions and the 5-hour stop, but nothing records the design cause. Not handled.
RP13_WORKER.md:14-17 verified: session is the restart path after a container restart.

## operations-2 (one failed session kills 8 lanes) -> HOLDS, re-rated medium
Verified: realplayer13/play.py:51-52 run_session with no try; :64-73 raises "a lane process exited with N"; harness.py run_session raises on
no result / player error (lines ~214-221); gate_r13.py:325-329 no retry around play(); keeper restarts. All 8 "Failed to fetch" stacks in the repo
(rp9_ops/m0 gate_run.log:237,3570; rp10_ops/m0 gate_run.log:481,1665,5750; realplayer11/runs/r10b_extra.log:37, r10b_extra2.log:39,106) end in
`player.html:118:44` (init.mp4 fetch loop, lines 117-118 identical in realplayer11 and 13) -> class A confirmed (also in RP9, not only RP10).
Class B: grep TimeoutExpired in rp10_ops/m0/gate_run.log -> 7 (lines 3612,3842,3868,3894,3920,3946,6018); start blocks
(07:46:41, 09:26:51, 18:45:48) each follow a container-restart note (interruptions.log:10,13,17) with rows unchanged (224/233/358) for 36-38 min. Confirmed.
Counter: the 16:26 restart (interruptions.log:6) was followed by a normal shard (lines 27-497, no timeout), so "every first shard after a restart" is 3 of 4 played
restarts (the 4th was a week build); the auditor's 7/7 statement itself is right.
Counts re-derived from interruptions.log: lane failure 5,5,1,1,4,1,5,5,5,0 = 32; shard-not-running 3; no-new-window 3; 78 lines. Match PARTB8_REPORT.md:1023-1026.
Overstatements: (1) "high": measured cost on m0 is ~3 x 37 min = 1.85 h of ~32.5 h (14:17 Oct 29 - 22:51 Oct 30) = ~6%, plus in-flight loss; no metric affected
(the report already says "Every one lost only the windows in flight", PARTB8_REPORT.md:1031). (2) "the lost time drove the 60-session layout" is not supported:
AMENDMENT_RP13_1.md section 3 gives the owner's speed requirement and the first-launch limit kill as the reason, not lane failures. Retry-per-window fix is sound and protocol-neutral.

## operations-3 (segment barrier) -> HOLDS, re-rated low; RP10 numbers in the finding are wrong
RP13: gate_r13.py:56-57 MACHINES 60 / PUSH_EVERY 3000, :325 loop, play.py:117-118 join -> 50 windows on 8 lanes = 6 full rounds + 2 windows; 7/6.25 = +12% wall-clock,
~19 min/segment, ~38 min/worker. Correct. Already listed as known in AUDIT_PROMPT_R14.md section 2 ("segment tails idling 7 of 8 lanes").
Wrong: finding says RP10 segment = 500/10 = 50 and "12 segments x 19 min = 3.8 h". gate_rp10.py:49 `PUSH_EVERY = 250` -> 25 windows/machine (3 rounds + 1 window), 24 segments
(commit titles "its windows below 250/500/750"). The RP10 loss is larger per segment (4 rounds vs 3.125, +28%), but RP10 stopped at look 2, so ~3.8 h is not derivable.
The 500/50 pair is RP13's pre-amendment setting. Window duration under a dynamic job queue means the loss is below the 1-round worst case (not quantified).

## operations-4 (profile leak, disk) -> HOLDS (leak real), re-rated low
Re-ran: `ls -d /tmp/rp_profile_* | wc -l` 181; by mtime day 60/45/20/42/14 (Oct 27-31); `du -shc` 1.2G; `df -h /` 252G 36G 4.0G 90%. session.py:101 mkdtemp, :116 rmtree in finally
(skipped under SIGTERM default / SIGKILL); rp13_kill.py MARKS includes realplayer13/session.py with SIGTERM then SIGKILL. 14 profiles on Oct 31 match RP13's stopped shard (3 starts x lanes).
Counter-evidence on impact: the coordinator plays nothing in RP13 (AMENDMENT section 1), so no new leaks there; the 1.2 GB is static and removable. RP10 shards total 112,125,277 bytes
(20 files, `git ls-tree -l -r origin/main .../sealed_rp10/shards`, sizes only) - RP13 will be a few hundred MB at most (not verified; sealed). Worker 0 reported 18 GB free.
The larger consumer is .git: 3.8G, 8307 loose objects 3.07 GiB (`git count-objects -vH`), which a gc would shrink. PARTB8_REPORT.md:1035-1036 "were deleted" vs present again: confirmed discrepancy
(possible snapshot restore; not verified). A full disk on the coordinator is unlikely in the remaining run.

## operations-5 (failure classes not in committed logs) -> DOES NOT HOLD as stated, low
Facts true: rp13_machine_keeper.sh:58 labels every lane death "lane failure"; .git/info/exclude excludes rp13_ops/m*/gate_run.log and rp10_ops/m*/gate_run.log.
But the impact is overstated: PARTB8_REPORT.md:1028-1029 already restricts the sub-class statement ("The failures inspected (machines 0, 1, 3, 7 and 8)"), and the
interruption accounting required by AMENDMENT_RP13_1.md (last bullet, "as for RP10") is by the keeper's categories (lane failure / shard not running / no new window / container restart / keeper start),
all reproducible from the committed interruptions.log (counts above). Sub-class counts are a nicety, not a reproducibility gap. The cited line "AMENDMENT_RP13_1.md:69" is the last bullet of section 5.

## operations-6 (no Chromium check after restart) -> HOLDS (gap real), re-rated low
Verified: no sha256/mm-delay/id check in rp13_machine_keeper.sh, RP13_WORKER.md step 5, or a restore script (only pipeline/rp10_m0_restore.sh:11-12); harness.py:123-124 stage() copies /opt chromium
unhashed. sha256sum of /opt/pw-browsers/chromium-1194/chrome-linux/chrome = 85918a99...a1a95 = rp9_machine_setup.sh:40 (checked now). /var/lib/ccr-ca-store/log last line
"programs: overwritten .../chrome" (marker programs.c31f6e89a142 dated Oct 27 22:29); pid 85 ca-store shell is alive (started 01:12:56, i.e. the latest restart, not 00:00Z) and its command
tests that marker first (skip branch).
Counter-evidence: rp13_machine_setup.sh -> rp9_machine_setup.sh:40-45 runs the sha256 check, the `cmp -s` RAM-copy check and `--version` on every worker at setup (set -e), so a worker whose Chromium was altered
before setup fails there. The alteration class is already disclosed (PARTB8_REPORT.md:1007; chromium_restored.txt: 607 bytes, three root-store public keys, "the player loads its pages and media over plain HTTP, which no root
certificate is used for"), so it would not be "undisclosed" nor plausibly move a metric. The trigger needs a new platform policy version (marker name changes) after setup - speculative. Cheap hardening still worthwhile.

## operations-7 (m0 shared path, silent poller failure) -> DOES NOT HOLD, low
rp13_final_poller.sh:16 runs `git pull -q --rebase --autostash` inside a subshell redirected `>> "$LOG" 2>&1` (final_poller.log), so a failing pull is logged, not silent; :17 final also logged.
The stop line (:20) is appended to m0/interruptions.log only once, after the final analysis (loop :13 exited, no later pull), so it cannot break a poller cycle. gate_r13.py:324,331-332 commits m0/interruptions.log
from worker 0 (true); AMENDMENT section 5 says the coordinator never changes that file again, which :20 contradicts at the very end (cosmetic inconsistency). `git status --short` in the main checkout is empty (HEAD 1db849d).
coordinator.log committed by hand (d3f38cc, b2deb4c, f1c3c35) is the coordinator's own log, not a failure mode. Missing: the pull's exit status is not recorded (true but minor).
