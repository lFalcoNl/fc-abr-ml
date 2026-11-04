# ladder14 (R14 W3, development only)

Real-media ladder injected into the existing simulator without editing any existing file. Run: `python3 -I test_ladder14.py`, `nice -n 19 python3 -I pilot.py play --workers 3`, `python3 -I pilot.py summary`.

## Assumptions in existing code and how each was handled
- abr.config.Config().ladder (default_factory with_real_sizes -> old 4.004-s manifest): replaced by install()
- simulator.player_step / next_segment_size / sizes_ahead: seg_s = ladder.segment_duration_s, real_sizes[rung][idx % len]: generic; works unchanged with 2.0 s and 76-entry rows
- simulator.n_segments_for: int((duration - 40) / seg_s): 100 segments for a 240 s window (49 at 4.004 s): generic; sessions loop the 76-segment excerpt once; metrics are per-segment means. m50 = first 50 segments (~100 s)
- simulator REAL_TIME_PLAYBACK full-buffer wait uses ladder.buffer_cap_s: OVERRIDDEN by install(): player_step wrapped, target 12 s / 30 s at top rung; planners see cap 12 (open item)
- features/schema.py: FeatureSpec('bitrate_kbps', scale 16000), next_size_kbit scale, throughput scales: NOT handled: ML nets get inputs in a different range (top rung 5.9 Mb/s vs 16 Mb/s). Pilot = unchanged nets; this is the out-of-distribution risk
- rcabr9/rcabr8/rcabr10: q = bitrates_kbps/1000 Mb/s in the planning QoE with stall_weight 24 / stall_price 458.1 / low_kbps 1500 / max_dl_ratio 100 (tuned on the 200..16000 ladder): NOT handled: unchanged specs; weights are in Mb/s units
- rcabr9._start/ buffer_cap_s - segment_duration_s: planner start buffer min(buffer, cap - seg): generic
- stallnet.features: log(size/(lvl*seg_s)), r/(n_rungs-1), buffer/10; abandon9/10/11 contexts: same: generic in seg_s and n_rungs; the nets were trained at 4.004 s / 8 rungs, so seg-size features are shifted (log 2x)
- abandon.fetch_a1 MIN_ELAPSED_S = 1.0 s evaluation grid, ABANDON_MULTIPLIER x seg_s: generic in seg_s but the 1-s grid is coarse for a 2-s segment (at most 1-2 checks); not changed
- physics5.penalized / queue_kbit: link queue from the window's median capacity: independent of the ladder
- metrics13.session_ssim / metrics13.table(): SSIM table of the OLD media indexed seg % len: NOT meaningful on the new ladder: ssim_db / ssim_qoe of play_one are NOT used; real_metrics.metrics14 replaces them (VMAF)
- p4.metrics4 -> metrics3.metrics14: P1203_LADDER / _HD_UTIL keyed by old bitrates, nominal sizes, 4.004-s: NOT used; real_metrics.metrics14 recomputes everything from the session + vmaf_table
- released14.media_table / PufferArm: vduration = round(seg_s * 90000) (180000, whole number), sizes from ladder.real_sizes, SSIM from pipeline/p13/ssim_ladder.json (OLD media, 8 rungs, seg % len): SSIM is the gap: see GAP below
- fugu13 / LinearBBA / Puffer MPC: chunk length, SSIM-dB utility, TTP bins in 0.5 s units, Puffer trained on 2.002-s chunks: Puffer chunk is 2.002 s: 2.0 s is a closer fit than the old 4.004 s

## Gap: SSIM for Puffer's released arms
Puffer's released RobustMPC, linear BBA and Fugu all maximise SSIM-dB (abr/mpc.cc:88-101, linear_bba.cc:30-79, puffer_ttp.cc): released14 passes the per-chunk SSIM index from pipeline/p13/ssim_ladder.json (measured on the OLD 320x180/intel-iot clip, indexed seg % len). The real media has VMAF (vmaf_v0.6.1) only; no SSIM was computed (the source film and the encodes are not on this machine). Feeding VMAF as an 'SSIM' needs a made-up mapping, so the released arms are NOT part of the faithful comparator set. robustmpc_vq / fugu_vq are an explicitly labelled PROXY (descriptive only).

## Comparator ports (dashjs.py)
See its docstring: deviations are no SwitchHistoryRule, no BOLA pause (setTimeToLoadDelay), progress events every 100 ms, first segment rung 0, MPD bandwidth = nominal ladder.

## Open items
- Buffer: target 12 s / 30 s on the top rung (coordinator, DECISIONS 22:45Z); ScheduleController source not vendored, rule unverified here. ML planner is told cap 12 (Config ladder), its true limit is 30 at the top rung. startup buffer 6 s unchanged.
- ML nets unchanged (trained on 200..16000 kb/s, 4.004 s).
- Fugu not run; robustmpc_vq is a VMAF-derived proxy (ssim_db = 0.2 x VMAF).
