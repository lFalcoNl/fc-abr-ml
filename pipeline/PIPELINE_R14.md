> **Superseded (2026-11-03).** The pipeline plan of record for R14 is now `pipeline/PIPELINE_R14F.md` (branch `claude/r14-fable`).
> This file is kept unchanged below as history; several of its statements (coordinator plays nothing, M divides 120, segments of 50,
> files moved in the freeze commit) are no longer true of the tree.

# PIPELINE_R14: the full test pipeline of the next registered test (stage 0 to stage 5)

Deliverable of `pipeline/AUDIT_PROMPT_R14.md` section 5 ("Full test pipeline"), read with its sections 1, 2 and 6.
Written 2026-11-03 on the worktree branch `claude/r14-audit` (`/home/user/fc-abr-r14`, base commit 85eafbe) against the
read-only main checkout (`/home/user/fc-abr`, `main`, HEAD 36ea42a, which contains 691ca83 "Amendment RP13-1").
Nothing in this file is a result. It does not change RP13, which stays as registered and amended
(`pipeline/AMENDMENT_RP13_1.md`).

**Conventions.** `file:line` is repo-relative. Every number is re-derived by a command in section 10, or it is labelled
"not verified". "Coordinator" means the one coordinating session. It plays no window (Amendment RP13-1,
`AMENDMENT_RP13_1.md:14,18`). "Worker K" means a worker session `K = 0..M-1`, which runs one machine. "Owner" means
the human owner. "New" means a file written under `pipeline/r14/` by the R14 implementer. These files are untracked on
the branch until the coordinator commits them (`git -C /home/user/fc-abr-r14 status --short pipeline/r14` gives
`?? pipeline/r14/`).

**The candidate.** `pipeline/AUDIT_R14.md` section 8 says "No fix is accepted; r11c stays the candidate". So, unless a
new candidate passes the brief's acceptance rule in stage 0 before the freeze, R14 freezes `p11_specs/cand_r11c.json`.
Its sha256 is `12e335a706aa8abc...`, and `R13.lock:158` holds the same hash. Its networks are the trigger
`p9_models/abandon9c_s0-4.pt`, the stall classifier `p10_models/stall10_s0-4.pt`, the planner
`p8_models/rc8_g8c_s0-4.pt` and the TTP `p8_models/ttp8_parity_s5-9.npz` (`AUDIT_R14.md` 4.6). All are in `R13.lock`
(lines 72, 82, 107, 137, 158).

---

## 0. Overview

### 0.1 The six stages at a glance

| stage | who runs it | reads | writes (committed unless noted) | gate before the look | logged before any result is seen |
|---|---|---|---|---|---|
| 0 development | development sessions on non-coordinating machines; one pilot machine for the browser | open data only: `rp9` (2024-07, burned), `dev6`, `devcheck`, `trainsel`, TRAIN, `realplayer11/runs` | `pipeline/p14_dev/...` rows, LEDGER `hypothesis`/`dev_result` | none (development) | a LEDGER `hypothesis` line per iteration, before its run |
| 1 freeze | coordinator (owner approves) | stage-0 evidence | `PREREG_R14.md`, `claim14.py`, `gate_r14.py`, `lock_r14.py`, `R14.lock`, LEDGER `freeze` + `lock` | `lock_r14.py write` refuses on a TODO, a missing file or an uncovered import graph | the full test list, margins, alpha, looks, seeds, M, owner rule, segment size |
| 2 draw | coordinator | file metadata (HTTP HEAD), the repository's burned list | `pipeline/p14/draw_r14.json`, `R14.lock` rewritten (draw joins), LEDGER `lock` | `draw_r14.py` refuses without `SEED` or if the output exists | the seed (committed before the draw), the excluded list and its sha256 |
| 3 simulator | coordinator (the gate) | `confirm14` week (1500), then `test14` week (3000) | `TEST_LOOKS.jsonl` `logged` then `result`, `p14_runs/sealed_confirm14/look.json` and so on | lock check, committed look bound to the candidate, draw and lock hash; for test, a committed confirm PASS | the `logged` event, committed and pushed before the run |
| 4 browser | M workers (play); coordinator (final poller only) | `rp14` week (6000) | shards `p14_runs/sealed_rp14/shards/mK.*` (gate commits), `mK/interruptions.log`, `coordinator.log`, the final result | the stage-3 checks plus the owner check, the constants bound to the look, `LAUNCH` and quick checks per worker | the `rp14` `logged` event (with `machines`, `push_every`, `order_seed`) and the launch parameters in `coordinator.log` |
| 5 report | coordinator | committed results, look files, ops logs, LEDGER | `FINAL_REPORT_R14.md` (or a section of `FINAL_REPORT_2026.md`), `REGISTERED_TESTS.md` regenerated | all looks final, nothing left running | n/a (the report changes no claim) |

### 0.2 Parameters fixed at the freeze (PREREG_R14 section "Execution"; constants in `gate_r14.py`)

| parameter | R13 value (source) | R14 rule |
|---|---|---|
| `M`, worker machines | 60 after Amendment RP13-1 (`gate_r13.py:56`), 10 before | a protocol constant. **M must divide 120**, so that each machine gets the same 6000/M windows in whole segments of 50. Allowed values: 10, 12, 15, 20, 24, 30, 40, 60, 120. Recommended 10-12 (`AUDIT_R14.md` 7.1 fix 4: "fewer, longer workers"); never above what ran together before (49 on RP13, `p13_runs/rp13_ops/coordinator.log:3`) |
| coordinator | plays nothing; runs only the final poller (`AMENDMENT_RP13_1.md:18`) | same |
| window -> machine `owner(i)` | `i % MACHINES` (`gate_r13.py:252-253`) | recommended `(i // 5) % M` (`r14/from_findings14.py:411-414`, statistics-6 and leakage-4). With `i % M` and an ML seed of `i % 5`, each machine plays one seed whenever 5 divides M (computed, section 10.5). PREREG_R14 states one rule. Both rules give equal loads and 50-window segments for every allowed M |
| segment size | 50 windows per machine (`PUSH_EVERY = 3000` for 60 machines, `gate_r13.py:57`) | 50 per machine: `PUSH_EVERY = 50 * M`. Segments end at multiples of `PUSH_EVERY` and at 6000 |
| lanes | 8 | 8. Accepted cost: 50 = 6 x 8 + 2, so each segment has a 7th round with 2 of 8 lanes busy. That adds about 25 min of wall time per segment at 25 min per window (operations-3, `AUDIT_R14.md` 7.3) |
| windows | 1500 / 3000 / 6000 (`gate_r13.py` `SIM_WEEKS`, `RP_WINDOWS`) | same |
| looks | one per week; the browser test has one final analysis, alpha 0.05, no interim (`PREREG_R13.md:64-67`) | same; one fixed-size look (statistics-1) |
| bootstrap seeds | 13050 decides, 13051 is reported (`claim13.py:35`) | new pair, e.g. 14050 / 14051, written in `claim14.py` before the draw |
| `ORDER_SEED` | 13052 (`gate_r13.py:58`) | new, e.g. 14052, in `gate_r14.py` |
| draw `SEED` | 20261113 (`draw_r13.py:22`) | new, committed in `draw_r14.py:58` before the draw |

Wall time per worker machine at the protocol's own 25 min per window per lane (`AMENDMENT_RP13_1.md:48`; not
measured here), without setup (45-60 min) and the week build (about 1 h):

| M | windows per machine | segments of 50 | pure play (6000/M x 25 / 8) | with the 7-round segments |
|---|---|---|---|---|
| 10 | 600 | 12 | 31.2 h | 35.0 h |
| 12 | 500 | 10 | 26.0 h | 29.2 h |
| 15 | 400 | 8 | 20.8 h | 23.3 h |
| 20 | 300 | 6 | 15.6 h | 17.5 h |
| 24 | 250 | 5 | 13.0 h | 14.6 h |
| 30 | 200 | 4 | 10.4 h | 11.7 h |
| 40 | 150 | 3 | 7.8 h | 8.8 h |
| 60 | 100 | 2 | 5.2 h | 5.8 h |

The choice of M trades wall time against the number of live sessions and their usage budget (section 6.6).

### 0.3 File layout of R14 (freeze decision; the new scripts already assume it)

- Scripts: **move every `pipeline/r14/*_r14.*`, `import_graph.py` and `RP14_WORKER.md` to `pipeline/` in the freeze
  commit.** This is required, not cosmetic. The keeper starts `python ../pipeline/$GATE_PY` (`r14/keeper_r14.sh:183`,
  `GATE_PY` default `gate_r14.py` at `:35`), so the gate must be `pipeline/gate_r14.py`. But `lock_r14.py` looks for
  the gate next to itself (`GATE = sibling("gate_r14.py")`, `r14/lock_r14.py:57`). Both agree only when the files sit
  side by side in `pipeline/`. The same commit drops the `r14/` prefix in `RP14_WORKER.md` (its line 18 says so).
  **Also move** (added 2026-11-03 with the gap-fill drafts, each verified by its self-test in place, section 10.9): `claim14.py`,
  `gate_r14_selftest.py`, `from_findings14.py` (the gate and the claim import it; `import_graph.py` will report it uncovered
  until it is in `lock_r14.NEW`), `prereg14_check.py`, `rp14_*.sh|py`, and the directory `pipeline/r14/realplayer14/` to
  `realplayer14/` at the repository root. `gate_r14_selftest.py` is imported by the gate only under `--self-test`; either lock
  it (add to `NEW`) or declare it in `PRUNE` with that reason, so that the graph test passes.
- Protocol: `pipeline/PREREG_R14.md`. Candidate specs: `pipeline/p14_specs/` (every `*.json` is locked,
  `lock_r14.py:78`). Do not copy `r14/p14_specs/cand_r14rt.json` there: it is the rejected real-trigger candidate
  (`AUDIT_R14.md` 8.1), and it would be locked as if it were registered.
- Draw: `pipeline/p14/draw_r14.json` (`draw_r14.py:61`). Weeks: `confirm14`, `test14`, `rp14` (`draw_r14.py:59`),
  built by the gate into `datasets/puffer/windows6_<kind>.npz`.
- Sealed outputs: `pipeline/p14_runs/sealed_{confirm14,test14,rp14}/`. Ops: `pipeline/p14_runs/rp14_ops/`
  (`coordinator.log`, `mK/`) (`keeper_r14.sh:37-39`).
- Harness: `realplayer14/`, a copy of `realplayer13` with the operations fixes (section 6.3). It is drafted and self-tested (12 fake tests, section 10.9; 20 in `tests/test_control14_arms.py` for the ablation arms; the full suite of 40 tests, run 2026-11-03 with `FCABR_REPO=/home/user/fc-abr python3 -m pytest -q realplayer14/tests`, had 39 passing and 1 failing (the Fugu arm needed the segment server; the test now stubs `RealTCP.observe`, and the 5 fake-session cases pass), so the other 35 were seen to pass and the 40th after the fix; section 1) but has never run in a real browser.

---

## 1. Stage 0: development (open data only)

**Purpose.** Produce the evidence that justifies the frozen candidate and each PREREG_R14 design decision. Nothing
sealed or reserved is read.

**Allowed data.** These are the burned or development splits. `rp9` is RP9's week 2024-07, development data since
LEDGER R11-start (`draw_r14.py --list-excluded`: "2024-07 ... LEDGER.jsonl:369 R11-start (what: burned)"). `dev6`,
`devcheck` and `trainsel` (TRAIN positions 8000-8999) are allowed, as are TRAIN itself, `realplayer11/runs`
(observe-only and pilot rows) and the burned confirm8/test8 and confirm9/test9 weeks. **Never**: 2023-02 (test13),
2023-11 (confirm13), 2023-12 (RP13), 2024-04 (RP10), 2024-08 (S11), or any of the 14 never-read months (section 3).
The `dev6` and `devcheck` window caches are absent on the coordinator machine (`AUDIT_R14.md` section 8, "How to launch
the full runs"). Development runs there use `rp9` and `trainsel`.

**Commands** (each from `abr_v2/`, as the gates run; rows are resumable):

| what | command | writes |
|---|---|---|
| simulator v5, R13 pool, any candidate | `python ../pipeline/r13.py play <split> pool` / `... ml:<spec.json>` then `python ../pipeline/r13.py score <split> --ml <name>` (`pipeline/r13.py:4-5`) | `pipeline/p13_runs/<split>/<label>.jsonl` (for R14 iterations, use a `p14_dev` tag) |
| R11-type rule variants | `python ../pipeline/r11.py full <name> --split rp9 ...` (`pipeline/r11.py:4`) | `pipeline/p11_runs/<name>/` |
| quick screens | `python ../pipeline/r13_variants.py rp9 600 '<json>' ...` (`r13_variants.py:4`) | `p13_runs/<split>/screen_<hash>.jsonl` |
| planner / trigger ablation (brief section 3.6) | `python ../pipeline/r14/planner_ablation.py play --split rp9 --arms all --workers 3` (about 3.4 h, `AUDIT_R14.md` "What to run" 4) | `pipeline/r14/planner_runs*/` |
| comparator-side arms (fairness-1,2,4,6; metrics-1) | `python ../pipeline/r14/exp_from_findings.py --run --stage all --workers 3` (about 2.5 h) | `pipeline/r14/results_from_findings/` |
| Fugu-linear, comparator + trigger, TTP-MPC | `python ../pipeline/r14/exp_comparator_hardening.py --full --go --workers 4` (about 5.4 h) | `pipeline/r14/results_comparator_hardening/` |
| **browser leg of the planner ablation** (brief 3.6; planner-3; `[drafted, fake-tested; never run in a browser]`) | `cd abr_v2 && python ../pipeline/r14/realplayer14/pilot14.py --windows ablation --tag p14_ablation --lanes 8` (`pilot14.py`: 238 distinct windows = the 160 of `realplayer11/runs/r10b_extra.indices.json` plus every 37th from 18 (81, 3 coincide; AUDIT 6.3 says "about 241"); 6 slots `ml`, `a1`, `ttpt`, `ttpa`, `rmpct`, `rmpc`; about 10.5 h on one 8-lane machine is `AUDIT_R14.md` 6.3's figure, not re-derived and not measured; at the protocol's 25 min per window per lane, 238/8 x 25 min is 12.4 h). The arms resolve in `realplayer14/control.py` (`ablation_spec`: `trig:<comp>:s<k>`, `a1:<cand>:ml_s<k>`, `a1:ttp_mpc`) | `pipeline/r14/realplayer14/runs/p14_ablation.jsonl` (commit it) |
| browser pilot, R13 pool (rp13risk-2) | `python ../realplayer13/pilot13.py --windows step10 --tag <tag> --ml <cand> --lanes 8` (about 15 h on one 8-lane machine; `realplayer13/pilot13.py:4`) | `realplayer13/runs/<tag>.jsonl`, **committed** |
| browser pilot, R11 harness, progress logging | `python ../realplayer11/pilot11.py --windows extra --tag <tag> [--ml r10b]` (`realplayer11/pilot11.py:4`) | `realplayer11/runs/<tag>.jsonl` |

**Who and where.** Simulator runs are multi-hour CPU jobs. They run on a machine that plays no browser test. Under the
owner's rules they never run on the RP13 coordinator while RP13 is live. Browser pilots need their own 8-lane machine
and nothing else running on it (CPU load distorts the player, `RP13_WORKER.md:22`).

**Logging rule (what is logged before a result is seen).** Before each iteration's run, append one LEDGER line
`{"event": "hypothesis", "prereg": "R14", "iteration": "R14-<id>", "utc", "changes", "hypothesis", "acceptance"}`, with
the pre-stated acceptance rule. That is the pattern of `LEDGER.jsonl:128,132`. After the run, append a `dev_result` line
that names the rows file. R13's iterations put "what" and "result" on one line written after the run
(`LEDGER.jsonl:388-391`), which does not show the order. R14 separates the two lines. Commit the rows files: the R13
browser pilots behind the freeze were left "(local)" and are lost (rp13risk-2, `AUDIT_R14.md` 5.2).

**Exit criterion of stage 0.** For each candidate change, the brief's rule: "accepted only if, on development data,
it does not lose any primary test the current candidate wins and improves the weakest margins"
(`AUDIT_PROMPT_R14.md:99-100`). Otherwise r11c stays. Stage 0 also settles the design decisions D1-D12 of section 2.1
with evidence. One of them is the P.1203 input (metrics-1), which needs the full-pool browser pilot above.

---

## 2. Stage 1: freeze

**Who.** The coordinator writes the files. The owner reads `PREREG_R14.md` and gives the go. Optionally the owner
registers it on OSF before the draw (`pipeline/OSF_REGISTRATION_R14.md` section 0, an untracked template) and takes an
external timestamp of the freeze commit (`pipeline/prereg_manifest.py`, untracked, local only).

### 2.1 `PREREG_R14.md`: what it must fix (each a decision written before the draw)

These are R13's sections (`PREREG_R13.md` sections 0-6), with the audit's changes ("For PREREG_R14", `AUDIT_R14.md`
summary):

| # | item | decision to write | source |
|---|---|---|---|
| D1 | candidate | spec path, sha256, every model file (r11c unless stage 0 accepted a successor) | `AUDIT_R14.md` 8 |
| D2 | pool | R13's six plus TTP-MPC. State in advance whether the P.1203 test against TTP-MPC is superiority or non-inferiority | fairness-4 |
| D3 | comparator settings | each planning comparator at its QoE-max setting **and** at a pre-stated stall-conservative setting (`from_findings14.CONSERVATIVE`), or the claim stated as Pareto dominance | fairness-1 |
| D4 | abandonment rule | the comparators' rule A1, labelled as the study's rule, not dash.js's. Optional arm: a dash.js-faithful rule (`from_findings14.make_fetch_dashjs`) | fairness-2 |
| D5 | primary tests | the exact list per comparator (R13: 7 superiority + 3 non-inferiority, `claim13.py:27-30`) with margins (`claim13.py:28`) | brief stage 1 |
| D6 | secondary tests | SSIM-QoE, SSIM variation (`claim13.py:31`), plus the descriptive arms "comparator + ML trigger" and "ML planner + A1" | fairness-5, planner-1 |
| D7 | P.1203 input | one input on the study's own ladder, a 1080p display and explicit audio; the 4K input as sensitivity | metrics-1, metrics-2 |
| D8 | statistic | recording-clustered paired bootstrap, 10,000 resamples, one-sided, intersection-union, alpha 0.05, seeds (section 0.2); simulator units = 5-seed mean + each seed (`claim13.py:82-103`); browser unit = the ML slot, seed `i % 5` | `PREREG_R13.md:46-51` |
| D9 | looks | confirm14 1500 -> test14 3000 (only after a committed confirm PASS) -> rp14 6000; one look each; no interim | brief stages 3-4; statistics-1 |
| D10 | execution | M, owner rule, `PUSH_EVERY = 50*M`, 8 lanes, `ORDER_SEED`, the harness and Chromium build (sha256 `85918a99...a1a95`, `rp10_m0_restore.sh:11`) | section 0.2 |
| D11 | failed windows | the rule for a window that fails N times: exclude it from all slots and disclose it (primary), with worst-case imputation as sensitivity (`from_findings14.failure_row`, a stub). Without such a rule, "all 6000 windows" can block the final analysis (`gate_r13.py:351-354`) | statistics-8 |
| D12 | rules | no row is inspected before its analysis; no look is rerun; no claim is changed after a result; locked files are never edited; every deviation is an amendment written before it takes effect (`PREREG_R13.md:73-75`); gates refuse abandoned looks | leakage-5 |

### 2.2 Files written at freeze (all new; nothing locked is edited)

- `pipeline/claim14.py`: `claim13.py` with D2-D8 (comparators, `TESTS`, `NI`, `SECONDARY`, seeds).
- `pipeline/gate_r14.py`: `gate_r13.py` with these changes. Each closes a confirmed finding:
  1. `owner()` = the D10 rule. `MACHINES`, `PUSH_EVERY`, `ORDER_SEED` and `RP_WINDOWS` are logged with the look
     (`log-rp` writes `machines`, `push_every`, `order_seed`, `windows`). `_checks` calls
     `from_findings14.check_gate_vs_look`, so the gate refuses unless the committed look's `lock_sha256` and constants
     equal the current ones, or a later committed `amendment` event names the new values (leakage-1, leakage-3,
     `from_findings14.py:395-408`). R13 logs `lock_sha256` (`gate_r13.py:162`) but never compares it (`:97-106`).
  2. `LOCKS` = the R13 tuple plus `lock_r14.py` (`gate_r13.py:60-61`).
  3. `CANDIDATE`, `DRAW` (`p14/draw_r14.json`), `PREREG = "PREREG_R14"`, `SIM_WEEKS = {"confirm14": 1500,
     "test14": 3000}`, `RP_KIND = "rp14"`, `OUT = p14_runs/sealed_rp14`, a session-independent commit trailer.
  4. The harness is `realplayer14`. The result line keeps the key order `"prereg", "event", "kind", "final"`, because
     the keeper's and the poller's stop pattern depends on it (`keeper_r14.sh:41`, `FINAL`).
  5. The shard commit also carries `mK/heartbeat`, so the coordinator can see a live keeper from git (section 6.1).
     Today the heartbeat is local only (`launch_checklist_r14.md` D).
  6. `merged_rows` and `restore_own` keep R13's foreign-window refusal (`gate_r13.py:301-303,338-341`).
  **Status 2026-11-03: drafted, not frozen** (`pipeline/r14/gate_r14.py`, `claim14.py`, `gate_r14_selftest.py`). `gate_r14.py`
  carries `DRAFT = True`, which makes every sealed command (`log-*`, `sim`, `shard`, `final`) refuse; the freeze commit sets it
  False after `prereg14_check.py --freeze` passes. Its changes 1-6 are implemented and tested by `--self-test` on a throw-away git
  repository and synthetic rows (61 checks, section 10.9). The values `MACHINES = 12`, `ORDER_SEED = 14052`, `CAND_NAME = "r11c"`
  and the seeds 14050/14051 in `claim14.py` are **proposals marked `TODO(Dn)`**, not decisions. Beyond changes 1-6 the draft also:
  refuses a look that is logged twice or closed by a LEDGER `abandoned` event; checks `protocol_problems()` (M divides 120,
  `PUSH_EVERY = 50 M`, every machine rotates through the 5 ML seeds) before logging and playing; refuses to run if the harness's
  `COMPARATORS` differ from the claim's; and implements the D11 failed-window rule (`final` excludes rows with `"failed": true` from
  every slot and discloses them; `claim14.MAX_EXCLUDED` is `None` until D11 is settled, and then `final` refuses to score and exits 3).
- `pipeline/claim14.py` (drafted, `--self-test` OK): `claim13.py` with the D2 `EXTRA_COMPARATORS` and `NI_OVERRIDES` hooks, D8 seeds,
  the D11 `final(..., excluded=)` and `final_sensitivity` (worst case for the ML, a sensitivity only), and `format_p` /
  `report_lines` from `from_findings14.fmt_p`. With the same rows and seed `claim14.tests` equals `claim13.tests` (checked by the
  self-test), so nothing but the listed decisions changes.
- `pipeline/lock_r14.py` (new). Fill its TODO markers (`lock_r14.py:70-79,82-86`): `CANDIDATE_FILES` (D1),
  `HARNESS = "realplayer14"`, and the `PRUNE` reason or the removal of the entry. Add to `NEW` every module that the
  graph test reports uncovered. The simplest complete choice is every `abr_v2/src/abr/**/*.py`. Also add the data
  table `_work/scopus/pensieve/video_sizes.json`, which the walk lists as an unlocked data reference
  (`abr_v2/src/abr/data/chunk_sizes.py:29`, leakage-2) and which `write` records but does not refuse.
- `pipeline/rp14_machine_setup.sh`, `pipeline/rp14_kill.py`, `pipeline/rp14_final_poller.sh`,
  `pipeline/rp14_status.sh`, `pipeline/rp14_m0_restore.sh`, `realplayer14/`: drafted and self-tested, see section 9 (its "still missing" column lists what remains: frozen constants, a real first run).

### 2.3 Commands, in order

```
cd /path/to/fc-abr-ml                                   # the coordinator's clone of main, clean
git mv / add the R14 files into pipeline/ (section 0.3)
python3 pipeline/lock_r13.py check                      # must print R13.lock OK: R14 edits nothing locked
python3 pipeline/import_graph.py --self-test            # import_graph self-test OK
python3 pipeline/lock_r14.py --self-test                # lock_r14 self-test OK (9 scenarios)
cd abr_v2 && python ../pipeline/gate_r14.py dry; cd .. # the code path on 40 RP9-week windows, not recorded
python3 pipeline/lock_r14.py status                     # 0 TODO, 0 missing, graph test OK
python3 pipeline/prereg14_check.py pipeline/PREREG_R14.md --freeze   # no open [[Dn]] marker, D1-D12 present, constants = code, DRAFT = False
git commit -m "PREREG_R14 frozen ..."                    # protocol + code + specs, before the lock
python3 pipeline/lock_r14.py write "PREREG_R14 frozen: <candidate>, <pool>, claim14 ..., before any week is drawn"
git add pipeline/R14.lock pipeline/LEDGER.jsonl && git commit && git push
```

### 2.4 Gate checks before leaving stage 1

- `lock_r14.py write` exits 0. It refuses on any TODO marker, any missing listed file, or an uncovered import graph
  (`lock_r14.py:152-167`). The LEDGER `lock` event carries `import_graph.uncovered = 0` and the list of
  `data_refs_unlocked`, which must be empty (`lock_r14.py:175-180`).
- `python3 pipeline/lock_r14.py check` prints `R14.lock OK`. It re-runs the graph test against the lock's own keys
  (`lock_r14.py:186-205`), so a later new import fails it.
- `gate_r14.py dry` reproduces the development rows of the same 40 windows exactly. R13 recorded "8800 values, 0
  differences" (`PREREG_R13.md:49`).
- RP13 has its final analysis on `main` or is closed by a LEDGER event. Reason: `lock_r14.py` locks `pipeline/R13.lock`
  (`lock_r14.py:61`), so any later R13 amendment rewrites `R13.lock` and breaks `R14.lock`. Also, RP14 workers would
  share the account's capacity with live RP13 workers (section 6.6). PREREG_R14 states whether RP13's result was known
  at the freeze.
- A LEDGER `freeze` event names the commit.

### 2.5 The import-graph test (brief: "add a test that walks it")

`pipeline/r14/import_graph.py GATE [--repo R] [--prune IMPORTER::MODULE] [--data] [--strict-dynamic] [--json OUT]`
follows imports in module and function bodies, `sys.path` insertions evaluated from the code, constant
`importlib.import_module` calls and script references. It compares the result with the union of the `files()` of the
lock scripts and exits 1 if a reachable repository `.py` file is covered by no lock (`import_graph.py` docstring,
lines 1-29). Run on main (section 10.3):

| gate | reachable `.py` | uncovered | exit |
|---|---|---|---|
| `pipeline/gate_r13.py` | 134 | 49 | 1 |
| `pipeline/gate_rp10.py` | 124 | 47 | 1 |
| `gate_r13.py --prune pipeline/common.py::scripts_real10_v4` | 106 | 21 | 1 |

These counts are the static over-approximation. The dynamic run found 12 modules plus `video_sizes.json`
(`AUDIT_R14.md` 4.2), and they are a subset of the static list. `lock_r14.py status --gate pipeline/gate_r13.py` on
main leaves 19 graph problems after lock_r14's additions (`lock4`/`lock5` and the others; section 10.4). The R14 gate
must reach 0 before `write` succeeds.

---

## 3. Stage 2: draw

**Who.** The coordinator, once, after stage 1 is on `main`.

**Excluded months.** `draw_r14.py` rebuilds the excluded list from the repository on every run; nothing is typed in
(`draw_r14.py:1-24`). It reads the `READ` sets of every `pipeline/draw*.py`, the weeks of every `*/draw*.json`, the
`week` of every look in `TEST_LOOKS.jsonl`, and the LEDGER's `abandoned` events and "burned" sentences. On main
(section 10.2) that gives **22 excluded and 14 never read**: 2022-05, 2022-08, 2022-10, 2022-12, 2023-04, 2023-06,
2023-07, 2024-02, 2024-03, 2024-05, 2024-09, 2024-10, 2024-11, 2024-12. The sha256 of the excluded list starts
`63757e788cffd372`. This matches `AUDIT_R14.md` 4 ("Months ever read (rebuilt) ... Never read, 14"). The RP13 week
2023-12 is excluded through `draw_r13.json` and `TEST_LOOKS.jsonl:40`.

**Commands.**

```
python3 pipeline/draw_r14.py --list-excluded            # no network; check 14 never-read months and the sha256
edit pipeline/draw_r14.py: SEED = <integer>; git commit -m "R14 draw seed fixed (before the draw)"; git push
python3 pipeline/draw_r14.py --self-test                # draw_r14 self-test OK
python3 pipeline/draw_r14.py                            # THE draw: HTTP HEAD per day file only (draw9.complete)
git add pipeline/p14/draw_r14.json && git commit -m "R14 draw ..." && git push
python3 pipeline/lock_r14.py write "R14 draw committed; draw output joins the lock; before any week is built"
git add pipeline/R14.lock pipeline/LEDGER.jsonl && git commit && git push
```

**Rules.**
- Metadata only. `draw9.complete` checks that `video_sent` and `video_acked` are non-empty for days 1-7
  (`draw9.py:39-47`). No trace is downloaded or read.
- It runs once. `draw_r14.py` refuses while `SEED` is `None` or if `draw_r14.json` exists (`draw_r14.py:163-166`).
- The rule is `draw_r13`'s: shuffle the never-read months with `random.Random(SEED)` and take the first three complete
  months in that order, as `confirm14`, `test14` and `rp14` (`draw_r14.py:130-145`). The output records `seed`,
  `never_read`, `order`, `skipped_incomplete`, `excluded`, `excluded_sha256` and `metadata_only`.
- The draw output is locked (`lock_r14.py:69,122-123`). R13 left its draw out of the lock (leakage-2). The second lock
  write happens before any week is built (`lock_r14.py:169`).
- After R14, 11 never-read months remain. The three drawn months join the burned list automatically through
  `draw_r14.json`.

---

## 4. Stage 3: simulator looks

**Who.** The coordinator runs the gate. The gate builds the week, plays, scores and commits.

**Commands.**

```
python pipeline/gate_r14.py log-sim confirm14 ; git add pipeline/TEST_LOOKS.jsonl ; git commit ; git push
cd abr_v2 && python ../pipeline/gate_r14.py sim confirm14     # one look, 1500 windows; commits its result
# only if the committed confirm14 result says PASS:
python pipeline/gate_r14.py log-sim test14 ; commit ; push
cd abr_v2 && python ../pipeline/gate_r14.py sim test14        # one look, 3000 windows
```

**Gate checks before each look** (R13 code, `gate_r13.py`, plus the R14 additions):
1. Every lock in `LOCKS` passes `check`, `R14.lock` included (`gate_r13.py:97-100`).
2. The **committed** `TEST_LOOKS.jsonl` (`git show HEAD:...`, `gate_r13.py:79-82`) holds a `logged` event of this
   kind for the candidate's sha256, and no `final` result of it (`gate_r13.py:90-94`).
3. The logged `draw_sha256` equals the current draw (`gate_r13.py:103-105`).
4. New in R14: the logged `lock_sha256` and constants equal the current ones, or a later amendment names them
   (`check_gate_vs_look`).
5. `test14` only after a committed `confirm14` PASS (`gate_r13.py:233-235`).
6. New in R14: the look is not abandoned. A LEDGER `abandoned` event, or a `TEST_LOOKS` line for it, makes the gate
   refuse (leakage-5; `from_findings14.check_looks14`).

**What makes the look valid.** Five ML seeds plus the full pool, under physics v5 with fill 0.5, rule A1 for the
comparators and Fugu on the trace-estimated TCP_INFO (`gate_r13.py:16-19`). The look covers the full target: units of
the 5-seed mean and each seed, against each comparator, on every test (`claim13.py:82-103`). The first n windows are
taken in hash order. The look is played once, scored before any row is read, and its `result` line, `look.json` and
`rows.jsonl` are committed at once by the gate (`gate_r13.py:240-248`). The decision uses the decide seed, and the
report seed is also recorded (`second_seed_PASS`).

**Where.** On the coordinator's clone, with no browser test playing on that machine. Run time: not measured here. R13
ran both looks in the coordinating session.

---

## 5. Stage 4: browser test

Amendment RP13-1 made these execution rules (`AMENDMENT_RP13_1.md` section 1). They are R14's from the start, with the
machine count as a parameter: **M worker sessions, K = 0..M-1; the coordinating session plays nothing; window i on
worker `owner(i)`; segments of 50 windows per machine (`PUSH_EVERY = 50*M`); 8 lanes; every window played (a window that fails the registered retries is recorded as a failed row and excluded, D11; see
section 12); one final analysis at alpha 0.05 when all 6000 are accounted for on `main`.** The brief's "10 machines, window i on machine i mod 10, machine
0 coordinates and runs final_poller" (`AUDIT_PROMPT_R14.md:113-114`) reads as follows. The coordinator is not a
numbered worker. Worker 0 is an ordinary worker. The coordinator runs `rp14_final_poller.sh` and writes only
`coordinator.log` (`AMENDMENT_RP13_1.md:67-68`).

### 5.1 Before the look (coordinator)

```
python pipeline/gate_r14.py log-rp        # writes windows, machines, push_every, order_seed, lock and draw sha256
git add pipeline/TEST_LOOKS.jsonl && git commit -m "RP14 logged ..." && git push
git rev-parse --short origin/main          # = LAUNCH, recorded in coordinator.log
```

Then follow `launch_checklist_r14.md` sections A-B (capacity, budget, concurrency, prerequisites, `LAUNCH`), and create
the M sessions from `RP14_WORKER.md` with `K`, `M` and `LAUNCH` substituted.

### 5.2 Each worker K (`RP14_WORKER.md`)

1. Clone `lFalcoNl/fc-abr-ml`, `git checkout main`, `git pull -q --rebase --autostash origin main`.
2. `git rev-parse --short HEAD` must equal `LAUNCH`, and `grep -E '^(MACHINES|PUSH_EVERY)' pipeline/gate_r14.py` must
   show `M`. If not, send `BLOCKED version` (`RP14_WORKER.md:24-28`). This closes leakage-1, the risk of a stale clone.
   On RP13 it remains unverified for K < 10 (`AUDIT_R14.md` 4.1).
3. `sh pipeline/rp14_machine_setup.sh` must end with `RP14 machine setup OK`. Then `sh pipeline/keeper_r14.sh check`
   must print `quick check OK`.
4. `setsid nohup sh pipeline/keeper_r14.sh K > /dev/null 2>&1 < /dev/null &`.
5. One background wait on `mK/interruptions.log`, then one-line messages only (`RP14_WORKER.md:46-69`).

The gate's `shard --machine K --lanes 8` (R13 code, `gate_r13.py:316-332`) runs these steps:
- restore K's pushed rows from `shards/mK.jsonl`, refusing foreign windows;
- check the identity of the rows against the week;
- for each segment end `n` in `PUSH_EVERY, 2*PUSH_EVERY, ..., 6000`: pull under the git lock, re-check the look, then
  play the windows below `n` that K owns with 8 lanes in `ORDER_SEED` order;
- commit `shards/mK.jsonl`, `mK.logs.jsonl.gz` and `mK/interruptions.log`, then push with retries (0, 2, 4, 8, 16 s;
  `gate_r13.py:144-157`).

**Each push is a gate commit**, titled "RP14 machine K: its windows below n played (not inspected)".

### 5.3 The final analysis (coordinator)

`rp14_final_poller.sh` runs every 20 minutes. It pulls, then runs `gate_r14.py final`, which does the following:
- merges the shards by window index after checking that every shard holds only its owner's windows
  (`gate_r13.py:335-343`);
- a failed row (`"failed": true`, D11) counts as accounted for; if any window is missing (neither played nor failed), prints "N of 6000 windows not yet played; nothing scored" and changes nothing
  (`:351-354`);
- otherwise scores once with `claim14.final` at the decide and report seeds. It also scores the simulator column of the
  same rows as `sim_not_registered`, writes `final.json` and `rows_final.jsonl`, appends the `result` line and commits
  it (`:355-371`).

The keepers see the result within 20 minutes and stop (`keeper_r14.sh` `final_recorded`).

### 5.4 Rules that make the browser look valid

- Every slot of window i (the ML seed slot and every comparator) is played on the same machine, back to back, by one
  `play()` call. So every paired difference is within-machine (`AMENDMENT_RP13_1.md:39-42`). A retried window replays
  all its slots, which keeps the pairing (operations-2 fix, `AUDIT_R14.md` 7.2).
- `owner(i)` is fixed before play and independent of trace content (windows are in hash order).
- Rows are never inspected before the final analysis. Only counts are read: the keeper's line count, and
  `rp14_status.sh` from git. Workers read only `interruptions.log`, `cleanup.log` and `heartbeat` (`RP14_WORKER.md:110-112`).
  Until `realplayer14/play.py` drops the per-window QoE print (`realplayer13/play.py:114-116`, statistics-7), nobody
  reads `mK/gate_run.log`.
- No early stopping and no interim look. A window in flight at an interruption replays from scratch, and every
  interruption is counted in the report.
- Every deviation (M, a missing machine, a take-over beyond the documented case) is an amendment, committed before it
  takes effect, with a LEDGER `amendment` event. Under the R14 gate, a changed constant without such an event makes
  the gate refuse.

---

## 6. Ops requirements for stage 4 (brief lines 118-122) and where each is met

| requirement | implemented by | status |
|---|---|---|
| keeper with a 3-hour build allowance | `keeper_r14.sh`: `BUILD_MIN=180` while `$WEEK` is absent (`:47`, `decide` `:106-107`) | new, self-tested |
| 45-minute stall rule counted from when the week appears | `STALL_MIN=45` (`:46`); the timer resets when `$WEEK` appears (`tick`, `if [ "$built" = 0 ] && [ -f "$WEEK" ]; then built=1; last_t=$(now_s); fi`) | new, self-tested |
| `rpX_m0_restore.sh` | worker side: `RP14_WORKER.md` section 4 (origin reset, `keeper_r14.sh check`, setup if needed, pull, log line, keeper). Coordinator side: `r14/rp14_m0_restore.sh` (origin reset, unfinished-git-operation and lock checks, poller restart through a `/proc` scan, one `coordinator.log` line, refuses when the final result is recorded; `rp10_m0_restore.sh:9-18` minus the keeper and minus the Chromium check, because the coordinator plays nothing) | new, self-test OK (12 checks, section 10.9); never run on a real restart |
| quick post-restart check (Chromium sha256, mm-link, rp user) before restarting a keeper | `keeper_r14.sh check` (`quick_check`, `:141-151`) and `preflight` before every (re)start (`:158-168`), which logs "restart refused" and stops | new, self-tested; also refuses below 10 GB free |
| disk cleanup of browser profiles older than 3 hours | `cleanup_profiles` (`:115-129`): `rp_*` directories in `$TMP` untouched for 180 min and not used by a live Chromium, every 20 min, logged to `mK/cleanup.log` | new, self-tested |
| worker instructions that forbid commits and rows inspection | `RP14_WORKER.md` "Never" (`:104-117`) | new |
| one-line milestone messages only | `RP14_WORKER.md` section 3 | new |
| launch checklist that verifies account capacity before creating sessions | `launch_checklist_r14.md` A3, and `from_findings14.py launch-check` (`launch_decision`, `from_findings14.py:452-469`) | new; the account's real allowance is not verified |
| documented resume procedure if sessions are lost | `launch_checklist_r14.md` C (symptom table, take-over of K, no replacements while the account limit is active) | new |

### 6.1 Monitoring without model turns

The keeper writes `mK/heartbeat` every tick (`keeper_r14.sh`, `tick`), but only locally. `gate_r14.py` now commits it with each
shard (section 2.2, change 5; `cmd_shard`, tested only for the file list, not on a live push). **Limit:** it is committed only
at segment ends (about 3 h apart at M = 12), so the committed heartbeat shows that a keeper was alive at the last push, not
that it is alive now. Between segments the coordinator relies on `r14/rp14_status.sh` (shard counts from `origin/main`,
heartbeat ages, the final-result count, the poller and keeper process counts from a `/proc` scan; counts only; self-test OK)
at long intervals.

### 6.2 Kill and process matching

There is no `pkill -f` or `pgrep -f`. `r14/rp14_kill.py` is `rp13_kill.py` with the R14 marks (`gate_r14.py shard`, the
`realplayer14` processes, `mm-delay`/`mm-link`, Chromium) and three safety changes: it spares this process **and every
ancestor** (R13 spared only itself and its parent), it never signals the keeper, the final poller, `rp14_m0_restore.sh`, a
gate that is scoring (`gate_r14.py final` / `sim`), or anything of RP13 (`gate_r13.py`, `realplayer13/`, `rp13_`), and `--dry`
prints what it would stop. Its self-test uses a fake `/proc` and a fake `kill`, plus one real child process with a unique mark
(so it never touches a process of the machine). Caution that remains from R13: the marks `multiprocessing.spawn`,
`mm-delay`, `mm-link` and `chrome-linux/chrome` match by substring, so on a machine that plays R14 they stop **any**
such process; run the kill only where the keeper runs. The keeper matches processes through `/proc` (`keeper_r14.sh`
`proc_matches`: a substring of the whole command line; a shell whose own command text contains `gate_r14.py shard` would count
as a running shard, which is why the new scripts match on the argument vector instead; not changed in the keeper).

### 6.3 Harness fixes in `realplayer14` (drafted 2026-11-03 in `pipeline/r14/realplayer14/`; not verified in a browser)

These come from `AUDIT_R14.md` 7.2-7.5 and are specified in `from_findings14.py` section D. `realplayer14/` is a copy of
`realplayer13/` (names `rp14_*`, `RP14_ML`; the controllers and the player's measurement code are unchanged; the diff to
`realplayer13` is `play.py`, `session.py`, `harness.py`, `control.py`, `player.html` and the tests). Status of each item:

| item | state |
|---|---|
| per-window retry inside the lane | **built** (`play._play_job` calls `run_window_with_retry`; the whole window replays in the same order; 7 fake-session tests pass) |
| failed window -> row `{"failed": true, "failure": ...}` that the keeper does not replay and the gate excludes (D11) | **built** (same tests; `gate_r14.cmd_final` tested on synthetic shards) |
| liveness watchdog | **built** (`session.wait_result`, `--quiet 180`, error text "no player event for N s" = class `quiet_hang`; 5 fake-clock tests). It counts player requests and a new loopback `/ping` heartbeat every 5 s from the page, so a slow network is never "quiet". **Risk, open (D11):** a quiet limit shorter than a legitimate silence would fail the same hard window four times and exclude it, which is not random; stage 0 must confirm from pilot logs that the heartbeat keeps the gap under the limit |
| warm-up init fetch retried | **built** in `player.html` (`fetchInit`, 5 attempts, 0.5 s steps); JS syntax checked with `node --check`; **not run in Chromium** |
| browser profile inside the per-session work directory, SIGTERM handler | **built** (`session.py`: `mkdtemp(dir=os.getcwd())`, `signal.SIGTERM` -> exit 143 through the existing `finally`); **not run in a real session** |
| failure class on the interruptions line | **not done**: the class is in each row's `tries`, but the keeper's `interruptions.log` still carries only its own reasons |
| no per-window metrics on stdout | **built** (the print says "played (n retries)" or "FAILED after retries"; a test reads the source) |
| decider death still kills the lane | **built** (a window failure with a dead decider process raises instead of excluding every later window) |

Not verified: that these changes remove the lane-failure classes; that `/ping` and the retry leave the player's timing and the
registered measurements unchanged (a pilot with `realplayer13` against `realplayer14` on the same windows would show it);
the two parity tests copied from `realplayer13/tests` were not re-run here (they need the TRAIN-select cache).

The original list, for reference:
- a per-window retry inside the lane (`run_window_with_retry`) with a `retries` field in the row;
- a liveness watchdog that ends a session silent for 180 s (`quiet_watchdog`), instead of the 1200 s timeout
  (`realplayer13/harness.py:65`);
- the warm-up init fetch retried, since it is the "Failed to fetch" class;
- the browser profile created inside the per-session work directory, with a SIGTERM handler
  (`realplayer13/session.py:101`);
- the failure class (`classify_failure`) on the interruptions line;
- no per-window metrics on stdout.

Without these, one failed session still kills all 8 lanes. That cost about 6% of machine 0's time in RP10
(`AUDIT_R14.md` 7.2).

### 6.4 What is logged where during the run

As specified in `launch_checklist_r14.md` D:

| file | writer | committed |
|---|---|---|
| `p14_runs/rp14_ops/coordinator.log` | coordinator only | yes, by the coordinator |
| `p14_runs/rp14_ops/mK/interruptions.log` | worker K's keeper (and the worker's restart line) | yes, with each shard by the gate |
| `mK/gate_run.log`, `keeper.out`, `heartbeat`, `cleanup.log`, `dry.log` | keeper | no (`.git/info/exclude`, set by `rp14_machine_setup.sh` as in `rp13_machine_setup.sh:13-14`); heartbeat yes once the gate commits it |
| `final_poller.log` | none: `r14/rp14_final_poller.sh` writes only `coordinator.log` (one line when its outcome changes and every 6th cycle, with the pull and gate exit status) | `coordinator.log` is committed by the coordinator. Fixed 2026-11-03: the `final_poller.log` row is removed from `launch_checklist_r14.md` D and the `coordinator.log` row now names the poller's lines |

### 6.5 Interruption classes counted in the report

These are container restart, lane failure (by class once `realplayer14` exists), no new window for 45 min, shard not
running (with its exit code), restart refused, keeper gave up, take-over of K, and session lost to a usage limit. The
counter is `pipeline/r14/operations_count_interruptions.py`. Its paths are hard-coded to `p11_runs`/`p13_runs`, so it
needs the `p14_runs` glob added.

### 6.6 Account capacity

This is the failure that stopped RP13 twice. The first time, the weekly limit stopped all 9 sessions at launch
(`p13_runs/rp13_ops/m0/interruptions.log:4`, as cited by `AUDIT_R14.md` 7.1). The second time, a five-hour limit
stopped 49 FAILED workers at 20:15-21:01Z on 2026-11-02 (`AUDIT_R14.md` 7.1; the coordinator's note is
`coordinator.log:4`). The rules follow:
1. Sessions are created only when `launch-check` returns ok and the coordinator's own last results carry no limit
   signal.
2. Workers make no periodic model turns. One background wait runs per worker, re-armed at its 2-hour timeout.
   `launch_checklist_r14.md` A3 targets under 50k tokens per worker per day. That figure is a target from
   `audit_operations.md` 7.1 and is not measured.
3. After an account-wide failure, no replacements are created until `resetsAt`.
4. RP14 does not launch while RP13 workers are live.

Never work around a limit.

**Reconciling batch versus one pass.** `launch_decision` defaults to `batch=4, ceiling=12`
(`from_findings14.py:452`), while `launch_checklist_r14.md` B2 creates all M sessions in one pass. For R14, run
`launch-check --created 0 --ceiling M --batch M`. A result of M means create all M in one pass. Anything less means do
not start: wait for the reset rather than leave a half-started set.

---

## 7. Stage 5: report

**Who.** The coordinator, after every look of R14 is final and every worker session is archived.

**Contents** (brief lines 116-117), each with its source:

| item | source |
|---|---|
| decision (PASS/FAIL) per look | `TEST_LOOKS.jsonl` `result` lines |
| every primary and secondary test, with difference, CI and p (p shown with its bootstrap resolution, `from_findings14.fmt_p`) | `sealed_confirm14/look.json`, `sealed_test14/look.json`, `sealed_rp14/final.json` |
| the second bootstrap seed | `seed_<report>` in the look files; `real_second_seed` in `final.json` |
| per-controller means in both environments | `rows_final.jsonl` (`real` and `sim` columns per slot), `final.json` `sim_not_registered` |
| every interruption from the ops logs | all `mK/interruptions.log` + `coordinator.log`, counted by class (section 6.5) |
| every deviation | LEDGER `amendment` and `ops` events with commits; take-overs; missing machines |
| the ablations | stage-0 `planner_ablation.py` and comparator-arm results; the secondary arms of D6 |
| limits | the audit's disclosure list: A1 vs dash.js, QoE-tuned comparator settings, P.1203 input and audio, Pensieve as an A2C re-implementation, physics label per simulator column, early-stop caveat for RP10, superiority and non-inferiority counted separately, comparators' unexplained browser gap (rp13risk-5) |

**Tools.** `pipeline/report_tables.py` (untracked on the branch) regenerates `REGISTERED_TESTS.md` from the committed
records only. It needs the R14 look files added to its registry. A descriptive by-machine table can follow
`rp9_describe.py`, but only after the final analysis is committed and only from `rows_final.jsonl`.

**Rule.** The report changes no claim. A result that disappoints is reported as it is, in the LEDGER and in the report
(`AUDIT_PROMPT_R14.md:126-127`).

---

## 8. Consolidated: what makes a look valid, and what is logged before a result is seen

**A look is valid only if all of the following hold:**
1. Its protocol (`PREREG_R14.md`), claim, gate and candidate were committed and locked before the draw (LEDGER `lock`
   event earlier than the draw commit).
2. Its week was drawn once, from never-read months, by metadata only, with a seed committed earlier. The draw is in
   `R14.lock`.
3. A `logged` event for it is in the committed `TEST_LOOKS.jsonl` before it runs. That event binds the candidate, draw
   and lock hashes and the constants, and no `final` result exists.
4. Every lock passes `check`, including the import-graph test. The gate's constants equal the logged ones, unless an
   amendment came first.
5. It runs once, and nobody inspects its rows before its score. The gate commits its result at once.
6. For `test14`: a committed `confirm14` PASS. For `rp14`: all 6000 windows played, merged with an ownership check, and
   scored once.
7. Every deviation is an amendment written and committed before it takes effect.

**Logged before a result is seen:**

| when | record |
|---|---|
| each development iteration | LEDGER `hypothesis` with its acceptance rule (stage 0) |
| freeze | `PREREG_R14.md` commit; LEDGER `freeze`; LEDGER `lock` with the import-graph summary |
| draw | the `SEED` commit; the draw commit; the second LEDGER `lock` |
| each simulator look | `TEST_LOOKS.jsonl` `logged` (committed and pushed) |
| browser look | `TEST_LOOKS.jsonl` `logged` with `machines`/`push_every`/`order_seed`/`windows`; `coordinator.log` launch line with M, `LAUNCH`, capacity answers, creation times |
| any change | `AMENDMENT_RP14_n.md` + LEDGER `amendment` (+ `lock` if a locked file changes) |

---

## 9. Scripts: exists (path) / new in pipeline/r14 (path) / still missing (what)

Updated 2026-11-03 (gap-fill): the rows below marked "drafted" or "new" were written and self-tested that day (section 10.9). A
draft is not a frozen file: nothing here is locked, and every `TODO(Dn)` in them is a decision for stage 0 (section 2.1).

| stage | function | exists on main (path) | new in pipeline/r14 (path) | still missing (what) |
|---|---|---|---|---|
| 0 | simulator v5 runner, R13 pool | `pipeline/r13.py`, `pipeline/r11.py`, `pipeline/r13_variants.py` | - | - |
| 0 | browser pilots | `realplayer13/pilot13.py`, `realplayer11/pilot11.py` | - | committed pilot rows (`realplayer13/runs` does not exist on main) |
| 0 | ablation and comparator arms | - | `planner_ablation.py`, `exp_from_findings.py`, `exp_comparator_hardening.py`, `from_findings14.py`, `comparator14.py` | the full runs (multi-hour; not launched) |
| 1 | protocol | `PREREG_R13.md` (template) | `PREREG_R14.md` skeleton (D1-D12 register, section 8 constants; 25 open `[[Dn]]` markers), `prereg14_check.py` (self-test OK) | the 11 decisions with open markers (D1-D8, D10-D12; D9 has a default only), settled by stage 0; then `prereg14_check.py --freeze` |
| 1 | claim | `pipeline/claim13.py` | `claim14.py` (drafted; equals `claim13` on the same rows and seed; self-test OK) | D2 comparator labels and `NI_OVERRIDES`, D6 arms, D8 final seeds, D11 `MAX_EXCLUDED` |
| 1 | gate | `pipeline/gate_r13.py` | `gate_r14.py` + `gate_r14_selftest.py` (drafted, `DRAFT = True`; wires `check_gate_vs_look`, `owner14`, `check_looks14`, `foreign_windows`, `failure_row`; `dry 12` ran end to end on RP9 windows, 61 self-test checks) | set `DRAFT = False` at the freeze; D1/D2/D3/D10 values; `dry` zero-difference comparison with development rows (section 2.4) is not implemented |
| 1 | lock with import-graph test | `pipeline/lock_r13.py` | `lock_r14.py`, `import_graph.py`, `import_graph_report.md` | TODO markers filled (candidate files, `realplayer14`, PRUNE); uncovered modules and `video_sizes.json` added |
| 1 | external timestamp / OSF | - | (untracked in `pipeline/`, not `r14/`) `prereg_manifest.py`, `OSF_REGISTRATION_R14.md` | owner's registration |
| 2 | draw | `pipeline/draw_r13.py`, `draw9.complete` | `draw_r14.py` | `SEED` value |
| 3 | simulator looks | `gate_r13.py sim` | - | `gate_r14.py sim` (inherits) |
| 4 | worker prompt | `RP13_WORKER.md` | `RP14_WORKER.md` | path update when moved to `pipeline/`; its setup step 4 and the wait command do not need change |
| 4 | launch checklist and resume procedure | - | `launch_checklist_r14.md` | - |
| 4 | keeper | `rp13_machine_keeper.sh` | `keeper_r14.sh` | nothing: `SOCK_GLOB` TODO closed 2026-11-03 (`rp14_decider*.sock` equals the pattern in `realplayer14/harness.py`; new self-test check 8, 49 checks OK) |
| 4 | machine setup | `rp13_machine_setup.sh` | `rp14_machine_setup.sh` (new; `--plan`, `--self-test` 9 checks; the full run is **not run**: it installs packages and builds mahimahi) | a first real run on a worker machine |
| 4 | kill | `rp13_kill.py` | `rp14_kill.py` (new; spares all ancestors; `--dry`; self-test 11 checks) | - |
| 4 | final poller | `rp13_final_poller.sh` | `rp14_final_poller.sh` (new; writes only `coordinator.log`, logs the pull and gate exit status, starts no kill; self-test 13 checks) | - |
| 4 | status (counts only) | `rp13_status.sh` | `rp14_status.sh` (new; M from the gate, heartbeat ages, `/proc` process counts; self-test 9 checks) | - |
| 4 | coordinator restore | `rp10_m0_restore.sh` (RP10) | `rp14_m0_restore.sh` (new; self-test 12 checks) | a real container restart (never exercised) |
| 4 | capacity check | - | `from_findings14.py launch-check` | - |
| 4 | harness | `realplayer13/` | `realplayer14/` (drafted: copy of `realplayer13` + retry, failed rows, liveness watchdog and `/ping`, init-fetch retry, profile in the work dir, SIGTERM cleanup, quiet stdout; 12 fake tests OK) | a pilot in a real browser (none run); the failure class on `interruptions.log`; D11 `RETRIES` and the quiet limit |
| 5 | tables | `rp9_describe.py`, `report_rp2.py` | `operations_count_interruptions.py` | `report_tables.py` (untracked) needs R14 looks; `p14_runs` glob in the counter |

---

## 10. Verification record (commands run for this file, 2026-11-03)

Run with `PYTHONDONTWRITEBYTECODE=1`. Main was only read: `git -C /home/user/fc-abr status --short` printed nothing
afterwards.

1. **Self-tests** (from `/home/user/fc-abr-r14/pipeline/r14`): `python3 import_graph.py --self-test` printed
   `import_graph self-test OK`. `python3 lock_r14.py --self-test` printed `lock_r14 self-test: 9 scenarios passed ...`
   and `lock_r14 self-test OK`. `python3 draw_r14.py --self-test` printed `draw_r14 self-test: 10 checks passed` and
   `draw_r14 self-test OK`. `sh keeper_r14.sh --self-test` printed `keeper self-test OK (fake directory ...)`.
   shellcheck was not run (not available; the implementer's report) and is not verified.
2. **Excluded months** (`cd /home/user/fc-abr/abr_v2 && FCABR_REPO=/home/user/fc-abr python3
   /home/user/fc-abr-r14/pipeline/r14/draw_r14.py --list-excluded`) printed `universe 2022-01..2024-12: 36 months;
   excluded inside it: 22; never read: 14`, the 14 months listed in section 3, and `sha256 of the excluded list:
   63757e788cffd372`.
3. **Import graph** (`python3 .../import_graph.py ../pipeline/gate_r13.py --repo /home/user/fc-abr`) printed
   `== pipeline/gate_r13.py: 134 repository .py files reachable ...`, `== UNCOVERED modules (in the gate's import
   graph, in no lock): 49 ==` and `RESULT: FAIL`. The same for `gate_rp10.py` gave 124 and 47. With `--prune
   pipeline/common.py::scripts_real10_v4` it gave 106 and 21. The last uncovered lines include `pipeline/lock4.py <-
   pipeline/lock5.py:18` and `pipeline/lock5.py <- pipeline/lock6.py:18`. Unlocked data references include
   `_work/scopus/pensieve/video_sizes.json <- abr_v2/src/abr/data/chunk_sizes.py:29`.
4. **Lock status** (`FCABR_REPO=/home/user/fc-abr python3 .../lock_r14.py status --gate pipeline/gate_r13.py`) printed
   `open TODO markers: 5`. It also printed `files to lock: 207; listed but missing: 6` (the `pipeline/r14/*` paths and
   `PREREG_R14.md`, absent on main) and `import-graph test on the files to lock: FAIL (19 problems)`, starting with
   `abr_v2/src/abr/__init__.py`, `abr/data/__init__.py`, `abr/data/chunk_sizes.py`, and including
   `abr/eval/abandon13.py`, `abr/policy/rcabr13.py`, `rcabr8.py`, `lookahead.py`, `riskctl.py`.
5. **Owner rules and loads** (`python3` loop over M in {10, 12, 20, 30, 48, 49, 60}, 6000 windows, seed `i % 5`):
   - `i % M` gives 1 seed per machine for M = 10, 20, 30, 60 and 5 seeds for M = 12, 48, 49.
   - `(i // 5) % M` gives 5 seeds for every M.
   - Both rules give 50 windows per machine in the first segment (`PUSH_EVERY = 50*M`).
   - Loads are equal for M dividing 120. M = 48 gives 125 per machine (a 25-window last segment), and M = 49 gives
     122-123 or 120-125.
6. **Candidate hash**: `sha256sum pipeline/p11_specs/cand_r11c.json` gave `12e335a706aa8abc...`, which equals
   `R13.lock:158`.
7. **Wall times** in section 0.2: `6000/M * 25 / 8 / 60` hours, and `(6000/M/50) * ceil(50/8) * 25 / 60` hours with the
   segment tail.
8. **Branch state**: main HEAD `36ea42a` contains `691ca83` (`git merge-base --is-ancestor`). The worktree is at
   `85eafbe`, which is before the amendment, so the coordinator rebases or merges before committing these files.

9. **Gap-fill scripts (2026-11-03; every command below was run, from `/home/user/fc-abr-r14/pipeline/r14`, with
   `PYTHONDONTWRITEBYTECODE=1`; main was read only, `git -C /home/user/fc-abr status --short` printed nothing and
   `python3 pipeline/lock_r13.py check` printed `R13.lock OK` afterwards).**

   | file | command | result |
   |---|---|---|
   | `rp14_final_poller.sh` | `sh -n`, `dash -n`, `sh rp14_final_poller.sh --self-test` | 13 `ok`, `rp14_final_poller self-test OK` (fake repo; pull exit 3 logged; unchanged cycles logged once; only `coordinator.log` created; a different key order does not match) |
   | `rp14_status.sh` | `dash -n`, `--self-test` | 9 `ok` (bare fake origin; counts, missing worker, heartbeat age, final count, no row content printed) |
   | `rp14_m0_restore.sh` | `dash -n`, `--self-test` | 12 `ok` (origin reset, one log line, no `m0/` file, poller started and not started twice, unfinished rebase / failed lock check / recorded final all refuse) |
   | `rp14_machine_setup.sh` | `dash -n`, `--plan`, `--self-test` | 9 `ok` incl. the lock list equal to `gate_r14.py` `LOCKS`; the full setup was **not run** |
   | `rp14_kill.py` | `python3 -I rp14_kill.py --self-test`, `--dry` | 11 `ok`; `--dry` printed `no R14 process` |
   | `keeper_r14.sh` | `sh keeper_r14.sh --self-test` | `keeper self-test OK` (49 `ok`; new check 8: `SOCK_GLOB` equals the harness's socket pattern) |
   | `claim14.py` | `cd abr_v2 && PYTHONPATH=src:../pipeline python3 .../claim14.py --self-test` | 23 `ok`, `claim14 self-test OK` (synthetic rows; `tests` equals `claim13.tests` on the same rows and seed) |
   | `gate_r14.py` | `... gate_r14.py --self-test` | 61 `ok`, `gate_r14 self-test OK` (throw-away git repo with a bare origin: lock binding, amendments, closed/abandoned looks, commit trailer and push, foreign windows, `final` on synthetic shards incl. failed windows) |
   | `gate_r14.py dry` | `FCABR_REPO=/home/user/fc-abr GATE_DRY_OUT=<scratch> WORKERS=2 python3 .../gate_r14.py dry 12` | exit 0, `{"dry_rp9_12": true, "passed": 151, "of": 360, "second_seed_passed": 152}`: the simulator path (ML specs, `specs13.pool`, `r13.play_one`, `claim14.sim_target`) runs end to end on 12 RP9-week windows (development data). The count is a code-path check on 12 windows, **not a result** |
   | `prereg14_check.py` | `--self-test`; run on the skeleton | 9 `ok`; the skeleton reports 25 open-marker lines covering D1-D8 and D10-D12 |
   | `realplayer14/tests` | `FCABR_REPO=/home/user/fc-abr PYTHONPATH=...  python3 -m pytest -q .../test_play14.py .../test_session14.py` | `12 passed` (fake sessions and a fake clock; no browser) |
   | `realplayer14/player.html` | script extracted, `node --check` | `JS syntax OK` (not run in Chromium) |

   `shellcheck` was not available (not verified with it). Not exercised: a real container restart, a live `git pull` by the
   poller, a real keeper start of `gate_r14.py shard`, a real browser session, `lock_r14.py write` with the new gate.

**Not verified:** the account's usage allowance and the per-worker token figure; the 25 min per window (the protocol's
figure); RP13 shard sizes; simulator look run time; whether `realplayer14` fixes remove the lane-failure classes (drafted and self-tested
with fakes only, never run in a browser); shellcheck cleanliness of `keeper_r14.sh`; a real `lock_r14.py write`, a real draw, and the keeper on a live gate
(none were run); the items listed at the end of 10.9.

---

## 11. Checklist for the next registered test

Tick each line in order. Record UTC and the commit where one is produced. Stop at any line that fails; a failure is
logged, never worked around.

**Preconditions**
- [ ] 1. RP13 has its final analysis on `main`, or a LEDGER event closes it. No RP13 worker session is live.
- [ ] 2. `python3 pipeline/lock_r13.py check` prints `R13.lock OK`.
- [ ] 3. The `claude/r14-audit` branch is rebased or merged onto `main` (at or after 691ca83) and committed by the
      coordinator. Each step gets its own commit with an R14-* LEDGER entry.

**Stage 0: development**
- [ ] 4. For every candidate change: a LEDGER `hypothesis` line with its acceptance rule, committed **before** the run.
- [ ] 5. Runs only on development splits (`rp9`, `dev6`, `devcheck`, `trainsel`, TRAIN), on a machine that plays no test.
- [ ] 6. A LEDGER `dev_result` line per iteration. Rows files are committed (simulator and browser pilots).
- [ ] 7. The full-pool browser pilot on RP9-week windows (`realplayer13/pilot13.py --windows step10`) is committed. It
      decides D7 (the P.1203 input) and checks the browser gaps.
- [ ] 8. Candidate decision written: r11c, or a successor that met the acceptance rule (`AUDIT_PROMPT_R14.md:99-100`).

**Stage 1: freeze**
- [ ] 9. Move the R14 scripts from `pipeline/r14/` to `pipeline/` (list in section 0.3, including `claim14.py`,
      `from_findings14.py`, `prereg14_check.py`, and `realplayer14/` to the repository root), and fix the paths in
      `RP14_WORKER.md`. Keep rejected specs out of `pipeline/p14_specs/`. Re-run every self-test of section 10.9 in the new place.
- [ ] 10. Write `PREREG_R14.md` with D1-D12. Choose M from {10, 12, 15, 20, 24, 30, 40, 60} (M divides 120; at most 49
      ran together before). Choose the owner rule (recommended `(i // 5) % M`), `PUSH_EVERY = 50*M`, 8 lanes, new
      bootstrap seeds and `ORDER_SEED`.
- [ ] 11. Drafts of `claim14.py`, `gate_r14.py`, `rp14_machine_setup.sh`, `rp14_kill.py`, `rp14_final_poller.sh`,
      `rp14_status.sh`, `rp14_m0_restore.sh` and `realplayer14/` exist (section 9, self-tests in 10.9). Settle every `TODO(Dn)`
      in them from the PREREG_R14 decisions, run a browser pilot of `realplayer14` against `realplayer13` on the same windows
      (the drafts are not verified in a browser), and set `gate_r14.py` `DRAFT = False` only in the freeze commit.
- [ ] 12. Fill `lock_r14.py`: `CANDIDATE_FILES`, `HARNESS = "realplayer14"`, the PRUNE decision, the uncovered modules
      (or all of `abr_v2/src/abr/**/*.py`), and `_work/scopus/pensieve/video_sizes.json`.
- [ ] 13. `python3 pipeline/import_graph.py --self-test` prints OK. `python3 pipeline/lock_r14.py --self-test` prints OK.
- [ ] 14. `cd abr_v2 && python ../pipeline/gate_r14.py dry` reproduces the development rows of the 40 windows with 0
      differences.
- [ ] 15. `python3 pipeline/lock_r14.py status` shows 0 TODO markers, 0 missing files and graph OK.
- [ ] 15a. `python3 pipeline/prereg14_check.py pipeline/PREREG_R14.md --freeze` prints `PREREG_R14 check OK`: no open `[[Dn]]`
      marker, D1-D12 in the register, section 8 constants equal to `gate_r14.py` / `claim14.py`, `DRAFT = False`.
- [ ] 16. Commit the protocol and code. Run `python3 pipeline/lock_r14.py write "PREREG_R14 frozen: ..."` and check
      that the LEDGER `lock` event shows `uncovered: 0` and empty `data_refs_unlocked`. Commit and push. Add a LEDGER
      `freeze` event.
- [ ] 17. Owner: read PREREG_R14 and give the go. Optional: register on OSF and take an external timestamp of the freeze
      commit (`prereg_manifest.py`). Both happen before the draw.

**Stage 2: draw**
- [ ] 18. `python3 pipeline/draw_r14.py --list-excluded` shows 14 never-read months (or fewer, if a new look was logged
      since). Record the excluded-list sha256.
- [ ] 19. Set `SEED` in `draw_r14.py`, then commit and push **before** the draw.
- [ ] 20. Run `python3 pipeline/draw_r14.py` once. It prints `confirm14`, `test14`, `rp14` and `skipped_incomplete`.
      Commit and push `pipeline/p14/draw_r14.json` at once.
- [ ] 21. `python3 pipeline/lock_r14.py write "R14 draw committed ..."`. Commit and push. `lock_r14.py check` prints OK.

**Stage 3: simulator**
- [ ] 22. `python pipeline/gate_r14.py log-sim confirm14`. Commit and push `TEST_LOOKS.jsonl`.
- [ ] 23. `cd abr_v2 && python ../pipeline/gate_r14.py sim confirm14`, once. Check that the gate committed the result,
      then push.
- [ ] 24. If confirm14 FAILED: stop. Write the LEDGER entry and go to stage 5 (report the failure). Do not run test14.
- [ ] 25. `log-sim test14`, commit, push. Then `sim test14`, once. The gate commits the result. If it FAILED: stop, and go
      to stage 5.

**Stage 4: browser**
- [ ] 26. `python pipeline/gate_r14.py log-rp`. Commit and push. `LAUNCH = git rev-parse --short origin/main`. Record it
      in `p14_runs/rp14_ops/coordinator.log`.
- [ ] 27. Capacity (`launch_checklist_r14.md` A3). No limit signal in the coordinator's recent results.
      `from_findings14.py launch-check --created 0 --ceiling M --batch M` returns M. The live sessions plus M stay at or
      below the concurrency that worked. The budget is computed. Log the answers. If any answer is "no", wait for the
      reset.
- [ ] 28. `df -h /` on the coordinator shows at least 10 GB free. `origin` is `lFalcoNl/fc-abr-ml`.
- [ ] 29. Create the M sessions `RP14 worker K` (tag `rp14`) in one pass from `RP14_WORKER.md`, with K, M and `LAUNCH`
      substituted. Log the creation times.
- [ ] 30. After 10 minutes, one `list_sessions`: all M are working. Re-create a failed K once. Otherwise follow
      `launch_checklist_r14.md` B4 and C.
- [ ] 31. Start `setsid nohup sh pipeline/rp14_final_poller.sh > /dev/null 2>&1 < /dev/null &` on the coordinator.
      Log it.
- [ ] 32. Receive one `m<K> setup OK <LAUNCH>` and one `m<K> keeper started` per K. A `BLOCKED version` or `BLOCKED lock`
      means fixing the clone, never a file.
- [ ] 33. During the run: `sh pipeline/rp14_status.sh` at long intervals (counts only). Never open `sealed_rp14/` or any
      `gate_run.log`. Never message a worker except for a resume after a limit reset.
- [ ] 34. Lost sessions: follow `launch_checklist_r14.md` C. Take over K with one new session under the same K, and
      never two live sessions with the same K. Log every take-over in `coordinator.log`. After a coordinator container
      restart, run `sh pipeline/rp14_m0_restore.sh`.
- [ ] 35. Any change to M, the owner rule, segments or the harness: an amendment file and a LEDGER `amendment` event,
      committed **before** it takes effect.
- [ ] 36. The final analysis lands on `main` (TEST_LOOKS `rp14` `final: true`). The keepers stop within 20 minutes.
      Archive the worker sessions you created.

**Stage 5: report**
- [ ] 37. Report the decision of each look, every primary and secondary test with difference, CI and p, the second
      seed, and per-controller means in the browser and the simulator (from `rows_final.jsonl` and `final.json`).
- [ ] 38. Report interruptions by class from every `mK/interruptions.log` and `coordinator.log` (the counter with the
      `p14_runs` glob), and every deviation with its commit.
- [ ] 39. Report the ablations and arms from stage 0 and the limits list (section 7).
- [ ] 40. Regenerate `REGISTERED_TESTS.md` (`report_tables.py`). Add a LEDGER `result` and `report` entry. Commit and
      push. Nothing about the claim changes.

---

## 12. Deviations from the brief (stage 4 and the ablation), each needing the owner's sign-off in PREREG_R14

The brief (`AUDIT_PROMPT_R14.md:113-114`) reads: "6000 windows on 10 machines, window i on machine i mod 10, 8 lanes, segments of
50, every window played, one final analysis at alpha 0.05; machine 0 coordinates and runs `final_poller`". R14 departs from it
in four places. None changes the claim, the candidate or a metric. Each is only a draft until PREREG_R14 states it (marker
`[[D10]]` or `[[D11]]`) and the owner signs it off there; until then the brief's value is the default.

| # | brief | R14 draft | reason (finding) | what PREREG_R14 must say |
|---|---|---|---|---|
| 1 | 10 machines | `M` is a parameter that divides 120 (10, 12, 15, 20, ...); 12 proposed, 10 allowed (section 0.2) | operations-1 (`AUDIT_R14.md` 7.1 fix 4): fewer, longer workers spend less usage allowance; M dividing 120 keeps 6000/M windows in whole segments of 50 | the value of M, or "M = 10 as in the brief". PREREG_R14 section 5 already leaves `[[D10]]` open |
| 2 | window i on machine `i mod 10` | `owner(i) = (i // 5) % M` | statistics-6 and leakage-4: with ML seed `i % 5`, `i % M` gives each machine a single seed whenever 5 divides M (computed, section 10.5: 1 seed per machine for M = 10, 20, 30, 60); `(i // 5) % M` gives 5 seeds per machine for every M and equal loads, and is independent of trace content | the owner rule, in the form `(i // 5) % M` (PREREG_R14 section 5 states it already). For M = 10 this is a different assignment from the brief's, so it is a deviation even at the brief's M |
| 3 | "machine 0 coordinates and runs `final_poller`" | the coordinating session is not a worker: it plays nothing and runs only `rp14_final_poller.sh`; worker K = 0..M-1 is an ordinary worker, so there are M workers plus the coordinator | operations-1 and `AMENDMENT_RP13_1.md:67-68`: the coordinator, which must stay alive for the final analysis, is not exposed to a worker's lane load, its CPU contention or its account's usage limit; the same arrangement ran on RP13 | the coordinator plays nothing and writes only `coordinator.log`; M counts workers only |
| 4 | "every window played" | every window is played; one that fails 1 + `RETRIES` whole-window attempts is recorded as `{"failed": true, ...}`, is excluded from every slot of the analysis and is listed; the ML-slot-worst-case imputation is reported as a sensitivity only; more than `MAX_EXCLUDED` failures stop the scoring | statistics-8: without a rule, one window that always fails blocks "all 6000 windows" for ever (`gate_r13.py:351-354`) | D11: `RETRIES`, `MAX_EXCLUDED`, the primary exclusion rule and the sensitivity. `claim14.MAX_EXCLUDED` is `None` now, and then `final` refuses to score when any window failed (`claim14.py:112-113`) |

Reconciliation of "every window played" with D11. The sentence in section 5 and in PREREG_R14 section 5 ("Every window is played")
is a statement about the attempt: every window is tried up to 1 + `RETRIES` times in the same order and lane. It is not a promise
that every window has a row of metrics. The gate treats a failed row as accounted for (`gate_r14.py:483-484`: `failed` and
`good` are separated, `claim14.final(..., failed)`), so the "N of 6000 windows not yet played" message appears only for windows
with neither a metric row nor a failed row. The exclusion is not random if the failure depends on the window (a hard trace that
times out), which is the reason for `MAX_EXCLUDED`, the quiet-limit check of section 6.3 and the worst-case sensitivity. The
sentence in PREREG_R14 section 5 should read "every window is played or, after `RETRIES` further attempts, recorded as failed
under D11; the one final analysis runs when all windows are accounted for".

Further departure, the ablation (brief 3.6, "design and run" the ablation "in a small browser pilot"): the browser leg is
drafted (`realplayer14/control.py` `ablation_spec`, `realplayer14/pilot14.py`, `tests/test_control14_arms.py`; stage-0 table
row, section 1) but **not run**: it needs a real 8-lane machine for about 10 h and there is none. If it is not run before the
freeze, the freeze must say so under "limits" (section 7 of PREREG_R14), and `AUDIT_R14.md` section 10 row 2, which still reads
"specified in 6.3, not built; `realplayer13/control.py:58-65,74-79` cannot resolve the arms", should read "arms and pilot script
built and fake-tested in `pipeline/r14/realplayer14/`; the browser pilot is not run" (this file may not write `AUDIT_R14.md`;
the coordinator edits it).
