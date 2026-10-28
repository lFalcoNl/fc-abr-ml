# CONTINUE HERE (RP9): handover for another Claude session

Written 2026-10-26 ~21:00 UTC. This is the entry point for continuing the work. `CONTINUE_HERE.md` (3 October) is
older background on the project.

(Коротко українською: триває запечатаний тест у реальному плеєрі RP9. Потрібно лише стежити, щоб він працював,
перезапускати після рестарту контейнера і чесно звітувати кожен «look». Нічого не міняти в заблокованих файлах.)

---

## 1. The user's instruction and the rules

**Instruction:** "Work autonomously until ml wins all". The work follows `CLOUD_AUDIT_WIN_PROMPT.md`.

**Integrity rules**, verbatim and binding:
- Never read confirm or sealed splits during Parts A or B.
- Never rerun a sealed look.
- Never change a claim after seeing a result.
- Report failures honestly.
- Never edit locked files, or any file used by an existing sealed result. Check with `python pipeline/lock*.py check`.
- Avoid `pkill -f` and `pgrep -f`. List PIDs first, then kill explicit PIDs (`pipeline/rp9_kill.py` does this
  safely).
- Make long jobs resumable and detached.

**Git:**
- Work and push only on branch `claude/ml-hard-scenarios-t08iad-8shx0j`.
- Commit after every iteration.
- Do not open a PR.
- End commit messages with:
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and
  `Claude-Session: https://claude.ai/code/session_01DahPgEQnBftzWe3ZVzQ8uT`.
  A new session may be given its own attribution lines; use those.

> **Repository moved (2026-10-28, owner's request):** the project now lives in the private repository
> `https://github.com/lFalcoNl/fc-abr-ml`. Its `main` is this branch with its full history; the other branches were
> copied under their own names (the old repository's `main` as `legacy-main`). The tag `prereg4-sealed-test-pass`
> (the session proxy refuses tag pushes) is still only in the old repository, `ghostCODERWEB/fc-abr`, which stays as
> it was and is kept in sync while sessions that started from it are still running.

## 2. Where things stand

| step | result | where |
|---|---|---|
| PREREG9 (simulator, physics v4) | **PASS**: confirm9 288/288, test9 288/288 | `pipeline/PREREG9.md`, `PARTB8_REPORT.md` section 9 |
| Comparator ablation (comparators given the ML's trigger) | r9i 193/288; most of the win is the abandonment rule | report section 9g |
| R10: real-player harness `realplayer9/`, dev pilot | Real abandonment has a cost (queued bytes drain first, median refetch time to first byte 0.65 s). Physics v5 models it (fill 0.5). r9i's real stall-frequency edge over BOLA and RobustMPC is not established. | `LEDGER.jsonl` R10-*, report section 10 |
| R10: candidate r10b (drain-aware rule `abandon10`, v5 stall classifier `stall10`, prices recalibrated under v5) | Under v5: dev6 288, devcheck 288, confirm8 258, test8 267. Real re-pilot: 5 stalled windows vs BOLA 7, RobustMPC 8. | report sections 10c-10d |
| **RP9: sealed real-player test of r10b (RUNNING)** | Look 1 pending | `pipeline/PREREG_RP9.md`, `RP9.lock` (7a0b7c04700c) |

**RP9 in one paragraph:**
- **What:** r10b (seed i mod 5 on window i) against PREREG9's six comparators (TTP-MPC, TTP-MPC6, MPC, RobustMPC,
  BOLA, Pensieve-Puffer), in Chromium over mahimahi.
- **Tests:** Part B's 8 tests against each comparator, 48 in all, every one required.
- **Week:** Puffer 2024-07-01..07, first 3000 windows.
- **Looks:** at 1000, 2000 and 3000 windows, with O'Brien-Fleming nominal levels 0.00068, 0.01609 and 0.04518, and
  non-binding futility (a wrong-side estimate with p > 0.9).
- **Recording:** the gate scores each look, appends it to `pipeline/TEST_LOOKS.jsonl`, and commits and pushes by
  itself.
- **Pace:** about 19 windows an hour on 8 lanes, so about 53, 105 and 158 hours to the three looks.
- **Started:** 2026-10-24 ~19:20 UTC.
- **Look 1 (2026-10-26 22:55 UTC, 1000 windows): CONTINUE, 36 of 48** (second seed CONTINUE; no futility). The 12
  misses are all in the right direction but short of look 1's level of 0.00068: QoE vs TTP-MPC +0.006 (p 0.38) and
  vs TTP-MPC6 +0.032 (p 0.029); the five stall tests vs RobustMPC (p 0.03-0.10); the five vs BOLA (p 0.0015-0.23).
  Look 2 at 2000 windows (level 0.0161) is due around 2026-10-29 ~03:00 UTC.

## 3. Running RP9: check, resume, do not touch

> **FINAL 2026-10-28 14:08 UTC: RP9 FAILED, 47 of 48 at look 3** (second seed FAIL 47/48). The one miss is QoE against
> TTP-MPC (+0.0130, p 0.107; needed < 0.04518). Every stall test passes. The simulator on the same windows passes 48 of
> 48 (not registered). Full result, tables, descriptive checks and every interruption are in `PARTB8_REPORT.md`
> section 10e; the ledger has the entry. RP9 is closed: never rerun a look. Next: section 6 below (a failure).
>
> **Status 2026-10-27 21:35 UTC (session_01N7LgNujEPt2h6HbLCt3xfW): RP9 RUNS ON TEN MACHINES (Amendments 3 and 4).**
>
> **Update 2026-10-28 ~11:00 UTC: look 2 = CONTINUE, 46 of 48. Amendment 5** (`pipeline/AMENDMENT_RP9_5.md`;
> RP9.lock `d013d0c15c80`) moves machine 6's and 7's windows from 2750 and machine 9's from 2500 (160) to machines
> 0,1,2,3,4,5,6,6,0,0 in turn (plan key `moves`; revised: machines 7, 8, 9 declined to switch and run Amendment 4's code
> to its end; their pushed rows of moved windows are set aside by the merge). Each machine switches with
> `setsid nohup sh pipeline/rp9_switch.sh K > /dev/null 2>&1 < /dev/null &` (waits for its next push, then restarts its
> keeper on the new code). After any container restart, a machine just starts its keeper again: the code on the branch
> already has the moves.
>
> **Earlier amendments:**
> - Amendment 1: media rebuilt; archive in `realplayer/media_rp9_archive/`.
> - Amendment 2: the trace writer is streamed.
>
> **Plan:** windows not in `sealed_rp9/rows_switchover.jsonl` (1024 rows) are played by machine `i mod 5`
> (`p9_runs/rp9_shards.json`). `RP9.lock` is `1435d113118b`.
>
> | Machine | Where | Started |
> |---|---|---|
> | 0 | this session's container; also scores looks (`rp9_look_poller.sh`) | 18:59 UTC |
> | 1 | `session_01DiwyE52PpVidWkfSGcQznD` ("RP9 machine 1", Sonnet) | 21:12 UTC |
> | 2 | `session_01DiwyE5e8QR3fPB1DqncX7f` | 21:12 UTC |
> | 3 | `session_01DiwyE5nvVBBCxSCD1tfmPS` | 21:26 UTC |
> | 4 | `session_01DiwyE1jnrMbnV9BZ6zFxQZ` | 21:30 UTC |
> | 5 | `session_01DiwyE4kBWNAzfShYAL4RvZ` (Amendment 4: windows from 2000 only) | 2026-10-28 ~03:15 UTC |
> | 6 | `session_01DiwyE3wvexoetJ3qXU7MRh` | ~03:15 UTC |
> | 7 | `session_01DiwyE4mMT2LJQMKUWFSuVM` (replacement; the first session for 7 stood down, stuck in a broken rebase) | ~06:45 UTC |
> | 8 | `session_01DiwyE3pr1wupnk6d9MgsGn` | ~03:15 UTC |
> | 9 | `session_01DiwyE67zCKzqTTZnZgDWgg` (replacement; the first session for 9 stood down, stuck in a broken rebase) | ~06:45 UTC |
>
> **Amendment 4** (`pipeline/AMENDMENT_RP9_4.md`, 2026-10-28): windows below 2000 stay on machine `i mod 5`; windows
> from 2000 on go to machine `i mod 10`. `RP9.lock` is `584072c07478`. Machines 0-4 restart onto this code after
> their next push.
>
> **Every machine runs:**
> - Chromium 141.0.7390.37 (`chromium-1194`, archived in `realplayer/chromium_1194_archive/`; the newer cloud image
>   ships Chrome 153, which the setup sets aside);
> - mahimahi `f1346c3`;
> - torch 2.14.1, numpy 2.5.3, scipy 1.18.1, itu-p1203 1.11.0 (from its GitHub commit).
>
> **Each machine's own files:**
> - log: `rp9_ops/mK/interruptions.log`;
> - rows pushed every 250 window positions: `sealed_rp9/shards/mK.*`.
>
> **To replace a lost machine K**, start a session on this branch:
> 1. `sh pipeline/rp9_machine_setup.sh`
> 2. `setsid nohup sh pipeline/rp9_machine_keeper.sh K &`
> 3. keep the session awake with a background waiter.
>
> It gets K's pushed rows back by itself.
>
> **Machine 0 after a container restart:** `setsid nohup sh pipeline/rp9_machine_keeper.sh 0 &` and
> `setsid nohup sh pipeline/rp9_look_poller.sh &`.
>
> **Look 2** (2000 windows) is expected around 2026-10-28 10:00-12:00 UTC. It is scored on machine 0 by `gate_rp9.py
> look` once every machine has pushed its windows below 2000.

**Check** (from `/home/user/fc-abr`):
```sh
wc -l < pipeline/p9_runs/sealed_rp9/rows.jsonl           # windows done (do NOT open the rows before a look)
ps -eo args | grep -c "[c]hrome-linux/chrome --headless"  # 8 = all lanes playing
ps -eo args | grep -c "[r]p9_resume.sh"                   # the keeper is alive (count >= 1)
cat pipeline/p9_runs/rp9_ops/interruptions.log            # every (re)start, for the report
grep '"prereg": "RP9"' pipeline/TEST_LOOKS.jsonl          # the logged look and any look results
```

**Resume after a container restart** (processes die, IP forwarding is reset to 0, and `/dev/shm/rp` is wiped; the
harness restages it):
```sh
cd /home/user/fc-abr && setsid nohup sh pipeline/rp9_resume.sh > /dev/null 2>&1 < /dev/null &
```

What `rp9_resume.sh` does:
- It starts the gate (`cd abr_v2 && python ../pipeline/gate_rp9.py run --lanes 8`), with IP forwarding on and stale
  sockets cleared. The log is `pipeline/p9_runs/rp9_ops/gate_run.log`.
- It restarts the gate if the gate dies, if the log shows `a lane process exited`, or if no new window arrives for
  75 minutes.
- The known failure: an intermittent mahimahi start-up hang makes a session time out after 20 min. The lane dies, and
  the gate then stops collecting results while the other lanes keep it alive.
- Completed windows are never replayed. Windows in flight replay from scratch (protocol section 5).
- **Report every interruption.**

**The host must stay otherwise idle** while RP9 runs (protocol: nothing else on the machine). Do no development
compute in the meantime.

**Do not:**
- inspect `rows.jsonl` before a look;
- edit any file in `RP9.lock` (the gate refuses if `lock_rp9.py check` fails);
- rerun a look. The gate skips looks already in `TEST_LOOKS.jsonl`.

**If the container is gone for good:** the run needs this machine's state.
- **Needed:** mahimahi (setuid, built from source), user `rp`, Chromium under `/opt/pw-browsers`, the media in
  `realplayer/media` (not committed; rebuilt by `realplayer/media.py`, and it must match the digest in `RP9.lock`),
  and the Puffer week cache `datasets/puffer/windows6_rp9.npz` (rebuilt by the gate from Puffer's public bucket).
- **Committed:** the rows themselves, `pipeline/p9_runs/sealed_rp9/rows.jsonl`, are committed at each look by the
  gate. Between looks they are excluded from git (`.git/info/exclude`); commit them by hand (`git add -f`) before
  giving up a container.

## 4. What to do at each look

The gate writes `pipeline/p9_runs/sealed_rp9/look{k}.json`, which holds three things:
- the real-player decision at bootstrap seed 9950;
- the second seed, 9951, for reporting;
- the not-registered score of the same windows under the v4 simulator.

It then appends the result to `TEST_LOOKS.jsonl` and commits.

1. Read the decision: `PASS`, `FUTILITY` (look 1 or 2 only), `CONTINUE`, or `FAIL` (look 3).
2. Report it to the user whatever it is: the decision, how many of the 48 tests passed, and which failed, with diff
   and p for each.
3. If the decision is **CONTINUE**, nothing else is needed; the gate goes on to the next look by itself.
4. If the decision is **final** (PASS, FUTILITY or FAIL):
   1. Fill in `RP9_RESULT` in `PARTB8_REPORT.md` section 10e, with the tables and the real-vs-simulated comparison.
   2. Disclose every interruption from `rp9_ops/interruptions.log`.
   3. Add a `LEDGER.jsonl` entry (prereg "RP9").
   4. Commit and push.

If you need a descriptive analysis after a look, `pipeline/r10_v5check.py` and `realplayer9/pilot.py` show the style.
Re-simulating the rows under v5 is fine after the look.

## 5. Key files

- **Protocol and machinery:** `pipeline/PREREG_RP9.md`, `claim_rp9.py`, `gate_rp9.py`, `lock_rp9.py`,
  `test_gate_rp9.py`, `draw_rp9.py` (with `p9_runs/draw_rp9.json`).
- **Candidate:** `pipeline/p10_specs/cand_r10b.json`.
- **Rules and physics:** `abr_v2/src/abr/eval/abandon10.py` (drain-aware rule), `abandon_rt.py` (`Learned10`, the
  real-player port), `physics5.py` (v5).
- **Classifier and runner:** `pipeline/stallnet10.py` (with `p10_models/stall10_s*.pt`), `pipeline/r10.py` (the v5
  development runner).
- **Harness:** `realplayer9/` (`control.py`, `decider.py`, `session.py`, `player.html`, `harness.py`, `play.py`);
  tests in `realplayer9/tests/` (all pass).
- **Run state:** `pipeline/p9_runs/sealed_rp9/` (rows, logs, look files) and `pipeline/p9_runs/rp9_ops/` (interruption
  log, gate log).
- **History:** `pipeline/LEDGER.jsonl` (every iteration, R9-* and R10-*); `pipeline/PARTB8_REPORT.md` (report;
  sections 9 and 10 cover R9, R10 and RP9).

## 6. After RP9

- **If RP9 PASSES:** the ML wins all 48 tests in a real player on a never-read week. Report it in full, with its
  limits: one week, the emulated link, the candidate developed with real-player dev pilots on dev6.
- **If RP9 fails or stops for futility:** report it honestly.
  - R10 found the limit: in calm weeks the ML's stall-frequency edge over the buffer-heavy comparators (BOLA,
    RobustMPC) is about 0.3 points under the real link's abandonment cost.
  - A clairvoyant abandonment removes that gap, so a real improvement needs outage foresight, not tuning.
  - Any new attempt needs a new pre-registration on a new never-read week. The never-read months are listed in
    `draw_rp9.py`: draw9's set minus 2023-05, 2024-06 and now 2024-07.
