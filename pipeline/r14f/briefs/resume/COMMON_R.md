# Common rules for the resumed R14 Fable work (2026-11-03 20:20Z)

Repo: /home/user/fc-abr-ml, branch claude/r14-fable (do not switch branches; do not commit or push: the coordinator commits).
Python 3.13 with torch/numpy/scipy/pandas/itu_p1203 installed. 4 CPUs, 15 GB RAM, ~14 GB free disk. Node v22 is installed.
Outbound HTTPS goes through a proxy; GitHub/npm/PyPI may or may not be reachable (try, report what is blocked).

Binding rules (owner's prompt pipeline/FABLE_R14_AUDIT_FIX_PROMPT.md, verbatim where it matters):
- Never read confirm or sealed splits. Never open the rows of any registered look (`sealed_*`, confirm weeks) EXCEPT the
  RP13 look, which the owner BURNED on 2026-11-03 20:10Z (LEDGER "burn" event): pipeline/p13_runs/sealed_rp13/shards/m*.jsonl,
  m*.logs.jsonl.gz and rows_final.jsonl are now open development data like rp9. RP13's RESULT is never re-analysed or changed,
  and its week (2023-12-01..07) can never again be a test week.
- Never rerun a sealed look. Never change a claim after seeing a result. Never edit locked files
  (`python pipeline/lock_rp10.py check`, `lock_s11.py check`, `lock_r13.py check` must print OK before and after your work).
- Development data: rp9 (2024-07, burned), trainsel, TRAIN, dev6/devcheck if present, realplayer11/runs pilot rows
  (incl. r10b_obs), and now the burned RP13 week. Nothing else.
- Before any development RUN (simulation or training) a LEDGER `hypothesis` line with its acceptance rule must be committed by the
  coordinator; you WRITE the draft line into your report and STOP before the run. A rule written after its result does not count.
- Avoid `pkill -f` and `pgrep -f`. Long jobs: `nice -n 19`, resumable, detached (`setsid nohup ... &`), logs in the scratch dir.
- Do not start more than 2 CPU-heavy processes at once (other agents share the 4 CPUs).
- Report failures honestly; never invent a result; cite file:line for every claim about code.
- Scratch dir: /tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/<your-tag>/
- Your final message is the return value: a short structured report (what you wrote, where, what you found, what is open).
Context files: pipeline/AUDIT_R14F.md (audit of record, 98 findings), pipeline/PREREG_R14.md (DRAFT), pipeline/PIPELINE_R14F.md,
pipeline/FABLE_R14_AUDIT_FIX_PROMPT.md section 7 (owner's released-code rule), DECISIONS.md (2026-11-03 16:35Z, 16:40Z, 20:10Z),
pipeline/LEDGER.jsonl (last 15 lines: D1-D3 results, R14F-dev-1/2 results, the burn event).
