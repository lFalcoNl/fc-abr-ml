# verify_metrics_refute (lens: refute) - findings metrics-1..4

Ran (from /home/user/fc-abr/abr_v2): copy of the auditor's p1203_mapping2.py with K=60 (sealed_rp9 logs, burned week, allowed).
Script asserts stored p1203 == recomputed under the pipeline input for every (window, slot): passed (no assertion error).
Output at 60 windows (ML minus): pipeline mpc +0.030 robustmpc +0.219 bola +0.132 pensieve +0.113; ssim_res mpc +0.001 rm +0.140 bola +0.074 pens +0.086;
disp1080 mpc -0.090 rm -0.055 bola -0.087 pens -0.003; audio128 mpc +0.035 rm +0.242 bola +0.147. Same sign/shape as the auditor's 400-window table
(400-window run not repeated, ~20 min; auditor's json not re-derived: "not verified" at n=400, verified qualitatively at n=60).

## metrics-1  holds=true, severity medium (auditor: high)
Real: the sensitivity (display 4K vs 1080p flips the ML's P.1203 margin vs MPC/BOLA/RobustMPC), reproduced at n=60.
Overstated: "undisclosed / nothing discloses it". Counter-evidence found:
- abr_v2/BROWSER_PUBLICATION_RULE.md:64 "no audio (the ladder has none); device pc, display 3840x2160, 150 cm" (Amendment 2, committed b44097f before scoring),
  and :60-61 "resolution from scripts/encode_ladder_4k.sh", :71-73 "P.1203 was trained and validated for resolutions up to 1080p, so the 1440p and
  2160p rungs lie outside its validated range ... secondary, indicative only".
- abr_v2/scripts_p1203.py:12 "IGen: device pc, display 3840x2160 (the top rung)", :27-29 same LADDER dict; abr_v2/tests/unit/test_p1203.py:29 asserts displaySize == "3840x2160".
- pipeline/AMENDMENT_1.md:32-33 defines P.1203 "in code (... abr.eval.extra_metrics)" i.e. by reference to the locked code.
Not disclosed: PREREG_R13.md:38-39 and R13_DESIGN.md:111 only say "P.1203 (mode 0)", and R13 promotes P.1203 to PRIMARY while the earlier rule called it
"secondary, indicative only" with the >1080p out-of-range caveat; that caveat was not carried over. That is the genuine residual problem (disclosure in R13 docs +
sensitivity), not a hidden/p-hacked input. Simulator-side margins under alternative inputs: not verified (auditor only tested real RP9 sessions).
Confirmed look.json margins: confirm13 p1203 bba +0.028, mpc +0.031; test13 bba +0.053, mpc +0.043.

## metrics-2  holds=true, severity low (auditor: medium)
Confirmed: my run printed "WARNING - p1203Pq - O21 has no scores, will assume constant high quality audio." despite contextlib.redirect_stderr (visible in tail of the run).
Audio-free assumption is stated in BROWSER_PUBLICATION_RULE.md:64 and scripts_p1203.py:15 ("audio (I11): none"), so "nothing discloses it" is wrong; the fixed O21=5.0 wording is not.
Effect on differences <= ~0.02 (n=60: audio128 shifts robustmpc margin 0.219->0.242, others <0.02). Hygiene only.

## metrics-3  holds=true, severity low
Re-derived from pipeline/p13/ssim_ladder.json: shape 8x60; max|db - (-10log10(1-ssim))| = 0.0; 60-seg means [14.19..21.04]; first-49 means [14.66,15.8,16.81,18.32,19.12,20.46,21.0,21.51];
4 segments (34,40,42,43) where rung idx 2 < rung idx 1 by 0.004-0.010 dB. JSON keys have no hashes; /tmp/ssim13 does not exist. R13.lock:182 pins the table sha256 (tests reproducible).
Mitigation the auditor under-weights: R13_DESIGN.md:95-106 discloses clips, 60 segments, x264 two-pass, ffmpeg ssim, clamp, 180p..1080p ladder; the "14.2-21.0 dB" figure appears only in
AUDIT_PROMPT_R14.md:62, not in any report, so no misstatement exists in the repo. Provenance-hash gap is real but cosmetic for the registered tests.

## metrics-4  holds=false, severity none
- Codec: itu_p1203/p1203Pv.py:502-509 check_codec raises "Unsupported codec" for anything but h264; the pipeline cannot declare VP9. Not a defect.
- Nominal bitrate: the metric is defined on the ladder's rung bitrate (AMENDMENT_1.md:32-35 "bitrate = mean segment bitrate in Mb/s"); the 7.6-20.4% real-size overhead is documented at
  abr_v2/src/abr/config.py:54-58 and real sizes drive download time (lad.real_sizes in train_fugu.py:82, r10_fitfill.py:34), so the effect on stalls is in the metrics. The browser media are stand-ins
  (320x180, <=500 kbps) for the nominal 200-16000 ladder by design. Same in both environments, no fairness effect (auditor agrees). At most a paper sentence.

## Second pass (this session) - re-checked counter-evidence directly
- BROWSER_PUBLICATION_RULE.md:58-70 (Amendment 2, commit b44097f): "no audio (the ladder has none); device pc, display 3840x2160, 150 cm", H.264 30 fps,
  "P.1203 ... validated for resolutions up to 1080p, so the 1440p and 2160p rungs lie outside its validated range ... secondary, indicative only". PREREG3.md:59 and
  AMENDMENT_1.md:32-33 define P.1203 by reference to the locked code. scripts_p1203.py:12-15,27-29 same input. So the input IS written down in the project, but NOT in PREREG_R13.md:39 /
  R13_DESIGN.md:111 ("P.1203 (mode 0)" only), which promote it to primary and drop the out-of-range caveat. Nominal ladder (200-16000 kbit/s, 16 Mb/s = 2160p) is the study's
  design ladder; 320x180 media are stand-ins, so 144p-2160p is the nominal-ladder convention, not a hidden choice.
- metrics-3: R13_DESIGN.md:93-106 discloses clips, 60 segments, x264 two-pass, ffmpeg ssim vs 1080p source, clamp, resolutions; "14.2-21.0" appears only in AUDIT_PROMPT_R14.md:62
  (grep over pipeline/*.md *.md abr_v2/*.md), so no misstatement in the repo. Missing hashes is real but cosmetic.
- metrics-4: config.py:54-58 already documents the 7.6-20.4 % overhead; p1203Pv.py check_codec accepts only h264.
