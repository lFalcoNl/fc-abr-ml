# Paste below the line into the Claude session that coordinates R18 (new or already running) on lFalcoNl/fc-abr-ml.

---------------------------------------------------------------------------------------------------------------------

Update from the owner. First `git pull` main of lFalcoNl/fc-abr-ml, then read `pipeline/r18/R18_CANDIDATE_POLICY.md`
and the DECISIONS.md entry "2026-11-06 21:50Z: R18 candidate policy". If you have not yet read
`pipeline/r18/START_HERE_FRESH.md` (and the files it lists), read it first; its rules are binding.

What I want: R18 must inherit the best design we have, which is R15 (frozen, tree b92fedba), plus only small fixes
that are proven not to hurt it. Concretely:
1. Base = frozen R15. Add at most 2 fixes as off-by-default fcabr flags (bit-identical to R15 when off), chosen in the
   policy's priority order: browser-calibrated stall refit from burned browser logs; buffer floor F1/F2
   (claude/r17-variants 7a0b510a); capacity-dependent byte price only as a companion. Do not retry anything on the
   policy's "do not retry" list.
2. Before any screen runs, register the do-no-harm screen in DECISIONS.md (policy §4). It uses ONLY burned data
   (SEL/D300 in the simulator; calib300, the R16 screen lists and the R17 Step 0 windows in the browser), with the
   simulator gate first, then an interleaved, blind, 2-replay browser gate. A fix passes only if it lowers stalls
   against R15 without losing VMAF or QoE beyond the registered margins.
3. If a fix passes, freeze R15 + that fix as the R18 arm (new tree hash in the identity table). If none passes, R18
   tests frozen R15 unchanged. Either way, the R18 bar (all 10 primaries z ≥ 2.81 + gate_holds in the browser; z ≥ 4
   in the simulator), the never-read draw (seed 18, one draw) and the failure rules stay exactly as written. If the
   arm is not R15, add frozen R15 as a descriptive extra arm in the confirmation if capacity allows.
4. Fit it to this account: run the capacity check first (START_HERE_FRESH §4). Do the screen and the confirmation at
   a size the account can really run; if the full confirmation does not fit, send me one short message with options
   and wait before freezing.
5. Then finish R18 (freeze, draw, run, blind verdict, R18_RESULT.md) and move on to the final report and the paper
   (Ukrainian first), reporting every screened fix and every registered look, failures included.

Keep `pipeline/r18/STATUS.md` updated and give me short updates in UTC+2. Never read sealed data, never change a rule
after seeing data, never change R15 itself, and record every decision in DECISIONS.md.
