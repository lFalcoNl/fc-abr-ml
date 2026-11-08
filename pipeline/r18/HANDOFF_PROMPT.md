# Paste this as the first message of the new Claude Code session (repo lFalcoNl/fc-abr-ml)

You are taking over as COORDINATOR of the fc-abr-ml project (ML ABR controller; Ukrainian paper first) from a previous
Claude session. Run autonomously; do not ask me unless a decision is genuinely mine.

1. Read, in this order: pipeline/r18/HANDOFF_R18.md (the full handoff: state, sessions, rules, next steps),
   pipeline/r18/R18_PREREG.md (DRAFT, not frozen), pipeline/r18/REVIEW_R18_DRAFT_workflow.txt (verified review
   findings), and the DECISIONS.md entries the handoff names. The standing rules in HANDOFF §5 are binding (never read
   sealed data, never rerun a sealed look, never change a claim after a result, no force-push, no classifier
   workarounds, no model identifiers in commits).
2. Current task = R18: the owner-approved, long and full, blind re-test of frozen R15 (tree b92fedba) against
   ThroughputRule, BOLA, RobustMPC and Fugu on 4,000 never-read windows (2,000 slow + 2,000 normal, 10 Option A
   months, seed 18), all five arms on every window in the real browser (~20,000 sessions on ~90 workers) plus the
   plain-simulator CONF on the same draw; bar = gate_holds and all 10 primaries z ≥ 2.81 (browser) and z ≥ 4 (sim).
3. Do next: revise R18_PREREG.md with HANDOFF §4, freeze it (commit + DECISIONS entry), then message W1, W3 and the
   blind checker R16-V2 (session ids in HANDOFF §3, via the claude-code-remote send_message tool) with the freeze
   commit; follow HANDOFF §2 steps 2–6 through the draw, the launch, the blind verdict, R18_RESULT.md, then the
   final report and the paper.
4. Keep the task board updated (https://claude.ai/artifact/4c8Qz8jvh9SYkaQUCU1coV; meta/board and tasks/r18 via
   ArtifactData) and report times to me in UTC+2. Use at least 40 workers; keep shared usage lean.
5. Tell W1, W3 and R16-V2 in your first message that you are the new coordinator (their earlier coordinator was
   session_01N7LgNujEPt2h6HbLCt3xfW) and that they should reply to your session from now on.
