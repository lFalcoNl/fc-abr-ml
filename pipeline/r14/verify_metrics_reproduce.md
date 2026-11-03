# Verify (reproduce lens): metrics-1..4

Scratch: /tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/verify_metrics_reproduce/ (mine.py, mine.out). My own script (not the auditor's), run from /home/user/fc-abr/abr_v2.

## metrics-1 HOLDS (high)
- Code lines re-read: extra_metrics.py:45-46 P1203_LADDER 256x144..3840x2160; :86 codec h264, fps 30.0; :91 I11 segments []; :94 displaySize 3840x2160. Introduced in 076480e (2026-10-05, git log -L).
- p1203Pv.py:75-79 upscaling scale_factor = display_res/coding_res (log penalty) confirmed. p1203_standalone.py:164-168 default 1920x1080 with warning "assuming full HD".
- manifest.json: resolution 320x180, codec vp09.00.31.08, encode_kbps [120,240,480,500x5]. ssim13.py:35 RES 180p..1080p, 6/10/16 Mb/s all 1080p.
- grep -n -i 'display|3840|2160|144p|audio|O21' pipeline/*.md *.md -> nothing outside AUDIT_PROMPT_R14.md. PREREG_R13.md:39 "P.1203 (mode 0)" only.
- Re-derivation: mine.py rebuilds 400 RP9 windows (p9_runs/sealed_rp9 rows.jsonl + logs, burned week) with realplayer13 harness.to_session + p1203_input; asserts stored real[slot].p1203 equals recomputed O46 to 1e-9 for all 5 slots x 400 (assert passed). ML minus comparator:
  - registered : mpc +0.0639 robustmpc +0.2358 bola +0.1474 pensieve_puffer +0.1091
  - ssim ladder: +0.0320 +0.1588 +0.0897 +0.0815
  - disp1080   : -0.0323 +0.0082 -0.0349 +0.0276
  - disp1080+ssim: -0.0360 -0.0042 -0.0447 +0.0198
  All identical to the claim to 4 decimals.
- Not verified: the 12-session p1203_experiment 1.855-1.857 value; the 14.17 vs 12.92 Mb/s means; look.json unit means +0.03-0.05.

## metrics-2 HOLDS (medium)
- p1203Pq.py:188-191: `if not self.has_audio: ... logger.warning("O21 has no scores, will assume constant high quality audio.") self.O21 = np.full(duration, 5.0)`.
- extra_metrics.py:108 redirects stdout+stderr, yet in mine.py (which scores with the same redirect pattern) the WARNING line reached the real stderr: 8000 WARNING lines for 8000 scorings (400 windows x 5 slots x 4 variants), i.e. every call. Redirect does not silence it (handler bound at import).
- No protocol text mentions audio/O21 (grep above empty).
- Not verified: audio 128 kbit/s effect (0.09 / 0.07) and the "~42,000 lines" extrapolation (arithmetic on fleet size, judgement).

## metrics-3 HOLDS (low)
- ssim_ladder.json keys: ssim, db, mean_db, kbps, res, encoded_kbps, clips, ffmpeg, segment_frames; no hashes; ssim13.py WORK=/tmp/ssim13 and that dir does not exist here; no sha/hashlib in ssim13.py. File sha256 c9ce7354... matches R13.lock:182.
- max |db - (-10 log10(1-ssim))| = 0.0. mean_db (60 seg) = [14.19,15.37,16.4,17.95,18.78,20.07,20.57,21.04]; first 49 = [14.66,15.8,16.81,18.32,19.12,20.46,21.0,21.51]. (Claim says quoted 14.2-21.0 are 60-seg means: yes, 14.19-21.04.)
- Inversions (rung r below r-1): 4 segments, k=34,40,42,43, at r=2 vs r=1, 0.01 dB. metrics13.py:29 q = [t[r][k % n_seg]...]; play.py:77 n_segments=49. fugu13.py:299 `return int(ok.max())` and :272-273 docstring (the claimed fugu13.py:272-273 lines are in abr_v2/src/abr/policy/fugu13.py, not pipeline/).

## metrics-4 HOLDS with a magnitude correction (low)
- metrics3.py (pipeline/metrics3.py:26) `rates = [session.ladder.bitrates_kbps[r] / 1000.0 ...]`; extra_metrics.py:82 kbps nominal; :86 h264/30 fps; manifest codec vp09, segment_duration_s 4.004; p1203Pv.py:502-509 check_codec h264 only. (the finding cites abr_v2/src/abr/eval/metrics3.py; the file is pipeline/metrics3.py.)
- Re-derived from manifest sizes_bytes (mean*8/4.004): per-rung mean overhead vs nominal = 17.2, 9.5, 6.0, 4.2, 3.1, 2.7, 2.5, 2.4 %. Per-rung HEAVIEST segment overhead = 20.4, 13.8, 11.7, 12.1, 11.5, 8.0, 7.6, 8.1 %; lightest segments are below nominal on rungs 2-7 (-0.6..-5.2 %). So "7.6-20.4 %" (config.py:56, safety.py:28) is the range over rungs of the heaviest segment, not the mean; the typical (mean) excess is 2.4-17.2 %. The nominal-vs-real point and the codec/fps mismatch stand; the quoted 7.6-20.4 % overstates the mean at high rungs.

## Re-check pass (second run, same verdicts)
Re-read mine.out (tail: 4 variant lines identical to the claim; 400 stored==recomputed asserts passed earlier; 8000 WARNING lines = 400 windows x 5 slots x 4 variants), re-read extra_metrics.py:45-46,94, metrics3.py:26, config.py:54-58 (7.6-20.4 % text), manifest keys (codec, sizes_bytes, resolution). All consistent with the notes above. Verdicts: metrics-1 holds/high, metrics-2 holds/medium, metrics-3 holds/low, metrics-4 holds/low (the 7.6-20.4 % is a heaviest-segment-per-rung range; mean overhead 2.4-17.2 %).
