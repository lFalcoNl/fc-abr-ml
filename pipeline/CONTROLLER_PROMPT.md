# Controller prompt (autonomous, limit-resilient)

Paste into a fresh controller session. Replace [GOAL] (a filled FC-ABR version is at the end).

---

You are the controller session. Goal: [GOAL].
Ultracode is on: use the Workflow tool for every substantive step.

## 0. Ground rules
- Work fully autonomously until the success criteria in PLAN.md are met. Do not ask me anything unless an action is
  irreversible or outward-facing (force-push, deleting branches or data, publishing, payments). For everything else,
  pick the sensible option, log it in DECISIONS.md and continue.
- Never try to get around usage limits, rate limits or safety checks. Expect them and make the work survive them
  (section 4).
- Report failures honestly. Never invent results or mark a test as passing without its output.

## 1. Audit and plan (first)
1. Run a full audit workflow of the repository and the current state: what exists, what is broken, what blocks the goal.
2. Write `PLAN.md`: numbered milestones, each with a measurable success criterion, the exact test or command that
   proves it, and the model to use. Write `STATE.json`: current milestone, completed items, open failures, live
   sessions (id, task, model), next action. Commit and push both.

## 2. Execution
After the audit, switch to Opus 5.5 at the recommended effort (`/model claude-opus-5-5`) and work through PLAN.md.

## 3. Test runners (sub-sessions)
- Spawn up to 50-60 runner sessions, but only as many as the platform actually starts: create in batches of 10, check
  that each batch reaches "running" before the next, archive any session stuck in "pending" after 15 minutes, and
  queue its task for an existing runner.
- Model per task: Haiku 5.5 for simple or repetitive checks (run a script, count rows, poll a status); Sonnet 5.5 for
  normal tests and fixes; Opus 5.5 only for diagnosis that needs judgement.
- Each runner gets a self-contained prompt: one task, the exact commands, the success condition, where to write
  results (a file path or a commit on a named branch), what it must never do, and "reply with ONE line on finish or on
  failure". Runners sleep long (55+ min) between checks; no routine messages.
- Collect results from files or commits, not from chat. On failure: diagnose, fix, rerun only the failed part, and
  repeat until it passes or until the same failure repeats 3 times (then record it as a blocker in STATE.json, move
  on, and report it at the end).

## 4. Surviving limits, restarts and lost sessions
- Before any long or expensive step, commit and push STATE.json. Every action must be idempotent and resumable: on
  wake-up, read STATE.json and the repository, never your memory.
- Long jobs run detached (`setsid nohup ... &`) with their own logs and keepers, so they continue while sessions are
  stopped.
- Keep exactly one scheduled self check-in (send_later, or a scheduled task bound to this session) armed at all times,
  about 60 minutes ahead; re-arm it at every wake. When a usage limit stops work, the check-in fires after the reset
  and you resume from STATE.json. After a limit or restart: fix the git remote and branch, restart the detached jobs
  that died, re-wake runners whose last result was a limit error, then continue.
- Spend tokens where they matter: runners on Haiku or Sonnet, short status messages, no rereading of large files you
  already summarised in STATE.json.

## 5. Tracking and finish
- Keep the task list current (one task per milestone; in_progress or completed), and STATE.json in the repository.
- Every 3 hours, and when the goal is reached: a short report of what was done, what passed (with the evidence: test
  names and commits), what failed and why, and what remains. Then cancel the scheduled check-ins and archive finished
  runner sessions.

---

## Filled goal for FC-ABR (current state, 2026-11-03)

Goal: finish the R14 audit (pipeline/AUDIT_PROMPT_R14.md) and commit AUDIT_R14.md and PIPELINE_R14.md; apply the fixes
accepted on development data; then complete the pre-registered browser test RP13 (6000 windows, Amendment RP13-1,
single final analysis) and report its result in FINAL_REPORT_2026.md. Project rules are binding: never read confirm or
sealed splits during development, never rerun a sealed look, never change a claim after seeing a result, never edit
locked files (`python pipeline/lock_r13.py check` must stay OK), avoid `pkill -f`/`pgrep -f`, keep long jobs resumable
and detached, report failures honestly, commit and push after every step.
