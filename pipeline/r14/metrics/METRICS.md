# R14 metric layer (W2)

| Metric | Source | Formula | Inputs | Code | Test | Status |
|---|---|---|---|---|---|---|
| VMAF | Netflix libvmaf, model `vmaf_v0.6.1` (github.com/Netflix/vmaf, planned tag v3.2.1) | per-segment mean frame VMAF, ref and test bicubic-upscaled to 1920x1080; session mean over played segments | served segments (init+seg), regenerated lossless testsrc2 source | `compute_vmaf.py`, `score_session.py` | `test_score` (synthetic table) | table by coordinator: `pipeline/r14/media/vmaf_table.json` (libvmaf, vmaf_v0.6.1) |
| P.1203 MOS (O46) | ITU-T P.1203 via `itu-p1203` @124b07dc | reference code on I13 (codec, fps, resolution, delivered kbit/s per segment), I23 stalls, IGen pc 1920x1080 | event log | `p1203_inputs.py` | `test_p1203_input` (input only; reference code not installed here) | audio: stream has none, I11 empty (video-only) |
| Stall count/duration, rebuffer ratio | CTA-2066 (section numbers to verify vs PDF; spec unreachable) | stall = `waiting` after first frame -> next `playing`; ratio = stall / (stall + media time played) | event log | `cta2066.py` | `test_cta`, `test_open_stall_and_no_stall` | done |
| Startup time | CTA-2066 | first_frame - play_request | event log | `cta2066.py` | `test_cta` | done |
| Delivered bitrate | CTA-2066 | sum(bytes)*8 / sum(media duration), played segments only | segment_loaded | `cta2066.py` | `test_cta` | done |
| Switch count / magnitude | CTA-2066 | count of quality_change with from!=to; sum abs(rung delta), sum abs(kbps delta) | quality_change | `cta2066.py` | `test_cta` | done |
| Linear QoE | Yin et al., SIGCOMM 2015, Sec. 3, Eq. 1-5 | mean of q(R) - 1*abs(dq) - 3000*rebuf - 3000*startup, q = nominal ladder kbps of the rung played (DECISIONS 17:20Z item 6; delivered-bytes form kept as `yin_qoe_bitrate_delivered`); weight sensitivity `yin_qoe_bitrate_avoid_instability` (lambda 3) and `yin_qoe_bitrate_avoid_rebuffering` (mu = mu_s = 6000) | log | `yin_qoe.py` | `test_yin`, `test_yin_nominal_ladder_rate_and_weights` | done |
| SSIM dB, mean abs dSSIM dB, Puffer objective | Puffer (Yan et al., NSDI 2020), StanfordSNR/puffer@7694567 `src/abr/puffer.hh:22-23`, `src/abr/mpc.hh:21-22` (REBUFFER_LENGTH_COEFF = 20, SSIM_DIFF_COEFF = 1) | per played segment SSIM dB (ssim_table.json); mean abs change between consecutive played segments; (sum SSIM dB - 1*sum abs dSSIM dB - 20*stall_s)/n | log + SSIM table | `yin_qoe.py`, `score_session.py` | `test_ssim_puffer_objective_and_bytes` | done (needs `ssim=`) |
| ssim_db_switch_part, ssim_db_rungmix_part (R15 owner decision) | W3 Stage 0 (claude/r14-w3 138f64b5, `pipeline/r14/w3/cand15/stage0.py` split()) | split of mean abs dSSIM dB over the same n-1 consecutive played pairs: switch part = pairs whose rung differs, rung-mix part = same rung (content variation); switch + rung-mix = ssim_db_abs_change exactly | log + SSIM table | `score_session.py` (ssim_db_split) | `test_ssim_switch_part_matches_w3_split` | done (needs `ssim=`) |
| total_bytes, redownload_bytes | (none; byte counts) | all segment downloads of the session; downloads of an index superseded by a later download of it (fastSwitch) | unfiltered log | `score_session.py` | `test_ssim_puffer_objective_and_bytes` | done |
| Linear QoE, VMAF variant | Yin form; weights lambda=1, mu=100 (Puffer convention; **not** from Yin) | same, q = VMAF | log + VMAF table | `yin_qoe.py` | `test_yin` | done (needs table) |

PRIMARY (owner, DECISIONS 22:20Z): Yin QoE, rebuffer ratio, mean VMAF. The other rows are secondary but still computed for every arm. `score_session.py` also emits worst-case fields: `worst_stall_s`, `worst_segment_vmaf`, `vmaf_p5`, `worst_segment_bitrate_kbps`, `worst_switch_step_rungs` (my reading of "worst-case"; adjust if the owner meant otherwise). Media and VMAF now come from the coordinator's `pipeline/r14/media/build_media.sh`; `compute_vmaf.py` is superseded.

## Findings the pre-registration must face

1. **Blocked: libvmaf.** The sandbox ffmpeg 6.1.1 has no libvmaf; apt has no libvmaf package; building Netflix/vmaf from
   source (git clone + meson) and `pip install` from git were refused by the session's permission classifier. No VMAF numbers exist
   yet. `compute_vmaf.py` is written but never run. Needs an authorised libvmaf build or static ffmpeg (record version + sha256).
2. **The served media is not a 1080p ladder.** `realplayer/media` (restored from `media_rp9_archive`, RP9 digest 80af4d2a...)
   is a synthetic 320x180 testsrc2 clip, encoded at 120/240/480/500/500/500/500/500 kbit/s, padded with `free` boxes to the
   ladder sizes. Rungs 3-7 are the same encode, so true VMAF will be flat across them (not strictly increasing), and
   P.1203 on the actual 320x180 format will score very low. Both metrics are only meaningful for the real-world test if
   W1 serves real multi-resolution content, or if the pre-registration explicitly accepts these caveats (`renditions`
   in `p1203_inputs` lets a stated 1080p-ladder assumption be used instead).
3. CTA-2066 section numbers unverified (shop.cta.tech not in the network allowlist).
4. itu-p1203 could not be installed (git pip install refused), so the P.1203 call is untested end to end.
