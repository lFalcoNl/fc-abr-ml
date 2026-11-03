# T4 speed-ups to build now (owner, 20:34Z): committed window cache + pre-setup worker brief

Read pipeline/r14f/briefs/resume/COMMON_R.md first. Tag: t4speed. Files: pipeline/gate_r14.py (new subcommand only), pipeline/RP14_WORKER.md,
pipeline/keeper_r14.sh, pipeline/rp14_machine_setup.sh, pipeline/launch_checklist_r14.md, pipeline/lock_r14.py (only if the new
cache path must be covered/excluded), tests under pipeline/test_*.py / realplayer14/tests. Do not commit. No sealed data; DRAFT stays.

Goal 1: after the draw, the R14 week's window cache (today each worker builds `windows6_rp14.npz` itself, ~1 h; find where:
gate_r14.py / from_findings14 / the realplayer14 harness, cite file:line) is built ONCE by the coordinator and COMMITTED
(size? if > 50 MB, git-lfs is not available: split or compress; check what R13 did with its week tables), so workers skip the build.
Add `gate_r14.py build-cache` (coordinator, after `draw_r14.py`, before the launch line) that builds, hashes (sha256 recorded in
the LAUNCH/lock record) and writes the cache; workers verify the hash at setup and refuse to build. Self-test with a tiny fake week.
Goal 2: RP14_WORKER.md rewritten so that 49 Haiku workers can be CREATED and run `rp14_machine_setup.sh` (pip, chromium pin check,
mahimahi, rp user, media restore; NO test data, no draw tables, no R14.lock) while the freeze is pending, then wait (one
run_in_background wait, 2 h, re-armed) for the coordinator's "LAUNCH <sha>" message, then pull, verify (lock, cache hash, HEAD
== LAUNCH) and start the keeper. Keep the owner's layout (M=50, owner(i)=(i//5)%50, 2 segments of 60, PUSH_EVERY 3000, 8 lanes,
batches of 10, recreate pending within 15 min). Make the brief short and mechanical (Haiku executes it). Keep the keeper's existing
checks (fix_review_phaseB.md H1-H3) intact; the pre-setup must not pre-empt any of them.
Goal 3: a dry run of the whole worker path on this machine: setup -> wait -> fake LAUNCH -> keeper preflight (no Chromium play,
the gate self-test mode), recorded in pipeline/r14f/TESTS.md as a new section "T4 pre-setup dry run".
Report: file:line of every change, the cache size and time, the dry-run output, what remains open.
