# R14F re-audit: leakage and integrity

Date: 2026-11-03. Branch `claude/r14-fable` (HEAD 14681047). Reviewer: independent re-audit of Opus findings leakage-1..6
plus new findings. No sealed/registered row was opened. Only this file was written (plus scratch under
`/tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/leakage/`).

## Commands run (all short, read-only on the repo)

```
python3 pipeline/lock_rp10.py check; lock_s11.py check; lock_r13.py check      -> RP10.lock OK / S11.lock OK / R13.lock OK
python3 -B pipeline/r14/import_graph.py pipeline/r14/gate_r14.py --repo /home/user/fc-abr-ml [--json scratch/graph.json]
python3 -B pipeline/r14/lock_r14.py status
cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml python3 -B ../pipeline/r14/draw_r14.py --list-excluded
cd abr_v2 && python3 -B ../pipeline/r14/gate_r14.py protocol
python3 -c '... gate_r14.protocol_problems(50, 3000, 6000) ...'
python3 -c '... from_findings14.check_gate_vs_look(<synthetic look/amendment>) ...'
python3 -c '... from_findings14.seed_coverage / owner14 for M=50 ...'
python3 -c '... from_findings14.open_looks(TEST_LOOKS.jsonl) ...'
python3 -c '... lock_rp9.media_digest() vs realplayer/media/* in R13/S11/RP10/RP9.lock ...'
python3 -c '... cand13.specs("r11c") model paths ...'
cd abr_v2 && PYTHONPATH=../pipeline python3 ../pipeline/r14/gate_r14.py --self-test   -> gate_r14 self-test OK
python3 ../pipeline/r14/lock_r14.py --self-test                                    -> lock_r14 self-test OK
cd pipeline/r14 && python3 claim14.py --self-test                                  -> claim14 self-test OK
cd pipeline/r14 && pytest -q test_from_findings14.py                               -> 5 failed, 10 passed (hard-coded /home/user/fc-abr)
git show --stat 829b5bc; git log ... -- <files>; cat .git/shallow; git fetch -q origin main (metadata only)
```

## Summary

| id | status | R14 severity |
|---|---|---|
| leakage-1 stale clone / no forced pull | still_true | medium |
| leakage-2 locks miss runtime modules + size table | still_true | medium |
| leakage-3 gate does not bind lock hash / constants | fixed (draft) with a hole (F-leakage-1) | low |
| leakage-4 one ML seed per machine | fixed (draft) | low |
| leakage-5 abandoned S11 look executable | needs_registration | low |
| leakage-6 brief names abandon10 | fixed (in R14 docs) | low |
| F-leakage-1 amendment check accepts stale in-memory constants | new, still_true | medium |
| F-leakage-2 gate refuses the owner's M=50 layout | new, still_true | high |
| F-leakage-3 R14.lock can never be written (unprunable dynamic import) | new, still_true | medium |
| F-leakage-4 graph resolves the harness to realplayer9 | new, still_true | medium |
| F-leakage-5 worker ops scripts not locked | new, still_true | low |
| F-leakage-6 third-party runtime (P.1203 lib, torch, numpy, Chrome) unlocked | new, needs_registration | medium |
| F-leakage-7 R13.lock inside R14.lock; RP13 final still pending | new, needs_registration | medium |
| F-leakage-8 shallow clone: pre-2026-10-30 history claims not re-derivable | new, still_true | low |

## Existing findings

### leakage-1: stale clone can play under an old gate; nothing scripted forces the pull — still_true, medium
Evidence: `grep -c pull pipeline/r14/keeper_r14.sh` -> `0` (only `git fetch` every FETCH_EVERY ticks, keeper_r14.sh:197);
the pull + `HEAD == LAUNCH` check is a manual step (`RP14_WORKER.md:25-27`). `gate_r14.py:83-84` `MACHINES`/`PUSH_EVERY` are
module constants read at import; `cmd_shard` pulls (`:460` `_pull()`) only after import, so a pulled amendment does not
change the running process's owner rule. The new `_verify_look` does not catch this (see F-leakage-1). Merge-time
`_foreign` (`gate_r14.py:428-431`, `merged_rows`) still makes it loud at `final`, not a bias.
Recommendation: keeper pulls and checks `git rev-parse HEAD` == LAUNCH before every `shard` start; the gate records
`sha256(__file__)` at import and re-execs itself (or refuses) if the file changed after `_pull()`.

### leakage-2: lock chain misses runtime modules and the segment-size table — still_true, medium
Evidence: `lock_r14.py status` -> `open TODO markers: 5`, `files to lock: 207; listed but missing: 1 ['pipeline/PREREG_R14.md']`,
`import-graph test on the files to lock: FAIL (24 problems)`: 23 not covered (abr `__init__`s, `data/chunk_sizes.py`,
`data/traces.py`, `data/real_traces.py`, `data/scenarios.py`, `eval/abandon13.py`, `features/{__init__,pipeline,schema}.py`,
`policy/{conformal,lcb,lookahead,rcabr13,rcabr8,riskctl}.py`, `training/__init__.py`, and R14's own
`pipeline/r14/from_findings14.py`, `dry_compare_r14.py`, `gate_r14_selftest.py`, `realplayer14/control.py`) + 1 dynamic import.
`gate_r14.py:69` says from_findings14 is "locked with the gate: lock_r14 NEW", but `lock_r14.py:55-63` NEW does not list it.
The size table: `import_graph` lists `_work/scopus/pensieve/video_sizes.json <- abr_v2/src/abr/data/chunk_sizes.py:29`
as "information only"; `grep -c video_sizes pipeline/*.lock lock_r14.py` -> 0 everywhere; `lock_r14.graph_test` never passes
`--data`, so the table stays unenforced. Browser manifest is fine: `realplayer/media/manifest.json` sits under the
gitignored `realplayer/media/` (.gitignore:192) and is covered by `media_digest()` (lock_rp9.py:45-50, rglob);
recomputed `80af4d2a...` equals `realplayer/media/*` in RP9/RP10/S11/R13.lock (import_graph's "unlocked" line for it is a
false positive). Positive: `lock_r14 write` refuses while uncovered (self-test scenario 2), so the gap is now loud.
Recommendation: add the 23 files (or the whole `abr_v2/src/abr` tree) and `video_sizes.json` to NEW/CANDIDATE_FILES; run
the graph test with data references counted; fix the `gate_r14.py:69` comment.

### leakage-3: gate does not bind the look's lock hash / constants — fixed (draft), low
Evidence: `gate_r14.py:191-204` `_verify_look` -> `ff.check_gate_vs_look(look, looks[idx+1:], lock_sha256=_sha(LOCK),
consts=_consts(kind))` (from_findings14.py:395-408), run before every segment (`gate_r14.py:461`); `_log` writes
lock/machines/push_every/order_seed/windows (`:275-279`). gate self-test: `gate_r14 self-test OK`, including "a lock
rewritten after the look is refused". For the record (RP13, unchanged): TEST_LOOKS.jsonl:40 rp13 `lock_sha256 26778c77...`,
`machines 10` vs `sha256sum pipeline/R13.lock` -> `5906ef80...` after Amendment RP13-2 (829b5bc), never compared by gate_r13.
Residual: F-leakage-1. Recommendation: fix F-leakage-1, keep the binding.

### leakage-4: one ML seed per machine — fixed (draft), low
Evidence: `gate_r14.py:378-379` `owner = ff.owner14(i, MACHINES, 5)` = `(i // 5) % M`; computed for the owner's M=50:
all 50 machines see all 5 seeds; each 3000-window segment gives every machine 60 windows, every (machine, seed) cell 12
(min = max). Recommendation: none beyond registering owner14 (and fixing F-leakage-2 so M=50 is accepted).

### leakage-5: abandoned S11 look still executable — needs_registration, low
Evidence: `gate_s11.py:66-70` refuses only without a logged look or with an S11 `result`; TEST_LOOKS.jsonl has 40 lines,
only `:35` mentions S11 (logged), no result/abandoned line; `from_findings14.open_looks(TEST_LOOKS)` -> `['s11', 'rp13']`;
`lock_s11.py check` -> `S11.lock OK` (gate_s11 is locked and cannot be edited). R14's own looks are closed by a LEDGER/
TEST_LOOKS `abandoned` event (`gate_r14.py:157-172`, `check_looks14`). The draw excludes 2024-08 (`draw_r14 --list-excluded`:
"2024-08 ... LEDGER.jsonl:382 abandoned PREREG_S11"). Recommendation: PREREG_R14 states S11 is closed (burned week, gate_s11
must never run) and adds an S11 `abandoned` line to TEST_LOOKS with the coordinator; note gate_s11 still ignores it.

### leakage-6: brief names `abandon10_s*.pt` as the trigger — fixed (in R14 docs), low
Evidence: `cand13.specs("r11c")` model paths -> `p9_models/abandon9c_s0..4.pt`, `p10_models/stall10_s0..4.pt`,
`p8_models/rc8_g8c_s0..4.pt`, `p8_models/ttp8_parity_s5..9.npz`; the abandon9c and stall10 files are in R13.lock.
`pipeline/r14/PREREG_R14.md:45` and `pipeline/PIPELINE_R14.md:19` name abandon9c correctly; only the historical
`pipeline/AUDIT_PROMPT_R14.md:24` still says abandon10. Recommendation: none; CANDIDATE_FILES at freeze must take its list
from the spec, not from the brief.

## New findings

### F-leakage-1: `check_gate_vs_look` accepts a gate whose in-memory constants are the OLD ones after a constant amendment — medium
Evidence (synthetic call, scratch): look `{lock OLD, machines 12, push_every 600}`, amendment `{lock NEW, machines 50,
push_every 3000}`, gate passing `lock_sha256=NEW, consts={machines 12, push_every 600, ...}` -> `stale old-constant process
ACCEPTED`. Cause (from_findings14.py:399-406): `bad` only lists constants differing from the LOOK; with old constants it is
empty, so any amendment naming the current lock passes `all(...)` over an empty dict. The gate self-test enshrines it
(`gate_r14_selftest.py:146-147` "back at the logged constants the earlier lock amendment suffices"). This is exactly the
leakage-1 state (old module constants, new lock on disk after `_pull()`). Also: a look missing a constant key passes
(`{lock L}` with consts `{machines 99}` -> `ACCEPTED`, because of `if k in look`).
Recommendation: effective constants = the latest committed amendment's values for every key it names (else the look's);
refuse unless the gate's constants equal them; refuse if the look lacks any key of `_consts(kind)`; replace self-test line 147.

### F-leakage-2: the R14 gate refuses the owner's browser layout (M=50, 60-window segments, PUSH_EVERY 3000) — high
Evidence: `gate_r14.py protocol` -> `{"machines": 12, "push_every": 600, ..., "problems": []}` (TODO(D10) values);
`protocol_problems(50, 3000, 6000)` -> `['MACHINES 50 does not divide 120 ...', 'PUSH_EVERY 3000 != 50 x MACHINES (2500) ...']`;
`(50, 2500, 6000)` -> also refused (`RP_WINDOWS 6000 is not a multiple of PUSH_EVERY 2500`). Cause: `SEGMENT = 50`
hard-coded (`gate_r14.py:93`) and the rule `120 % m` (`:111`), which is not needed: with owner14 a segment is balanced when
PUSH_EVERY is a multiple of 5*M (M=50, 3000: 60 per machine, 12 per machine-seed, computed). `log-rp` and every sealed
command refuse (`:534-535`, `:183-184`). `RP14_WORKER.md:26-27`/`launch_checklist_r14.md:15` assume M=10/12 timing.
Loud, but the launch as planned cannot start, and a hurried edit would change locked code after the lock.
Recommendation: before the freeze set MACHINES=50, PUSH_EVERY=3000, SEGMENT=60 (or derive SEGMENT=PUSH_EVERY/M) and
replace the "M divides 120" rule by "PUSH_EVERY % (5*M) == 0 and RP_WINDOWS % PUSH_EVERY == 0"; register D10 = this.

### F-leakage-3: R14.lock can never be written as designed (an unprunable dynamic import in the walk itself) — medium
Evidence: `lock_r14.py status` problem 24: `unresolved dynamic import: pipeline/r14/import_graph.py:401: importlib.import_module(name)`.
import_graph.py is reachable (`pipeline/r14/import_graph.py <- pipeline/r14/lock_r14.py:40`, lock_r14 reached through the
`LOCKS` string at gate_r14.py:87-88); `graph_test` uses `strict_dynamic=True` (lock_r14.py:134); dynamic calls are appended
to `g.dynamic` (import_graph.py:315-322) before the PRUNE test (`:324`), and `check_graph` adds all of `g.dynamic` to `bad`
(`:482-483`), so no PRUNE entry can clear it. Recommendation: allow a declared, justified dynamic-import exemption
(file:line) in lock_r14, or make import_graph's import constant-free; re-run `status` to 0 problems before the freeze.

### F-leakage-4: the walk resolves the gate's harness imports to realplayer9, not realplayer14 — medium
Evidence: `gate_r14.py:92` `HARNESS = REPO / "realplayer14"` -> `ls realplayer14`: "No such file"; the harness lives at
`pipeline/r14/realplayer14/`; lock_r14 `HARNESS = "TODO:realplayer14"`. Search roots (6) contain `realplayer9` (from
gate_rp9.py:142) but no realplayer14; graph.json `reachable` contains `realplayer9/play.py`, `realplayer9/control.py`,
`session.py`, `server.py`, `harness.py`, `decider.py` (all RP9-locked), so `from play import play` (`:456`) and
`from control import COMPARATORS` (`:408`) look "covered" by the wrong files; only `realplayer14/control.py` is found (via
gate_r14_selftest.py:257-263). `pilot14.py:24` defaults ROOT to `/home/user/fc-abr`. Recommendation: settle one harness path
at freeze (gate HARNESS, lock HARNESS, actual directory), add it as an EXTRA_ROOT/explicit search root, and require
`ambiguous` (two `play.py`) to be empty; lock the whole harness dir (rglob) as planned.

### F-leakage-5: worker-side operational scripts are not in any lock — low
Evidence: R13.lock keys ending in .sh/keeper/setup/poller/kill: only `realplayer13/kill13.py`. lock_r14 NEW omits
`keeper_r14.sh`, `rp14_machine_setup.sh`, `rp14_final_poller.sh`, `rp14_kill.py`, `RP14_WORKER.md`; import_graph lists
`pipeline/r14/keeper_r14.sh` and `rp14_final_poller.sh` only as unlocked data refs (from gate_r14_selftest.py:225). They
decide restarts, what is committed and when `final` is detected. Recommendation: add them to NEW.

### F-leakage-6: third-party runtime is unpinned and unhashed (P.1203 library, torch, numpy, Chrome) — medium
Evidence: `python3 -c "import itu_p1203"` -> `/usr/local/lib/python3.13/site-packages/itu_p1203/__init__.py 1.11.0`
(used by from_findings14.py:345 and abr/eval/extra_metrics.py for the registered P.1203 test); torch here is `2.14.1+cu130`,
installed in this session; `git grep` finds no pin of itu_p1203 in any requirements/toml and no `pip freeze` record in
pipeline/; Chrome is passed by path (`realplayer14/session.py:118,142`). 50 independently provisioned machines may differ.
Recommendation: PREREG_R14 pins versions; each shard commit records `pip freeze` sha256, `chrome --version`, python
version; the gate refuses at `final` if shards differ from the registered environment.

### F-leakage-7: R14 locks R13.lock and the R13 chain while RP13's final is still pending — medium
Evidence: lock_r14 `real_cfg()` uses `lock_r13.files` as base and NEW lists `pipeline/R13.lock`; gate LOCKS runs
`lock_r13.py check`. Amendment RP13-2 (829b5bc) already rewrote R13.lock (-> `5906ef80...`, LEDGER lock event) and changed
`gate_r13.py`/`claim13.py`; `git show origin/main:pipeline/TEST_LOOKS.jsonl | wc -l` -> `40` (no RP13 result yet). Any
further RP13 fix would change locked R13 files and break R14.lock -> an R14 amendment. The draw_r14 excluded list already
holds 2023-12 (`p13_runs/draw_r13.json rp13; TEST_LOOKS.jsonl:40`), so the draw itself is safe either way.
Recommendation: write R14.lock only after RP13's result is committed on main and merged; PREREG_R14 states that RP13-2's
lock rewrite is part of the locked base.

### F-leakage-8: this checkout is shallow; history claims before 2026-10-30 cannot be re-derived — low
Evidence: `.git/shallow` -> `f769e61a...`; `git log --reverse` starts with `f769e61a 2026-10-30 "RP10 machine 0: its windows
below 2000 played"`, which adds the whole tree (incl. `chunk_sizes.py`, `video_sizes.json`); `git rev-list --count HEAD` ->
644. So the Opus statement "`git log --since=2026-10-22 main -- <files>` empty" returns `f769e61a` here, and RP10/S11
order-of-events claims (Oct 22-28) have no git evidence in this clone. Recommendation: the freeze session unshallows (or
runs on the full clone) before citing history; PREREG_R14 cites commit ids, not clone-local logs.

## Checked and sound
- Lock checks: RP10/S11/R13 OK; media digest equal in all four locks.
- `draw_r14.py --list-excluded`: 22 excluded months, 14 never read (2022-05 08 10 12; 2023-04 06 07; 2024-02 03 05 09 10 11 12),
  sha `63757e788cffd372`; equals the Opus rebuilt list. 2023-02/11/12, 2024-04/07/08 all excluded.
- Dev data paths in R14 tooling: grep over pipeline/r14/*.py and realplayer14/*.py finds only rp9/dev6/devcheck/train6 caches
  (exp_*.py, ssimb_core.py:126, planner_ablation.py:61); `pilot14.py:57-59` sets `SEALED_OK` but loads only `rp9` (burned).
  Running background jobs: `puffer6.py build train6` (TRAIN days 2022-01-01..14) and `planner_ablation.py play --split rp9`.
- `rp13risk_risk.py:11-14` reads committed look.json summaries of test13/confirm13/rp10/rp9 (allowed summaries; R14 design
  is informed by earlier test outcomes, which PREREG_R14 should disclose).
- `gate_r14.py` DRAFT=True blocks `_log` and `_checks` (`:183`, `:269`).

## Not verified
- `leakage_dyn_imports.py` dynamic closure for gate_r14 (not run: builds pools/sessions; static walk only).
- Whether `windows6_s11.*` still exists on any machine (forbidden to list; gate_s11 executability by code only).
- Behaviour of the walk after the harness is moved to `REPO/realplayer14` (ambiguity with realplayer9 not tested).
- 5 failing tests of test_from_findings14.py (hard-coded `MAIN = /home/user/fc-abr`, from_findings14.py:45); the S11-closed
  test was re-derived by hand via `open_looks`.
- Pre-2026-10-30 git history (shallow clone, F-leakage-8).
- Environment parity of the 49 worker machines (not reachable from here).
- Whether `realplayer14/control.py` resolves trig:/a1: arms (gap 4; a pytest on test_control14_arms.py was running, not mine).

## Decision proposals for PREREG_R14
1. D10 browser layout: MACHINES=50, PUSH_EVERY=3000, 60-window segments, owner14; gate rule "PUSH_EVERY % (5M) == 0" replaces
   "M divides 120" (F-leakage-2; protocol_problems output above).
2. Amendment binding: a gate run is valid only if its constants equal the latest committed amendment's (else the look's) and
   the lock hash matches; the gate re-execs after any pull that changes its own file (F-leakage-1, leakage-1).
3. Lock contents: NEW includes from_findings14, dry_compare_r14, gate_r14_selftest, the whole `abr_v2/src/abr` closure,
   `video_sizes.json`, harness dir, keeper/setup/poller/kill scripts, RP14_WORKER.md; `lock_r14 status` must report 0 problems
   (with data refs counted) at freeze (leakage-2, F-leakage-3/4/5).
4. Environment: pinned versions of itu_p1203, torch, numpy, python, Chrome; per-shard environment hash; mismatch refuses
   `final` (F-leakage-6).
5. Order: R14.lock is written only after RP13's final is committed on main and merged; RP13-2's R13.lock (5906ef80...) is
   part of the locked base (F-leakage-7).
6. S11 is declared closed (burned, never run) in PREREG_R14 and by an `abandoned` TEST_LOOKS line (leakage-5).
7. Disclosure: R14's design used committed summaries of earlier looks (test13, confirm13, rp10, rp9), never rows.
