Continue the FC-ABR project in the repository fc-abr, branch `claude/ml-hard-scenarios-t08iad-8shx0j` (work and push
only there; do not open a PR; commit after every step).

My standing instruction is: "Work autonomously until ml wins all".

Before you do anything, read `CONTINUE_RP9.md` in the repository root. It is the full handover: the integrity rules,
the results so far, the running sealed real-player test RP9, and how to check it, resume it and report it. The
background is in `CONTINUE_HERE.md`, `pipeline/PARTB8_REPORT.md` (sections 9 and 10) and `pipeline/LEDGER.jsonl`.

**Binding rules:**
- Never read confirm or sealed splits during development.
- Never rerun a sealed look.
- Never change a claim after seeing a result.
- Never edit locked files (check with `python pipeline/lock_rp9.py check`).
- Report failures honestly.
- Avoid `pkill -f` and `pgrep -f`.
- Make long jobs resumable and detached.

**Your tasks:**
1. Check whether RP9 is still running in this environment:
   - `wc -l < pipeline/p9_runs/sealed_rp9/rows.jsonl`;
   - `ps -eo args | grep -c "[c]hrome-linux/chrome --headless"` (8 means all lanes are playing);
   - `cat pipeline/p9_runs/rp9_ops/interruptions.log`;
   - `grep '"prereg": "RP9"' pipeline/TEST_LOOKS.jsonl`.
2. If RP9 is not running and has no final look, resume it from the repository root:
   `setsid nohup sh pipeline/rp9_resume.sh > /dev/null 2>&1 < /dev/null &`.
   - If this environment lacks mahimahi, Chromium, the media or the week cache, follow section 3 of
     `CONTINUE_RP9.md`, or tell me what is missing.
   - Keep the machine otherwise idle while RP9 runs.
3. Do not open the RP9 rows before a look. The gate scores looks at 1000, 2000 and 3000 windows itself, and commits
   and pushes them.
4. At every look, report it to me whatever it says, from `pipeline/p9_runs/sealed_rp9/look{k}.json` and the last RP9
   entry in `TEST_LOOKS.jsonl`: the decision, how many of the 48 tests passed, and which failed, with diff and p.
5. On a final decision (PASS, FUTILITY or FAIL):
   1. Fill in `RP9_RESULT` in `pipeline/PARTB8_REPORT.md` section 10e.
   2. Disclose every interruption from `pipeline/p9_runs/rp9_ops/interruptions.log`.
   3. Add a `LEDGER.jsonl` entry.
   4. Commit and push.
6. After RP9 ends, follow section 6 of `CONTINUE_RP9.md`.

Use these lines at the end of commit messages:
`Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and the session link you are given.
