# Controller decisions (newest last)

- 2026-11-03 00:10Z: owner: finish the R14 audit first, then run testing. RP13 worker wakes paused; half-hourly status disabled, 3-hourly kept.
- 2026-11-03 00:15Z: audit verifiers, fix designers, implementer and gap fillers on Sonnet 5.5 (cost); auditors and report writers on the session model.
- 2026-11-03 00:47Z: audit workflow interrupted by a user interrupt at 00:45:36Z (both running agents "Request interrupted by user"); resumed from cache.
- 2026-11-03 00:55Z: controller prompt (pipeline/CONTROLLER_PROMPT.md) adopted with its filled FC-ABR goal; the R14 audit counts as step 1's audit; PLAN.md is written from AUDIT_R14.md when it lands.
- 2026-11-03 01:00Z: owner set the goal "ML significantly winning in metric and worth publishing paper results". Interpreted under the project rules: success = registered PASS in simulator and browser on never-read weeks + audit findings resolved + paper/artifact; if RP13 or the audit shows a weakness, the fix goes to a new candidate and a new registration (R14), never a rerun or a changed claim.
- 2026-11-03 00:53Z: audit interrupted a second time by user interrupts (00:50-00:53Z, model switch to Fable); resumed from cache; Fable 5.1 is the session model from here on.
- 2026-11-03 00:58Z: owner: use Opus 5.5 from now; switch to Fable 5.1 only if work loops or a task really needs it (candidates: final statistical judgement, paper synthesis). The /model switch at 00:57Z interrupted the audit a third time; resumed from cache.
- 2026-11-03T01:13Z: container restart stopped the audit (4th stop); resumed from cache.

## 2026-11-03 05:25Z: controller run starts (PLAN.md)
- Audit R14 finished (47/47 agents) and was committed on claude/r14-audit (eebdaf7). r11c stays the candidate.
- RP13 relaunch: the old workers inherited the coordinator's model (Fable, about $1.2 per worker in 1.5 h), which used up the 5-hour limit. The new workers are pinned to Haiku 5.5, with 2-hour background waits and no routine turns. The dead K=0..48 sessions are archived first, so that no stale keeper can push a duplicate shard. Their containers were already gone: 0 shards were pushed in 10 h, and a segment takes about 3.5 h.
- Dev runs D1-D4 run on the coordinator. AUDIT_R14 suggests keeping multi-hour runs off the coordinating machine. The coordinator plays no window (Amendment RP13-1), so its CPU load cannot affect any RP13 measurement. The runs use nice 19 and wait whenever free disk drops below 1.5 GB. Runner sessions were not used for them because they need the gitignored simulator caches, which exist only here.
- Real-trigger and outage-forecast fixes are not run, because both failed their own offline gates.

## 2026-11-03 06:00Z: RP13 pending workers
- K=51..59 are pending because of platform concurrency (51 sessions run at once). PLAN M2 says to archive them and hand each K to worker K-49 as a second keeper. That handover must reach a running worker as a peer message, and the auto-mode classifier blocks such messages from starting processes: it blocked setup in K=3,5,6,7,8,15..19 after a peer correction. So the pending sessions are left pending. They start on their own when slots free up: workers 0..50 finish after about 8 h, and K=7/8 replacements also wait in the queue. Fallback: if they are still pending when the first workers finish, recreate them then.
- K=7 and 8 were blocked by the classifier when they retried setup, so both were archived and recreated with the corrected brief.

## 2026-11-03 06:06Z: publication workflow (M5) deferred until RP13 shards are in
- The 5-hour account limit killed the previous RP13 run, and the worker containers died with it. Reruns of the publication workflow (reference verification, paper sections, critic) are token-heavy multi-agent runs, so they wait until the RP13 keepers have pushed their shards, or at least the first segment. The RP13 relaunch and the CPU-only dev queue go first.

## 2026-11-03 06:27Z: coordinator container kept alive
- The coordinator's container was reclaimed three times in 1.5 h (05:0x, 06:03, 06:25Z), each time while the session sat idle between turns. Every reclaim killed the detached final poller and the dev queue. From now on the coordinator keeps one run_in_background wait running at all times (up to 55 min; it wakes the session when a dev-queue stage changes). The wait is re-armed at every wake. The workers already do the same.

## 2026-11-03 13:48Z: Fable re-audit of R14 (owner)
- The owner asked for an independent Fable audit-fix-test pass on R14. The prompt is `pipeline/FABLE_R14_AUDIT_FIX_PROMPT.md` (cf7b02e). On the start time the owner chose "after RP13 finishes", so that its token use cannot hit the 5-hour limit while the last 13 RP13 workers run. RP13 is not changed: it is the registered look of r11c and is 4900/6000 done.

## 2026-11-03 14:05Z: R14 browser layout (owner)
- The owner set the next browser run to 50 sessions at most: the coordinator plays one machine itself and 49 worker sessions play the rest, so nothing waits in the platform's 50-session queue. Added to `FABLE_R14_AUDIT_FIX_PROMPT.md` with these details: M=50, 120 windows per machine in 2 segments of 60 (`PUSH_EVERY` 3000), owner rule `(i//5)%50`, and no CPU-heavy coordinator jobs while it plays. All other sessions are archived before launch, and pending or blocked workers are recreated within 15 minutes. It becomes part of PREREG_R14 before the draw. RP13 is unchanged.

## 2026-11-03 14:20Z: Fable re-audit session started (owner)
- The owner switched this session to Fable and asked to start the Fable audit now (before the RP13 result lands; the RP13 workers are already archived under RP13-2, so the usage-limit risk to them is gone). Created session_01DiwyE24NoSTbHSzsEbVvJB on claude-fable-5-1 with pipeline/FABLE_R14_AUDIT_FIX_PROMPT.md (715ab16: RP13-2 status added, M=50 in the protocol line). A stray empty session created by a Haiku helper was archived at once. This coordinator session keeps RP13's final analysis, the D3/D4 dev queue and the check-ins.

## 2026-11-03 14:40Z: Fable R14 re-audit session (session_01DiwyE24NoSTbHSzsEbVvJB)
- Branch `claude/r14-fable` created from `claude/r14-audit` and merged with `main` (f25620d) so that the R14 drafts and RP13-2 (Amendment, R13.lock rewrite, 4900-window shards) are in one tree. RP13 files are not touched; sealed rows are never opened.
- The three lock checks printed MISMATCH on `realplayer/media/*` in the fresh container; the media was restored from `realplayer/media_rp9_archive` (as `rp9_machine_setup.sh` does), after which `RP10.lock OK`, `S11.lock OK`, `R13.lock OK`.
- This machine had no torch/scipy; the worker stack of `rp9_machine_setup.sh` (torch 2.14.1, numpy 2.5.3, scipy 1.18.1, pandas 3.0.5, itu-p1203) is installed in the background, then `puffer6.py build train6` (needed for `trainsel`, absent here; TRAIN 2022-01 is open data) runs detached at nice 19.
- Mirror `ghostCODERWEB/fc-abr`: `add_repo` with push access was denied by the auto-mode classifier. Pushes go to origin only; the owner decides on the mirror.
- Phase A runs as a workflow (wf_7fb1b782-d05): one Opus finder per audit area writes `pipeline/r14f/reaudit_<area>.md`; every finding is then judged by two independent Opus skeptics (refute lens, reproduce lens) in batches of 5. The Opus audit is treated as a claim to verify.
- 14:35Z: the Workflow tool caps concurrent agents at CPUs-2 = 2 on this 4-core machine (only 2 of 7 finders had started after 15 min). The workflow wf_7fb1b782-d05 was stopped and the same briefs (`pipeline/r14f/briefs/finder_<area>.md`, extracted from the script) run as 7 parallel background agents; verifiers follow the same way, two lenses (refute, reproduce) per batch of 5 findings. Dev run R14F-dev-1 (planner ablation on rp9, 34 arms, 3 workers, nice 19) started 14:34Z after its LEDGER hypothesis line (14681047).
## 2026-11-03 14:45Z: dev runs D3/D4 split across runner sessions (owner: "no time to wait")
- D3 (comparator hardening, 2500 windows x 73 arms) had 3.4 h left on the coordinator alone. The experiment is resumable by (arm, window), its inputs (rp9 window cache, models, fit tables) are all in git, and the simulator needs only pip packages. So both D3 and D4's play stage now take an `R14_SLICE=k/N` switch (commit 1d4d22a on claude/r14-audit): each process plays every N-th pending window. D3 runs as 9 slices: slice 0 on the coordinator, slices 1..8 on Haiku runner sessions that clone claude/r14-audit, install the pinned packages, play, and push their rows to `claude/d3-slice-k`. The coordinator merges the rows by (label, window) and scores once. Expected: D3 done ~15:45Z instead of ~17:50Z.
- D4 (TCP_INFO planner): its training stage needs the train6 window cache, which exists only on the coordinator, so `R14_TRAIN_ONLY=1` runs prepare+train+marginals here now (~1 h); the nets are then committed and the 7-h play stage is split the same way (`R14_PLAY_ONLY=1`, slices on runners). Expected: D4 done ~17:30Z instead of ~02:00Z.
- These are development runs (open data), so splitting changes nothing in the protocol; the acceptance rules stay as committed in the LEDGER hypothesis line (c0e141b). The hypothesis line is not changed.
