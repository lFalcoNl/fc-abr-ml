# Completeness critic, round 2: AUDIT_R14.md and PIPELINE_R14.md against AUDIT_PROMPT_R14.md sections 3-6

Written 2026-11-03 (after 04:00Z) by the second completeness critic. Read only; this file is my only write.
Main checkout: `git status --short` empty, `python3 pipeline/lock_r13.py check` -> `R13.lock OK`, HEAD 0118091
(36ea42a..0118091 changes only STATE.json).

## Complete (checked)
- Brief 3.1-3.7: each has a section with verdict, file:line evidence, "checked and found sound", "not verified".
  3.3 now answers multiplicity and seeds 11050/11051 (AUDIT 603-630). 3.7 now has container restarts (7.9) and 7.8 is
  verified by command. Index: 46 findings, every one with status; refuted rp13risk-3 and planner-2 marked in index and
  headings (AUDIT 803, 904). No "disputed"/"unverified" left; 7.8 labelled one-verifier.
- Brief 4: six fixes, each with problem/change/evidence/acceptance/command; all have --dry outputs; 8.7 has a
  verification column; 8.8 re-derives the 8.1 and 8.4 gates.
- Brief 5: stages 0-5 concrete with commands, gate checks, logging; scripts table; 40-line checklist; self-tests of
  the new scripts recorded (PIPELINE 10.9).
- Summary (AUDIT 32-89, about 58 lines) answers what is wrong / why ML could fail / what to change / what to run.
- AUDIT 10 lists unmet brief items with blocking rule and closing command.

## Forbidden-file grep
`grep -rnoE 'sealed_rp13...|windows6_(rp13|rp10|s11|confirm13|test13)...|sealed_(confirm13|test13|rp10|s11)/(rows|logs)|sealed9/'`
over r14 *.md/*.py/*.sh/*.out/*.json(l): no read/decompress of content (`grep -rnE '(zcat|gunzip|gzip\.open|open\().{0,80}<forbidden>'`
-> nothing). Month grep over scripts/outputs (2023-12/11/02, 2024-04/08) excluding draw exclusion lists -> nothing.
Metadata touches found: sealed_rp13 sizes and existence (disclosed, AUDIT 9) and windows6_rp10/s11 build times and
existence (NOT disclosed, gap 7). `p13_runs/rp13_ops/m0/gate_run.log` (cited by AUDIT 7.9): `grep -c 'qoe\|QoE'` -> 0, so
no per-window result was read there.

## Gaps, most important first
1. AUDIT is stale against the r14 tree. It says not built / not written for files that now exist and self-test:
   `rp14_m0_restore.sh` (AUDIT 1133, 1548), heartbeat commit (1138; now `gate_r14.py:458`), realplayer14 retry/watchdog
   wiring (1024, 1324, 1338-1339, 1542, 1546; PIPELINE 6.3 says built, 12 fake tests pass), `RP14_RESUME.md`
   (999, 1548; the resume procedure is `launch_checklist_r14.md` section C), LEDGER R14 entries "0" (1547; now
   `r14/LEDGER_R14_append.jsonl`, 9 lines), PREREG_R14 (summary 72 points to PIPELINE only; skeleton `r14/PREREG_R14.md`).
   Fix: update each line to "drafted, self-tested (PIPELINE 10.9), not run live" and the deviation table rows 2, 6, 7, 8.
2. "Pre-stated" gates not verifiable and AUDIT says otherwise. `LEDGER_R14_append_AUDIT8.md` (8.9) was never inserted.
   Re-checked mtimes (UTC): `exp_outage_forecast.py` 02:39:54 holds `gate_status` (:267) but the newest result file is
   02:38:04; `exp_real_trigger.py` 02:05:34 (gate :150) later than `offline.json` 01:54:34. AUDIT 1173, 1198, 1203,
   1286, 1450 call them pre-stated. Fix: insert 8.9 and reword to "stated in untracked files; order not verifiable".
3. PIPELINE contradicts itself. 0.3 last bullet says realplayer14 "is not built yet". 2.2 last bullet sends rp14_* to
   "still missing". Section 10 "Not verified ... (not built)". The defect noted in 6.4 (launch_checklist_r14.md D still
   lists final_poller.log) is not fixed. Fix all four.
4. Browser ablation (brief 3.6, needed for stage 5's "the ablations") is not concrete. `grep -n "trig:\|a1:"
   r14/realplayer14/control.py` -> nothing, so realplayer14 cannot play the arms, and PIPELINE stage 0 has no browser
   ablation row. Fix: add arm resolution plus a parity test to realplayer14, and a stage-0 command row. Or declare
   the gap in PIPELINE and in AUDIT 10 row 2.
5. A stage-1 script is missing. The `gate_r14.py dry` zero-difference comparison with development rows is "not
   implemented" (PIPELINE 9), but checklist 14 and 2.4 depend on it. Fix: implement a compare mode with a self-test.
6. PIPELINE has no list of deviations from the brief's stage 4. These are: M as a parameter (12 proposed) instead of
   10; `(i//5)%M` instead of `i mod 10`; the coordinator is not machine 0; the D11 rule excludes failed windows, which
   conflicts with "every window played" (PIPELINE 331). Fix: add a section with reasons and require the owner's sign-off.
7. The forbidden-metadata disclosure is incomplete. AUDIT 9 covers sealed_rp13 only. Not covered:
   - `audit_leakage.md:82` gives build times for `windows6_rp10.npz` (16:37) and `windows6_s11.npz` (00:13);
   - `verify_leakage_refute.md:26` says "windows6_s11.{json,npz} exist";
   - `verify_planner_reproduce.md:32` refers to the untracked sealed_rp13 on disk.

   Fix: add these to AUDIT 9 with how each was obtained. If no command was recorded, mark it "not verified".
8. The numbers of fixes 8.2, 8.3, 8.5 and 8.6 are all implementer-reported, and the summary's R14 recommendations
   rest on 8.5 and 8.6. Fix: re-derive 8.3's REJECT from `results_ssim_bounded`, and 8.5's TTP-MPC
   P.1203 +0.0039, p 0.0623, and its parity from `results_comparator_hardening`. Label them in 8.7 and 8.8.
9. Minor: the AUDIT header says main is at 36ea42a; it is now 0118091 (STATE.json only). Add the UTC of the RP13 state
   snapshot. The final_poller.log still shows "6000 of 6000 not yet played" at line 180.
