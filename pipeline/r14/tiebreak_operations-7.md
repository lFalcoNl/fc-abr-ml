# Tiebreak operations-7

Verdict: holds = true, severity low. The "fail silently" part of the claim is wrong and is corrected below.

Confirmed (commands run in /home/user/fc-abr, read only):
- pipeline/rp13_final_poller.sh:8 `OPS=$R/pipeline/p13_runs/rp13_ops/m0`; :20 appends the stop line to `$OPS/interruptions.log`.
- pipeline/gate_r13.py:324 `ops = PIPE / "p13_runs" / "rp13_ops" / f"m{machine}" / "interruptions.log"`; :331-332 commits it for machine 0.
- AMENDMENT_RP13_1.md:67-68: "the coordinator writes only to `rp13_ops/coordinator.log` and never changes `m0/interruptions.log` again". The poller still writes that file, so the amendment is not followed.
- `git ls-files pipeline/p13_runs/rp13_ops` tracks coordinator.log and m0/interruptions.log.
- `git status --short | wc -l` gave 0 (clean).
- coordinator.log history: f1c3c35, b2deb4c, d3f38cc, 1db849d, all hand commits.

Refuted:
- rp13_final_poller.sh:16 runs `git pull -q --rebase --autostash` inside a subshell whose output goes `>> "$LOG" 2>&1` (final_poller.log). -q hides progress, not errors, so a failed pull is logged. It is not silent. What is missing is the exit status. Pull failures are visible only as git's stderr text.
- The stop line (:20) is written once, after the loop ends and the analysis is recorded. The poller does not pull afterward, so that dirty file cannot break a later cycle.
- The hand-edit scenario is hypothetical.

Net: a real but cosmetic conformance gap (shared m0 path against the amendment, hand-committed coordinator.log, pull exit status not logged). No operational harm today. Low severity.
