# RP9 Amendment 2 (implementation): the link trace is written in a streaming way

Written 2026-10-27, before RP9 resumed. This amendment is an implementation fix in the locked harness. Every
session's mahimahi link trace stays byte-identical, so the claim, tests, levels, windows, comparators, candidate,
media and the link every session sees are all unchanged.

## Decision and timing

- **Decided by:** the project owner, on 2026-10-27, after the defect below was reported to them with three options:
  1. this fix;
  2. adding swap;
  3. closing RP9 as interrupted.
- **Taken after look 1 had been seen.** Look 1 was CONTINUE, 36 of 48 tests, at 1000 windows. No row past window
  1000 exists or has been seen.

## The defect

`realplayer9/harness.py` (locked) built each session's downlink trace in memory before writing it:
- `opportunities()` builds a Python list of every 1500-byte delivery opportunity of the window, repeated 3 times;
- `write_traces()` then joins that list into one string.

That memory grows with the window's capacity times its length. A typical window's trace file is 20 to 50 MB, but one
fast window among the first sealed windows after 1000 needed more than 6 GB in a single lane. With eight lanes that
exceeded the session's 14.3 GB memory limit.

The kernel killed that lane three times, each time at the same size (anon RSS about 6.0 GB, total-vm 9.18 GB). A
`py-spy` stack dump of the growing lane (function names and lines only, no variable values) showed
`opportunities`/`write_traces` (`p9_runs/rp9_ops/interruptions.log`).

The original container most likely never reached that window, because it was lost minutes after look 1. No sealed
window or row was opened to diagnose this. Leftover session folders were deleted unopened.

## The fix (`realplayer9/harness.py`)

- **`opportunities_by_second()`** yields the same timestamps one second at a time. Its arithmetic is the original's,
  line for line.
- **`opportunities()`** concatenates them, so its output is unchanged.
- **`write_traces()`** writes the downlink trace one second at a time. The uplink trace is written as before.

Peak memory of the writer for a synthetic 120 s window at 1 Gbit/s (213 MB trace file) is 32 MB.

## Evidence that nothing else changes

- **Before the edit,** a scratch streaming writer was compared with the locked `write_traces` on two sets:
  - 2000 TRAIN-select windows (every 15th of 30000): 2000 of 2000 byte-identical;
  - 46 synthetic extremes (zero, near-zero and 300 Mbit/s seconds, carry edge cases): 46 of 46 byte-identical.
- **After the edit,** `realplayer9/tests/test_write_traces_stream.py` (new) compares the edited `write_traces` with
  the locked implementation, kept verbatim as the reference:
  - 26 synthetic windows;
  - `opportunities` unchanged;
  - 100 TRAIN-select windows.

  All 28 tests pass.
- **The whole harness suite and the gate tests are re-run** (`realplayer9/tests`, `test_gate_rp9.py`).
  Result: 59 of 59 pass (the 31 earlier tests and the 28 new ones).
- **`RP9.lock` is rewritten by `lock_rp9.py write`** (new hash `b3d09115e0b5…`). Its ledger entry lists exactly one
  changed entry, `realplayer9/harness.py`. All other locks pass.

## Disclosure in the report

- Both amendments, every interruption, and the windows 0..999 versus 1000+ descriptive check of Amendment 1 will be
  reported.
- The fast window plays as registered. A trace that fast may be limited by mahimahi's own throughput on this machine
  rather than by the trace, for all seven policies alike. The report will name that window's capacity only after
  the run ends.
