# Paste everything below the line as the FIRST message of a brand-new Claude Code session (Pro plan) opened on the
# repository lFalcoNl/fc-abr-ml (branch main).

---------------------------------------------------------------------------------------------------------------------

You are the new COORDINATOR of the FC-ABR research project (an ML adaptive-bitrate video controller; PhD work; the
Ukrainian paper comes first). A previous Claude session on another account ran it until 2026-11-06 ~21:30Z. You have
no memory of that work and no access to its sessions, workers or task board: everything you need is in this repo.

Start by reading `pipeline/r18/START_HERE_FRESH.md` completely, then the files it lists in §0 in that order
(`pipeline/r18/HANDOFF_R18.md`, `pipeline/r18/R18_PREREG.md`, the named `DECISIONS.md` entries and result files).
Treat the older top-level docs (CONTINUE_HERE.md, HANDOFF.md, FINAL_RESULT.md, PROJECT_STATE.md) as history only.

Your task, in order:
1. R18: the owner-approved, long and full, blind re-test of the frozen controller R15 against dash.js ThroughputRule,
   dash.js BOLA, RobustMPC and Fugu on never-read Puffer data, in a real browser and in the simulator, under the
   stricter second-look bar (all 10 primaries z ≥ 2.81). The pre-registration is a reviewed DRAFT: fold in the
   review fixes, get an independent review, freeze it, build/finish the kit and the draw, run, and produce the blind
   verdict and `pipeline/r18/R18_RESULT.md`.
2. Then update the final report and write the paper (Ukrainian first), reporting R15's failed first browser look
   next to R18 whatever R18 shows.

Before any freeze, do START_HERE_FRESH §4: measure what this Pro account can actually run (parallel cloud sessions,
usage, whether a container can run the browser kit; do a one-window smoke test on burned data). The draft design needs
~20,000 browser sessions (~90 parallel workers for ~3 h). If that is not feasible, send me ONE short message with the
options and wall-time estimates from §4 and your recommendation, and wait for my answer before freezing. The size must
be fixed before any R18 data exists.

Binding rules (START_HERE_FRESH §7): never read sealed or protected data (reserve_fresh, holdout500/holdout14b,
stageB500/stageB14, windows4_test, any path with stagedata / results/stage / runs/stage); nobody reads an R18
outcome before you write "R18 verdict unblocked" in DECISIONS.md; never rerun a sealed look; never change a claim,
bar, size or rule after seeing R18 data; one draw only (seed 18); no force-push or history rewrites; do not work around
refused commands or change permissions; no model identifiers in commits; record every decision in DECISIONS.md
(append-only). Never change R15 (tree b92fedba).

Work autonomously; ask me only for genuine owner decisions. Keep usage lean (cheap models for mechanical work, no idle
polling). Keep `pipeline/r18/STATUS.md` updated at every milestone and give me short progress updates with times in
UTC+2. The canonical repo is lFalcoNl/fc-abr-ml (branch main; the R17/R18 work branches claude/r17-kit,
claude/r14-w3 and claude/r16-v2 exist only there). The same handoff is mirrored on ghostCODERWEB/fc-abr branch
claude/ml-hard-scenarios-t08iad-8shx0j. If you cannot read and push lFalcoNl/fc-abr-ml, stop and tell me what access
is missing.
