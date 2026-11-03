# AUDIT_R14F: the Fable re-audit of R14 (audit of record)

Date: 2026-11-03. Branch `claude/r14-fable`, HEAD `187e9ef1` when this file was written (`git rev-parse --short HEAD`).

**What this file supersedes.** This file is the audit of record for R14. It supersedes `pipeline/AUDIT_R14.md` (the Opus audit,
46 findings) as the audit of record. `AUDIT_R14.md` stays in the tree as history and is not edited.

**Snapshot and paths.** The audit snapshot is commit `08d1218e` ("R14F phase A: all verdicts harvested; findings index complete").
Every `file:line` cite below refers to the paths at that commit, exactly as the finders and verifiers cited them. After the
snapshot, commit `187e9ef1` moved the R14 runtime drafts with `git mv` (DECISIONS.md, 2026-11-03 15:12Z entry):
`pipeline/r14/{gate_r14,gate_r14_selftest,claim14,lock_r14,import_graph,draw_r14,from_findings14,dry_compare_r14,prereg14_check,test_from_findings14}.py`,
`pipeline/r14/{keeper_r14.sh,rp14_*.sh|py}` and `pipeline/r14/{RP14_WORKER,launch_checklist_r14,PREREG_R14}.md` now live in `pipeline/`,
and `pipeline/r14/realplayer14/` now lives at `realplayer14/` in the repository root. So a cite such as
`pipeline/r14/gate_r14.py:93` or `realplayer14/play.py:52` (the finders often wrote the harness without the `pipeline/r14/`
prefix) means the file at that path in `08d1218e`; today it is `pipeline/gate_r14.py` or `realplayer14/play.py`. The move
changed one line of content (the PREREG_R14 title line, "SKELETON" -> "DRAFT, not frozen"); `git diff 08d1218e 187e9ef1` shows
8 insertions and 9 deletions over 35 renamed files. The experiments, audit notes and results stay under `pipeline/r14/`
(`exp_*.py`, `comparator14.py`, `planner_ablation.py`, `results_*`, `rp13risk_*`, `audit_*.md`, `fix_*.md`). `PIPELINE_R14.md` was already in `pipeline/` and did not move.
Nothing in this audit was re-checked after the move unless it says so.

**Sign convention (read this before any number).** All paired differences quoted from D1 (`score.txt`) and from RP13
(`final.json`) come from `claim13.one` (`pipeline/claim13.py:39-45`). It is called with `a` = the ML and `b` = the comparator
(`claim13.py:62`), and `claim13.py:40` sets `diff = (a - b) if HIGHER.get(m) else (b - a)`. So for a higher-is-better metric
(QoE, P.1203, SSIM, bitrate) the diff is ML minus comparator; for a lower-is-better metric (rebuffer, stall count, longest stall,
stalled share, startup) it is **comparator minus ML**. A positive diff always favours the ML. In `score.txt`, "lost" means "a
registered-type test the ML does not pass"; it does not always mean the ML is worse on average. Example: "vs cons_robustmpc_h8
... rebuffer_s +0.011 p0.051" means the ML rebuffers 0.011 s per window less than cons_robustmpc_h8 on average, and the test
still fails because p 0.051 is above 0.05.

**Method in 5 lines.**
1. Seven Opus finders, one per area (fairness, metrics, statistics, leakage, planner, rp13risk, operations), each re-checked every Opus finding in its area and hunted new ones (`pipeline/r14f/briefs/finder_<area>.md`).
2. Each finder wrote a note (`pipeline/r14f/reaudit_<area>.md`) and a JSON file (`pipeline/r14f/json/find_<area>.json`): 98 findings, 46 existing and 52 new.
3. Every finding was judged by two independent Opus skeptics, a refute lens and a reproduce lens, in batches of 5 (`verdict_<area>_b<k>_<lens>.json`, 44 files, 22 batches).
4. `pipeline/r14f/consolidate.py` merged them: kept only if every lens present holds it; disputed if the lenses split; dropped if none holds; unverified if no lens; final severity = the lowest of finder and verifier severities; the finder's status label stands only if every lens accepts it, else "label disputed".
5. This file was written from those inputs; where a verifier corrected a finder's number or line, the corrected value is used and the correction is named.

**RP13's registered result (read only from committed files).** `pipeline/TEST_LOOKS.jsonl` (last line, 41 lines in all),
`pipeline/LEDGER.jsonl:405` (event `result`, look `rp13`, 2026-11-03T14:43:02Z, commit 9a8f3bc) and
`pipeline/p13_runs/sealed_rp13/final.json`: **FAIL, 58 of 60**, 4900 windows of 2023-12-01..07 in the real browser, under
Amendment RP13-2 (machines 7, 8, 51..59 stopped unplayed). The second seed is also FAIL 58 of 60. The two failed tests:

| test | diff (sign as above) | 95% CI | p | reading |
|---|---|---|---|---|
| P.1203 vs BBA (superiority) | +0.0032 | [-0.0044, 0.0108] | 0.209 (second seed 0.212) | ML ahead by 0.0032 MOS, not significant |
| stall_count vs RobustMPC (superiority) | +0.0033 | [-0.0010, 0.0075] | 0.074 (second seed 0.075) | ML stalls 0.0033 times per window **less** than RobustMPC, not significant |

The LEDGER result line (`LEDGER.jsonl:405`) words the second test as "+0.0033 stalls/window against the ML". That is a wording
error: by `claim13.py:40` a positive diff on a lower-is-better metric is comparator minus ML, so the ML stalled slightly less, and
the test failed only because p = 0.074 is above alpha 0.05 (the reproduce verifier of rp13risk-3 makes the same point). The
other 58 tests pass, including every test against Fugu, MPC, BOLA and Pensieve, and QoE, rebuffer and SSIM against BBA and
RobustMPC. The SSIM non-inferiority test vs BBA passed with diff -0.1398 dB, CI [-0.1462, -0.1335], margin 0.2. The simulator
replay of the same 4900 windows passes 60 of 60; it is reported in `final.json` as `sim_not_registered` and is not decisive (in it,
P.1203 vs BBA is +0.0347, p 0.0001, and stall_count vs RobustMPC is +0.0073, p 0.0001). No RP13 row was opened.

---

## 1. One-page summary

**Verdict in one line.** RP13 failed on exactly the two tests the Opus audit flagged, and the R14 drafts are not yet registrable:
the claim structure (P.1203 input and test form, stall-conservative comparators, TTP-MPC) is undecided with development evidence
already showing which choices fail, and the drafted gate refuses the owner's M=50 layout.

**What is wrong (high and medium findings that matter for R14).**

- *The P.1203 test has no robust form.* On the registered 4K input the ML barely beats BBA in the browser (RP13: +0.0032, p 0.209)
  (rp13risk-1, high). On the D7 default input (1080p, study ladder, audio 5) the ML loses P.1203 to BBA by -0.076 with p 1.000 in
  the simulator, and to BOLA, Pensieve, MPC, TTP-MPC and the conservative MPC and RobustMPC settings too (F-fairness-1, F-rp13risk-1,
  F-statistics-5, metrics-1, all high). That input is also blind above 6 Mb/s: it scores 6 Mb/s (4.6077) above 10 and 16 Mb/s
  (4.5947), an outcome-independent validity defect (F-metrics-1, high). More windows do not fix it (F-rp13risk-2, high). The R14
  harness and claim still compute only the registered 4K key (F-metrics-2, F-rp13risk-3, medium), and the evidence D7 names does
  not exist (F-metrics-3, rp13risk-2, medium).
- *The comparators are not at their strongest stall settings.* They sit at QoE-max points (fairness-1, high). Against
  stall-conservative RobustMPC h8 the ML does not pass 5 stall tests in D1 (rebuffer +0.011 p 0.051), and against the dash.js-rule
  RobustMPC and BOLA it does not pass any of the 5 stall tests (fairness-2, high). The conservative rule was chosen after r9i numbers were
  seen and picks other points under physics v5 (F-fairness-2, medium). TTP-MPC, the closest linear-QoE competitor, is out of the
  pool (fairness-4, medium). The harness cannot play any of the added arms (F-fairness-3, medium).
- *RobustMPC stall count is a real risk, not a refuted one.* The finder called the Opus "one in five" risk refuted; both verifiers
  overturned that and RP13 then failed that very test (rp13risk-3, see 3.6).
- *The drafted gate and documents contradict the owner's layout.* `protocol_problems(50,3000,6000)` refuses M=50 (F-statistics-1,
  F-leakage-2, F-operations-1, F-rp13risk-5); every tool assumes the coordinator plays nothing, but under the owner's plan it plays
  machine 0 (F-operations-2, medium).
- *Missing rules that RP13 needed.* No registered rule for machines that never start or finish (F-statistics-2, F-operations-5 high,
  F-rp13risk-6); no rule for windows that fail repeatedly, and whole-window retries turn a transient machine fault into permanent
  exclusions (statistics-8, F-statistics-4, F-operations-3 high); the D11 worst-case sensitivity is degenerate (F-statistics-3).
- *Lock and amendment integrity.* `check_gate_vs_look` accepts a gate still running old constants (F-leakage-1); the lock misses 23
  modules and a data table (leakage-2); R14.lock cannot be written because of the walk's own dynamic import (F-leakage-3); the walk
  resolves the harness to realplayer9 (F-leakage-4); nothing forces the pull (leakage-1).
- *Capacity and operations.* The usage limit and the 50-session edge (operations-1 high, F-rp13risk-6); worker waits that exit on
  old log lines (F-operations-4); a Chromium check that hashes a different binary than the one played (operations-6).
- *Planner and ablation.* The planner share is still unmeasured (planner-1); no browser ablation has run and none has analysis
  code (planner-3, F-planner-3); no drafted pilot measures the R14 pool in the R14 harness (F-rp13risk-4, high).

**Why RP13 failed and what that confirms.** Both failed tests were forecast. P.1203 vs BBA: AUDIT_R14 put P(pass) at about 0.64;
the finder re-derived 0.626 at 4900 windows; RP13 gave +0.0032 against a projected margin of 0.0183 (F-rp13risk-2), which is a
small true browser margin, not a lack of power. The verifiers note the simulator-to-browser shift for BBA P.1203 (+0.0347 sim vs
+0.0032 real, shift -0.0315) is inside the audit's assumed -0.035 +/- 0.020 (F-rp13risk-1). RobustMPC stall count: the model's P(pass)
is 0.87/0.85 with correct SEs and 0.81/0.79 at the draft tau 0.006 (rp13risk-3); RP13 failed it at p 0.074 with the ML ahead on
average. RP13 therefore confirms rp13risk-1 and fairness-1's direction, refutes the finder's refutation of rp13risk-3, and shows that
R13's primary list (which PREREG_R14 D5 keeps by default) contains two tests that fail in the browser.

**What must change in the R14 protocol (decision list; section 4 has the evidence; all proposals, none frozen).**
D1 keep r11c. D2 TTP-MPC in the pool, P.1203 against it as non-inferiority with an externally justified margin. D3 register the
conservative settings as fixed specs; stall tests against them as NI or a Pareto claim, not "beats both". D4 A1 relabelled as the
study's rule, dash.js-rule arms secondary. D5/D7 decide the P.1203 input and test form together, with D1 on the table and
disclosed. D6 descriptive ablation arms with CIs, and either a committed browser pilot or "no browser ablation". D8 state B and CI
levels; co-report robustness p values. D9 one fixed look each, with a power table. D10 M=50, 60-window segments, PUSH_EVERY 3000,
owner `(i//5)%50`, coordinator plays m0. D11 retries with backoff, machine-level failures replay unseen, MAX_EXCLUDED set,
tipping-point sensitivity, and a missing-machine rule with a minimum analysed n. D12 amendment binding, lock contents, S11 closed,
R13.lock 5906ef80 as base, and the disclosure list.

**What must be fixed in the tooling before any freeze.** Gate protocol check and self-test for M=50 (F-statistics-1, F-leakage-2,
F-operations-1); `check_gate_vs_look` (F-leakage-1); lock_r14 to 0 problems: 23 modules, video_sizes.json, ops scripts, a declared
dynamic-import exemption, one harness path (leakage-2, F-leakage-3, F-leakage-4, F-leakage-5); the chosen P.1203 key in
realplayer14 rows, gate_r14 and claim14 (F-metrics-2, F-rp13risk-3); chosen arms in control.py, gate_r14, claim14 and the page with a
parity test (F-fairness-3); per-attempt failure logging, backoff, machine-level shard stop (statistics-8, F-operations-3); m0 keeper
restore and a dev-job guard (F-operations-2); worker wait and heartbeat (F-operations-4); Chromium staging hash (operations-6);
hard-coded `/home/user/fc-abr` paths (F-fairness-7, F-metrics-5, F-planner-5, F-rp13risk-7, F-operations-8); an ablation scorer
(F-planner-3); test assertions (F-planner-4); the stale `test_abandoned_look_is_closed` (F-fairness-7 verifier).

**What needs the owner's yes.** (1) The P.1203 claim form: drop from primary superiority, keep the registered 4K input primary, or
NI on the study-ladder input (D5/D7; claim-shaping). (2) The conservative-comparator claim form: NI margin or Pareto (D3). (3) The
TTP-MPC P.1203 NI margin (D2). (4) Whether to spend about 10-12 h of an 8-lane machine on a full-pool browser pilot and the ablation
pilot before the freeze, or register "no browser ablation" (D6, F-rp13risk-4). (5) Coordinator plays m0 (owner's plan) with the m0
keeper path, or stays a non-player; 60- or 40-window segments (D10). (6) B = 10,000 or 100,000 (D8). (7) The minimum analysed n of
the missing-machine rule (D11). (8) Whether a near-tie comparator becomes primary at 12,000 windows (F-statistics-6). (9) The
report title change ("under rule A1", fairness-5).

---

## 2. Findings index

Columns: final severity from `consolidate.py` (high = can make R14 unregistrable, invalid or lose the claim; medium = changes the
protocol or the claim wording; low = hygiene or disclosure); status vs the Opus audit (for an existing finding: the finder's status
and the Opus audit's final severity from `AUDIT_R14.md` lines 95-154; for a new one: "new" and its status label); verification
(what the two lenses said; "label disputed" names the lens that rejected the status label). All columns come from
`consolidate.py`'s last run, made at the end of writing with all 44 verdict files present.

| area | id | kind | title (short) | final sev | status vs the Opus audit | verification | what R14 does about it |
|---|---|---|---|---|---|---|---|
| fairness | fairness-1 | existing | Comparator settings are QoE-max and sit at the stall-worst end of their grids | high | needs_registration (Opus final: medium) | both lenses hold | Register RobustMPC h8 mu16 own, MPC h8 mu24 lowest, BOLA bt12 lowest as fixed specs; stall tests vs them NI or Pareto (D3) |
| fairness | fairness-2 | existing | The comparators' A1 rule is not dash.js's AbandonRequestsRule | high | needs_registration (Opus final: medium) | both lenses hold | Relabel A1 as the study's rule (page, abandon.py, report); dash.js-rule arms as simulator secondaries (D4) |
| fairness | fairness-3 | existing | Fugu's TTP runs beyond its training chunk sizes and is optimistic on large... | low | still_true (Opus final: medium) | both lenses hold | Disclose the TTP bias; keep a1_fugu_bc descriptive; no retraining (D12) |
| fairness | fairness-4 | existing | Dropping TTP-MPC removed the closest linear-QoE competitor | medium | needs_registration (Opus final: medium) | both lenses hold | TTP-MPC back in the primary pool; P.1203 vs TTP-MPC as NI with a stated margin (D2) |
| fairness | fairness-5 | existing | The comparator + ML trigger arm is not registered and the title omits the a... | low | needs_registration (Opus final: low) | both lenses hold | Comparator + ML-trigger arms descriptive under D6; add 'rule A1' to the title |
| fairness | fairness-6 | existing | BBA and BOLA decide on the decision-time buffer | low | needs_registration (Opus final: low) | both lenses hold | Keep decision-time BBA/BOLA primary; disclose that send-time BBA is slightly stronger on stalls |
| fairness | fairness-7 | existing | Pensieve-Puffer is this study's A2C re-implementation, trained without A1 | low | still_true (Opus final: low) | both lenses hold | Rename Pensieve as the study's A2C re-implementation; state stall comparison per metric |
| fairness | fairness-8 | existing | BOLA's throughput safeguard and parameters differ from dash.js | low | still_true (Opus final: low) | both lenses hold | Reword BOLA description or add a dash.js-faithful BOLA as a disclosed arm |
| fairness | fairness-9 | existing | tcpinfo.py cites a test that does not exist | low | still_true (Opus final: low) | both lenses hold | Fix the tcpinfo docstring or add a bytes_acked check to machine setup |
| fairness | fairness-10 | existing | Fugu's startup rule and the TCP_INFO effect sign were settled on 30-60 windows | low | still_true (Opus final: low) | both lenses hold | Restate 'can only flatter' as a limit of unknown sign |
| fairness | F-fairness-1 | new | The PREREG_R14 D7 default P.1203 input makes the ML lose P.1203 superiority... | high | new, needs_registration | both lenses hold | Decide D7 and D5 together; no P.1203 superiority on the study-ladder input |
| fairness | F-fairness-2 | new | The stall-conservative 'pre-stated rule' is post hoc and picks other points... | medium | new, needs_registration | both lenses hold | Register conservative arms as fixed specs; disclose post hoc choice and report the v5 replay |
| fairness | F-fairness-3 | new | The R14 browser harness and claim cannot play the arms the fairness fixes add | medium | new, still_true | both lenses hold | Wire chosen arms into control.py, gate_r14, claim14, page with a parity test, or register them simulator-only |
| fairness | F-fairness-4 | new | D1's ML unit (5-seed mean) is stronger than the registered units, so D1's l... | medium | new, needs_registration | both lenses hold | Compute dev evidence for margins and pool in the registered units (seed i%5, per seed) |
| fairness | F-fairness-5 | new | The send-time BOLA arm does nothing at bt6, and send-time BOLA bt12 can nev... | low | new, still_true | both lenses hold | Report sb_bola as equal to BOLA or drop it; never wrap bt12 |
| fairness | F-fairness-6 | new | The dash.js arm's stable-buffer exemption can never fire in this player | low | new, still_true | both lenses hold | Describe the dash.js arm as dash.js's rule in a 15 s-buffer player |
| fairness | F-fairness-7 | new | The fairness tooling is hard-wired to a checkout path that does not exist here | low | new, still_true | both lenses hold | Repo root from env var or __file__ before tests count as launch evidence |
| metrics | metrics-1 | existing | P.1203 rests on 4K display / 144p-2160p ladder; the input alone flips the M... | high | needs_registration (Opus final: medium) | both lenses hold | Choose the P.1203 input and test form with D1 on the table (D5/D7); disclose it |
| metrics | metrics-2 | existing | Audio fixed at O21=5; 'explicit audio' is cosmetic; warning still leaks on... | medium | needs_registration (Opus final: low) | both lenses hold | Name the metric 'P.1203 mode 0, video-only, audio fixed at MOS 5'; AAC-128 as sensitivity |
| metrics | metrics-3 | existing | SSIM table not regenerable; 60- vs 49-segment means | low | still_true (Opus final: low) | both lenses hold | Add sha256 provenance of clips and encodes before the lock; quote 49-segment means |
| metrics | metrics-4 | existing | Nominal bitrates; P.1203 told h264 30 fps for VP9 29.97 fps | low | needs_registration (Opus final: low) | both lenses hold | One sentence in PREREG_R14 section 2 (h264/30 fps declared, nominal bitrates) |
| metrics | F-metrics-1 | new | On R14 input P.1203 is blind to top three rungs and ranks 6 Mb/s above 10/1... | high | new, needs_registration | both lenses hold | Cite as the outcome-independent reason in D7; mean SSIM dB NI as the quality guard |
| metrics | F-metrics-2 | new | R14 browser rows and claim14 still test the registered 4K P.1203 input | medium | new, still_true | both lenses hold | Store the registered P.1203 key in real and sim rows; claim14 and prereg14_check assert it |
| metrics | F-metrics-3 | new | PREREG_R14 D7's named evidence is absent; P.1203 input choice is now outcom... | medium | new, needs_registration | both lenses hold | State that the P.1203 decision followed D1; correct the D7 evidence column |
| metrics | F-metrics-4 | new | P.1203 recency makes the artificial 49-segment window end decisive | low | new, needs_registration | both lenses hold | Disclose that P.1203 treats the window cut as session end |
| metrics | F-metrics-5 | new | P.1203 parity repo test does not run on this checkout | low | new, still_true | both lenses hold | Default MAIN to the checkout or honour FINDINGS_REPO in use_repo |
| metrics | F-metrics-6 | new | Two different QoE_hd utility tables | low | new, still_true | both lenses hold | Report only metrics3 qoe_hd; never quote hd_qoe |
| statistics | statistics-1 | existing | RP10 margins carry early-stopping bias | low | needs_registration (Opus final: medium) | both lenses hold | Fill the D12 caveat (corrected ~0.0235 s); never size R14 from RP10 margins |
| statistics | statistics-2 | existing | Percentile bootstrap p most favourable on thin stall tests | low | needs_registration (Opus final: low) | both lenses hold | Co-report cluster sign-flip and cluster-robust t as non-decisive (D8) |
| statistics | statistics-3 | existing | Abandoned S11 missing from record of registered tests | low | still_true (Opus final: low) | both lenses hold | Append the S11 abandoned line; list S11 and 2024-08 in the R14 report |
| statistics | statistics-4 | existing | NI tests add almost no evidence; counts overstate | low | still_true (Opus final: low) | both lenses hold | Count superiority and NI separately in claim14 and the report |
| statistics | statistics-5 | existing | Bootstrap resolution and interval labels | low | needs_registration (Opus final: low) | both lenses hold | Decide B in D8; chunked bootstrap if 1e5; print CI level per line |
| statistics | statistics-6 | existing | ML seed confounded with machine | low | fixed (Opus final: low) | both lenses hold | Register owner14; gate check must accept M=50 (F-statistics-1) |
| statistics | statistics-7 | existing | Per-window metrics in worker logs | low | fixed (Opus final: low) | both lenses hold | None (worker logs carry no metric) |
| statistics | statistics-8 | existing | No rule for repeated window failure | medium | needs_registration (Opus final: low) | both lenses hold | D11 states N, MAX_EXCLUDED, primary rule, sensitivity; store every attempt's slot/class |
| statistics | F-statistics-1 | new | Drafted gate rejects the owner's layout M=50/PUSH_EVERY=3000; PREREG D10 stale | medium | new, still_true | both lenses hold | D10: M=50, SEGMENT=60, PUSH_EVERY=3000, coordinator=m0; rewrite the gate check |
| statistics | F-statistics-2 | new | No pre-registered rule for machines that never finish | medium | new, needs_registration | both lenses hold | Register an outcome-blind machine/segment drop-out rule with a minimum analysed n |
| statistics | F-statistics-3 | new | D11 worst-case sensitivity is degenerate | low | new, still_true | both lenses hold | Replace the 1200-s imputation with a tipping-point report |
| statistics | F-statistics-4 | new | Excluding a failed window from all slots favours the failing slot | medium | new, needs_registration | both lenses hold | Per-attempt slot logging, failure-by-slot table, tipping point next to the decision |
| statistics | F-statistics-5 | new | D3/D7 defaults make the registered R14 claim fail on development evidence | high | new, needs_registration | both lenses hold | Choose the claim structure (P.1203 input, conservative arms) before the lock, with D1 disclosed |
| statistics | F-statistics-6 | new | Power of the single 6000-window look and the 3-look chain | medium | new, needs_registration | both lenses hold | Power table per primary test; dash.js arms secondary at 6000 |
| statistics | F-statistics-7 | new | RP13-2 reweights the ML-slot estimand; per-seed browser numbers stay machin... | low | new, needs_registration | both lenses hold; label disputed (refute) | Disclose seed weights and per-seed machine confounding; claim wording 'uniform mixture of 5 seeds' |
| statistics | F-statistics-8 | new | P.1203 NI margin vs TTP-MPC would be set after seeing the dev gap | low | new, needs_registration | both lenses hold | Justify the TTP-MPC P.1203 NI margin externally; disclose it was set after D1 |
| leakage | leakage-1 | existing | Stale clone can play under an old gate; nothing scripted forces the pull | medium | still_true (Opus final: low) | both lenses hold | Keeper pulls and checks HEAD == LAUNCH; gate re-execs or refuses if its file changed |
| leakage | leakage-2 | existing | Lock chain misses runtime modules and the segment-size table | medium | still_true (Opus final: low) | both lenses hold | Add the uncovered modules, video_sizes.json; lock_r14 status 0 problems at freeze |
| leakage | leakage-3 | existing | Gate does not bind the look's lock hash or protocol constants | low | fixed (Opus final: low) | both lenses hold | Keep the binding; fix F-leakage-1 |
| leakage | leakage-4 | existing | One ML seed per machine | low | fixed (Opus final: low) | both lenses hold; label disputed (refute) | Register owner14; make the gate accept M=50 (F-leakage-2) |
| leakage | leakage-5 | existing | Abandoned S11 look still executable | low | needs_registration (Opus final: low) | both lenses hold | Declare S11 closed in PREREG_R14; append an abandoned line; disclose gate_s11 ignores it |
| leakage | leakage-6 | existing | Brief names abandon10_s*.pt as the trigger | low | fixed (Opus final: low) | both lenses hold | Derive CANDIDATE_FILES from the spec at freeze |
| leakage | F-leakage-1 | new | check_gate_vs_look accepts a gate whose in-memory constants are still the o... | medium | new, still_true | both lenses hold | Take effective constants from the latest amendment; refuse looks missing keys; fix self-test :147 |
| leakage | F-leakage-2 | new | R14 gate refuses the owner's browser layout (M=50, 60-window segments, PUSH... | medium | new, still_true | both lenses hold | SEGMENT=PUSH_EVERY/M; rule 'PUSH_EVERY % (5M) == 0'; register as D10 |
| leakage | F-leakage-3 | new | R14.lock can never be written as designed: the walk's own dynamic import ca... | medium | new, still_true | both lenses hold | Declared dynamic-import exemption in lock_r14, or a constant import |
| leakage | F-leakage-4 | new | Import walk resolves the gate's harness imports to realplayer9, not realpla... | medium | new, still_true | both lenses hold | One harness path for gate, lock and disk; explicit search root; no ambiguous play.py |
| leakage | F-leakage-5 | new | Worker-side operational scripts are in no lock | low | new, still_true | both lenses hold | Add keeper, setup (incl. rp9_machine_setup.sh), poller, kill, m0 restore, status scripts and RP14_WORKER.md to NEW |
| leakage | F-leakage-6 | new | Third-party runtime is unpinned and unhashed (P.1203 library, torch, numpy,... | low | new, needs_registration; dropped | both lenses: does not hold; label disputed (reproduce) | Dropped; residual: per-shard environment record, hashed installs, reconcile requirements-lock (torch 2.2.2) with setup pins (2.14.1) |
| leakage | F-leakage-7 | new | R14 locks R13.lock and the R13 chain while RP13's final is still pending | low | new, needs_registration; dropped | both lenses: does not hold; label disputed (refute, reproduce) | Dropped; residual: PREREG_R14 cites R13.lock 5906ef80 as part of the locked base |
| leakage | F-leakage-8 | new | Shallow clone: history claims before 2026-10-30 cannot be re-derived here | low | new, still_true | both lenses hold | Freeze session uses a full clone; PREREG_R14 cites commit ids |
| planner | planner-1 | existing | Planner share never measured for r11c / physics v5 / R13 pool | medium | still_true (Opus final: low) | both lenses hold | Finish R14F-dev-1 and commit rows, score_all.json and a LEDGER dev_result before freeze |
| planner | planner-2 | existing | 'Paper must claim the system, not the planner' | low | refuted (Opus final: refuted) | both lenses hold | Qualify FINAL_REPORT_2026.md:106 or replace it with R14F-dev-1 numbers |
| planner | planner-3 | existing | No browser ablation exists; realplayer13 cannot run one | medium | needs_registration (Opus final: low) | both lenses hold | Play pilot14 before freeze and commit rows, or register 'no browser ablation' (D6/limits) |
| planner | planner-4 | existing | Audit brief named the wrong trigger files (= leakage-6) | low | fixed (Opus final: low) | both lenses hold | None; keep the D1 model list with sha256s |
| planner | planner-5 | existing | R13 dev and browser pilot rows cited in LEDGER are not in the repo | low | still_true (Opus final: low) | both lenses hold | Disclose in PREREG_R14 section 0 that these figures exist only in the LEDGER |
| planner | F-planner-1 | new | D2 stall guard F2 is below the resolution of its sample, but SSIM-level arm... | low | new, still_true | both lenses hold | Do not relax F2 post hoc; keep r11c; any future SSIM fix needs an absolute stall NI margin |
| planner | F-planner-2 | new | LEDGER:401 says 'all 22 arms fail F2'; it is 20 of 22 | low | new, still_true | both lenses hold | Append a LEDGER correction (20 of 22 fail F2) |
| planner | F-planner-3 | new | The browser ablation has no analysis code | medium | new, still_true | both lenses hold | Commit a scorer and a LEDGER hypothesis before any browser ablation row exists |
| planner | F-planner-4 | new | test_control14_arms.py assertions are weaker than its docstring | low | new, still_true | both lenses hold | Remove 'or True', assert abandonments > 0, add an A1 rung-parity test |
| planner | F-planner-5 | new | pilot14.py defaults to a missing checkout and turns off the seal guard | low | new, still_true | both lenses hold | Require FCABR_REPO; handle rp9 access by a scoped puffer6 change, not a blanket SEALED_OK |
| planner | F-planner-6 | new | Planner ablation leaves out the stall-conservative comparators the ML canno... | low | new, still_true | both lenses hold | Add cons_robustmpc_h8 +/- trigger as descriptive arms, or state the decomposition is from TTP-MPC+A1 only |
| planner | F-planner-7 | new | Planner share is a bare ratio with no uncertainty; R14F-dev-1's 'mainly' ha... | low | new, still_true | both lenses hold | Report contrasts with CIs; define 'mainly' numerically before reading or drop the word |
| planner | F-planner-8 | new | r11c's freeze over R13 variants rests on small, single-seed, uncommitted ru... | low | new, still_true | both lenses hold | Disclose in D1 that the max_up/refetch rejections exist only in the LEDGER |
| rp13risk | rp13risk-1 | existing | P.1203 vs BBA near coin flip in the browser (ML false abandonments, rung-0... | high | still_true (Opus final: high) | both lenses hold | Register the P.1203 test form and input deliberately (D5/D7); committed full-pool pilot |
| rp13risk | rp13risk-2 | existing | Development browser evidence behind the freeze not in the repo | medium | still_true (Opus final: medium) | both lenses hold | Run and commit a full-pool pilot in the R14 harness before the freeze |
| rp13risk | rp13risk-3 | existing | RobustMPC stall-count 'one in five' risk | high (see 3.6) | Opus 'refuted' overturned: still_true (RP13 failed this test) | both lenses reject the finder's 'refuted'; Opus risk stands | Opus risk stands: state pre-run P(pass) for stall_count vs RobustMPC; dash.js/conservative stall tests secondary or NI |
| rp13risk | rp13risk-4 | existing | Mean-SSIM NI vs BBA headroom 0.05-0.09 dB | low | needs_registration (Opus final: low) | both lenses hold | Disclose as a forecast risk in PREREG_R14 limits |
| rp13risk | rp13risk-5 | existing | Comparators' browser-vs-simulator gap largest and unexplained | low | still_true (Opus final: low) | both lenses hold | Disclose; optionally log the planner throughput estimate in the R14 pilot |
| rp13risk | rp13risk-6 | existing | 'Simulator on the same windows' was physics v4 | low | needs_registration (Opus final: low) | both lenses hold | Label each simulator column with its physics in PREREG_R14 limits |
| rp13risk | F-rp13risk-1 | new | D7's proposed P.1203 input (1080p, study ladder, audio 5.0) makes the ML lo... | high | new, needs_registration | both lenses hold | Decide D7 with the test form before any draw; do not adopt p1203_14 as primary superiority |
| rp13risk | F-rp13risk-2 | new | Browser P.1203-vs-BBA risk is not a power problem; RP13-2's 4900 and seed i... | high | new, needs_registration | both lenses hold | State pre-run P(pass) per thin test; more windows do not fix it |
| rp13risk | F-rp13risk-3 | new | R14 browser harness and gate compute only the registered P.1203 input | medium | new, still_true | both lenses hold | Wire the D7-chosen input into realplayer14 rows, gate_r14, claim14 under one key with a self-test |
| rp13risk | F-rp13risk-4 | new | No drafted pilot measures the R14 pool in the R14 harness; ablation pilot i... | high | new, still_true | both lenses hold | One committed full-pool pilot in realplayer14 on unselected RP9 windows before freeze |
| rp13risk | F-rp13risk-5 | new | gate_r14 constants and PREREG/worker docs contradict the owner's M=50 layout | high | new, still_true | both lenses hold | Amend the constants check and the four documents for coordinator-plays-m0 before the lock |
| rp13risk | F-rp13risk-6 | new | Session-capacity edge: M=50 equals RP13's observed concurrency | medium | new, needs_registration | both lenses hold | Pre-register a lost-machine rule; archive all other sessions; confirm 49 workers before window 1 |
| rp13risk | F-rp13risk-7 | new | rp13risk scripts and pilot14 not reproducible from this checkout | low | new, still_true | both lenses hold | Repo-relative paths in R14 analysis and pilot scripts |
| operations | operations-1 | existing | Usage limit; worker sessions burn the capacity the keepers depend on | high | needs_registration (Opus final: high) | both lenses hold | Register a capacity budget for M=50 and the action on a mid-run usage limit; launch_decision batch 10, ceiling 50 |
| operations | operations-2 | existing | One failed session kills 8 lanes; Failed to fetch; 1200 s hang | low | fixed (Opus final: medium) | both lenses hold | Dev pilot injects a pre-session hang to show which limit fires |
| operations | operations-3 | existing | Segment barrier idles lanes at each segment's tail | low | still_true (Opus final: low) | both lenses hold | Disclose the tail cost at 60-window segments, or use 3 x 40 (needs owner yes) |
| operations | operations-4 | existing | Browser profiles leak on kill; disk | low | fixed (Opus final: low) | both lenses hold | Free well over 10 GB on m0 before launch |
| operations | operations-5 | existing | Committed logs cannot distinguish lane-failure classes | low | still_true (Opus final: low) | both lenses hold | Keeper logs class + sid; counter gets a p14 glob, repo-relative root, R14 classes |
| operations | operations-6 | existing | No Chromium/mahimahi/rp-user check before restart | medium | still_true (Opus final: low) | both lenses hold | stage() copies only the pinned build and hashes the RAM copy; add the check to m0 restore |
| operations | operations-7 | existing | m0 path shared by worker 0 and poller; coordinator.log hand-committed | low | still_true (Opus final: low) | both lenses hold | Poller commits coordinator.log under r14_git.lock |
| operations | F-operations-1 | new | Gate protocol check and self-test reject the owner's M=50 layout | medium | new, still_true | both lenses hold | Rewrite the gate rule and self-test; register SEG in D10 |
| operations | F-operations-2 | new | Coordinator plays m0 under owner layout, but all R14 tooling assumes it pla... | medium | new, still_true | both lenses hold | m0 restore restarts keeper_r14.sh 0; wait always armed; /proc check refuses dev jobs |
| operations | F-operations-3 | new | Whole-window retries turn transient machine-level faults into permanent exc... | high | new, still_true | both lenses hold | Machine-level failures stop the shard (window replays unseen); backoff; register N, MAX_EXCLUDED |
| operations | F-operations-4 | new | Worker wait reads old log lines and never detects a dead keeper; committed... | medium | new, still_true | both lenses hold | Wait greps only new lines and ends on a stale heartbeat; fix checklist D |
| operations | F-operations-5 | new | Launch/replacement steps contradict owner plan; no registered missing-machi... | high | new, needs_registration | both lenses hold | Register a missing/late-machine rule; rewrite checklist B/C to the owner's launch plan |
| operations | F-operations-6 | new | On m0 the coordinator's hand commits share a clone with gate commits outsid... | low | new, still_true | both lenses hold | No hand commits on the playing clone; poller commits under the lock |
| operations | F-operations-7 | new | Setup runs the 45-60 min machine build before the cheap lock checks | low | new, still_true; disputed | disputed (refute: no; reproduce: yes); label disputed (refute) | Disputed; at most move lock_r14 earlier; MACHINES grep already precedes setup |
| operations | F-operations-8 | new | Drafted tooling not runnable as-is from this checkout | low | new, still_true | both lenses hold | Freeze move done 15:12Z (not re-verified); self-tests accept any mktemp dir; repo-relative paths |

**Counts (from the last `consolidate.py` run: `98 {('disputed','low'): 1, ('dropped','low'): 3, ('kept','high'): 14, ('kept','low'): 52, ('kept','medium'): 28}`).**

| area | findings | existing / new | kept high / medium / low | disputed | dropped |
|---|---|---|---|---|---|
| fairness | 17 | 10 / 7 | 3 / 4 / 10 | 0 | 0 |
| metrics | 10 | 4 / 6 | 2 / 3 / 5 | 0 | 0 |
| statistics | 16 | 8 / 8 | 1 / 5 / 10 | 0 | 0 |
| leakage | 14 | 6 / 8 | 0 / 6 / 6 | 0 | 2 (F-leakage-6, F-leakage-7) |
| planner | 13 | 5 / 8 | 0 / 3 / 10 | 0 | 0 |
| rp13risk | 13 | 6 / 7 | 5 / 3 / 4 | 0 | 1 (rp13risk-3, see below) |
| operations | 15 | 7 / 8 | 3 / 4 / 7 | 1 (F-operations-7) | 0 |
| **all** | **98** | **46 / 52** | **14 / 28 / 52** | **1** | **3** |

- Kept: 94 (45 existing, 49 new). All 94 are held by both lenses; no finding is left on one lens or unverified at the last run.
- **rp13risk-3 is a special case.** `consolidate.py` prints it as "dropped, low", because both lenses said holds = false. But what
  they rejected is the finder's claim that the Opus finding is *refuted*. Both verifiers held the Opus finding itself: with the
  correct SEs P(pass) is 0.868/0.846 (6000/4900 windows), the finder's own tau 0.006 case gives 0.807/0.787, and RP13 then failed
  exactly this test (p 0.074). So the Opus finding stands, status still_true, severity high for R14 (both verifiers rated it high).
  Counting it as standing, R14F has 95 standing findings, 15 of them high.
- Dropped by the verifiers: F-leakage-6 (environment is pinned by hash and setup-script pins; what remains is no per-shard record)
  and F-leakage-7 (RP13's result is now on main, so the ordering concern is moot). Their residuals are listed in 3.4.
- Disputed: F-operations-7 (the lock checks need the media that setup restores, so they cannot move before setup; the MACHINES
  grep already precedes setup).
- Status labels judged overstated by a verifier: F-statistics-7 (refute lens: a disclosure note, not a registration gap), leakage-4
  (refute lens: "fixed" overstated, the gate cannot run M=50, so needs_registration), F-leakage-7 (both lenses: rested on "RP13 final
  pending", now fixed), F-leakage-6 (reproduce lens), rp13risk-3 (both), F-operations-7 (refute).
- Final severity below the finder's: F-fairness-3 high -> medium, F-leakage-2 high -> medium, F-operations-2 high -> medium,
  F-planner-1 medium -> low, F-planner-6 medium -> low (one lens lowered each; the rule takes the lower), and F-leakage-6 and
  F-leakage-7 medium -> low (dropped).
- Against the Opus audit's 46: 19 still_true, 17 needs_registration, 8 fixed, 2 refuted by the finders. Of the two refuted, planner-2
  stays refuted (both lenses agree), and rp13risk-3's refutation is overturned. Severity rose against the Opus final severity for
  fairness-1, fairness-2 and metrics-1 (medium -> high), metrics-2, statistics-8, leakage-1, leakage-2, planner-1, planner-3 and
  operations-6 (low -> medium), and rp13risk-3 (refuted -> high). It fell for fairness-3, statistics-1 and operations-2 (medium ->
  low; operations-2 is fixed in draft). The other existing findings keep the Opus final severity.


---

## 3. Per-area sections

Each entry: claim; evidence (file:line at `08d1218e`, commands and outputs); verification (what the lenses confirmed or
corrected); recommendation. "R" = refute lens, "P" = reproduce lens. Finder notes are cited as `reaudit_<area>.md`.

### 3.1 Fairness (finder note `pipeline/r14f/reaudit_fairness.md`; 17 findings)

**fairness-1. Comparator settings are QoE-max and sit at the stall-heavy end of their grids.** high, needs_registration (Opus: medium).
- Evidence: `pipeline/p8_runs/comparators8.json:218` rule "max pooled linear QoE on dev-select-6 positions 0..1499"; chosen
  robustmpc h3 mu16 lowest QoE 11.4117 (stalled 0.0273) vs h8 mu16 own 10.8180 (0.012); mpc stalled 0.1193 -> h8 mu24 0.046; bola
  bt6 0.024 -> bt12 0.020. Nothing registers the conservative points: `claim14.py:46` `EXTRA_COMPARATORS = ()`, `gate_r14.py`
  pool_specs TODO, `realplayer14/control.py:42` TODO. D1 `score.txt:49`: vs cons_robustmpc_h8 the ML does not pass rebuffer_s
  (+0.011, p 0.051), longest (p 0.050), stall_count (p 0.260), stalled (p 0.243); vs cons_bola_bt12 stalled p 0.120 (`:51`).
- Verification: both lenses hold. R: "stall-worst end" holds for BOLA (worst of 10) and RobustMPC (3rd worst of 18) but MPC is
  only 6th worst of 18. P: the gate_r14 TODO is at lines 226-227 (inside 223-230); the dev6 stall shares come from the finder's
  scratch `tune8_means.json`, whose QoE values equal comparators8.json. Both note RP13 failed stall_count vs RobustMPC (p 0.074)
  even against the QoE-max setting.
- Recommendation: register RobustMPC h8 mu16 own, MPC h8 mu24 lowest and BOLA bt12 lowest as fixed specs; test stall metrics
  against them as NI with a margin fixed before the draw, or state a Pareto claim (D3).

**fairness-2. The comparators' A1 rule is not dash.js's AbandonRequestsRule.** high, needs_registration (Opus: medium).
- Evidence: the "dash.js AbandonRequestsRule" label is in `abr_v2/src/abr/eval/abandon.py:1`, `FINAL_REPORT_2026.md:71,107` and the
  R14 page `realplayer14/player.html:17,51`. The only dash.js transcription is simulator-side (`from_findings14.make_fetch_dashjs`,
  `from_findings14.py:68-108`, which documents differences i-iv from A1). D1 `score.txt:44-45`: vs dj_robustmpc and dj_bola the ML
  passes none of the 5 stall tests (p 0.100-0.631; on dj_bola stall_count -0.000 and stalled -0.001 the ML is behind).
- Verification: both lenses hold. Neither lens re-ran the `make_fetch_dashjs` property test or the real/nominal size ratio
  (finder: largest ratio 1.204): finder only.
- Recommendation: relabel A1 as the study's rule in the page, abandon.py and the report; dash.js-rule arms as simulator
  secondaries; claim "stall superiority under rule A1"; browser dash.js arms only with a page variant and parity test (D4).

**fairness-3. Fugu's TTP runs beyond its training chunk sizes.** low, still_true (Opus: medium).
- Evidence: `p13/tcp_stats.json:13` size_pkts q50/q99/max 439.9/2163.3/6924.5; D1 `fugu_bias.json` pred/actual before
  [0.651, 0.823, 0.81, 0.829, 0.829, 0.801] -> after [0.651, 0.82, 1.002, 1.001, 0.986, 1.017]; bins 0-1 are left uncorrected by
  design, so acceptance rule R4 fails; fit and eval are odd and even windows of one week (`exp_from_findings.py:51-56`). Fugu QoE
  4.7231 -> 4.7123; ML passes 12 of 12 against both versions.
- Verification: both hold. R: the title misplaces the optimism; it is largest in the smallest bin (< 500 packets, 0.651), not on
  large chunks.
- Recommendation: disclose; keep a1_fugu_bc descriptive; no retraining needed for the claim.

**fairness-4. Dropping TTP-MPC removed the closest linear-QoE competitor.** medium, needs_registration (Opus: medium).
- Evidence: `R13_DESIGN.md:14`; `claim14.py:46` empty, `:52` `NI_OVERRIDES = {}`; TTP-MPC only as ablation arm a1:ttp_mpc
  (`control.py:59,71`). D1: ML QoE 13.698 vs a1_ttp_mpc 13.619, but P.1203 (registered input) not passed: +0.0056 p 0.080 (5-seed mean),
  +0.0067 p 0.054 (seed i%5 unit).
- Verification: both hold. Neither lens re-ran the i%5 figure here; it is reproduced by both lenses under F-fairness-4.
- Recommendation: TTP-MPC (`ttp_mpc_p4|h5|mu16|lowest`) in the primary pool; P.1203 vs TTP-MPC as NI with the margin in section 3
  and in NI_OVERRIDES (D2).

**fairness-5. The comparator + ML trigger arm is not registered; the title omits the asymmetry.** low, needs_registration.
- Evidence: `FINAL_REPORT_2026.md:1` unchanged. AUDIT_R14 1.5's "not built" is stale: `control.ablation_spec` (`control.py:77-104`)
  resolves trig:/a1: arms and `test_control14_arms.py` gives 20 passed.
- Verification: both hold (both re-ran the 20 tests).
- Recommendation: add the descriptive arms under D6; add "as they run in the study's player (rule A1)" to the title.

**fairness-6. BBA and BOLA decide on the decision-time buffer.** low, needs_registration.
- Evidence: `score.txt:9` a1_bba QoE 12.4956, P.1203 4.2075; `:26` sb_bba 8.4712, 4.1973. sb_bola and a1_bola rows identical (`:12,:27`).
- Verification: both hold, with a correction: decision-time BBA is the stronger opponent only on QoE and P.1203. On stalls send-time
  BBA is slightly stronger (rebuffer 0.305 vs 0.318 s, stalled 0.0513 vs 0.0567). P adds that the sb_bba QoE drop to 8.47 is large
  and unexplained.
- Recommendation: keep decision-time BBA/BOLA primary; disclose, including the stall direction; report sb_bba only.

**fairness-7. Pensieve-Puffer is this study's A2C re-implementation, trained without A1.** low, still_true.
- Evidence: `grep -c abandon abr_v2/src/abr/training/pensieve_rl.py` -> 0; `p4_models/pensieve_puffer.json` physics v4, positions
  0..8999; `R13_DESIGN.md:21` "the one Puffer itself deployed". D1: stall_count 0.2100 vs MPC 0.1253, stalled 0.0593 vs 0.0653.
- Verification: both hold.
- Recommendation: rename as an A2C re-implementation; state the stall comparison metric by metric.

**fairness-8. BOLA's safeguard and parameters differ from dash.js.** low, still_true.
- Evidence: `classics.py:151-154` applies `min(best_r, throughput_cap)` unconditionally; buffer target bt6; `R13_DESIGN.md:16`
  "as dash.js runs it"; dj_bola changes only the abandonment rule.
- Verification: both hold. R's remark that dash.js BolaRule caps only an upswitch is from recall, not checked here.
- Recommendation: reword, or add a dash.js-faithful BOLA as a disclosed arm.

**fairness-9. tcpinfo.py cites a test that does not exist.** low, still_true.
- Evidence: `realplayer14/tcpinfo.py:4` cites `tests/test_tcpinfo.py`; `find / -name 'test_tcpinfo*'` -> nothing;
  `rp14_machine_setup.sh:69` asserts only cwnd > 0.
- Verification: both hold. R: `git log --all -- '*test_tcpinfo*'` is empty (never committed); `realplayer13/tcpinfo.py` has the same docstring.
- Recommendation: add a bytes_acked check to setup, or fix the docstring.

**fairness-10. Fugu's startup rule and the TCP_INFO sign were settled on 30-60 windows.** low, still_true.
- Evidence: fugu_own exists (`comparator14.py:263`) but ran only in the 20-window pilot (`results_comparator_hardening/pilot.out:71,78`:
  pool_fugu 4.4881 vs fugu_own 4.2865); not in D1.
- Verification: both hold. R: the evidence does not cover the TCP_INFO-sign half of the title (not checked). P: `R13_DESIGN.md:83`
  bases the startup choice on 30 RP9-week windows.
- Recommendation: immaterial to any test; restate "can only flatter" as a limit of unknown sign.

**F-fairness-1. The D7 default P.1203 input makes the ML lose P.1203 superiority.** high, new, needs_registration.
- Evidence: `from_findings14.py:362` p1203_14 = 1080p display, study-ladder resolutions, audio 5.0 (the D7 default,
  `PREREG_R14.md:26`). ML minus arm, 5-seed mean: bba -0.0759, bola -0.0208, pensieve -0.0231, mpc -0.0072, ttp_mpc -0.0196,
  cons_robustmpc_h8 -0.0370.
- Verification: both hold, both re-ran claim13.one on the committed `arms_rows.tgz`. Corrections: the title says five comparators
  but six are listed, and cons_mpc_h8 is a seventh (-0.0242, p 1.000); score.txt also shows dj_bba, sb_bba, sb_bola; the lowest
  seed-unit p is 0.846 (s2 vs a1_mpc), not 0.86.
- Recommendation: decide D7 and D5 together; with this input primary, P.1203 cannot be superiority (vs BBA an NI margin would have
  to exceed 0.076 MOS).

**F-fairness-2. The stall-conservative "pre-stated rule" is post hoc and picks other points under v5.** medium, new, needs_registration.
- Evidence: `audit_fairness.md:50,68` fixed h8 mu16 own and computed r9i against it before the rule appeared (`:94` "e.g.");
  `from_findings14.py:113` "frozen BEFORE any ML number". On the committed v5 trainsel grid (46 points, 1000 windows)
  `ff.select_conservative` picks robustmpc h8|mu24|lowest (stalled 0.008) instead of h8|mu16|own (0.009), mpc h8|mu32|lowest (0.044)
  instead of h8|mu24|lowest (0.046); bola bt12 unchanged. h8 is the largest horizon of the grid (h3, h5, h8). AUDIT 1.1's "tune14 not
  written" is stale: `exp_from_findings.py:124-152 --stage grid` did the replay.
- Verification: both hold, both re-ran the replay with identical picks.
- Recommendation: register the arms as fixed specs; disclose they were chosen after r9i numbers were seen; report the v5 replay.

**F-fairness-3. The R14 browser harness and claim cannot play the arms the fairness fixes add.** medium (finder high), new, still_true.
- Evidence: `control.py:42` COMPARATORS = R13's six (TODO D2); gate_r14 pool_specs = `specs13.pool()` (TODO); `claim14.py:46,52`
  empty; `player.html:51` rules a1 and ml only; no dash.js page rule, no parity test.
- Verification: both hold. R lowered to medium: TTP-MPC under A1 is already playable as the ablation arm a1:ttp_mpc (not as a
  pool comparator), and the gaps are flagged TODOs that depend on D2. P kept high and confirmed none of the cons_, dj_ or sb_ arms
  has a path.
- Recommendation: before the freeze, wire the chosen arms into control.py, gate_r14, claim14 and the page with a sim-vs-page parity
  test, or register them simulator-only.

**F-fairness-4. D1's ML unit (5-seed mean) is stronger than the registered units.** medium, new, needs_registration.
- Evidence: `exp_from_findings.py:187` uses the seed mean; `claim13.py:15` registers seed i mod 5. In the i%5 unit, stall_count vs
  cons_bola_bt12 turns from pass (+0.0051 p 0.049) to fail (+0.0047 p 0.087); P.1203 vs a1_ttp_mpc moves to p 0.054.
- Verification: both hold. P ran the per-seed units: stall_count vs cons_bola_bt12 fails in s0, s1, s3; P.1203 vs a1_ttp_mpc fails in
  s0, s1, s4. Both say "lower bounds" is not strict: cons_robustmpc_h8 stall_count has p 0.260 in the mean unit and 0.366 in i%5.
- Recommendation: compute any dev number used for margins or pool choice in the registered units.

**F-fairness-5. Send-time BOLA does nothing at bt6 and can never reach the top rung at bt12.** low, new, still_true.
- Evidence: send-time limit 15 - 4.004 = 10.996 s; BOLA first picks the top rung at a buffer of 5.885 s (bt6) and 11.538 s (bt12)
  (P's figures; finder 5.89/11.54). sb_bola rows equal a1_bola on all 1500 windows; the only SendTimeBuffer test uses an Echo policy
  (`test_from_findings14.py:328-342`).
- Verification: both hold.
- Recommendation: drop sb_bola from reports or say it equals BOLA; do not wrap bt12.

**F-fairness-6. The dash.js arm's stable-buffer exemption can never fire.** low, new, still_true.
- Evidence: `from_findings14.py:60,93` skips the rule while more than 12 s is left; downloads start at no more than 10.996 s
  (`simulator.py:154-159`, `config.py:52-54,333`); the 14 s test case (`test_from_findings14.py:223`) cannot occur. Abandons per
  window: dj_robustmpc 1.5173 vs a1 0.2820; dj_bba 2.9273 vs 1.0987.
- Verification: both hold. P corrects the QoE cost: 12.767 - 11.208 = 1.56 for RobustMPC and 12.496 - 11.552 = 0.94 for BBA, so
  "about 1.0-1.6" is slightly generous at the low end. R: code reading plus arithmetic, no instrumented run.
- Recommendation: describe the arm as dash.js's rule in a 15 s-buffer player.

**F-fairness-7. The fairness tooling is hard-wired to a missing checkout path.** low, new, still_true.
- Evidence: `comparator14.py:35`, `from_findings14.py:45` (finder wrote :46), `planner_ablation.py:49` set MAIN=/home/user/fc-abr,
  which does not exist; `test_comparator14.py` fails at collection (ModuleNotFoundError 'abr').
- Verification: both hold, with corrections. R: overstated for planner_ablation, which honours PLANNER_REPO and falls back to this
  checkout when the rp9 inputs exist (they do). P: patched copies give 7 passed for comparator14; test_from_findings14 has 4
  test_repo_* tests, all pass after the patch; the patched run still fails 1 of 15 (`test_abandoned_look_is_closed` expects
  ['s11','rp13'] open and gets ['s11'] because RP13 is now closed: a stale test); unpatched it fails 5 of 15.
- Recommendation: take the repo root from an env var or `__file__`; update the stale test before any test is cited as launch evidence.

### 3.2 Metrics (finder note `pipeline/r14f/reaudit_metrics.md`; 10 findings)

**metrics-1. P.1203 rests on a 4K display and a 144p-2160p ladder; the input alone flips the ML-vs-BBA sign.** high, needs_registration (Opus: medium).
- Evidence: `abr_v2/src/abr/eval/extra_metrics.py:45-46,86,94` (4K, h264, 30 fps) unchanged; `metrics3.py:38` stores it; lock_r13
  check OK. Parity of from_findings14 p1203_reg vs extra_metrics p1203_o46: max |diff| 0 on 6 sessions. D1, ML_s0 minus a1_bba on 1500
  windows: p1203 +0.0381, p1203_14 -0.0763, p1203_1080 -0.0666; vs a1_mpc p1203 +0.0309, p1203_14 -0.0076. SSIM agrees with the 1080p
  input: ML 20.788-20.791 dB vs a1_bba 20.893.
- Verification: both hold. P reproduced every paired number to 4 decimals and the parity. R corrects the sub-claim "4K p1203 lost vs
  none": score.txt counts 4K p1203 as not passed vs a1_ttp_mpc (+0.006, p 0.080); within the six-comparator A1 pool the ML fails only
  p1203_14 and p1203_1080 (P). The vs-a1_mpc p1203_14 failure is weak (p 0.911). R did not verify the stall-free deltas.
- Recommendation (finder): drop P.1203 from primary superiority; p1203_14 secondary with the 4K input as sensitivity; disclose that the
  choice follows D1. Section 4 (D5/D7) sets this against the other areas' options.

**metrics-2. Audio fixed at O21 = 5; "explicit audio" is cosmetic; the warning still leaks.** medium, needs_registration (Opus: low).
- Evidence: `from_findings14.py:336-339` sets O21=[5.0]*ceil(T); p1203_14 equals the implicit-O21 score at every rung (rung 3:
  3.9414 vs 3.9414). R14 input: O35 = 5.0000 from 3000 kbit/s up; with AAC-128 declared, O35 at 3000 is 4.8959 (finder 4.896) and 5.000
  from 6000. The registered path prints the O21 warning despite the stderr redirect (`extra_metrics.py:106-110`).
- Verification: both hold. P: the warning printed once per call. R did not verify the O22 values; P did (3000: 3.8726, 6000: 4.4361,
  16000: 4.5445).
- Recommendation: name the metric "P.1203 mode 0, video-only, audio fixed at MOS 5"; AAC-128 as a sensitivity.

**metrics-3. SSIM table not regenerable; 60- vs 49-segment means.** low, still_true.
- Evidence: `p13/ssim_ladder.json` has no checksums and no provenance file; 60-segment means 14.19..21.04; 49-segment
  [14.66, 15.8, 16.81, 18.32, 19.12, 20.46, 21.0, 21.51]; rung 2 < rung 1 in segments [34, 40, 42, 43]; dB identity exact; pinned by
  `lock_r13.py:25`.
- Verification: both hold. R: "not regenerable" is overstated; `ssim13.py` documents source, clips and recipe; what cannot be checked
  is that a rebuild matches, because the clips are not pinned by hash.
- Recommendation: sha256 provenance of clips and encodes before the R14 lock; quote 49-segment means.

**metrics-4. Nominal bitrates; P.1203 told h264 at 30 fps for VP9 at 29.97 fps.** low, needs_registration.
- Evidence: `extra_metrics.py:86`; no hit for nominal/h264/vp9/29.97 in PREREG_R14.md; at 6000 kbit/s O22 4.4362 (29.97) vs 4.4361
  (30) and O46 4.6077 in both; encoded kbps within 1.32% of nominal (rung 0: 202.6 vs 200).
- Verification: both hold.
- Recommendation: one sentence in PREREG_R14 section 2.

**F-metrics-1. On the R14 input P.1203 is blind to the top three rungs and ranks 6 Mb/s above 10 and 16 Mb/s.** high, new, needs_registration.
- Evidence: constant 49-segment sessions, startup 0.5 s, p1203_14: 3000 4.5181, 6000 4.6077, 10000 4.5947, 16000 4.5947; a 25 x 16 Mb/s
  + 24 x 6 Mb/s mix scores the same as constant 16 Mb/s; with AAC-128: 6000 4.5482, 10000/16000 4.5348. Cause: O35 clipped at 5 and
  `ssim13.py:36` gives 6, 10 and 16 Mb/s the same 1920x1080. Outcome-independent.
- Verification: both hold, exact. R: the defect is specific to the R14 input; the registered 4K input is monotone at the top and flat at
  the bottom (200-800 kbit/s all 1.9262). P: the 0 s-startup run gives the same ordering.
- Recommendation: cite as the outcome-independent reason in D7; keep mean SSIM dB NI as the quality guard.

**F-metrics-2. R14 browser rows and claim14 still test the registered 4K input.** medium, new, still_true.
- Evidence: `realplayer14/play.py:44-49` `_real_metrics = {**metrics4(s), **session_ssim(s)}` -> metrics3 -> extra_metrics with
  displaySize 3840x2160 (`extra_metrics.py:94`); `claim14.py:48,53` test key 'p1203'. D7 is not wired.
- Verification: both hold. P: the variants also appear in `from_findings14.py:551,627` and `test_from_findings14.py:259`, still dev only.
- Recommendation: store the registered key for real and sim sessions; claim14 and prereg14_check assert it.

**F-metrics-3. D7's named evidence is absent; the P.1203 input choice is now outcome-informed.** medium, new, needs_registration.
- Evidence: `PREREG_R14.md:26` cites "realplayer13/pilot13.py --windows step10, committed rows"; no realplayer13 pilot rows in git,
  `realplayer13/runs` does not exist.
- Verification: both hold. P: the finder's 'pilot10' grep hits are summaries. R: "outcome-informed" is slightly overstated: PREREG_R14
  with the 1080p default was committed at 05:21, before D1's score.txt (09:26); but `fix_from_findings.md`, in the same commit, already
  reported simulator pilot results per P.1203 input, so any final D7 choice is made knowing which input favours the ML.
- Recommendation: state in PREREG_R14 that the P.1203 decision was taken after D1; correct the D7 evidence column.

**F-metrics-4. P.1203 recency makes the artificial 49-segment window end decisive.** low, new, needs_registration.
- Evidence: p1203_14, all top rung 4.5947; one rung-0 segment first 4.4993, middle 4.4505, last 4.1629 (-0.43 MOS); startup 0.5 -> 2.0 s
  4.5841 (-0.0106).
- Verification: both hold. Stall numbers depend on position, which the finder did not give: with the stall at index 24, 1 s gives
  4.1986 and 3 s 4.1616 (finder 4.2154, 4.1783); P's sweep runs from 4.2843 (segment 5) to 4.0938 (segment 47) for 1 s, growing toward
  the end. The finder's `first.py` is not in the repo.
- Recommendation: disclose that P.1203 treats the window cut as session end.

**F-metrics-5. The P.1203 parity repo test does not run on this checkout.** low, new, still_true.
- Evidence: `from_findings14.py:45` MAIN=/home/user/fc-abr; `pytest -q test_from_findings14.py -k p1203` -> FAILED test_repo_p1203
  (ModuleNotFoundError), also with FINDINGS_REPO set.
- Verification: both hold. `use_repo` (`:48-55`) writes FINDINGS_REPO but never reads it; only `_init` (`:637`) does. With MAIN set by
  hand, parity holds exactly.
- Recommendation: default MAIN to the file's own checkout, or honour FINDINGS_REPO in use_repo.

**F-metrics-6. Two different QoE_hd utility tables.** low, new, still_true.
- Evidence: `metrics3.py:12` HD_Q gives 10 Mb/s utility 20; `extra_metrics.py:44` gives 18 and feeds hd_qoe (`:182`); neither is in
  claim14's lists.
- Verification: both hold.
- Recommendation: report only metrics3 qoe_hd; never quote hd_qoe.

### 3.3 Statistics (finder note `pipeline/r14f/reaudit_statistics.md`; 16 findings)

**statistics-1. RP10 margins carry early-stopping bias.** low, needs_registration (Opus: medium).
- Evidence: `sealed_rp10/look1.json` robustmpc rebuffer_s +0.01805 p 0.09239 (43/48, continue); `look2.json` +0.03481 p 0.00250, CI
  [0.00582, 0.06912]. Finder's Monte Carlo (200k runs per theta, OBF looks 2000/4000/6000): E[est | stop at 2] = 0.0308 at theta 0,
  0.0347 at 0.0235, 0.0384 at 0.0348; fixed-6000 power 0.751 (0.0235) vs 0.964 (0.0348). No report mentions early stopping;
  `FINAL_REPORT_2026.md:88` still quotes +0.035 s p 0.0025.
- Verification: both hold; both Monte Carlos reproduce to about 3 decimals. R: the D12 placeholder starts at `PREREG_R14.md:123`, not
  125; "corrected ~0.0235 s" is the effect whose conditional expectation equals the observed value, not an exact bias-corrected
  estimate. P: with the SE taken from the look-2 CI instead of from p, the bias is a little larger.
- Recommendation: fill D12 with the caveat; never size R14 from RP10 margins.

**statistics-2. The percentile bootstrap p is most favourable on thin stall tests.** low, needs_registration.
- Evidence: `common.py:242` percentile p; `claim14.py:43` imports it; no sign-flip or t co-report in gate_r14 or claim14. Finder's
  synthetic check (zero-inflated diffs, n 1500, B 1e4, 10 reps): median basic/pct 1.18, flip/pct 1.05, 1/10 pass on percentile only.
- Verification: both hold, but weaker. R: in 3 of 6 near-boundary reps the percentile p was not the smallest. P: medians 1.08 and
  1.04, 0/10 pass on percentile only, percentile lowest in 6 of 10. So "most favourable" is a small, design-dependent tendency. The
  2.4-2.6x magnitude needs RP9 registered rows: not verified.
- Recommendation: register a non-decisive robustness table (cluster sign-flip, cluster-robust t) in the gate's final output.

**statistics-3. Abandoned S11 missing from the record of registered tests.** low, still_true.
- Evidence: TEST_LOOKS has only a 'logged' S11 line (`:35`); `LEDGER.jsonl:382` abandoned; the append file was never applied; R14 not
  blocked (gate_r14 matches PREREG_R14 only).
- Verification: both hold. Both correct the counts: TEST_LOOKS now has 41 lines (RP13 result appended) and `open_looks` returns
  ['s11'] only, not ['s11', 'rp13'].
- Recommendation: append the abandoned line; list S11 and the burned 2024-08 week in the R14 report.

**statistics-4. NI tests add almost no evidence; counts overstate.** low, still_true.
- Evidence: test13 look.json (360/360, 108 NI tests): every NI p at the floor 0.0001; startup vs fugu/mpc/robustmpc/bola diff 0 with CI
  [0, 0]; closest NI ssim_db vs BBA -0.1455, CI [-0.1557, -0.1355], margin 0.2; `claim14.final` reports one passed/of.
- Verification: both hold. Margin/SE is 6.3-102.3 with SE = (hi-lo)/3.92 (P, matching the finder) and 8.3-122.2 with the 90% CI SE (R).
- Recommendation: count superiority and NI separately. The finder notes it becomes medium if a P.1203 NI override is adopted.

**statistics-5. Bootstrap resolution and interval labels.** low, needs_registration.
- Evidence: `common.py:36` BOOT=10000; common.py is in all 15 tracked .lock files; PREREG_R14 D8 keeps 10,000 (`AUDIT_R14.md:580` says
  100,000); report_lines prints "CI" with no level; PARTB8 has 3 "95% CI". MC SE at p 0.05: 0.0022 (1e4) vs 0.00069 (1e5).
- Verification: both hold. P measured 2.8 s and about 0.46 GB at 1e4 with 2725 clusters (finder 2.7 s, 0.53 GB, 3192 clusters),
  implying about 5 GB at 1e5 unchunked; chunked draws give the same stream. R: the interval is a two-sided 1-alpha quantile interval,
  so its level varies with alpha (nominal 0.016 at RP10 look 2) and the fixed "95% CI" labels are doubtful.
- Recommendation: decide B in D8; if 1e5, a chunked R14 bootstrap checked equal at 1e4; CI level on every line.

**statistics-6. ML seed confounded with machine.** low, fixed.
- Evidence: `gate_r14.py:378-379` owner = `ff.owner14 = (i//5)%M` (`from_findings14.py:411-414`). At M=50, 6000 windows: 120 per
  machine, 250 machine x seed cells of 24, each segment 60 per machine and 12 per cell; old i%50 gives one seed per machine.
- Verification: both hold. Both note "fixed" applies to the owner rule only; the live constant is still MACHINES=12 and the gate refuses M=50.
- Recommendation: none beyond F-statistics-1.

**statistics-7. Per-window metrics in worker logs.** low, fixed.
- Evidence: `realplayer14/play.py:152-153` prints only "played (n retries)" or "FAILED after retries"; `tests/test_play14.py:110-115`;
  7 passed; `RP14_WORKER.md:110-112` forbids inspecting sealed_rp14.
- Verification: both hold. P: the shard commit message carries no metric either.
- Recommendation: none.

**statistics-8. No rule for repeated window failure.** medium, needs_registration (Opus: low).
- Evidence: `play.py:52` RETRIES = 3 TODO(D11); failed row keeps only the last error (`:72-73`); `claim14.py:60` MAX_EXCLUDED = None
  and `:112-113` raise -> gate exits 3 "nothing scored"; `play.py:68` calls `run_window_with_retry` without `log=`, so earlier attempts'
  slot and class are lost.
- Verification: both hold.
- Recommendation: D11 states N, MAX_EXCLUDED, the primary rule and the sensitivity; store every attempt's slot and class.

**F-statistics-1. The drafted gate rejects M=50 / PUSH_EVERY=3000; PREREG D10 stale.** medium, new, still_true.
- Evidence: `protocol_problems(50,3000,6000)` -> ['MACHINES 50 does not divide 120 ...', 'PUSH_EVERY 3000 != 50 x MACHINES (2500) ...'];
  (50,2500) also fails; (12,600) and (60,3000) -> []. `gate_r14.py:93` SEGMENT=50, `:124-127`; PIPELINE_R14 and PREREG_R14 D10 say M=12
  and a coordinator that plays nothing.
- Verification: both hold, exact.
- Recommendation: D10 M=50, SEGMENT=60, PUSH_EVERY=3000, coordinator = machine 0; check `RP_WINDOWS % (M*SEGMENT) == 0`,
  `SEGMENT % 5 == 0` and seed coverage, before the lock.

**F-statistics-2. No pre-registered rule for machines that never finish.** medium, new, needs_registration.
- Evidence: `gate_r14.py:488-491` scores nothing until all 6000 exist; RP13 needed Amendment RP13-2. Under owner14 machine-level loss keeps
  exact seed balance: drop {7} -> 5880 (1176 per seed); {7, 8} -> 5760 (1152); 10 machines -> 4800 (960); 10 machines lose segment 2 ->
  5400 (1080 per seed). RP13's i%60 gave 1100/1000/900/900/1000.
- Verification: both hold. P corrects the finder's "1080x5" to 5400 kept, 1080 per seed.
- Recommendation: register an outcome-blind drop-out rule (count-based trigger; whole machines or segments; minimum analysed n, for
  example at least 4800; same tests).

**F-statistics-3. D11 worst-case sensitivity is degenerate.** low, new, still_true.
- Evidence: `failure_row` (`from_findings14.py:437-446`) books 1200 s as rebuffer and longest stall; imputed QoE -391.637; ML mean shift
  per failed window at n 6000: rebuffer +0.1999 s, QoE -0.0669, against the RP10 browser margin +0.0348 s. The window is 240 s
  (`puffer.py:29`).
- Verification: both hold. P: "every test flips" is slightly overstated; the RP10 margins vs mpc (0.216) and pensieve (0.312) exceed the
  0.2 s shift (they would still very likely fail, P's estimate, not run); the imputed stall_count is the worst played value (3.0), not 1.
- Recommendation: a tipping-point report (how many ML-worst imputations flip each test).

**F-statistics-4. Excluding a failed window from all slots favours the failing slot.** medium, new, needs_registration.
- Evidence: `claim14.py:101-107` and PREREG D11 default: a failed window leaves every slot; replays are deterministic (same lane and order,
  `from_findings14.py:479-484`), so a policy-induced failure recurs and removes that policy's worst windows.
- Verification: both hold. Both correct one point: the failed row's error string still names the last attempt's slot and class; only the
  per-attempt list is dropped. P: that such failures recur under replay is an inference that needs the browser.
- Recommendation: per-attempt slot logging, a failure-by-slot table, and a rule that ML-concentrated failures put the tipping-point
  result next to the decision; keep MAX_EXCLUDED small.

**F-statistics-5. D3/D7 defaults make the registered R14 claim fail on development evidence.** high, new, needs_registration.
- Evidence: D1 score.txt; registered R13 input ML mean 4.2461 vs BBA 4.2075. D3 "beats both": vs cons_robustmpc_h8 rebuffer +0.011 p 0.051,
  stall_count p 0.260, stalled p 0.243; per-seed ties are exact (stall_count cons 0.0167 = ml_s0 = ml_s3; stalled cons 0.0113 = ml_s3).
- Verification: both hold. R corrects a mislabel: the quoted p1203_1080 numbers are the 1080p-display-only input; the D7 default is
  p1203_14 and loses by more (vs a1_bba -0.076 p 1.000, a1_mpc -0.007 p 0.911, a1_bola -0.021, a1_pensieve -0.023 p 0.999, a1_ttp_mpc
  -0.020, cons_robustmpc_h8 -0.037, cons_mpc_h8 -0.024). P adds that on the registered input the ML also fails vs a1_ttp_mpc (+0.006,
  p 0.080), so making the R13 input primary does not by itself clear TTP-MPC, and under D2's NI default the TTP-MPC P.1203 result
  depends on the margin. Simulator only, n 1500.
- Recommendation: choose the claim structure before the lock with D1 on the table and say so in PREREG.

**F-statistics-6. Power of the single 6000-window look and of the 3-look chain.** medium, new, needs_registration.
- Evidence: plug-in power from D1 p (SE scaled by sqrt(1500/n)), at 4900/6000/12000: dj_robustmpc rebuffer 0.48/0.55/0.80, stall_count
  0.75/0.82/0.98, longest 0.40/0.45/0.70, stalled 0.58/0.66/0.89; dj_bola rebuffer 0.33/0.38/0.60; cons_robustmpc_h8 rebuffer
  0.91/0.95/1.00 (R: 0.90 at 4900), stall_count 0.31/0.36/0.57; cons_bola_bt12 stalled 0.68/0.76/0.95.
- Verification: both hold. The joint product vs dj_robustmpc at 6000 over the four stall metrics is 0.13 (0.073 with rebuffer_ratio
  as a fifth factor, P), the minimum 0.45; the finder's "3 x 0.8 = 0.51" means 0.8^3 = 0.512. These are simulator plug-in estimates,
  not browser power.
- Recommendation: a power table per primary test in PREREG; dash.js arms secondary at 6000; a near-tie primary comparator needs
  12,000 windows or a narrower family.

**F-statistics-7. RP13-2 reweights the ML-slot estimand; per-seed browser numbers stay machine-confounded.** low, new, label disputed.
- Evidence: seeds 1100/1000/900/900/1000, machines per seed 11/10/9/9/10 (`AMENDMENT_RP13_2.md:16`); weights .2245/.2041/.1837/.1837/.2041;
  estimand shift with D1 seed means: rebuffer +9.1e-05, stall_count +4.6e-05, p1203 -6.9e-05; SE x 1.107.
- Verification: both hold the facts. R judged the label needs_registration overstated: the seed counts are already disclosed in
  `AMENDMENT_RP13_2.md:16`, R14's owner14 removes the machine-seed confound by design, RP13 is closed and cannot be amended, and the
  only open item is the claim wording; it is a disclosure note, not a registration gap. P: the 1.107 factor comes from the smaller n
  (sqrt(6000/4900)); unequal weights add only 1.003; the aliasing does not carry over to R14.
- Recommendation: disclose the realised seed weights and the per-seed confounding in the RP13 report; word the claim "a uniform
  mixture of 5 trained seeds".

**F-statistics-8. The P.1203 NI margin vs TTP-MPC would be set after seeing the dev gap.** low, new, needs_registration.
- Evidence: `claim14.py:50-52` example `{('ttp_mpc','p1203'): (0.0, 0.05)}`, dict empty; PREREG D2 margin unwritten. D1: p1203 +0.0056
  p 0.080, p1203_1080 -0.0169 p 1.000, p1203_14 -0.0196 p 1.000.
- Verification: both hold, with two corrections. "It would be the only binding NI test" is wrong: startup, bitrate and ssim_db are NI
  tests already (`claim14.py:48`); it would only be the one NI override. "Any margin above ~0.02 passes": R could not verify (score.json
  has no bounds); P's bootstrap gives 5% lower bounds of -0.0010 (p1203), -0.0243 (p1203_1080), -0.0283 (p1203_14), so the registered
  input passes with any margin above about 0.001 and a 1080p input needs about 0.025. P also notes `PREREG_R14.md:21` quotes the stale
  +0.0039 p 0.062, not D1's numbers.
- Recommendation: justify the margin from an external quantity (a published P.1203/MOS JND); disclose it was set after D1; report the
  superiority p too.

### 3.4 Leakage and lock integrity (finder note `pipeline/r14f/reaudit_leakage.md`; 14 findings)

**leakage-1. A stale clone can play under an old gate; nothing scripted forces the pull.** medium, still_true (Opus: low).
- Evidence: `grep -c pull keeper_r14.sh` -> 0 (fetch only, `:197`); pull + HEAD == LAUNCH is manual (`RP14_WORKER.md:25-27`);
  MACHINES/PUSH_EVERY read at import (`gate_r14.py:83-84`), `_pull()` runs only per segment, so a pulled amendment does not change the
  running owner rule. The merge-time `_foreign` refusal makes it loud at final.
- Verification: both hold; both confirmed the check_gate_vs_look hole directly. Line drift: `_pull` at `:463-464` (cited :460),
  `_foreign` at `:431-434`.
- Recommendation: the keeper pulls and checks HEAD == LAUNCH before every shard start; the gate records sha256(__file__) at import and
  re-execs or refuses if it changed after `_pull()`.

**leakage-2. The lock chain misses runtime modules and the segment-size table.** medium, still_true (Opus: low).
- Evidence: `lock_r14.py status` -> "open TODO markers: 5", "files to lock: 207; listed but missing: 1 [pipeline/PREREG_R14.md]",
  "import-graph test ... FAIL (24 problems)": 23 uncovered modules (abr `__init__`s, data/chunk_sizes.py, traces, real_traces,
  scenarios, eval/abandon13, features/*, several policy modules, and from_findings14, dry_compare_r14, gate_r14_selftest,
  realplayer14/control.py) and 1 dynamic import. `gate_r14.py:69` says from_findings14 is in NEW; it is not. video_sizes.json
  (`chunk_sizes.py:29`) is in no lock. The media manifest is covered (digest 80af4d2a... equal across locks).
- Verification: both hold, exact. R: lock_r14 write refuses while modules are uncovered (`lock_r14.py:163-165`), so the risk is at
  freeze time; the data-file gap is not caught by that refusal; control.py and candidate modules may be covered once the HARNESS and
  CANDIDATE_FILES placeholders are filled.
- Recommendation: add the 23 files (or the whole `abr_v2/src/abr` closure) and video_sizes.json; count data refs in the graph test;
  fix the `gate_r14.py:69` comment; 0 problems at freeze.

**leakage-3. The gate does not bind the look's lock hash or constants.** low, fixed.
- Evidence: `_verify_look` -> `ff.check_gate_vs_look` before every segment; `_log` records lock and constants; self-test OK. RP13:
  `TEST_LOOKS.jsonl:40` lock 26778c77..., R13.lock now 5906ef80... (829b5bc); gate_r13 never compares them.
- Verification: both hold. Line drift: `_verify_look` at `gate_r14.py:179-192`, `_log` at `:271-279`. "Fixed" is acceptable for a draft
  with the F-leakage-1 hole disclosed.
- Recommendation: keep the binding; fix F-leakage-1.

**leakage-4. One ML seed per machine.** low, fixed; label disputed.
- Evidence: owner14 in the draft gate; at M=50 every machine sees all 5 seeds; each 3000-window segment gives 60 per machine and 12 per
  (machine, seed) cell.
- Verification: both hold the arithmetic. R judged "fixed" overstated: MACHINES is still 12 (TODO D10) and protocol_problems refuses
  M=50/3000, so the gate cannot run the planned layout; the rule is drafted, unregistered and blocked, so needs_registration fits better.
  P accepted the label with the same caveat.
- Recommendation: register owner14 and make the gate accept M=50 (F-leakage-2).

**leakage-5. The abandoned S11 look is still executable.** low, needs_registration.
- Evidence: `gate_s11.py:66-70` refuses only with no logged look or an S11 result; lock_s11 OK, so it cannot be edited; draw_r14 keeps
  2024-08 excluded.
- Verification: both hold; both correct the counts to 41 lines and open_looks ['s11'].
- Recommendation: PREREG_R14 declares S11 closed; append an abandoned line; disclose that gate_s11 ignores it.

**leakage-6. The brief named abandon10_s*.pt as the trigger.** low, fixed.
- Evidence: `cand13.specs('r11c')` loads abandon9c_s0-4, stall10_s0-4, rc8_g8c_s0-4, ttp8_parity_s5-9; R14 drafts name abandon9c; only the
  historical `AUDIT_PROMPT_R14.md:24` says abandon10.
- Verification: both hold. P: `p10_models/abandon10_s0-4.pt` exist in no lock; harmless, nothing loads them.
- Recommendation: derive CANDIDATE_FILES from the spec at freeze.

**F-leakage-1. check_gate_vs_look accepts a gate whose in-memory constants are still the old ones.** medium, new, still_true.
- Evidence: synthetic call: look {lock OLD, machines 12, push_every 600}, amendment {lock NEW, machines 50, push_every 3000}, gate with lock
  NEW and consts {12, 600} -> "stale old-constant process ACCEPTED". `from_findings14.py:399` builds `bad` only from keys present in the
  look; a look missing a key also passes. `gate_r14_selftest.py:146-147` asserts the stale case as intended.
- Verification: both hold, both re-ran it. R: the missing-key case is latent because log-rp writes every key (`gate_r14.py:536`); the
  stale-constant case is real.
- Recommendation: take the effective constants from the latest committed amendment, else the look, and refuse unless equal; refuse a
  look missing any key; replace self-test line 147.

**F-leakage-2. The R14 gate refuses the owner's layout.** medium (finder high), new, still_true.
- Evidence: `gate_r14.py protocol` -> machines 12, push_every 600; protocol_problems(50,3000,6000) and (50,2500,6000) refused; SEGMENT=50
  hard-coded (`:93`). With owner14 a segment is balanced whenever PUSH_EVERY % (5M) == 0.
- Verification: both hold. R lowered to medium: a loud refusal before any data is read; it blocks the launch, it does not bias a result.
  P kept high. Line corrections (P): the "120 % m" rule is at `:124` (cited :111); `_checks` at `:195`, its protocol_problems call at `:199`.
- Recommendation: SEGMENT = PUSH_EVERY / M (60); rule "PUSH_EVERY % (5M) == 0 and RP_WINDOWS % PUSH_EVERY == 0"; register as D10.

**F-leakage-3. R14.lock can never be written as designed.** medium, new, still_true.
- Evidence: problem 24 of lock_r14 status: "unresolved dynamic import: pipeline/r14/import_graph.py:401: importlib.import_module(name)";
  import_graph is reachable from the gate; dynamic calls go to `g.dynamic` (`import_graph.py:315-322`) before the prune test (`:324`),
  and `check_graph` adds every one with strict_dynamic (`:482-483`).
- Verification: both hold. P: strict_dynamic=True is at `lock_r14.py:139`, not :134.
- Recommendation: a declared, justified dynamic-import exemption (file:line) in lock_r14, or a constant import.

**F-leakage-4. The import walk resolves the gate's harness imports to realplayer9.** medium, new, still_true.
- Evidence (at 08d1218e): `gate_r14.py:92` HARNESS = REPO/'realplayer14' did not exist; the harness was in `pipeline/r14/realplayer14/`;
  lock_r14 HARNESS = 'TODO:realplayer14'; the walk's roots include realplayer9 and no realplayer14, so `from control import` (`:408`) and
  `from play import` (`:456`) resolve to RP9-locked files.
- Verification: both hold. R: `pilot14.py` was at `pipeline/r14/realplayer14/pilot14.py`, ROOT default at its line 23-24; whether the
  walk follows `sys.path.insert(0, str(HARNESS))` after a move is not verified.
- After the snapshot: commit 187e9ef1 moved the harness to `realplayer14/` (DECISIONS.md 15:12Z says this closes the path ambiguity).
  This audit did not re-run the walk after the move: not verified.
- Recommendation: one harness path across gate, lock and disk; an explicit search root; require the "ambiguous" list empty; rglob-lock the directory.

**F-leakage-5. Worker-side operational scripts are in no lock.** low (P rated medium), new, still_true.
- Evidence: R13.lock's only ops script is `realplayer13/kill13.py`; lock_r14 NEW omits keeper_r14.sh, rp14_machine_setup.sh,
  rp14_final_poller.sh, rp14_kill.py and RP14_WORKER.md.
- Verification: both hold. R: `gate_r14_selftest.py:225` is a self-test that reads the two .sh files, not an import_graph listing; the
  scripts sit outside the HARNESS directory so a harness rglob would not pick them up. P: the gap is wider: rp9_machine_setup.sh (which
  installs the pinned packages), rp14_m0_restore.sh and rp14_status.sh are unlocked too; P rated it medium because these scripts decide
  restarts, what is committed and which windows reach the shards. `lock_r14.py` is byte-identical before and after the move.
- Recommendation: add all of them to NEW.

**F-leakage-6. Third-party runtime is unpinned and unhashed.** dropped (both lenses: does not hold), label disputed (P).
- Finder's claim: itu_p1203, torch, numpy and Chrome are unpinned and unhashed; no pip-freeze record.
- Verification: R: Chrome is pinned by hash (`rp14_machine_setup.sh` CHROME_SHA with `sha256sum -c`; `keeper_r14.sh` quick_check);
  itu-p1203 1.11.0 is pinned by git commit in `rp9_machine_setup.sh:27`. P: `rp9_machine_setup.sh:26-27` pins torch==2.14.1, numpy==2.5.3,
  scipy==1.18.1 and itu-p1203 at commit 124b07dc, exactly what is installed here; the finder's grep covered only requirements/toml files.
- What remains (both lenses): no per-shard record of pip freeze or python version; the python version is not pinned; installs have no
  `--require-hashes` and pyyaml/pytest are unpinned; the pins live in an unlocked shell script (F-leakage-5); and
  `abr_v2/requirements-lock.txt` and `pyproject.toml` pin torch==2.2.2 (numpy 1.26.4), which contradicts the setup script. Note also
  operations-6: the binary that is played is a RAM copy that is not hashed.
- Recommendation: low-severity residual for PREREG_R14 and the shard record.

**F-leakage-7. R14 locks R13.lock while RP13's final is pending.** dropped (both lenses: does not hold), label disputed (both).
- Finder's claim: any further RP13 fix would break R14.lock; origin/main TEST_LOOKS had 40 lines, no RP13 result.
- Verification: RP13's final is committed (9a8f3bc, 14:43Z, an ancestor of 08d1218e; TEST_LOOKS 41 lines, FAIL 58/60, 4900 windows). The
  final commit did not touch R13.lock: its last change is still 829b5bc, hash 5906ef80..., matching the LEDGER lock line, lock_r13 OK.
  R14.lock does not exist yet, so the recommended order is already met; the label rested on "RP13 final pending" (P: should read fixed).
- What remains: PREREG_R14 should cite R13.lock 5906ef80 as part of the locked base.

**F-leakage-8. Shallow clone: history before 2026-10-30 cannot be re-derived here.** low, new, still_true.
- Evidence: `.git/shallow` -> f769e61a; the oldest commit (2026-10-30) adds the whole tree (6026 files), so AUDIT_R14's
  `git log --since=2026-10-22 -- <file>` returns f769e61a here.
- Verification: both hold. The commit count is time-dependent: 649 at the finder's commit f3a7c096, 668 at 08d1218e, 666-670 as read by the
  lenses at different times; 644 was not reproduced at a cited commit.
- Recommendation: the freeze session uses a full clone before citing history; PREREG_R14 cites commit ids.

### 3.5 Planner and ablation (finder note `pipeline/r14f/reaudit_planner.md`; 13 findings)

**planner-1. Planner share never measured for r11c / physics v5 / R13 pool.** medium, still_true (Opus: low).
- Evidence: only `pipeline/r14/planner_runs_dry` (20 windows) is committed. R14F-dev-1 (hypothesis `LEDGER.jsonl:404`, 14:32:58Z) is
  running; dry timing 12.11 s/window for 34 arms -> 3.36 h at 3 workers. Smoke `score_all.json` (n 20): qoe_lin total +0.1710,
  trigger-first +0.1588, planner-first -0.0081, Shapley share 0.012; one stalled window. `PREREG_R14.md:25` (D6) cites this run.
- Verification: both hold. The finder's 68/111-window progress snapshots were not checked; the lenses saw 201-207 timing lines at
  14:43Z (run still going, untracked).
- Recommendation: finish R14F-dev-1; commit rows, score_all.json and a LEDGER dev_result before the freeze; quote it as descriptive.

**planner-2. "The paper must claim the system, not the planner."** low, refuted (Opus: refuted).
- Evidence: `FINAL_REPORT_2026.md:103-106` already says the ML is a system; the tiebreak residual is unapplied: line 106 still says "The
  ML keeps the highest QoE with or without the trigger on the comparators."
- Verification: both hold the refutation and the residual.
- Recommendation: qualify line 106, or replace it with R14F-dev-1 numbers.

**planner-3. No browser ablation exists.** medium, needs_registration (Opus: low).
- Evidence: built: `realplayer14/control.py:77-103` resolves trig:<comp>:s<k>, a1:<cand>:ml_s<k>, a1:ttp_mpc|ttp_mpc6; `make_policy`
  (`:145-161`); `test_control14_arms.py` -> 20 passed; parity COUNT {ml_s0 [294,2], trig:ttp_mpc:s1 [294,4], trig:robustmpc:s2 [294,2],
  trig:bba:s3 [294,3], trig:fugu:s4 [294,11]}. The pilot has never run. In the r11c pilot (realplayer11 r11c_pilot), real stalled
  0.0341 vs sim 0.0171; abandons 1.031 vs 0.471.
- Verification: both hold. R did not verify the COUNT values or the r9.py build chain; P did. P: ~12.4 h is PIPELINE_R14.md:115's own
  derivation (238/8 x 25 min); AUDIT 6.3 gives about 10.5 h.
- Recommendation: play pilot14 on a non-coordinator 8-lane dev machine before the freeze and commit rows, or register "no browser
  ablation; simulator decomposition only". Never quote the simulator share as the browser share.

**planner-4. The audit brief named the wrong trigger files (= leakage-6).** low, fixed.
- Evidence: cand13 thresholds 0.24/0.20/0.19/0.22/0.19; PIPELINE_R14.md:19 and PREREG_R14.md:45 name abandon9c and stall10.
- Verification: both hold. R: "fixed" applies to the drafts; the historical brief was not edited.
- Recommendation: none.

**planner-5. R13 dev and browser pilot rows cited in the LEDGER are not in the repo.** low, still_true.
- Evidence: `git ls-files pipeline/p13_runs` (names only) has no R13-dev1 rows; `git ls-files | grep realplayer13/runs` -> nothing;
  LEDGER:385, :387, :389, :391 cannot be re-derived.
- Verification: both hold, names only, nothing sealed opened. R: the dev run can be regenerated with `pipeline/r13_runs/dev_rp9.sh`.
- Recommendation: disclose in PREREG_R14 section 0; R14 dev runs commit rows (D1, D2 do).

**F-planner-1. D2's stall guard F2 is below the resolution of its sample, but SSIM-level arms do stall more.** low (finder medium), new, still_true.
- Evidence: `exp_ssim_bounded.py:25-26,341-349`; gaps rebuffer 0.005854, stalled 0.0030, stall_count 0.0055 -> thresholds 0.001463 /
  0.00075 / 0.001375 on 1000 trainsel windows x 2 seeds. For b_s8_d1 stalled diff 0.0, hi 0.00201, se 0.00122: a zero-effect arm passes
  with P 0.151 (rebuffer 0.0875, stall_count 0.108). 9 arms have a rebuffer lower bound > 0. The rule was committed (eebdaf7f 05:21Z)
  before the run (LEDGER:399 05:24Z).
- Verification: both hold the core, with five corrections from both lenses: (a) the rebuffer increase is not monotone in weight (u_s8
  +0.0108 < u_s4 +0.0110; u_b12 +0.0139 < u_b8 +0.0162); (b) F2 alone blocks 13 arms, not 12; the 13th, u_v1, has a negative SSIM change,
  and for the 12 with a gain the range is +0.0108..+0.0335 dB (u_s4), not +0.011..+0.026; (c) the stalled threshold is 1.5 seed-windows
  of 2000, not "less than 1"; (d) the "20 SSIM-level/both arms" count includes the variation-only u_v1 (there are 19 s/b arms);
  (e) 13:37Z is the summary commit (81d0d44f), the LEDGER result says 13:40Z. R lowered to low: the decision (r11c stays) is unchanged.
- Recommendation: do not relax F2 post hoc; keep r11c; a future SSIM fix needs an absolute stall NI margin and a sample sized for it.

**F-planner-2. LEDGER:401 says "all 22 arms fail F2"; it is 20 of 22.** low, new, still_true.
- Evidence: selection.json: u_v2 and u_v4 pass F2 and fail F1/F3 (SSIM -0.0871 / -0.5783 dB).
- Verification: both hold.
- Recommendation: append a LEDGER correction; the verdict is unchanged.

**F-planner-3. The browser ablation has no analysis code.** medium, new, still_true.
- Evidence: `AUDIT_R14.md:935-936` calls the analysis "fixed" and ends "Not built."; `grep -rlnE 'rmpct|ttpt' --include=*.py` finds only
  pilot14.py; planner_ablation reads simulator per-label files, not the pilot14 layout (row 'i' indexes `<tag>.indices.json`).
- Verification: both hold.
- Recommendation: commit a scorer and a LEDGER hypothesis before any browser row exists.

**F-planner-4. test_control14_arms.py assertions are weaker than its docstring.** low, new, still_true.
- Evidence: line 58 (cited 57) ends "or True"; docstring item 4 (`:12`) claims A1 arms decide the same rungs as the simulator, the test
  checks only 0 <= rung < n_rungs (`:140`); the parity test asserts n > 100, never an abandonment (`:126`).
- Verification: both hold. P re-ran the parity loop: 294 checks per arm, 2-11 abandonments.
- Recommendation: remove "or True"; assert abandonments > 0; add an A1 rung-parity test.

**F-planner-5. pilot14.py defaults to a missing checkout and turns off the seal guard.** low, new, still_true.
- Evidence: `pilot14.py:24` (cited 23) ROOT default /home/user/fc-abr (absent); `:58` (cited 57) `puffer6.SEALED_OK = True`;
  `puffer6.py:37` says it is set only by gate6.py.
- Verification: both hold the facts; both say the recommendation does not work as written: rp9 is not in `puffer6.OPEN` (dev6, train6
  only), so loading rp9 needs SEALED_OK or a puffer6 change. R: setting SEALED_OK is the established pattern (`r11_fixeval.py:44`,
  `r11_noise.py:38`, `r11_progress.py:79`, `gate_r14.py:214`), so the puffer6 comment is stale; whether puffer6.py is locked was not checked.
- Recommendation: require FCABR_REPO; give rp9 a scoped access path rather than a blanket SEALED_OK.

**F-planner-6. The planner ablation leaves out the stall-conservative comparators.** low (finder medium), new, still_true.
- Evidence: `planner_ablation.py:102-123` arms; no `cons_` arm; D1 `score.txt:49` vs cons_robustmpc_h8 7 of 12 not passed; cons QoE
  12.4109, rebuffer 0.0350; ML 13.69-13.70, 0.019-0.027.
- Verification: both hold. R lowered to low (the ablation is descriptive, LEDGER:404 "no accept/reject"). Both note the ML's mean
  rebuffer is lower than cons_robustmpc_h8's; the rebuffer tests fail at p 0.050-0.052 (not passed, not a clear loss).
- Recommendation: add cons_robustmpc_h8 +/- trigger as descriptive arms, or state that the decomposition is from TTP-MPC+A1 only.

**F-planner-7. The planner share is a bare ratio with no uncertainty.** low, new, still_true.
- Evidence: `planner_ablation.py:389` share with no bootstrap; smoke startup share nan, rebuffer_ratio share -7.9e-17; LEDGER:404
  "mainly" has no numeric criterion. `contrast()` (`:299-312`) already bootstraps each contrast.
- Verification: both hold.
- Recommendation: report contrasts with CIs; define "mainly" numerically before reading the score, or drop it.

**F-planner-8. r11c's freeze over R13 variants rests on small, single-seed, uncommitted runs.** low, new, still_true.
- Evidence: LEDGER:392 cites :386 (40 windows, seed 0), :388 (600, seed 0), :390-391 (81 windows); no rows committed; sha256 of
  `pipeline/p11_specs/cand_r11c.json` 12e335a706aa8abc... matches PREREG_R14.md:20.
- Verification: both hold, with one correction: "single-seed" is wrong for refetch; LEDGER:390 also records a full-rp9, 5-seed
  simulator run in which r13a and r11c both pass 360 of 360, so the deciding evidence is the 81-window real pilot (:391).
- Recommendation: disclose in D1 that the max_up and refetch rejections exist only in the LEDGER.

### 3.6 RP13 risk and browser risk (finder note `pipeline/r14f/reaudit_rp13risk.md`; 13 findings)

The finder wrote before RP13's result was committed (its note: "Not there yet" at origin/main 8b6fae73). The verifiers read the
committed result.

**rp13risk-1. P.1203 vs BBA is a near coin flip in the browser.** high, still_true (Opus: high).
- Evidence: `rp13risk_gap_v5.py` re-run byte-identical: "p1203 real 4.1900 | v4 4.2574 | v5 unit 4.2529"; ML P.1203 real minus v5: all
  -0.0628, windows with extra real abandons -0.3322 (n 258); r10b abandons real 0.3023 vs v5 0.1763 (1.71x). Closed form P(pass) 0.639 at
  6000, 0.626 at 4900. LEDGER:389: pooled browser ML-BBA about +0.006. D1 margin 4.2461 - 4.2075 = +0.0386.
- Verification: both hold, and RP13 confirms it: P.1203 vs BBA diff +0.0032, CI [-0.0044, 0.0108], p 0.209 (second seed 0.212), the test
  that failed. P re-derived 0.639 and 0.626; R found 0.639 in `rp13risk_risk.out` and 0.626 in no committed output. Both: the cited
  `PREREG_R14.md:44-48` is the D1 placeholder that keeps r11c only by default, not a decision. P could not verify that the
  real-trigger and outage-forecast gates failed (their result JSONs have no verdict field).
- Recommendation: treat as the primary R14 browser risk; register the P.1203 test form and input deliberately (D5/D7).

**rp13risk-2. Development browser evidence behind the freeze is not in the repo.** medium, still_true (Opus: medium).
- Evidence: `ls realplayer13/runs pipeline/p13_runs/rp9` -> no such directory; `git ls-files | grep -c realplayer13/runs` -> 0; `git
  log --all` on both paths empty. D7 depends on it.
- Verification: both hold. P: `PIPELINE_R14.md:116` does not claim the rows are committed; it instructs the operator to commit them;
  `PIPELINE_R14.md:126-128` itself says the R13 pilots were left local and lost. R: older pilot rows (realplayer11 r10b) are committed,
  none from the r11c/R13 pool pilots.
- Recommendation: run and commit a full-pool pilot in the R14 harness before the freeze (F-rp13risk-4).

**rp13risk-3. RobustMPC stall-count risk "one in five".** high for R14; the Opus finding stands; the finder's "refuted" is rejected by both lenses.
- Finder's claim: refuted; weeks [0.0126, 0.0212, 0.00967], SEs 0.0053/0.0059 (+ rp9 0.0030) -> Q 3.05, tau 0.0033, P(pass) 0.888 / 0.865
  (6000/4900), 0.805/0.785 at the draft tau 0.006; risk 11-14%.
- Verification: both lenses say holds = false and status_ok = false, so `consolidate.py` prints "dropped". What they reject is the
  refutation. P: the SEs are wrong; claim13's CIs are two-sided 1-alpha quantiles (`common.py:241`, alpha 0.05), so SE = width/(2 x 1.96)
  = 0.0044/0.0049, not width/(2 x 1.645); with correct SEs Q is 3.98, tau 0.0040 and P(pass) 0.868/0.846; the finder's own tau 0.006 case
  gives 0.807/0.787, a 19-21% risk, which is "one in five". R: `rp13risk_risk.out` gives P 0.807 for this test; the finder's
  0.888/0.865/0.805/0.785 are in no committed output. Then RP13 failed exactly this test: stall_count vs RobustMPC diff +0.0033, CI
  [-0.0010, 0.0075], p 0.074 (second seed 0.075). Sign (P, and `claim13.py:40`): the diff is RobustMPC minus ML, so the ML stalled
  slightly less on average; the test failed for lack of significance (projected mu 0.0100, realised 0.0033), not because the ML was
  worse. LEDGER:405's "against the ML" gets the sign wrong.
- Status: the Opus finding stands, still_true, high for R14 (both lenses rated high), because R14 keeps R13's primary list by default
  (D5) and this is a demonstrated failure mode.
- Recommendation: state the pre-run P(pass) for this test in PREREG_R14; if D4 registers dash.js or stall-conservative comparators, their
  stall tests become real losses (D1: dj_robustmpc 5 of 12 not passed, cons_robustmpc_h8 7 of 12): keep them secondary or NI.

**rp13risk-4. Mean-SSIM NI vs BBA headroom 0.05-0.09 dB.** low, needs_registration.
- Evidence: test13 seed units ssim_db -0.1439..-0.1478, margin 0.2; P(pass) 0.803 (6000) / 0.797 (4900); D1 -0.104 dB; D2 no feasible arm.
- Verification: both hold. RP13 passed it: diff -0.1398, CI lower bound -0.1462, about 0.054-0.06 dB of headroom, inside the stated range.
  R did not verify 0.797; P re-derived it. P: confirm13 headroom 0.093.
- Recommendation: disclose as a forecast risk; no code fix exists.

**rp13risk-5. The comparators' browser-vs-simulator gap is largest and unexplained.** low, still_true.
- Evidence: re-run identical: robustmpc qoe_lin real 11.2704 vs v5 12.7810; p1203 real 3.9317 vs v5 4.1583; ML QoE margin over RobustMPC
  +2.0471 in the browser vs +0.9148 in v5. `realplayer14/decider.py:90-96` logs /decide and /progress bodies and replies.
- Verification: both hold. P: the shift is 1.1323, z 48.30; the /decide reply is {rung, rule, check} (`decider.py:53`), so the planner's
  throughput estimate is not logged; no replay script exists. R: `pipeline/r11_gap.py` explains only the ML-vs-TTP-MPC gap.
- Recommendation: disclose; optionally log the planner estimate in the R14 pilot.

**rp13risk-6. "Simulator on the same windows" was physics v4.** low, needs_registration.
- Evidence: ML stalled share v4 0.0037, v5 0.0083, real 0.0090 (`rp13risk_gap_v5.out`); `realplayer14/play.py:10,34` label v5; PREREG_R14
  names the physics only inside a placeholder (`:122-125`).
- Verification: both hold. P: the v4 column is r10b and the v5 column r11c, so the difference mixes physics with the model change.
- Recommendation: label each simulator column with its physics.

**F-rp13risk-1. D7's input makes the ML lose P.1203 to BBA already in the simulator.** high, new, needs_registration.
- Evidence: `from_findings14.py:362` = D7's input; `score.txt:34` vs a1_bba p1203_14 -0.076 p 1.000, p1203_1080 -0.066 p 1.000; also bola
  -0.021, pensieve -0.023 p 0.999, cons_robustmpc_h8 -0.037. With a browser shift of -0.035 +/- 0.020 the closed-form P is about 0; on the
  registered 4K input on an RP9-like week (mu 0.0036) P 0.43.
- Verification: both hold. P: P under D7 about 6e-6, registered 0.428. R: the 1080p display drives most of the loss (p1203_1080 alone
  -0.066), not the study ladder; RP13's BBA P.1203 shift (sim +0.0347, real +0.0032, shift -0.0315) is inside the assumed range.
- Recommendation: decide D7 jointly with the test form before any draw; do not adopt p1203_14 as primary superiority.

**F-rp13risk-2. The browser P.1203-vs-BBA risk is not a power problem.** high, new, needs_registration.
- Evidence: closed form (tau 0.0179, se_shift 0.020): n 4900 0.626, 6000 0.639, 9000 0.661, 12000 0.674, infinite 0.752; NI 0.02 -> 0.862,
  0.05 -> 0.986. RP13-2 seed counts {0: 1100, 1: 1000, 4: 1000, 2: 900, 3: 900}; seed weighting changes the test13 margins only in the
  fourth decimal.
- Verification: both hold. Corrections: the margin needed for P >= 0.9 is 0.0436, not 0.045; P gets 0.662 (9000) and 0.675 (12000).
  The all-60 product (about 0.314 -> 0.30) is a scaling and was not verified. RP13's realised +0.0032 (projected 0.0183) supports the claim.
- Recommendation: state pre-run P(pass) per thin test in PREREG_R14; only a different test form or a larger true margin helps.

**F-rp13risk-3. The R14 harness and gate compute only the registered P.1203 input.** medium, new, still_true.
- Evidence: `realplayer14/play.py:43-48`; `grep p1203 realplayer14/*.py gate_r14.py` -> no hits; `claim14.py:48` scores 'p1203'.
- Verification: both hold. Both correct one cite: `r13.py:115` is the SHOW tuple; the keys come from `play_one` (`r13.py:51-65`).
- Recommendation: wire the chosen input into real and sim rows, gate_r14 and claim14 under one key, with a self-test.

**F-rp13risk-4. No drafted pilot measures the R14 pool in the R14 harness; the ablation pilot is outcome-selected and lacks BBA and Fugu.** high, new, still_true.
- Evidence: `realplayer13/pilot13.py:42` slots fugu, bba, mpc, robustmpc, bola, pensieve_puffer (no TTP-MPC, R13 harness);
  `realplayer14/pilot14.py:38-44` slots ml, a1, ttpt, ttpa, rmpct, rmpc only; its windows are 160 outcome-selected r10b windows (real
  abandons > sim abandons, `realplayer11/pilot11.py:31-33`) plus 81 step-37 windows minus 3 overlaps = 238, so 78 are ordinary
  (verifiers' count). `PIPELINE_R14.md:88`: realplayer14 never ran in a real browser. AUDIT 5.1's acceptance (ML-minus-BBA browser shift
  within 0.02 on a committed pilot) cannot be evaluated with any R14 tool.
- Verification: both hold; P notes RP13 then failed exactly on P.1203 vs BBA.
- Recommendation: one committed full-pool pilot (incl. TTP-MPC, BBA, Fugu) in realplayer14 on unselected RP9 windows (step 5, 600)
  before the freeze; report ablation contrasts on selected and ordinary windows separately.

**F-rp13risk-5. gate_r14 constants and the documents contradict the owner's M=50 layout.** high, new, still_true.
- Evidence: `gate_r14.py:83,93,124-127`; protocol_problems refuses 3000 and 2500; `PREREG_R14.md:100`, `RP14_WORKER.md:15`,
  `launch_checklist_r14.md:37`, `PIPELINE_R14.md:43,331` say the coordinator plays nothing. RP13's i%60 tied each machine to one seed
  (`gate_r13.py:253-254`), which caused RP13-2's 1100/900 imbalance.
- Verification: both hold. Corrections: `PREREG_R14.md:28` is the D10/D9 row, the "plays nothing" text is at `:100`; P: the "MACHINES 50
  does not divide 120" message is itself wrong, since 6000/50 = 120 windows per machine is an even split; the check tests 120 % M.
- Recommendation: amend the check (SEGMENT 60 or derived) and the four documents before the lock; add the no-CPU-heavy coordinator rule.

**F-rp13risk-6. Session-capacity edge: M=50 equals RP13's observed concurrency.** medium, new, needs_registration.
- Evidence: `LEDGER.jsonl:398` R13-ops-1: 11 of 60 workers (K=49..59) never started while K=0..48 plus the coordinator ran (50 sessions).
- Verification: both hold. P: "50 is the platform cap" is an inference (50 ran, 60 did not); RP13-2 also excluded machines 7 and 8;
  that D3/D4 runner sessions are still live was not verified; `launch_checklist_r14.md:29-31` already says to stay at or below 49
  workers but registers no exclusion rule and no minimum n.
- Recommendation: pre-register a lost or never-started machine rule (take-over first, whole-machine exclusion, minimum analysed n);
  archive all other sessions and confirm 49 workers running before the first window.

**F-rp13risk-7. rp13risk scripts and pilot14 are not reproducible from this checkout.** low, new, still_true.
- Evidence: hard-coded paths: gap_v5 4, risk 3, pilots 2, rp9_gap 1 (`/home/user/fc-abr/`, `/home/user/fc-abr-r14/`), neither exists;
  `pilot14.py:24` (cited 22). After rewriting, all outputs byte-identical (P: four .out and two .json).
- Verification: both hold the core. Both correct one claim: `pipeline/p11_runs/t15_rp9/rp9.jsonl` is present in the working tree and git
  status is clean, so "missing" does not hold now and "restore rp9.jsonl" is moot.
- Recommendation: repo-relative paths in R14 analysis and pilot scripts.

### 3.7 Operations (finder note `pipeline/r14f/reaudit_operations.md`; 15 findings)

**operations-1. Usage limit; worker sessions burn the capacity the keepers depend on.** high, needs_registration (Opus: high).
- Evidence: resetsAt 1793664000 = 2026-11-03 00:00:00 UTC; `RP14_WORKER.md:71-85` only the worker restarts the keeper after a container
  restart; `from_findings14.py:452` `launch_decision(ceiling=12, batch=4)`, CLI `:721-722`; RP13 cut to 4900 of 6000.
- Verification: both hold, with corrections: "10-12 workers" is item 2 of `fix_from_findings.md` (`:151`), not item 4; the RP13 cut came
  from the platform's concurrent-session cap (`AMENDMENT_RP13_2.md:7`), not from a usage limit, so it shows a capacity risk, not the usage
  limit itself; R: an action for a usage limit already exists in the plan and checklist ("no replacements until resetsAt"), so the gap is
  that it is not registered. P: one usage limit stopped 49 sessions in about 46 minutes (`fix_from_findings.md:152`). This re-audit was
  itself hit: the 5-hour limit cut 17 running verifiers at about 14:55Z (DECISIONS.md 15:01Z).
- Recommendation: register a capacity budget for M=50 (turns per worker, model pinned, coordinator cadence) and the mid-run action;
  launch_decision batch 10, ceiling 50.

**operations-2. One failed session kills 8 lanes; "Failed to fetch"; 1200 s hang.** low, fixed (Opus: medium).
- Evidence: in-lane whole-window retry (`play.py:55-86`, `from_findings14.py:479-503`); `harness.py:68` QUIET_S=180; 12 tests pass.
  Residuals: a dead decider still kills the lane (`play.py:70-71`) and the shard (`:109`, `:159`); the 1200 s outer timeout
  (`harness.py:67,217`) still applies if the hang is before session.py starts. Not run live.
- Verification: both hold. P: the outer timeout covers the whole mm-delay/mm-link wrapper.
- Recommendation: inject a pre-session hang in the dev pilot to see which limit fires; fix F-operations-3.

**operations-3. The segment barrier idles lanes at each segment's tail.** low, still_true.
- Evidence: `gate_r14.py:462-466` one play() per segment; `play.py:155` joins every lane. At M=50, 60 windows / 8 lanes = 8 rounds per
  segment, 16 per machine instead of 15: 6.25 h vs 6.67 h at 25 min per window, 200 idle lane-minutes per machine.
- Verification: both hold. R: `PIPELINE_R14.md:46` discloses the cost only for the old 50-window layout; 25 min/window is the protocol's
  figure. P: PUSH_EVERY 2000 gives 40 per segment, 15 rounds; the current check rejects both 3000 and 2000 for M=50.
- Recommendation: disclose the cost at 60-window segments, or use 3 x 40 (PUSH_EVERY 2000), which needs the owner's yes.

**operations-4. Browser profiles leak on kill; disk.** low, fixed.
- Evidence: profile inside the work dir (`session.py:139`), SIGTERM handler (`:127-129`), work dir removed (`harness.py:204,222`; cited
  203); keeper cleans rp_* older than 180 min and refuses below 10 GB (`keeper_r14.sh:115-129,158-167`); 15G free here (62-63% used).
- Verification: both hold. Not run live.
- Recommendation: if the coordinator plays m0, free well over 10 GB there.

**operations-5. Committed logs cannot distinguish lane-failure classes.** low, still_true.
- Evidence: rows carry tries[].class but are sealed; `keeper_r14.sh:105` logs "lane failure" with no class or sid;
  `operations_count_interruptions.py:2` hard-codes /home/user/fc-abr/pipeline, has no p14 glob and no "restart refused" or "giving up" class.
- Verification: both hold. R: the keeper does write separate "restart refused" (`:174`) and "giving up" (`:219`) lines; only the counter
  fails to classify them.
- Recommendation: class and sid in the keeper line; a p14 glob, repo-relative root and R14 classes in the counter.

**operations-6. No Chromium/mahimahi/rp-user check before restart.** medium, still_true (Opus: low).
- Evidence: the keeper hashes `/opt/pw-browsers/chromium-1194` (`keeper_r14.sh:53`), but the harness plays `/dev/shm/rp/chromium`
  (`harness.py:65,115-116`), copied from the newest `/opt/pw-browsers/chromium-*` only if no copy exists, never hashed (`:126-127`);
  `rp14_m0_restore.sh` has no check.
- Verification: both hold. On this container only chromium-1243 exists, so the keeper would refuse and `stage()` would copy 1243
  unchecked; whether 1194 exists on worker machines was not verified.
- Recommendation: stage only the pinned build and hash the RAM copy; record the hash in the shard commit; add the check to m0 restore.

**operations-7. m0 path shared by worker 0 and poller; coordinator.log hand-committed.** low, still_true.
- Evidence: the poller writes only coordinator.log (`rp14_final_poller.sh:7-9,33,53-66`); nothing commits it; `launch_checklist_r14.md:85`
  relies on the coordinator's hand commits.
- Verification: both hold; impact cosmetic.
- Recommendation: the poller commits coordinator.log under r14_git.lock.

**F-operations-1. The gate's protocol check and self-test reject M=50.** medium, new, still_true.
- Evidence: `gate_r14.py:83-84,93,124-127`; protocol_problems(50,3000,6000) refused; `gate_r14_selftest.py:60-63,75-76` assert segment 50;
  PREREG_R14.md:29 says M=12.
- Verification: both hold. P: `PIPELINE_R14.md:44-45` states the owner rule and a 50 segment; M=12 is at `:771`.
- Recommendation: rule RP_WINDOWS % M == 0, (RP_WINDOWS // M) % SEG == 0, PUSH_EVERY == SEG x M, plus seed coverage; register SEG.

**F-operations-2. The coordinator plays m0 under the owner's layout, but all R14 tooling assumes it plays nothing.** medium (finder high), new, still_true.
- Evidence: `rp14_m0_restore.sh:3-4` "no keeper, no shard and no Chromium to restore", restarts only the poller (`:89-97`), self-test
  asserts no m0 directory (`:123`); same assumption in RP14_WORKER.md:15, launch_checklist_r14.md:36-37,89, PREREG_R14.md:100,
  PIPELINE_R14.md:43,331,773. DECISIONS.md 06:27Z: the coordinator container was reclaimed 3 times in 1.5 h while idle. If m0 is missing
  the gate scores nothing (`gate_r14.py:489-491`). No checklist guard against CPU-heavy jobs.
- Verification: both hold. R lowered to medium: the failure stalls the test, it does not corrupt data. P kept high.
- Recommendation: m0 restore runs `keeper_r14.sh check` and restarts `keeper_r14.sh 0`; a run_in_background wait always armed; a
  launch step refusing dev jobs (/proc scan). Or keep the coordinator a non-player (owner's call, D10).

**F-operations-3. Whole-window retries turn transient machine faults into permanent exclusions.** high, new, still_true.
- Evidence: after RETRIES+1 = 4 failures a failed row is written (`play.py:149`) and never replayed (done includes it, `:121-123`);
  retries are immediate, no backoff (`from_findings14.py:486-503`). RP10's class-B hang hit all lanes for 36-38 min after a restart.
  Derived (180 s watchdog assumed): about 3 windows per lane, 24 per machine per event.
- Verification: both hold. The derivation is not an observation (both). P: claim14 refuses only when the excluded list is non-empty and
  MAX_EXCLUDED unset; in practice the first failed row blocks scoring.
- Recommendation: machine-level failure classes (quiet_hang, timeout, conn_refused, or failures on 2 or more lanes) stop the shard so the
  windows replay unseen; backoff between attempts; register N, MAX_EXCLUDED and this split in D11.

**F-operations-4. The worker wait reads old log lines and never detects a dead keeper; the heartbeat is committed too rarely.** medium, new, still_true.
- Evidence: `RP14_WORKER.md:49-50` greps the whole interruptions.log, which is committed with every shard (`gate_r14.py:468`), so a
  take-over clone inherits old "giving up"/"restart refused" lines; no liveness test (`:53-54`); heartbeat written every 120 s but
  committed only at segment ends, 2 commits per machine at M=50; checklist D says heartbeat "no (local)".
- Verification: both hold. P adds the same-clone case (a keeper restarted after an earlier terminal line). Both correct "about 4.3 h"
  to the first commit: about 4.1 h after keeper start (R), 4.1-5 h after session start (P).
- Recommendation: the wait greps only new lines and also ends when the heartbeat is older than 10 min; fix checklist D.

**F-operations-5. Launch and replacement steps contradict the owner's plan; no registered missing-machine rule.** high, new, needs_registration.
- Evidence: RP13 lost 1100 windows (11 machines x 100) to the concurrency cap and classifier blocks (DECISIONS.md 06:00Z), fixed only by
  RP13-2. No missing or late-machine rule in PREREG_R14, gate_r14 or claim14. Checklist conflicts: `:49` all sessions in one pass (owner:
  batches of 10); `:51-55` retry once then stop (owner: recreate within 15 min); no archive-first step; `:66` resumes by send_message;
  `:14-16` durations only for M=10/12.
- Verification: both hold. Both add checklist `:36-37` "the coordinator plays nothing"; the 'archive' grep also hits `:52` and `:73`, none
  an archive-first step.
- Recommendation: register a missing/late-machine rule before the draw; rewrite checklist B/C to the owner's plan with self-contained
  opening prompts and no peer message needed to start a process.

**F-operations-6. On m0 the coordinator's hand commits share a clone with gate commits outside the git lock.** low, new, still_true.
- Evidence: `gate_r14.py:253-259` `git add -f` then a path-less commit under git_lock; the poller takes the same lock (`:45`); hand
  commits (`launch_checklist_r14.md:85`) take none.
- Verification: both hold. The window is narrow and the cost is commit attribution, not lost rows.
- Recommendation: no hand commits on the playing clone; the poller commits under the lock.

**F-operations-7. Setup runs the 45-60 min build before the cheap lock checks.** low, new, disputed (R: does not hold; P: holds).
- Finder's claim: `rp14_machine_setup.sh:59` runs rp9_machine_setup.sh before the lock checks (`:60-63`); up to 49 x 45-60 min wasted.
- R (does not hold, label overstated): the lock checks for lock6..lock_rp9 already run early inside `rp9_machine_setup.sh:32`; and the
  recommended fix is unsafe, because on a fresh clone the media-covering locks fail until `rp9_machine_setup.sh:28-30` restores
  `realplayer/media` from the archive (this happened on this machine, DECISIONS.md 14:40Z). So the lock checks need the media that setup
  restores and cannot move before setup. The MACHINES grep already precedes setup (`RP14_WORKER.md` step 2). At most lock_r14 could move earlier.
- P (holds, low): the waste is up to 49 parallel builds, about 1 h of wall time, not 49 x 45-60 min serially; the MACHINES half of the
  recommendation is already met.
- Conclusion: disputed; nothing to change beyond possibly moving lock_r14 check earlier.

**F-operations-8. Drafted tooling is not runnable as-is from this checkout.** low, new, still_true.
- Evidence: `test_from_findings14.run_all()` 14/16 (FileNotFoundError for /home/user/fc-abr/pipeline/TEST_LOOKS.jsonl, and "max()
  iterable argument is empty" in repo_conservative_selection); AUDIT 7.9 said 16/16 (`AUDIT_R14.md:1155`); self-tests refuse dirs outside
  the implementer's scratch layout; post-freeze paths did not exist; `rp14_machine_setup.sh:34` still excludes final_poller.log.
- Verification: both hold, 14/16 with the gates' PYTHONPATH and 10/16 without.
- After the snapshot: commit 187e9ef1 did the freeze move (DECISIONS.md 15:12Z); not re-verified here.
- Recommendation: self-tests accept any mktemp directory; tests and the counter use repo-relative paths.

---

## 4. Decisions proposed for PREREG_R14 (D1-D12)

Every item below is a **proposal, not frozen**. It consolidates the `decision_proposals` of all seven finder JSON files, with the
verifiers' corrections applied. Where areas disagree, the options are set side by side with their evidence; claim-shaping choices
are left to the owner.

**D1. Candidate: keep r11c.** Proposal, not frozen.
Evidence: sha256 of `pipeline/p11_specs/cand_r11c.json` 12e335a706aa8abc... matches `PREREG_R14.md:20` (F-planner-8, both lenses). D2's
`selection.json` has feasible [] and its F2 was committed before the run (eebdaf7f 05:21Z < LEDGER:399 05:24Z), so it must not be relaxed
post hoc (F-planner-1). No other fix passed its own gate (rp13risk-1 P could not verify the real-trigger/outage verdicts from their JSONs).
Disclose that the max_up and refetch rejections exist only in the LEDGER (F-planner-8).

**D2. Pool: R13's six plus TTP-MPC; P.1203 against TTP-MPC as non-inferiority.** Proposal, not frozen; the margin needs the owner's yes.
Evidence: D1 registered-input P.1203 vs a1_ttp_mpc +0.0056 p 0.080 (5-seed mean), +0.0067 p 0.054 (seed i%5), fails in s0, s1, s4
(fairness-4, F-fairness-4); on the 1080p and study-ladder inputs -0.0169 and -0.0196 with p 1.000. P's 5% lower bounds: -0.0010
(registered), -0.0243 (1080p), -0.0283 (study ladder), so the registered input passes with any margin above about 0.001 and a 1080p input
needs about 0.025 (F-statistics-8). The margin would be set after seeing these gaps: justify it from an external quantity (a published
P.1203/MOS JND), disclose that, and report the superiority p too. Update `PREREG_R14.md:21`, which quotes the stale +0.0039 p 0.062.

**D3. Comparator settings: register the stall-conservative settings as fixed specs.** Proposal, not frozen; the claim form needs the owner's yes.
Specs: RobustMPC h8 mu16 own, MPC h8 mu24 lowest, BOLA bt12 lowest (`from_findings14.CONSERVATIVE`). Options for the stall tests against them:
- (a) Superiority, "beats both" (the PREREG_R14 default). Evidence against: D1 vs cons_robustmpc_h8 rebuffer +0.011 p 0.051, longest
  p 0.050, stall_count p 0.260, stalled p 0.243; per-seed ties are exact (F-statistics-5); plug-in power of stall_count vs cons_robustmpc_h8
  at 6000 is 0.36 (F-statistics-6). RP13 failed stall_count even against the QoE-max RobustMPC (rp13risk-3).
- (b) Non-inferiority with a margin fixed before the draw (fairness area, rp13risk area).
- (c) A Pareto or descriptive claim (statistics area, planner area).
The evidence favours (b) or (c) over (a); (a) is near-certain to fail on development data. Disclose that the points were chosen after r9i
numbers were seen and that the rule re-applied under v5 picks robustmpc h8|mu24|lowest and mpc h8|mu32|lowest (F-fairness-2), and compute
any margin in the registered units (F-fairness-4).

**D4. Abandonment rule: A1 primary, relabelled as the study's rule; dash.js-rule arms as simulator secondaries.** Proposal, not frozen.
Evidence: A1 is not dash.js's rule (fairness-2); under the dash.js rule the ML passes none of the 5 stall tests vs dj_robustmpc and dj_bola,
and against the dj_cons arms it is not Pareto-dominant on stalled share (0.0095 ML mean vs 0.0067; fairness note); plug-in power of the
dj_robustmpc stall family at 6000 is 0.13-0.45 (F-statistics-6). The claim says "stall superiority under rule A1". Describe the dj arm as
"dash.js's rule in a 15 s-buffer player" (F-fairness-6). Play dash.js arms in the browser only with a page variant and parity test (F-fairness-3).

**D5 and D7 (together). The primary list and the P.1203 input.** Proposal, not frozen; claim-shaping: the owner decides.
Facts that every option must face:
- Registered 4K input: ML ahead of BBA in the simulator (+0.0381; mean 4.2461 vs 4.2075) but outside the display the study ships; in the
  browser RP13 gave +0.0032, p 0.209 (fail). Closed-form P(pass) about 0.64 at 6000 and unrescued by n (rp13risk-1, F-rp13risk-2).
- D7 default input p1203_14 (1080p, study ladder, audio 5): ML loses to BBA (-0.076), BOLA, Pensieve, MPC, TTP-MPC, cons_robustmpc_h8
  and cons_mpc_h8 with p 0.91-1.000 (F-fairness-1, F-statistics-5); P(pass) about 0 in the browser (F-rp13risk-1). And it is invalid at the
  top of the ladder for reasons independent of any outcome: 6 Mb/s 4.6077 > 10 = 16 Mb/s 4.5947 (F-metrics-1). Most of the loss comes from
  the 1080p display (p1203_1080 -0.066), not the ladder (F-rp13risk-1 R).
- Neither input is wired into realplayer14 rows and claim14 except the 4K key (F-metrics-2, F-rp13risk-3), and D7's named evidence does not
  exist (F-metrics-3, rp13risk-2).
Options:
- (a) Drop P.1203 from the primary superiority family; primary = linear QoE + 5 stall metrics (superiority), startup, bitrate, mean SSIM dB
  49-seg (NI, R13 margins); P.1203 secondary with CIs under both inputs, p1203_14 main, 4K and AAC-128 as sensitivities (metrics area).
- (b) Keep the registered 4K input as primary superiority, study-ladder input as disclosed secondary (rp13risk area option 1; statistics
  area option 1). RP13 shows this test fails in the browser with the ML ahead by 0.0032.
- (c) Register P.1203 vs BBA (and others) as NI with a stated margin: NI 0.02 gives P 0.862 and 0.05 gives 0.986 under the audit model on the
  registered input (F-rp13risk-2); on p1203_14 the margin vs BBA would have to exceed 0.076 MOS (F-fairness-1), which metrics calls a choice
  that must come from a validity argument (for example 0.1 MOS) and be disclosed as made after D1.
What the evidence favours: no P.1203 superiority form survives both the browser result (4K) and the validity analysis (study ladder), so
the evidence favours removing P.1203 from primary *superiority*, by (a) or by (c) on the registered input with an externally justified
margin. Option (b) repeats the RP13 failure mode. Whichever is chosen, PREREG_R14 states that the choice was made after D1, names the
metric exactly ("P.1203 mode 0, video-only, audio fixed at MOS 5", metrics-2), discloses h264/30 fps and nominal bitrates (metrics-4) and
the window-end effect (F-metrics-4), and the chosen key is computed in real and sim rows, the gate and claim14 under one name with a
self-test before the lock. Keep RobustMPC stall_count with its pre-run P(pass) stated (rp13risk-3).

**D6. Secondary tests and descriptive arms.** Proposal, not frozen; the browser pilot needs the owner's yes.
- "Comparator + ML trigger" and "ML planner + A1" are descriptive only, with numbers from the committed R14F-dev-1 `score_all.json`
  (planner-1); report contrasts with CIs, not a bare Shapley share, and define "mainly" numerically before reading the score or drop it
  (F-planner-7).
- Add cons_robustmpc_h8 +/- trigger as descriptive arms, or state the decomposition is from TTP-MPC + A1 only (F-planner-6).
- Browser ablation: either play pilot14 on a non-coordinator 8-lane machine before the freeze (about 12.4 h by PIPELINE_R14.md:115; AUDIT
  6.3 says about 10.5 h) with a scorer and a LEDGER hypothesis committed first (F-planner-3), FCABR_REPO required and no blanket SEALED_OK
  (F-planner-5), expecting only about 10 ML-stalled windows; or register "no browser ablation; simulator decomposition only". In the r11c
  browser pilot the trigger fired about twice as often as in the simulator (1.031 vs 0.471 abandons per window; stalled 3.41% vs 1.71%).
- Separately, a full-pool pilot (R14 pool incl. TTP-MPC, BBA, Fugu) in realplayer14 on unselected RP9 windows (step 5, 600) with the
  acceptance "ML-minus-BBA browser P.1203 shift within 0.02 of the simulator" (F-rp13risk-4); no drafted tool does it today.
- Report sb_bba only; sb_bola equals BOLA (fairness-6, F-fairness-5). Keep a1_fugu_bc descriptive (fairness-3).

**D7.** See D5.

**D8. Statistic and seeds.** Proposal, not frozen; B needs the owner's yes.
Keep the recording-clustered paired bootstrap, one-sided, intersection-union, alpha 0.05, seeds 14050/14051. State B: 10,000 (as drafted;
MC SE 0.0022 at p 0.05) or 100,000 (SE 0.00069) through a new chunked bootstrap in claim14, checked equal to `common.clustered_bootstrap`
at 1e4, run only after machine 0 stops playing (statistics-5; about 5 GB unchunked). Print the CI level on every line. Co-report cluster
sign-flip and cluster-robust t as non-decisive (statistics-2; a small, design-dependent tendency per both lenses).

**D9. Looks.** Proposal, not frozen.
One fixed-size look each (already drafted; statistics-1). Add a power table per primary test from dev rows (F-statistics-6): the
confirm14 -> test14 -> rp14 intersection-union chain multiplies (0.8^3 = 0.512). If a near-tie comparator must be primary, 12,000 windows
or a narrower family (owner's yes).

**D10. Execution constants.** Proposal, not frozen; the coordinator role needs the owner's yes.
M = 50, owner `(i // 5) % 50`, 120 windows per machine, SEGMENT 60, PUSH_EVERY 3000, 8 lanes, ORDER_SEED 14052 (statistics, leakage,
rp13risk, operations areas agree). Computed balance: 60 windows per machine and 12 per machine-seed per segment, 24 per cell overall
(statistics-6, leakage-4). Rewrite the gate rule (for example "PUSH_EVERY % (5M) == 0 and RP_WINDOWS % PUSH_EVERY == 0", F-leakage-2, or
the equivalent of F-operations-1) and its self-test; update PREREG_R14 D10, PIPELINE_R14, RP14_WORKER, the checklist. Options that differ:
- Segments: 60 (owner's 2026-11-03 layout) or 40 with PUSH_EVERY 2000, which removes the barrier idle (16 -> 15 rounds) and doubles the
  heartbeat commits (operations-3, F-operations-4).
- Coordinator: plays m0 (owner's layout) only with an m0 keeper-restore path, an always-armed wait and a /proc dev-job guard
  (F-operations-2); or a non-player. Chromium: stage only the pinned build and hash the RAM copy (operations-6).
- Capacity: a budget per worker (turns, model pinned) and the action on a mid-run usage limit (operations-1); launch protocol: archive all
  other sessions first, create in 5 batches of 10, recreate pending or blocked K within 15 min, self-contained prompts, never rely on a peer
  message to start a process (F-operations-5).

**D11. Failures and missing machines.** Proposal, not frozen; the minimum n needs the owner's yes.
- Windows: N = 3 retries with backoff; machine-level failure classes stop the shard so the windows replay unseen instead of writing a
  failed row (F-operations-3); MAX_EXCLUDED set small; every attempt's slot and class stored (statistics-8); a failure-by-slot table, and if
  failures concentrate in the ML slot (above its share and at least 3) the tipping-point result sits next to the decision (F-statistics-4);
  a tipping-point report instead of the 1200-s imputation (F-statistics-3).
- Machines: an outcome-blind, count-based drop-out rule written before the draw: take-over first, then exclusion of whole machines or
  whole segments only, a minimum analysed n (the statistics area proposes at least 4800), same tests (F-statistics-2, F-rp13risk-6,
  F-operations-5). Under owner14 any such exclusion keeps the seeds exactly balanced.

**D12. Standing rules and limits.** Proposal, not frozen.
Rules: a gate run is valid only if its constants equal the latest committed amendment's (else the look's) and the lock hash matches; the
gate re-execs after a pull that changes its own file; the keeper checks HEAD == LAUNCH (F-leakage-1, leakage-1). Lock contents: NEW includes
from_findings14, dry_compare_r14, gate_r14_selftest, the `abr_v2/src/abr` closure, video_sizes.json, the harness directory, the ops
scripts (keeper, setups incl. rp9_machine_setup.sh, poller, kill, m0 restore, status) and RP14_WORKER.md; lock_r14 status 0 problems with
data refs counted and a justified dynamic-import exemption (leakage-2, F-leakage-3, F-leakage-4, F-leakage-5). The RP13-2 R13.lock
(5906ef80...) is part of the locked base (F-leakage-7 residual). S11 declared closed (burned, never run) with an abandoned TEST_LOOKS line
(leakage-5, statistics-3). A per-shard environment record (pip freeze hash, python version, Chromium hash) (F-leakage-6 residual).
Limits to disclose: A1 label and rule; Pensieve provenance; BOLA wording; Fugu TTP bias (immaterial); the dash.js exemption that never
fires; conservative points chosen after r9i numbers; RP10 early-stop caveat with corrected about 0.0235 s; superiority and NI counted
separately; P.1203 decision timeline after D1; h264/30 fps and nominal bitrates; window cut as session end; physics label of every
simulator column; RP13-2 seed weights and per-seed machine confounding; R13 dev and pilot figures that exist only in the LEDGER; the
comparators' unexplained browser gap; pre-run P(pass) for the thin tests (BBA P.1203, BBA SSIM NI about 0.80, RobustMPC stall count
0.85-0.87); "no browser ablation" if pilot14 is not played. The design used committed look summaries of test13, confirm13, rp10 and rp9
only, never sealed rows; R14 development data is rp9, dev6, devcheck and train6; the draw excludes 22 months and 14 remain never read
(sha 63757e788cffd372) (leakage area). Report corrections: qualify `FINAL_REPORT_2026.md:106` (planner-2), title "under rule A1"
(fairness-5), a LEDGER correction for LEDGER:401 (F-planner-2), and a correction of LEDGER:405's "against the ML" wording (section 0).

---

## 5. The four critic gaps (`pipeline/r14/critic2_completeness.md` gaps 1-4)

| gap | status after this re-audit | evidence |
|---|---|---|
| 1. AUDIT_R14.md stale against the r14 tree | Still stale; resolved by supersession. | `git diff 08d1218e HEAD -- pipeline/AUDIT_R14.md` is empty (writer's check). The finders found further stale items: 1.1 "tune14 not written" (F-fairness-2: `exp_from_findings.py --stage grid` did the replay); 1.5 "not built" (fairness-5: 20 arm tests pass); 7.9 "16/16" (F-operations-8: 14/16); 935-936 analysis "fixed" but "Not built" (F-planner-3); the summary's "RP13 has 0 windows pushed" is overtaken by RP13 FAIL 58/60. This file is now the audit of record; AUDIT_R14.md is history. |
| 2. "Pre-stated" gates vs file mtimes | Partly open. | The two gates the critic named (`exp_outage_forecast.py`, `exp_real_trigger.py`) were **not re-checked** by any finder: open. `LEDGER_R14_append_AUDIT8.md` is still not inserted: LEDGER.jsonl has 405 lines and no R14-audit or R14-pipeline id (writer's grep). For the R14 dev gates: D2's F2 was committed before its full run (eebdaf7f 05:21:30Z < LEDGER:399 05:24:10Z < 81d0d44f 13:37:19Z), but the pilot20 rows sit in the same commit, so git cannot order the rule against the pilot (F-planner-1; planner not_verified); the conservative-comparator rule is post hoc (F-fairness-2); the D7 default was committed before D1, with simulator pilot results by input already known (F-metrics-3 R). |
| 3. PIPELINE_R14 self-contradictions (0.3, 2.2, 10, 6.4) | The four named contradictions are resolved in text at 08d1218e; new ones exist. | Writer's grep of `PIPELINE_R14.md` at 08d1218e (not a finder or lens check): 0.3 now calls realplayer14 "drafted and self-tested"; 2.2 points to section 9's "still missing" column; section 10 has no "not built"; 6.4's final_poller.log row reads "none ... writes only coordinator.log" and the checklist no longer lists it, but `rp14_machine_setup.sh:34` still excludes final_poller.log (F-operations-8). New contradictions with the owner's layout: PIPELINE_R14 still says the coordinator plays nothing (`:10`, `:43`, `:331`, `:773`) and M=12 (`:771`) (F-rp13risk-5, F-operations-1, F-operations-2); its section 12 deviation table describes M dividing 120 and a non-playing coordinator. `:116` instructs a committed R13 pilot that does not exist (rp13risk-2). |
| 4. Browser ablation arm resolution | Resolution closed; the ablation itself still open. | `realplayer14/control.py:77-103` `ablation_spec` resolves trig:<comp>:s<k>, a1:<cand>:ml_s<k> and a1:ttp_mpc|ttp_mpc6; `test_control14_arms.py` 20 passed, re-run by both lenses (fairness-5, planner-3, F-rp13risk-4). Open: the test's assertions are weaker than its docstring (F-planner-4); no scorer for the rows (F-planner-3); the pilot was never run; its window set is outcome-selected and has no BBA or Fugu slot (F-rp13risk-4); ':' arm names end to end in a real lane were not tested (planner not_verified). |

---

## 6. What this audit did not verify, and the data never opened

**Not verified (union of the finders' `not_verified` lists, deduplicated, plus the lenses' explicit gaps).**
- RP13: the finders wrote before RP13's result; the verifiers read it from committed `final.json`, TEST_LOOKS and LEDGER only.
- D3 and D4 results (running on other machines and runner sessions); R14F-dev-1's full result (still running at the snapshot).
- Anything in a real browser: realplayer14 never ran live; the dash.js-rule, conservative and TTP-MPC primary arms in the page (not
  built); whether ':' arm names work end to end; P.1203 on worker machines; how many windows fail 4 times; where a post-restart hang sits
  (180 s watchdog or 1200 s limit); whether failures recur under replay (F-statistics-4).
- All power and P(pass) numbers are simulator plug-in or closed-form model estimates; tau and shift priors are model inputs; the
  about-0.30 all-60 product is a scaling. statistics-2's 2.4-2.6x magnitude needs RP9 registered rows (not opened).
- Per-seed simulator units against all D1 arms and behaviour at n > 1500; the v5 grid ordering on rp9 rather than trainsel; horizons or mu
  beyond h8; Fugu in the browser and transfer of the in-week bias fit.
- The dash.js v4.7.4 source (no copy here; sample averaging, grace time and BOLA upswitch cap taken from AUDIT_R14 1.2 or recall).
- Why the ML loses p1203_14 to BBA on stall-free windows (-0.097) despite +0.55 Mb/s (rows carry no per-segment rungs); bootstrap CIs
  for the P.1203 variants (only P computed a few lower bounds); served-media bitrate overhead 2.4-17.2%; linear QoE and stall identities on
  committed rows.
- The dynamic import closure of gate_r14 (only the static walk was checked); the walk after the harness move (commit 187e9ef1); git history
  before 2026-10-30 (shallow clone).
- Environment parity of the 49 worker machines; whether chromium-1194 exists on them; account allowance and per-turn token cost of Haiku
  workers at M=50; whether a worker session is re-invoked after its container restarts; whether a run_in_background wait prevents idle
  reclaim; the exact platform session cap (inferred 50); whether D3/D4 runner sessions are still live; 25 min per window per lane.
- Keeper, m0 restore, poller and setup `--self-test`s (not re-run: directory restriction); the per-event count of permanently failed windows
  (F-operations-3, arithmetic only).
- Cluster count of a 6000-window rp14 week (rp9 has 3000 windows / 2309 clusters); the 5 GB at B = 1e5.
- Whether the real-trigger and outage-forecast gates failed (their result JSONs have no verdict field; rp13risk-1 P); the
  `exp_outage_forecast.py` / `exp_real_trigger.py` mtime ordering (critic gap 2).
- Whether D2's F2 rule was written before the pilot20 result was seen (same commit); whether `puffer6.py` is locked (F-planner-5).
- dev6 under v5 (cache absent); whether windows6_s11.* still exists anywhere (forbidden to list); gate_s11 executability from code only.
- r11c's "4x more abandonments in the real player" (LEDGER:389) and BBA real-minus-sim -0.009 (LEDGER:387): pilot files absent.
- Findings whose sub-claims a lens marked unverified are named in section 3 (for example fairness-2's property test, fairness-10's
  TCP_INFO-sign half, metrics-1's stall-free deltas, statistics-5's timing on R's side, F-rp13risk-2's seed-weighted margins on R's side).

**Data that was never opened.** By the binding rules of `pipeline/r14f/briefs/COMMON.md`: nothing under
`pipeline/p13_runs/sealed_rp13/**` except `final.json` (a test summary, read for this file); no `rows.jsonl`, `*.logs.jsonl.gz` or shard of
`sealed_rp10`, `sealed_s11`, `sealed_confirm13`, `sealed_test13`, `sealed9` or `sealed_rp13`; no `datasets/puffer/windows6_{rp13,rp10,s11,confirm13,test13}.*`;
no raw Puffer file of 2023-02, 2023-11, 2023-12, 2024-04 or 2024-08. Where existence mattered it was checked with `git ls-files` names only
(planner-5, F-metrics-3). Committed look.json, final.json, LEDGER.jsonl and TEST_LOOKS.jsonl summaries were read. Development data used:
rp9 (2024-07, burned), trainsel/train6, dev6 where present, realplayer11 pilot rows, `pipeline/r14/results_*`, `pipeline/p9_runs/sealed_rp9/rows_look3.jsonl`
(burned RP9 development rows, rp13risk note).

---

## 7. Method and record

**Agents.** Seven Opus finders, one per area, launched as parallel background agents after the Workflow tool capped concurrency at 2 on
this 4-core machine (DECISIONS.md 14:40Z entry). Forty-four Opus verifier runs: two lenses (refute, reproduce) for each batch of 5 findings
(fairness 4 batches, metrics 2, statistics 4, leakage 3, planner 3, rp13risk 3, operations 3). The account's 5-hour usage limit hit at about
14:55Z while 17 verifiers ran; the cut-off verifiers were resumed in place with their context (DECISIONS.md 15:01Z). One writer (this file).

**Briefs.** `pipeline/r14f/briefs/COMMON.md` (rules, owner's M=50 layout), `finder_<area>.md` (7), `verify/verify_<area>_b<k>_<lens>.md`
(44 at the snapshot), `FINDINGS_SCHEMA.json`, `VERDICT_SCHEMA.json`, and `writer_audit_r14f.md` (this file's brief). The fairness b0 refute
verifier reported that its brief file and `find_fairness.json` were missing when it started; it rebuilt batch b0 as fairness-1..5 from
`reaudit_fairness.md` (its verdicts match the ids of `find_fairness.json`).

**Outputs.** Finder notes `pipeline/r14f/reaudit_<area>.md` (7); finder JSON `pipeline/r14f/json/find_<area>.json` (7); verdicts
`pipeline/r14f/json/verdict_<area>_b<k>_<lens>.json` (44); `pipeline/r14f/findings_index.{json,md}` from `pipeline/r14f/consolidate.py`.
Verifiers' scratch scripts (for example `seedunit.py`, `grid.py`, `rec.py`) live in the session scratch directory and are not committed;
their outputs are quoted in the verdict `evidence` fields.

**Consolidation rule (`consolidate.py` docstring).** Kept only if every lens present holds the finding; disputed if some do and some do not;
dropped if none does; unverified if no lens. Final severity = the minimum of the finder's and the verifiers' severities. The finder's status
label stands only if every lens accepts it, else "label disputed". One limit of the rule shows in rp13risk-3: when the finder's status is
"refuted", a lens that rejects the refutation records holds = false, and the script prints "dropped, low" for a finding whose underlying risk
both lenses rated high. This file reports it as standing (section 2).

**Counts.** 98 findings (46 existing, 52 new): kept 94 (14 high, 28 medium, 52 low), disputed 1, dropped 3 (of which rp13risk-3's
"dropped" is a rejected refutation), unverified 0. Per area: fairness 17 kept; metrics 10 kept; statistics 16 kept; leakage 12 kept, 2
dropped; planner 13 kept; rp13risk 12 kept, 1 "dropped" (rp13risk-3, standing); operations 14 kept, 1 disputed. Status labels disputed: 6
(F-statistics-7, leakage-4, F-leakage-6, F-leakage-7, rp13risk-3, F-operations-7). Severity lowered by the rule: 7 findings.

**Limits of the method.** Both lenses are Opus agents reading the same tree, so they share blind spots (for example none ran a browser, and
both had to work from the same development rows); "both lenses hold" means two independent re-derivations agreed, not that the claim is
true in the browser. The finders and verifiers worked on a moving tree (TEST_LOOKS grew from 40 to 41 lines and RP13's result landed
between them; the commit count moved 644 -> 670), so some counts in the finder notes are stale and are corrected here only where a lens
said so. Many findings are about drafted, not frozen, code: "fixed" means fixed in draft, never run live. Line numbers drift by one or two
in several files; the corrected ones are given. The writer added only cheap checks of its own (`git diff`, `grep` of PIPELINE_R14.md and
LEDGER.jsonl, `claim13.py:39-45,62` for the sign convention), each labelled as such; nothing else in this file was computed by the writer.
