# Tiebreak metrics-4 (nominal bitrate inputs; P.1203 declared h264 30 fps)

Verdict: HOLDS, severity low (disclosure only; no fairness effect).

## Re-derived
- Code: metrics3.py:26 `rates = [session.ladder.bitrates_kbps[r] / 1000.0 for r in session.rungs]`; abr_v2/src/abr/eval/extra_metrics.py:82 `kbps = session.ladder.bitrates_kbps[rung]`, :86 `"codec": "h264", "duration": seg_s, "fps": 30.0`. (Note: extra_metrics.py lives under abr_v2/src/abr/eval/, not pipeline/.) Resolution is taken from the P1203_LADDER table (:45), not from the 320x180 media.
- Manifest: realplayer/media/manifest.json has codec vp09.00.31.08, segment_duration_s 4.004. Installed itu_p1203/p1203Pv.py:502-509 check_codec raises for anything but h264, so VP9 cannot be declared; the h264 label is forced, and 30 vs 29.97 fps is immaterial. That part of the finding is a non-issue by itself.
- Overhead recomputed from manifest sizes_bytes / (kbps*1000/8*4.004), identical to LadderConfig.with_real_sizes real_sizes (both ran):
  per-rung mean overhead 17.2, 9.5, 6.0, 4.2, 3.1, 2.7, 2.5, 2.4 % (rungs 200..16000 kbps);
  per-rung max 20.4, 13.8, 11.7, 12.1, 11.5, 8.0, 7.6, 8.1 %; per-rung min 14.2, 5.0, -0.6, -3.6, -5.2, -2.7, -3.1, -2.4 %.
  So the claim "7.6-20.4% heavier" is imprecise: 7.6-20.4 is the range of per-rung MAXIMA (config.py:56-58 comment is likewise loose: "on every rung" is false for rungs 2-7, whose lightest segments are below nominal). True bytes-vs-nominal: mean +2.4..+17.2% by rung, heaviest on the lowest rungs, ~+3% at 3-16 Mb/s.
- Definition: AMENDMENT_1.md:32-35 "bitrate = mean segment bitrate in Mb/s"; claim13.py:28 NI bitrate margin 2% of comparator mean. So the test is on nominal rung bitrates by design, same in simulator and browser, same for ML and all comparators.
- Disclosure: grep of pipeline/*.md finds no statement that bitrate_mbps/P.1203 use nominal rung bitrates or that P.1203 is told h264 for VP9 media; only pooled-QoE sizing note (FINAL_REPORT.md:156) and R13_DESIGN.md:91 stand-in note exist.

## Reasoning
Both verifiers agree on the facts. Refuter's "not a finding" rests on design intent and that VP9 cannot be declared; that explains the cause but does not make it disclosed. Reproducer's magnitude nuance is confirmed (mean 2.4-17.2%, not 7.6-20.4% uniformly). Effect on conclusions: none on fairness (identical for all arms); the 2% bitrate NI margin is on nominal values, and a delivered-bytes bitrate would be ~2-17% higher but arm-dependent only via rung mix. Remains a low-severity paper-sentence item: state that bitrate and P.1203 use nominal rung bitrates (P.1203 as h264, 4.004 s segments, ladder resolutions) and correct the 7.6-20.4% wording to per-rung mean 2.4-17.2% (max 20.4%). Delivered Mbit/s from server logs: not verified (sealed logs not opened).
