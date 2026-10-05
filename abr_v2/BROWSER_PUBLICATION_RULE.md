# Publication real-player campaign: rule (committed before the first run)

## Substrate
Chromium + HLS.js, real encoded segments (8 renditions 144p..4K, 200 kbps..16 Mb/s) over real HTTP,
player buffer 15 s, real-time playback; network REPLAYED from measured recordings (bandwidth only,
other channels constant). Not a live network. Startup is excluded by the testbed (it buffers, then
restarts the trace at second 0), so browser QoE has no startup term.

## Traces
One 240 s window per independent recording of the frozen GPS test pool (eb0711a): 39 recordings
(5 3G Norway, 13 4G Belgium, 21 5G Ireland), the EARLIEST window of each recording that the loader
produces (scripts_stage_publication_traces.py; sha256 manifest
evidence/browser_audit/publication/staged_traces.json). Profile real_pub, seeds 0..38.

## Controllers (8) and audit gates
fcabr_v22 (ours: FC-ABR, v12 DAgger seed 7, retrained in the fixed physics), fcabr_safe, ewma_sim,
bola_sim (11 s), robust_mpc_sim, pensieve_v12, pensieve_v11, comyco_v12. Every run is gated by the
parity reports in evidence/browser_audit (all PASS) and records sha256 of every served file.

## Design
2 rounds per (recording, controller): 39 x 8 x 2 = 624 runs, about 47 h.

## Analysis (scripts_score_browser_publication.py), fixed now
* Run QoE from the player's measurements: mean delivered Mb/s - 16 x stall s / n_seg - sum |dq| / n_seg.
* Healthy run = 240 samples and no fatal HLS error; unhealthy runs are excluded AND reported.
* Per recording: mean over the healthy rounds. Only recordings complete for all 8 controllers.
* Primary: ours vs each baseline, per-recording paired difference, 3G / 4G / 5G weighted equally,
  one-sample t-test over recordings, BH-FDR over the 7 baselines; a "win" needs p_adj < 0.05.
* Secondary: per-network means, stall seconds, runs with a stall, run-to-run noise (round 1 vs 2),
  agreement with the simulation ranking. All controllers and all networks are reported.
* Limitation stated up front: only 5 independent 3G recordings exist outside training/validation.
* The 80-run pilot on the 10 GPS scenarios (evidence/browser_audit/pilot10) is reported separately.

## Interim look (logged 2026-10-05 08:58, before reading any result)
One interim look at the recordings complete so far, requested by the user to decide whether the
campaign is worth finishing. It may only stop the campaign for FUTILITY; it can never end it early
as a success. Any final claim uses the full campaign and discloses this look.

## Amendment 1: secondary metrics (committed 2026-10-05, before the final scoring)
Added at the user's request, after the interim look, and disclosed as such. The interim look saw the
standard QoE and the stall columns (stall seconds per run, runs with a stall) for 14 of 39
recordings (3G and 4G only, no 5G); the metrics below were not computed on publication data before
this commit. All are REPORTED for every controller; none replaces the primary metric.
* Log QoE (Pensieve QoE_log, Mao et al. 2017): per second log(delivered bitrate / 200 kbps), stall
  weight 2.66 per second per segment, smoothness |change of log target bitrate| per segment.
* Stall events per run; share of runs with any stall; rebuffer ratio = stall s / (stall s + 240 s).
* Each: ours vs each baseline paired by recording, networks weighted equally, one-sample t-test,
  BH within the metric over the 7 baselines (direction: higher log QoE, fewer / shorter stalls).
* ITU-T P.1203 is pending the user's approval to install the itu-p1203 package; if added, it is
  committed here before scoring, like the others.

## Amendment 2: ITU-T P.1203 (committed before the final scoring)
Added at the user's request, after the interim look and amendment 1, and disclosed as such. P.1203 was
not computed on any campaign data (pilot or publication) before this commit. REPORTED for every
controller as one more secondary metric; it replaces nothing.
* Model: ITU-T P.1203 mode 0 (metadata only), reference implementation itu-p1203 (Raake et al. 2017;
  Robitza et al. MMSys 2018), installed from github.com/itu-p1203/itu-p1203 because it is not on PyPI.
  The installed itu-p1203 version is recorded with the result. Reported value: O46, MOS 1..5.
* Input per run, built from the player's per-second samples by scripts_p1203.py (fixed now, unit
  tested in tests/unit/test_p1203.py): video segments at the ladder rung nearest to the delivered
  bitrate (CBR bitrate, H.264, 30 fps, resolution from scripts/encode_ladder_4k.sh), media time
  reduced by the stall time added in each second; stalls = consecutive seconds with added stall time
  (> 0.05 s) merged into one event at the media time it began; no initial loading (the testbed
  excludes startup); no audio (the ladder has none); device pc, display 3840x2160, 150 cm.
* Analysis exactly as amendment 1: per recording mean over healthy rounds, ours vs each baseline
  paired by recording, networks weighted equally, one-sample t-test, BH within this metric over the
  7 baselines, higher is better.
* Limitations stated up front: P.1203 was trained and validated for resolutions up to 1080p, so the
  1440p and 2160p rungs lie outside its validated range; mode 0 sees bitrate, resolution and frame
  rate, not the encoded bits. For both reasons it is a secondary, indicative measure only.
