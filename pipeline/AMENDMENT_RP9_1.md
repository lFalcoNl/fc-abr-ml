# RP9 Amendment 1 (operational): media rebuilt after the original container was lost

Written 2026-10-27, before RP9 resumed in the new container. It is an operational deviation from `PREREG_RP9.md`.
It does not change the claim, the tests, the levels, the windows, the comparators, the candidate or any code.

## Decision and timing

- **Decided by the project owner** on 2026-10-27, choosing among three options put to them:
  1. continue in the original container;
  2. amend the media digest and resume;
  3. close RP9 as interrupted.
- **Taken after look 1 had been seen and reported.** Look 1 (1000 windows) was CONTINUE, 36 of 48 tests (`TEST_LOOKS.jsonl`).
  Nothing about the result motivated the change. The trigger was the loss of the files listed below.
- No row past window 1000 has been seen by anyone.

## What happened

1. **The original container became unreachable.** RP9 ran in the container of session
   `session_01DahPgEQnBftzWe3ZVzQ8uT`, which is not reachable from the session that continues it
   (`session_01N7LgNujEPt2h6HbLCt3xfW`).
   - Its rows past look 1 were never committed; by design the gate commits rows only at a look.
   - The locked media (`realplayer/media`) were never committed either, because of their size (RP1's design).
2. **The locked media cannot be rebuilt.** `realplayer/media.py` (locked, unchanged) is not byte-reproducible.
   - Its VP9 encode (`-deadline realtime -cpu-used 8 -row-mt 1`) is nondeterministic.
   - Two rebuilds in the new container, with the same ffmpeg (`6.1.1-3ubuntu5`, the version string in the
     manifest), gave media digests `80af4d2a…` and `4397ce02…`. Both differ from each other and from the locked
     `1c6d2984…`.
   - `lock_rp9.py check` therefore fails, and the gate refuses to run.
3. **mahimahi was missing.** The new container had no mahimahi installed.

## The change

**`RP9.lock`: only the entry `realplayer/media/*` changes**, from `1c6d2984f6743e6c…` to the digest of the first
rebuild, the one that was already in place at `realplayer/media`. Choosing it involved no comparison or selection.
- The lock is rewritten by `python pipeline/lock_rp9.py write …`, which records the changed entries in
  `LEDGER.jsonl`.
- The new lock hash is `59eb409447fb…` (2026-10-27 13:38 UTC); its ledger entry lists exactly one changed entry,
  `realplayer/media/*`.
- Every other locked file is byte-identical. The other locks (`lock6` through `lock9`) pass unchanged.
- The logged RP9 look still records the original lock hash (`7a0b7c04…`); this amendment is the record of why the
  lock now differs.
- **The rebuilt media are committed**, so this cannot happen again and anyone can verify the digest. They are in
  `realplayer/media_rp9_archive/` as an xz tar in four parts with `SHA256SUMS`. The restored archive was checked to
  give the same media digest.

**What is identical between the locked media and the rebuild.** This was checked between the two rebuilds, and
follows from `media.py`'s design.
- Every media segment's byte size: the simulator's `real_sizes`, met exactly by padding with a `free` box. These
  are the bytes each controller downloads and sees.
- Every init segment, byte for byte.
- The codec string, resolution, segment duration, encoder bitrates and the manifest's sizes.

**What differs.** Only the VP9 payload inside each segment, and with it the split between payload and padding
bytes. That split is not visible to any controller.

## The host

These are re-created in the new container:
- **mahimahi:** built from source from `github.com/ravinet/mahimahi` at commit `f1346c3` (2025-04-14), installed
  setuid. The original was also built from source, but its commit was not recorded.
- **User `rp`:** re-created (mahimahi refuses to run as root).
- **Chromium:** the one under `/opt/pw-browsers` (`chromium-1194`).
- **Python:** torch 2.14.1, numpy 2.5.3, scipy 1.18.1.

Before the resume:
- the harness tests are re-run (decision parity and both port parities, on TRAIN-select, open data);
- the gate's own tests are re-run;
- the drawn week's window cache is rebuilt by the gate itself.

## Rows

- **Windows 0..999 are kept.** They were committed at look 1 and played on the original media and host.
- **Windows past 999 are played from scratch here.** Any that the original container completed after look 1 were
  never committed and are lost unseen. This is the protocol's rule for windows in flight (section 5).
- **The interruption is disclosed** in `p9_runs/rp9_ops/interruptions.log` and will be in the report.

## Added reporting (descriptive, not registered; fixed now, before any further row)

At every later look, the report will add:
1. **Media/host check:** each policy's mean of every Part B metric on windows 0..999 (original media and host)
   against windows 1000 and later (rebuilt media, new host), with the ML-minus-comparator differences in each part.
   It also gives the simulator's score of the same two parts, so that a shift in the real-minus-simulated gap would
   show a harness effect.
2. **Harness health:** browser hiccups and CPU load in the two parts (the rows' `hiccups` and `cpu_busy`), and
   session time-outs and restarts (`rp9_ops/interruptions.log` and the gate log).

The registered decision is unaffected. It is the gate's, on all windows, exactly as in `PREREG_RP9.md`.
