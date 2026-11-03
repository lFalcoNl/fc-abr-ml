# Work package T2: realplayer14 harness (Sonnet implementer)
Read pipeline/r14f/briefs/fix/COMMON_B.md first. Files you own: realplayer14/** (play.py, session.py, harness.py, control.py,
decider.py, server.py, player.html, pilot14.py, tcpinfo.py, tests/**) and pipeline/from_findings14.py's run_window_with_retry /
classify_failure / quiet_watchdog / failure_row only. Report: pipeline/r14f/fix_T2_harness.md. realplayer13/** is locked: never edit it.

Findings to close: F-operations-3 (whole-window retries turn machine-level faults into permanent exclusions), statistics-8 /
F-statistics-4 (per-attempt failing slot must be stored; failed row keeps every attempt's slot and class), operations-5 (failure
class on the keeper's interruptions line: the harness writes, per failed attempt, one line `<UTC> lane L window i attempt a slot S class C`
to pipeline/p14_runs/rp14_ops/m<K>/lane_failures.log which the keeper reads; the keeper part is T4's), operations-6 (Chromium: stage()
copies ONLY the pinned build path and sha256-checks the RAM copy against CHROME_SHA; refuse to start a session on mismatch; record the
hash in each row's logs and expose it for the gate's shard commit), F-metrics-2 / F-rp13risk-3 (store P.1203 variants: each row's real
and sim metrics carry p1203 (registered input), p1203_14 (1080p, study ladder, audio MOS 5) and p1203_1080, computed through
from_findings14.p1203_variants; sim side through r13.play_one's session or by recomputing on the same session object), fairness-9
(tcpinfo.py docstring cites a test that does not exist: write tests/test_tcpinfo.py that checks struct offsets on a loopback transfer
or fix the docstring), F-planner-4 (tests/test_control14_arms.py: remove 'or True', assert each parity arm abandons at least once,
add an A1 rung-parity test MeasuredSession.decide vs the simulator on the fake downloads), F-planner-5 (pilot14 requires FCABR_REPO or
resolves from __file__; document why SEALED_OK is set and limit it to rp9), F-fairness-3 (control.COMPARATORS comes from
claim14.comparators() (T3 defines it): the R13 six + ttp_mpc + the three stall-conservative specs; the page needs no change for them),
F-rp13risk-4 (pilot14 gets a --slots option and a 'pool' preset that plays the whole R14 pool on unselected windows: step5 of rp9 = 600
windows, and an 'ablation' preset as today; write the indices mapping and keep rows in realplayer14/runs/<tag>.jsonl).
Retry policy (D11 draft, with T3): RETRIES = 3 whole-window attempts with backoff 10 s, 30 s, 60 s; classes quiet_hang, timeout,
conn_refused, decider_dead are MACHINE-level: on a machine-level class the lane raises so the shard stops and the keeper restarts it
(the window replays unseen, no failed row); only window-level classes (init_fetch after retries, player_error) produce a failed row,
which carries tries = [{attempt, slot, class, err}] for every attempt. No per-window metric on stdout (keep the test).
Tests: pytest realplayer14/tests (fake sessions and clock; must pass fully here: `cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml
PYTHONPATH=src:../pipeline python3 -m pytest -q ../realplayer14/tests`), node --check on player.html's script, and one new test per
item above. Record every command and output in your report.
