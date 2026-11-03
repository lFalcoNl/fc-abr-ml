# Completeness critic: AUDIT_R14.md and PIPELINE_R14.md against AUDIT_PROMPT_R14.md sections 3-6

Written 2026-11-03 by the completeness critic. I read only. My only writes are this file and the scratch directory
`/tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/critic/`, which holds py_compile outputs.

## What is complete (checked)

- **Section 3, items 1-7.** Each has its own section (AUDIT 1-7). Each has a verdict, evidence with file:line and
  numbers, a list headed "checked and found sound", and a list headed "not verified".
- **Finding index.** It has 46 rows. I recounted the statuses from the table (`sed -n 136,183p | awk`):
  - 2 high, confirmed;
  - 8 medium, confirmed;
  - 27 low, confirmed;
  - 7 low, confirmed after tiebreak;
  - 2 refuted (rp13risk-3 and planner-2).

  These match the counts the file states. The refuted findings are marked in the index and in their sections. Item
  7.8 is marked unverified.
- **Section 4.** All six fix scripts have `--dry`, `--full` and `--go`/`--run` flags. All compile
  (`py_compile`, run to scratch). All have dry outputs under `results_*/dry*`. All print a detached full-run command.
  Each fix has an acceptance rule and a decision (AUDIT 8.7). I re-derived one number from the outage forecast's
  `ceiling.json`: `stall_s_base` 75.64, `floor` 34.98, `avoidable` 40.66. This matches AUDIT 8.4.
- **Section 5.** Stages 0-5 are concrete: commands, gate checks, what is logged before each result, a scripts table
  and a 40-line checklist (PIPELINE 1-11).
- **One-page summary.** It is present (AUDIT lines 20-126) and answers all four questions: what is wrong, why the ML
  could fail, what to change, what to run.

## Gaps, most important first

1. **The RP13 state contradicts the LEDGER.**
   - AUDIT lines 12-16 say "RP13 ... has played nothing". Summary item 1 says "stopped at 0 of 6000 windows". AUDIT
     7.1 repeats this.
   - `pipeline/LEDGER.jsonl:398` (R13-ops-1, 20:00:46Z) says the opposite: "Workers K=0..48 are playing since
     ~19:05-19:20Z (8 rows each at ~19:50Z)". That is about 390 windows played on worker containers and never pushed.
   - `grep -nE 'R13-ops-1|8 rows|LEDGER.jsonl:398' AUDIT_R14.md PIPELINE_R14.md` returns nothing, so this is not
     reconciled anywhere.
   - **Instruction:** reword to "0 windows pushed to main". Add LEDGER:398. State what happens to the unpushed rows:
     they are either restored by `restore_own` if the container survives, or replayed unseen if it does not. Mark
     their current existence as not verified.
2. **Section 5 says "implement the missing scripts", and most of them are not implemented.** PIPELINE section 9 lists
   these as "still missing":
   - `gate_r14.py`, `claim14.py` and a `PREREG_R14.md` draft;
   - `rp14_m0_restore.sh`, which the brief names explicitly;
   - `rp14_final_poller.sh`, `rp14_status.sh`, `rp14_kill.py` and `rp14_machine_setup.sh`;
   - `realplayer14/`;
   - the `SOCK_GLOB` TODO in `keeper_r14.sh:43`.

   **Instruction:** implement under `pipeline/r14/`, each with a self-test:
   - the small ones as copy-and-modify of `rp10_m0_restore.sh:9-18` (minus the keeper), `rp13_final_poller.sh`
     (writing only `coordinator.log` and logging the pull exit status), `rp13_status.sh`, `rp13_kill.py` and
     `rp13_machine_setup.sh`;
   - `gate_r14.py` and `claim14.py` as drafts that wire the `from_findings14` helpers named in PIPELINE 2.2;
   - a `PREREG_R14.md` skeleton with D1-D12, marking the decisions that stage 0 must still settle.
3. **LEDGER R14-\* entries are missing for most fixes.**
   - Text exists for only 2 of the 6: `fix_comparator_hardening.md:316` and `fix_tcpinfo_planner.md:216`.
   - Real-trigger, SSIM-bounded, outage-forecast and from-findings have none. The audit and pipeline deliverables
     have none either.
   - Nothing under `pipeline/r14/` is tracked, so "pre-stated acceptance rule" cannot be checked against a
     timestamp.
   - **Instruction:** write `pipeline/r14/LEDGER_R14_append.jsonl` with one JSON line per fix: id R14-<fix>, files,
     acceptance rule, result, decision. Reference it in AUDIT 8. Say in AUDIT 8 that the rules were written in
     untracked files before the full runs, so their order is not externally verifiable.
4. **Section 8 has no verification status, while sections 1-7 have one per finding.** The following numbers are the
   implementers' own, with no refute or reproduce pass:
   - 8.1: 35 vs 42 on-time catches, 141.12 vs 142.42 s;
   - 8.4: E1-E3;
   - 8.5: TTP-MPC P.1203 +0.0039, p 0.0623;
   - 8.3: budget 0.035.

   **Instruction:** add a "verification" column to the 8.7 table. Re-derive at least the two rejection gates from
   `results_real_trigger/offline*.json` and `results_outage_forecast/{info,ceiling,caution}.json`. For the 8.4
   ceiling, cite my check above.
5. **Container restarts are not root-caused, and 7.8 is unverified.** Brief 3.7 lists container restarts first
   (restore scripts, origin reset, keep-alive). There is no section for that class: no count per machine from the
   `interruptions.log` files, no cause (platform or OOM: the `exit 137` is listed only as not verified), and no test.
   7.8 was "not submitted for verification".
   **Instruction:** add a container-restart subsection with:
   - counts from `p11_runs/rp10_ops/m*/interruptions.log` and `p13_runs/rp13_ops/**`;
   - cause known or "not determinable";
   - the fix (`rp14_m0_restore.sh` plus the keeper heartbeat) and a test.

   Then verify 7.8 by command: `sed -n 37p;59,61p rp13_machine_keeper.sh` and `ls pipeline/rp13_m0_restore.sh`.
6. **There is no consolidated "deviations from the brief" section.** These brief items were not done:
   - 3.6: the planner ablation was to be designed and run in v5 plus a browser pilot. Only a 20-window smoke run
     exists.
   - Section 4: browser pilots for the fixes, the dev6/devcheck evidence, and one commit per fix.
   - 3.7: "Failed to fetch" was not reproduced on dev windows.

   The reasons are scattered: the owner's compute rule, the RP13 coordinator, and no browser on this machine.
   **Instruction:** add an AUDIT section that lists each unmet brief item, the binding rule that blocked it, and
   the command that closes it. Link it from the summary.
7. **Forbidden-path metadata was touched, and this is not disclosed.**
   - `audit_leakage.md:84` reports that `p13_runs/sealed_rp13/` holds `rows.jsonl` of 0 bytes and a 47-byte "empty"
     `rows.jsonl.logs.jsonl.gz`. That is a listing inside a forbidden directory.
   - `audit_operations.md:43-44` and `verify_operations_refute.md:12` query `sealed_rp13` paths through `gh api` and
     `git ls-tree`.
   - AUDIT section 9 ("Data never opened") is silent on both.
   - **Instruction:** disclose these as metadata-only reads (existence and size), and say how "empty" was
     established. If it came from size alone, write "47 bytes (size only)".
8. **Statistics multiplicity is not answered in AUDIT 3.** The brief asks about multiplicity across 5 seeds plus the
   mean. The answer is only in `audit_statistics.md:14-15`: intersection-union over every unit, so no correction is
   owed. **Instruction:** add it to "Checked and found sound (statistics)" with a `claim13.py` line cite. Also say
   why seeds 11050/11051 are unused (S11 was abandoned).
9. **The summary is about 105 lines of about 120 characters, which is about two pages.** **Instruction:** trim it to
   one page and move the per-item numbers to the sections.

## Forbidden-file grep (my commands)

- **Sealed paths.** `grep -rnE 'sealed_rp13|windows6_rp13|windows6_rp10|windows6_s11|windows6_confirm13|windows6_test13|sealed_(confirm13|test13|rp10|s11)/(rows|.*logs\.jsonl)|p9_runs/sealed9/' r14 ...`
  found no opening of row or window content. It found only the metadata items of gap 7 and a static code reference
  in `import_graph_report.md:476`.
- **Months.** A grep for `2023-12|2023-11|2023-02|2024-04|2024-08` in scripts and outputs found only the draw
  self-test set (`draw_r14.py:201`) and a comment in `rp13risk_risk.py:3`.
- **What the scripts open.** The `open(` calls in `rp13risk_*.py` and `statistics_*.py` read only:
  - `sealed_rp9` (allowed);
  - `t15_rp9` and `comps_f0.5`;
  - look.json files.
