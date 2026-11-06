# Stage looks (R15 browser bar), blind, ML = frozen fcabr tree b92fedba…

- **reserve_fresh**: unsealed ONCE (analysis14 19fbb188, tool stage_unseal.py 9c6f88a7) -> GATE FAIL (see reserve_fresh/GATE.md, verdict.json). Registered rule: failed look = stop.
- **holdout500 and stageB500 were played blind and never unsealed** (no scoring, no merge; only completeness verification, which reads no outcome). Their sealed data stay on branches `claude/r14-w1-stage-holdout500-{0..16}`, `claude/r14-w1-stage-stageB500-{0..17}` and `claude/r14-w1-stage-stageB500-retry2`, `-retry3` (fugu windows 383/396). They may be opened only with an owner-approved DECISIONS entry.
