# R14 comparator pool under the owner's released-code rule: design (T2, DESIGN ONLY)

Status: DRAFT design, 2026-11-03 (T2 designer, Opus). Nothing here is frozen, nothing was cloned into the repository, nothing
was installed, no simulation or training was run. Companion file: `pipeline/r14f/comparator_defaults14.draft.json` (the
defaults table and the vendoring manifest draft).

Binding rule (FABLE_R14_AUDIT_FIX_PROMPT.md section 7; DECISIONS 2026-11-03 16:35Z, 16:40Z; the 20:15Z addendum relayed by the
coordinator): every registered comparator is the authors' ORIGINAL released source code, unmodified, at its published defaults,
vendored from its official upstream at a pinned commit with a committed manifest (URL, commit, sha256 per file) and a test that
fails on any difference; one generic adapter passes I/O and timing only and never changes a decision; abandonment is the
comparator's own published behaviour; a comparator whose released code cannot be obtained, or cannot run unmodified, LEAVES the
registered pool and is reported only as a disclosed re-implementation; where the network blocks a source we name it and propose
the closest legitimate source, and never write a substitute.

Scratch evidence (fetched read-only, not in the repository):
`/tmp/claude-0/-home-user-fc-abr-ml/0d883087-7c3b-5f36-9705-ccae8129d4bb/scratchpad/r14f/t2design/pin/` (upstream files at the
pinned commits; `manifest_draft.txt` holds their sha256), `.../t2design/dl/` (dash.js v4.7.4 and v5.0.3 for comparison),
`.../t2design/untrusted_ttp/` (two released Fugu TTP tarballs, listed, not loaded), `.../t2design/puffer_models_list.json`
(the 1365 objects of `gs://puffer-models/puffer-ttp/`). Upstream line numbers below refer to those pinned copies.

---------------------------------------------------------------------------------------------------------------------------

## 0. Summary

- **None of the ten arms of `claim14.COMPARATORS` is the released code at its published defaults.** Fugu and BBA are our
  Python ports of Puffer's C++ (Fugu with a TTP we re-trained, a planning-buffer change and a startup wrapper); MPC, RobustMPC,
  BOLA and TTP-MPC are our re-implementations with parameters tuned on our dev data; Pensieve is our own A2C re-training; the
  three `cons_*` arms are post hoc stall-conservative settings of our re-implementations. Every one of them plays our
  abandonment rule A1, which no upstream has (Puffer's algorithms never abandon; dash.js has its own AbandonRequestsRule).
- **Released code exists and is reachable for:** dash.js (all rules + AbandonRequestsRule; pin **v5.2.1**, commit
  `a9a8542cd7e6257116be4046ebf16ac49e1cec91`, npm `dashjs@5.2.1`), Puffer's Fugu / linear BBA / MPC / RobustMPC (StanfordSNR/puffer
  `7694567162669c9067123bcf09c7f1a712f42e7e`), Fugu's **released TTP weights** (public bucket `gs://puffer-models/puffer-ttp/`,
  daily models 2019-01-22..2022-10-14; e.g. `bbr-20220115-1.tar.gz`, sha256 `a2136129...a953b4`, five TorchScript nets
  `cpp-0..4.pt` + `cpp-meta-0..4.json`, 62 inputs), Pensieve's released model and the Pensieve-repo MPC/RobustMPC/BB
  (hongzimao/pensieve `1120bb173958dc9bc9f2ebff1a8fe688b6f4e93c`, MIT licence).
- **What can run UNMODIFIED on the study's media (8 rungs 200..16000 kb/s, 4.004 s segments, 15 s buffer):** Puffer's four
  C++ algorithms (they read formats, sizes, SSIM and chunk duration from the channel object, `puffer.cc:53-58`, `mpc.cc:64-69`,
  `linear_bba.cc:24-30`) and dash.js (ladder-agnostic). **What cannot:** Pensieve's released model (6 actions, normalised by
  4300 kb/s, `test/rl_no_training.py:13,16,35,123`) and the Pensieve-repo MPC/RobustMPC (6 hard-coded rungs, the Envivio
  video's chunk sizes inlined, `rl_server/robust_mpc_server.py:21,47-58`; `test/mpc.py:14,82,203`, `curr_buffer += 4`), both
  Python 2 / TF 1.1. These leave the registered pool unless the owner changes the study's media (Q10).
- **Under the owner's 20:34Z addendum (simulator-only margins, freeze Tue 4 Nov 08:00 UTC; section 7 supersedes the
  two-day plan below):** realistic registered pool = the four Puffer arms `bba`, `robustmpc`, `mpc` (high feasibility) and
  `fugu` (medium: libtorch build); dash.js cannot have simulator margins by 08:00 (its released code needs the real
  AbrController/ThroughputController in a Node shim, 16-24 h), so it is out of the R14 registered pool unless the owner moves
  the freeze (Q14).
- **Recommended registered pool (original two-day estimate):** `fugu` (Puffer puffer_ttp + released TTP), `bba` (Puffer
  linear_bba), `robustmpc` (Puffer robust_mpc), `mpc` (Puffer mpc), all without abandonment (their published behaviour), in
  simulator and browser through one C++ adapter; plus `dashjs` (dash.js 5.2.1 player at defaults: dynamic BOLA/Throughput,
  InsufficientBuffer, SwitchHistory, AbandonRequestsRule) in the browser only, unless the Node shim and its parity test pass
  in time. Pensieve, TTP-MPC, our BOLA, all `cons_*`, `dj_*`, `sb_*`, `a1_*`, `fugu_bc` and every comparator + ML-trigger arm
  become descriptive.
- **Blocked:** the GitHub REST API for StanfordSNR/puffer and hongzimao/pensieve (`gh api` 403 "GitHub access to this
  repository is not enabled for this session"); `download.pytorch.org` (proxy 403). Workarounds that are the same upstream:
  `git ls-remote` and `raw.githubusercontent.com/<repo>/<commit>/<path>` work for all three repos; libtorch comes with the
  installed torch 2.14.1 wheel (headers and `libtorch.so` present). npm, PyPI, apt (archive.ubuntu.com) and the public Puffer
  GCS buckets are reachable.

---------------------------------------------------------------------------------------------------------------------------

## 1. Audit of the current pool (released vs ours)

Roster: `claim14.COMPARATORS = COMPARATORS_R13 + EXTRA_COMPARATORS` (`pipeline/claim14.py:61-64`) = fugu, bba, mpc,
robustmpc, bola, pensieve_puffer, ttp_mpc, cons_robustmpc_h8, cons_mpc_h8, cons_bola_bt12. Specs: `specs13.pool()`
(`pipeline/specs13.py:20-32`), `specs8.comparators()` reading `pipeline/p8_runs/comparators8.json` (`specs8.py:24-37`),
`from_findings14.CONSERVATIVE` (`from_findings14.py:128-132`); builders `specs13.build` (`specs13.py:46-73`) and
`roster8.build` (`roster8.py:69-115`). Every comparator is played with rule A1 unless it carries its own `fetch_rule`
(`from_findings14.play_one14`, `from_findings14.py:812`; `specs13.py:71` sets `fetch_rule = None`, so Fugu and BBA get A1
too). A1 is `abr.eval.abandon.fetch_a1` (`abandon.py:76-102`), wrapped by physics v5's `penalized` (`physics5.py:37-55`).

Common to every arm (harness-level, applies to the ML as well): ladder 200..16000 kb/s, 4.004 s, cap 15 s, startup threshold
6 s (`config.py:18,51-54`); real-time full-buffer wait (`simulator.py:154-160`); the first chunk is forced to rung 0 and the
policy is not consulted (`simulator.py:309-310`); the policy sees `State` (`policy/base.py:19-40`) built by
`build_state` (`simulator.py:242-275`) from our measured goodput, not raw request traces.

| arm | implementation (file:line) | released code? | what is ours | departures from the published default | audit evidence |
|---|---|---|---|---|---|
| fugu | `abr/policy/fugu13.py:142-267` (FuguPolicy), spec `specs13.py:22`, built `specs13.py:66-68`, TTP `pipeline/p13/fugu_ttp.json` | No: a Python PORT of `puffer.cc`/`puffer_ttp.cc` (`fugu13.py:3-4`) | the DP and TTP inference code; the TTP WEIGHTS, re-trained by us on Puffer TRAIN 2022-01-01..14 (`p13/fugu_ttp.meta.json`: "data": "Puffer TRAIN 2022-01-01..14", 119 epochs); SimTCP's estimated TCP_INFO in the simulator (`fugu13.py:95-139`, ratios `p13/tcp_stats.json`) | (i) not the released weights (Puffer publishes daily models, section 2.1); (ii) planning buffer min(buffer, cap - seg) (`fugu13.py:233-235`, "one change follows this study's player", `:19-21`) vs Puffer's `video_playback_buf` (`puffer.cc:70-71`); (iii) `startup: lowest` wrapper `StartupLowest` (`specs13.py:72`, `startup_fairness.py:33-45`) vs Puffer deciding chunk 0 itself (`is_init_`, `puffer.cc:74-79`); (iv) A1 abandonment; Puffer never aborts a chunk; (v) chunk 0 forced to rung 0 (harness) | fairness-3 (TTP optimism, bias table), fairness-10 (startup rule settled on 30-60 windows), F-fairness-3 |
| bba | `fugu13.py:270-299` (LinearBBA), spec `specs13.py:23` | No: Python port of Puffer `linear_bba.cc` | the port | A1 abandonment (Puffer: none); otherwise reservoirs 0.2/0.8 equal Puffer's (`linear_bba.hh:15-16`); highest-SSIM pick replaced by highest rung under the size (`fugu13.py:271-273`; equal only if SSIM increases with rung on every segment) | fairness-6 (decision-time buffer), F-fairness-1 |
| mpc | `abr/policy/comparators8.py:87-118` (MPC8), spec `comparators8.json:25-34` (`mpc|h3|mu32|lowest`) | No: re-implementation of Yin et al. 2015 | everything | horizon 3 (paper and Pensieve repo: 5, `test/mpc.py:11`), stall weight mu 32 TUNED on dev-select-6 (`comparators8.json:218` "max pooled linear QoE"), A1 planning buffer (`comparators8.py:33-37`), StartupLowest (`roster8.py:115`), DP over a 0.25 s grid instead of enumeration, A1 abandonment | fairness-1 (QoE-max point), F-fairness-2 |
| robustmpc | `comparators8.py:121-130` + `classics.py:201-215`, spec `comparators8.json:35-44` (`robustmpc|h3|mu16|lowest`) | No | everything | horizon 3 (published 5), mu 16 tuned, error window = length of the goodput window (`classics.py:209-211`) vs last 5 (`test/mpc.py:168-171`), A1 planning buffer, StartupLowest, A1 abandonment | fairness-1, F-fairness-2; RP13 stall_count vs RobustMPC p 0.074 (AUDIT_R14F fairness-1) |
| bola | `abr/policy/classics.py:67-154` (BOLAPolicy), spec `comparators8.json:45-52` (`bola|bt6|lowest`) | No: re-implementation "as deployed in dash.js" | everything | buffer target 6 s TUNED (dash.js 5.2.1: `bufferTime = max(bufferTimeDefault 18, 10 + 2 x n_rungs)` = 26 s for 8 rungs, `BolaRule.js:257-265`, `Settings.js:1288`); safeguard applied unconditionally (`classics.py:151-154`) instead of dash.js's state machine with placeholder buffer (`BolaRule.js:48-57,153-182`); no InsufficientBuffer/SwitchHistory rules, no dynamic switch; StartupLowest; A1 instead of AbandonRequestsRule | fairness-8, F-fairness-5, F-fairness-6 |
| pensieve_puffer | `abr/policy/pensieve.py:1-183`, trained by `abr/training/pensieve_rl.py`, net `pipeline/p4_models/pensieve_puffer_s42.pt` (`specs8.py:20,33-34`) | No: "a faithful re-implementation trained IN THIS substrate" (`pensieve.py:3`) | network, training (A2C, our simulator physics v4, positions 0..8999, `p4_models/pensieve_puffer.json`), inputs | not the released model (`test/models/pretrain_linear_reward.ckpt`), not A3C with 16 agents; trained without A1 yet played with A1 | fairness-7 |
| ttp_mpc | `comparators8.py:70-84` + `ttp_mpc.py` (TTPMPC8), spec `comparators8.json:3-12` | No: "Reimplemented from the paper's description; no Puffer code is copied" (`ttp_mpc.py:3`) | everything incl. TTP (`pipeline/p4_models/ttp4_s0.npz`) | linear-QoE objective instead of SSIM, no TCP_INFO, mu 16 / h5 tuned, StartupLowest, A1 | fairness-4 |
| cons_robustmpc_h8 | spec `from_findings14.py:129` | No | as robustmpc | h8 mu16 own: chosen after r9i numbers were seen (post hoc) | fairness-1, F-fairness-2, F-fairness-4 |
| cons_mpc_h8 | `from_findings14.py:130` | No | as mpc | h8 mu24 lowest, post hoc | fairness-1, F-fairness-2 |
| cons_bola_bt12 | `from_findings14.py:131` | No | as bola | bt12 lowest, post hoc | fairness-1, F-fairness-2, F-fairness-5 |

Descriptive arms of `from_findings14.arms_def` (`from_findings14.py:745-771`):

| arm | implementation | status under the rule |
|---|---|---|
| `a1_<c>` (7 comparators) | the rows above under A1 | descriptive (status-quo contrast) |
| `dj_<c>`, `dj_cons_<c>` | the same re-implementations with `make_fetch_dashjs` (`from_findings14.py:82-124`), OUR transcription of dash.js v4.7.4 AbandonRequestsRule (event spacing assumed 0.25 s, `:73`; stable-buffer skip that cannot fire in a 15 s player, F-fairness-6) | descriptive; never "dash.js" in the registered sense (it is not dash.js's code; dash.js 5.x also changed the parameters: `minThroughputSamplesThreshold 6`, `minSegmentDownloadTimeThresholdInMs 500`, skip above `bufferTimeDefault` 18 s, `Settings.js:1455-1460`, `AbandonRequestsRule.js:72-82`) |
| `cons_<c>` | CONSERVATIVE specs under A1 | descriptive (DECISIONS 16:35Z) |
| `sb_bba`, `sb_bola` | `SendTimeBuffer` wrapper (`from_findings14.py:233-256`) changes the buffer a decision sees | descriptive; a wrapper that changes inputs to change decisions is forbidden for registered arms (F-fairness-5: sb_bola == a1_bola) |
| `a1_fugu_bc` | `BinnedTTP` per-size-bin stretch of the TTP (`from_findings14.py:321-346`, `:381-387`) | descriptive (fairness-3) |
| `ml_s<k>` | the candidate | the ML (ours by definition) |
| comparator + ML trigger (`trig:<comp>:s<k>`, `realplayer14/control.py:77-104`), `a1:<cand>:ml_s<k>`, `a1:ttp_mpc` | ablation | descriptive, never in the pool (DECISIONS 16:40Z) |

Conclusion of the audit: the registered pool has to be rebuilt; no current arm can be re-labelled into compliance.

---------------------------------------------------------------------------------------------------------------------------

## 2. Released artefacts, pins, and how each can run unmodified

Reachability checks run (2026-11-03 ~20:20Z):

| check | result |
|---|---|
| `npm view dashjs version` | `5.2.1` (npm time: 2026-08-17T06:10Z; 5.3.0-rc.0 exists, not stable) |
| `git ls-remote https://github.com/Dash-Industry-Forum/dash.js` | OK; `refs/tags/v5.2.1 a9a8542c...` (lightweight tag = commit), `v4.7.4 fa13682b...` |
| `git ls-remote https://github.com/StanfordSNR/puffer` | OK; `HEAD 7694567162669c9067123bcf09c7f1a712f42e7e` |
| `git ls-remote https://github.com/hongzimao/pensieve` | OK; `HEAD 1120bb173958dc9bc9f2ebff1a8fe688b6f4e93c` |
| `raw.githubusercontent.com/<repo>/<commit>/<path>` | OK for all three (files hashed in `manifest_draft.txt`) |
| `gh api repos/StanfordSNR/puffer/git/trees/...`, same for pensieve | **BLOCKED**: HTTP 403 "GitHub access to this repository is not enabled for this session" (fix: `add_repo` read access, or keep using ls-remote + raw by commit, which is the same upstream content) |
| `https://storage.googleapis.com/storage/v1/b/puffer-models/o?prefix=puffer-ttp/` | OK, public; 1365 objects |
| `https://download.pytorch.org/libtorch/` | **BLOCKED** (proxy 403); use the libtorch inside the installed torch 2.14.1 wheel (`torch/include`, `torch/lib/libtorch.so`, `torch/share/cmake/Torch`: all present) |
| PyPI | reachable (`pip download tensorflow-cpu` succeeded; `itu-p1203` is not on PyPI under that name, irrelevant here) |
| apt `archive.ubuntu.com` | reachable; candidates `libyaml-cpp-dev 0.8.0`, `nlohmann-json3-dev 3.11.3` |
| `pip download dashjs` | not a thing (dash.js is npm/GitHub only) |

### 2.1 Fugu (Yan et al., NSDI 2020): Puffer `puffer_ttp`

- Artefact: StanfordSNR/puffer @ `7694567` `src/abr/puffer.{hh,cc}`, `puffer_ttp.{hh,cc}`, `abr_algo.{hh,cc}`; registered in
  the Puffer client factory as `abr_name == "puffer_ttp"` (`src/media-server/ws_client.cc:218-219`). Defaults are header
  constants: horizon 5, rebuffer coeff 20, SSIM-diff coeff 1, 0.5 s buffer unit, 20 time bins, eps 1e-5
  (`puffer.hh:19-27`); `dis_buf_length_ = discretize(MAX_BUFFER_S = 15)` (`puffer.cc:30-31`, `ws_client.hh:129`); the YAML
  `abr_config` may override horizon/coefficients (`puffer.cc:16-28`) and must give `model_dir` (`puffer_ttp.cc:11-21,65-66`);
  blur is off unless `blur_params` is given (`puffer_ttp.cc:40`).
- Weights: the released daily TTPs `gs://puffer-models/puffer-ttp/bbr-YYYYMMDD-N.tar.gz` (2019-01-22..2022-10-14, plus
  `fcc-bbr`, `0101-0115-{bbr,cubic}`). Format equals what `puffer_ttp.cc:17-28` loads (`cpp-i.pt` TorchScript, `cpp-meta-i.json`
  with 62-long `obs_mean`/`obs_std`). Caution: `bbr-20221014-1` (the last) is INCOMPLETE (no `cpp-0`, `cpp-1`; 37 files);
  `bbr-20220115-1` is complete (61 files, sha256 `a21361291a2586356357bab3cfffc8dd83c7a88c339f57c8038f2215c7a953b4`). The
  choice of date is Q3; the implementer scans for the chosen tarball's completeness. No leakage risk onto 2023+ test weeks
  (all models predate them).
- (a) Simulator: compile the five released `.cc` files UNCHANGED against a shim header set that provides the classes they
  include but that live in Puffer's media server (`ws_client.hh`: `WebSocketClient::MAX_BUFFER_S`, `channel()`, `next_vts()`,
  `video_playback_buf()`, `tcp_info()`; a `Channel` with `vformats()`, `vduration()`, `timescale()`, `vready_frontier()`,
  `vdata(ts)`, `vssim(ts)`; `media_formats.hh`, `yaml.hh`, `filesystem.hh`, `json.hpp`). The shim only stores what the harness
  hands it. Link with yaml-cpp, nlohmann-json, libtorch from the torch wheel. Per decision the adapter calls
  `video_chunk_acked(Chunk)` for the last delivered chunk (size bytes, trans_time ms, TCP fields, SSIM) and then
  `select_video_format()`. TCP_INFO in the simulator is the existing SimTCP estimate (harness-level, disclosed; Q4).
  Server congestion control: the host runs `bbr` (`sysctl net.ipv4.tcp_congestion_control`), matching the `bbr-*` models.
- (b) Browser: Fugu is server-side in Puffer; here the decider on the host already reads the segment server's TCP_INFO
  (`realplayer14/control.py:221-244`, `server.py` `/tcpinfo`). The same compiled adapter is called from `decider.py` instead of
  `FuguPolicy`; no page change. Cost: low once (a) exists.
- Known incomparability (disclosed, not fixed): Puffer chunks are 2.002 s and its TTP was trained on Puffer's ladder; our
  4.004 s chunks up to 16 Mb/s are out of the TTP's training range (fairness-3: our sizes q99 2163 pkts, max 6925 pkts);
  >= 9.75 s transfers fall into the open bin. This is the released Fugu on our media, which is what the rule asks for.

### 2.2 Linear BBA: Puffer `linear_bba`

- Huang et al. (SIGCOMM 2014) published no code. The closest released implementation is Puffer's `linear_bba.{hh,cc}` (lower
  0.2, upper 0.8 of 15 s, highest-SSIM chunk under a linearly growing size, `linear_bba.hh:15-19`, `linear_bba.cc:54-85`).
  Alternative released code: Pensieve's `test/bb.py` (RESERVOIR 5 s, CUSHION 10 s, 6-rung, simulator script). Q1.
- (a)/(b): same shim and adapter as Fugu (needs `vdata`, `vssim`, `video_playback_buf` only). No abandonment.

### 2.3 MPC and RobustMPC

- Yin et al. (SIGCOMM 2015): no released code was found by us (to confirm by the owner; we did not search beyond the repos
  above). Two released third-party implementations exist:
  - Pensieve repo (Mao et al.): `test/mpc.py` (RobustMPC in simulation, `:152-172`), `rl_server/mpc_server.py`,
    `rl_server/robust_mpc_server.py` (HTTP servers for their dash.js fork). Python 2 (`BaseHTTPServer`), 6 rungs and
    the Envivio video's sizes hard-coded (`robust_mpc_server.py:21,47-58`), 6^5 combos for 6 rungs (`test/mpc.py:82`),
    `curr_buffer += 4` (4 s chunks), REBUF_PENALTY 4.3 (max bitrate of their ladder). CANNOT run unmodified on our media:
    adapting VIDEO_BIT_RATE, sizes and the combo list is a code change. Under rule (4) it leaves the registered pool.
  - Puffer (Yan et al.): `src/abr/mpc.{hh,cc}`, `abr_name` `mpc` / `robust_mpc` (`ws_client.cc:208-211`, `mpc.cc:29-31`):
    harmonic-mean-equivalent unit sending time over the last 5 chunks (`mpc.hh:18`, `mpc.cc:106-134`), robust discount
    `1 + max_err` (`mpc.cc:44-46,133`), horizon up to 10 (`mpc.hh:19`), rebuffer coeff 20, SSIM-diff 1, SSIM objective,
    100-step buffer grid (`mpc.hh:20-24`, `mpc.cc:33-37`). Ladder-agnostic: runs unmodified through the Fugu shim.
  Recommendation: register Puffer's `robust_mpc` and `mpc` as "RobustMPC / MPC as released in Puffer" (Q2), disclose that
  they optimise Puffer's SSIM objective, not Yin et al.'s bitrate QoE.
- (a)/(b): same adapter as Fugu. No abandonment (Puffer has none).

### 2.4 dash.js family (BOLA, Throughput, Dynamic, AbandonRequestsRule)

- Pin: **dash.js v5.2.1** (`a9a8542c`, npm 2026-08-17, latest stable; satisfies the two-week rule). v4.7.4 (`fa13682b`) is
  what our transcription followed; its defaults differ (stableBufferTime 12, sliding-window throughput, abandon minLength 5,
  `Settings.js` v4.7.4 `:917-920,1026-1071`). The rule says "real-world released"; the current release is 5.2.1 (Q7).
- Defaults at v5.2.1 (`src/core/Settings.js`): `abr.hybridSwitchBufferTime 12` (`:1420`); rules active: throughputRule,
  bolaRule, insufficientBufferRule (throughputSafetyFactor 0.7, segmentIgnoreCount 2), switchHistoryRule (sampleSize 8,
  threshold 0.075), abandonRequestsRule (abandonDurationMultiplier 1.8, minSegmentDownloadTimeThresholdInMs 500,
  minThroughputSamplesThreshold 6); droppedFramesRule, l2ARule, loLPRule inactive (`:1421-1470`); throughput EWMA
  (slow 8 s, fast 3 s), bandwidthSafetyFactor 0.9, useDeadTimeLatency true, vod sample 4 (`:1471-1497`); buffer
  `bufferTimeDefault 18`, `bufferTimeAtTopQuality 30`, `bufferTimeAtTopQualityLongForm 60`, `bufferToKeep 20`,
  `stallThreshold 0.3` (`:1280-1290`). Dynamic strategy: BOLA when buffer >= 12 s, back to Throughput below 6 s
  (`AbrController.js:993-1000`). BOLA's target = max(18, 10 + 2 n) (`BolaRule.js:257-265`) = 26 s for our 8 rungs.
  AbandonRequestsRule is skipped while buffer > bufferTimeDefault (`AbandonRequestsRule.js:72-75`).
- (a) Simulator, option A "rules in Node with a shim": the rule modules are ES modules that import FactoryMaker, Settings,
  EventBus, Debug, SwitchRequest, constants and, for BOLA, AbrController and MediaPlayerEvents. Running them unmodified needs
  the REAL AbrController, ThroughputController/ThroughputModel, MediaPlayerModel and Settings (they select the representation,
  `getOptimalRepresentationForBitrate`, and compute the EWMA) plus fakes for DashMetrics, StreamController, PlaybackController
  and the request objects (`firstByteDate`, `traces`, `bytesLoaded`). A shim that re-implemented AbrController's selection would
  be a substitute (forbidden), so the real one must be loaded from the npm package (`dashjs@5.2.1` ships `src/`; to verify).
  Effort 16-24 h, high risk of event-ordering mismatches. Option B "whole dash.js in headless Chromium against the simulator"
  is the browser harness itself. Recommendation: no dash.js simulator arm before the freeze; dev evidence for dash.js comes
  from browser pilots on burned weeks (rp9, RP13).
- (b) Browser: a page variant `player_dashjs.html` that loads the vendored `dash.all.min.js` (5.2.1, sha256 in the manifest),
  an MPD generated from `realplayer/media/manifest.json` (SegmentTemplate `r$RepresentationID$/seg$Number$.m4s`, init
  `r*/init.mp4`, the trailing `free` box is a valid MP4 box), `player.updateSettings` only for harness-level items (Q6), and
  the same measurement as `player.html`: stalls from the video element's `waiting`/`playing` (`player.html:127-134`),
  per-segment log from dash.js events (`FRAGMENT_LOADING_COMPLETED`, `QUALITY_CHANGE_REQUESTED/RENDERED`, abandon via
  `FRAGMENT_LOADING_ABANDONED`), the trace-start alignment by delaying `player.initialize` to `START_AT` (`player.html:149-153`).
  Cost 12-16 h incl. a 20-window smoke. Comparability risks: dash.js schedules its own requests (no decide-then-idle,
  `player.html:141-147`), its own buffer target (18/30 s vs our 15 s cap) and its own startup (plays from the first
  appended segment vs our 6 s threshold): rebuffering and startup then measure two different players (Q6).

### 2.5 Pensieve (Mao et al., SIGCOMM 2017)

- Artefact: hongzimao/pensieve @ `1120bb1` `test/models/pretrain_linear_reward.ckpt.{index,meta,data-00000-of-00001}`
  (2.67 MB data, sha256 in the manifest), inference in `test/rl_no_training.py` / `rl_server/rl_server_no_training.py`
  with `test/a3c.py` (TF 1.1 + TFLearn 0.3.1, README "Prerequisites").
- It cannot run unmodified on our media: A_DIM 6 and the 6-rung VIDEO_BIT_RATE 300..4300 kb/s are part of the trained network
  (`rl_no_training.py:13,16,35`), next-chunk sizes enter as 6 values (`:127`), 48-chunk video (`:18,128`). Python 3.13 cannot
  install TF 1.1 (a TF 2 `tf.compat.v1` restore of the `.meta` graph is possible in principle, unverified with TFLearn ops).
  Puffer's Pensieve (`src/abr/pensieve.cc`) calls an external model (`pensieve_path`, `nn_path`, `:29-35`) that Puffer did not
  publish in `gs://puffer-models` (only `puffer-ttp/`).
- Decision: Pensieve LEAVES the registered pool; `pensieve_puffer` (our A2C re-training) is a disclosed descriptive arm (rule 4,
  DECISIONS 16:40Z). Exception only if the owner changes the study's media to Pensieve's Envivio ladder (Q10).

### 2.6 TTP-MPC, our BOLA, conservative and wrapper arms

No released code (all ours): descriptive only.

---------------------------------------------------------------------------------------------------------------------------

## 3. The generic adapter

One interface for every comparator, in simulator and browser. The adapter converts units and forwards; it holds no state that
the comparator's own code does not ask for, and it never edits, clamps or replaces the comparator's answer.

```
Observation (per decision k >= 0):
  t_s                    harness time of the decision
  index k, n_segments    next segment and video length (VOD: every segment is "ready")
  buffer_s, playing      the player's buffer at the decision (what Puffer's client reports, what dash.js's BufferController measures)
  ladder                 bitrates_kbps[r], segment_duration_s, resolution[r]   (harness-level)
  sizes_bytes[j][r]      sizes of segments k..k+H-1 at every rung (the media manifest)
  ssim[j][r]             per-segment SSIM index (Puffer's vssim; harness media table pipeline/p13/ssim_ladder.json)
  last_chunk             {rung, bytes, trans_time_s (request sent -> last byte), ttfb_s, abandoned,
                          tcp: {delivery_rate_Bps, cwnd, in_flight, min_rtt_us, rtt_us} (browser: server TCP_INFO;
                          simulator: SimTCP estimate)}  or null for k = 0
  request_traces         (dash.js only) per-request progress samples {t, bytes} as the browser produced them
Answer:
  rung                   the comparator's own choice, passed through unchanged
Progress (during a download, only for comparators that abandon: dash.js):
  {elapsed_s, bytes_loaded, first_byte_t, buffer_s} -> {abandon: bool, rung}   (the comparator's own rule's answer)
```

Wrapping, per family:

- **Puffer family** (`puffer_ttp`, `linear_bba`, `mpc`, `robust_mpc`): one C++ binary `puffer_adapter` (JSON lines on
  stdin/stdout, or a pybind11 module), built from the vendored, hash-checked `.cc` files plus shim headers. `ack(last_chunk)`
  maps to `video_chunk_acked(Chunk{format, ssim, size, trans_time ms, cwnd, in_flight, min_rtt, rtt, delivery_rate})`
  (`abr_algo.hh:18-28`); `decide(obs)` sets the shim client's `video_playback_buf`, `next_vts = k * vduration`,
  `vready_frontier = (n_segments-1) * vduration`, channel sizes/SSIM, then calls `select_video_format()` and returns the
  format's index. `abr_config` is built from the defaults table only (`model_dir` for Fugu; nothing else). No abandonment
  hook (the comparator has none). The simulator calls the binary per chunk through a thin Python `Policy` whose `decide`
  returns the binary's answer verbatim; the harness's chunk-0 rule (Q11) and timing stay harness-level and identical for all.
- **dash.js** (browser): the whole player at defaults; the adapter is the page (`player_dashjs.html`): media URLs, MPD,
  start alignment, logging. No `setQualityFor`, no custom rules, `autoSwitchBitrate` left true.
- **Prohibited in the adapter** (enforced by test): clamping the rung, changing the buffer it is given (no
  `min(buffer, cap - seg)`, no SendTimeBuffer), StartupLowest, injecting A1 or any fetch rule, smoothing inputs.

Parity tests (development data only: rp9, RP13 burned week, trainsel; no confirm/sealed rows):

1. **Pass-through test** (unit, no data): for 10 000 random observations the adapter's answer equals a direct call of the
   comparator object (C++ test driver / Node driver) on the same inputs. 0 disagreements required.
2. **Port vs released** (Puffer family): replay logged sessions decision by decision. Sources: RP13 browser logs
   `pipeline/p13_runs/sealed_rp13/shards/m*.logs.jsonl.gz` (now burned; per-segment bytes, timings, server TCP_INFO) and rp9
   simulator sessions. Feed the same inputs to (i) `puffer_adapter` and (ii) our Python port (`fugu13.FuguPolicy` with the
   RELEASED weights converted to `TTP13` json, a1_start=False, no StartupLowest; `LinearBBA`). Report disagreements per 1000
   decisions. Expected: BBA 0 (except SSIM-ties); Fugu small (float32 TorchScript vs float64 numpy) and every disagreement
   listed with the two rungs' Q-values. Rule (to be committed before the run): the released binary is the arm regardless; the
   port is retired from the pool either way; the count is disclosed.
3. **Gate check** (every look): the rung logged as "decided" for a comparator arm equals the adapter's answer in every row,
   and a comparator arm's row never carries an abandonment unless its own rule produced it (dash.js), never for Puffer arms.
4. **dash.js measurement parity** (browser pilot, development weeks): the same window played by `player.html` (fixed-rung
   arm) and `player_dashjs.html` with `autoSwitchBitrate` off at the same rung (a harness test configuration, never a
   comparator) must give the same stall count and bytes within tolerance; this isolates the page from the ABR.

---------------------------------------------------------------------------------------------------------------------------

## 4. Defaults table

`pipeline/r14f/comparator_defaults14.draft.json`. Per comparator: upstream URL, commit, the vendored files with sha256,
every parameter with value, source (file:line at the commit), and class: `published_default` (the upstream's own default),
`no_published_default_fixed_before_draw`, or `harness_level` (identical for every arm incl. the ML: ladder, segment length,
buffer cap, startup threshold, chunk-0 rule, TCP_INFO source, media SSIM). Version pins: dash.js 5.2.1 `a9a8542c`;
Puffer `7694567`; Fugu TTP model `bbr-20220115-1` (proposed, Q3); Pensieve `1120bb1` (descriptive reference only).

Parameters with no published default that must be fixed before the draw (proposed values in the JSON):
Fugu `model_dir` (which daily model), Puffer `abr_config` keys left absent (so header defaults apply), the shim's
`vready_frontier` for VOD (all segments ready), SSIM source for our media, TCP_INFO in the simulator (SimTCP ratios from
`p13/tcp_stats.json`), dash.js settings that collide with the harness (Q6).

The gate enforces one build path: `comparator14.build_released(name)` reads ONLY the committed table, verifies the manifest
hashes of the vendored files, refuses any parameter not in the table, and is the only constructor the gate, claim14 and
realplayer14 may call for a registered comparator.

---------------------------------------------------------------------------------------------------------------------------

## 5. Effort, risk, recommended pool, owner questions

| comparator | released source | effort (h) | CPU | risk / incomparability |
|---|---|---|---|---|
| vendoring + manifest + hash test (all) | 3 repos + GCS + npm | 3 | none | low |
| fugu (puffer_ttp + bbr-20220115-1) | Puffer C++ + released TTP | 10-14 (shim headers, CMake with torch's libtorch, yaml-cpp/nlohmann via apt, adapter, parity) | C++ decision ~1-5 ms; simulator cost similar to the Python port | TTP out of its training range on 4 s / 16 Mb/s chunks (likely a weaker Fugu; disclosed); SimTCP is an estimate (simulator only); float32 vs float64 |
| bba (linear_bba) | Puffer C++ | +1 on the Fugu shim | negligible | Puffer variant of BBA, not BBA-0 (Q1) |
| robustmpc, mpc (Puffer) | Puffer C++ | +2 | horizon 10 x 8 formats x 101 buffer states: ms | SSIM objective, not Yin's bitrate QoE (Q2); horizon 10 vs paper 5 |
| dashjs (5.2.1, whole player) | dash.js dist | 12-16 browser; 16-24 more for a Node simulator shim | browser lanes as today | own buffer target and startup; scheduling differs; stall/startup comparability (Q6); no simulator dev evidence unless the shim is built |
| pensieve (released) | Pensieve TF1 model | n/a on our media | n/a | 6-rung model; leaves the pool |

Recommended registered pool for R14 (if the parity tests pass before the freeze): **fugu, bba, robustmpc, mpc** (Puffer
released code, no abandonment, simulator + browser) and **dashjs** (dash.js 5.2.1 defaults, browser; simulator only if the
Node shim passes its parity test). Fallback if dash.js does not pass the browser smoke in time: register the four Puffer arms
only and report dash.js descriptively. Five comparators instead of ten also shrinks the multiplicity burden for T3.

Descriptive (disclosed, never in a primary test): pensieve_puffer (our A2C), ttp_mpc, our bola/mpc/robustmpc re-implementations
(at PREREG9 settings, for continuity with R13), cons_*, dj_*, sb_*, a1_*, fugu ports (`fugu13`, `a1_fugu_bc`), every
comparator + ML-trigger and ablation arm.

Two-day plan: day 1 vendoring, Puffer adapter, pass-through and port-vs-released parity on dev logs, then (after a committed
LEDGER hypothesis) the simulator dev run of r11c vs the four Puffer arms on rp9/trainsel; day 2 the dash.js page, the
measurement-parity smoke and a browser pilot on a burned week (each with its own LEDGER line first).

Questions only the owner can answer:

1. **BBA:** Puffer's `linear_bba` (released, Puffer authors), Pensieve's `test/bb.py` (released, simulator script, 6 rungs), or
   BBA-0 from the paper (no released code, so descriptive only under rule 4)? Recommendation: Puffer `linear_bba`.
2. **MPC/RobustMPC:** is Puffer's `mpc`/`robust_mpc` (released, runnable, SSIM objective) acceptable as "the authors' released
   implementation"? The Pensieve-repo MPC cannot run on our media without code changes. If not acceptable, MPC/RobustMPC
   leave the registered pool.
3. **Fugu model:** which released TTP (proposed `bbr-20220115-1`, complete, trained right after the period our port used;
   the last model `bbr-20221014-1` is incomplete)? Or the NSDI paper's `fcc-bbr` / `0101-0115-bbr`?
4. **Fugu's TCP_INFO:** accept SimTCP's estimate in the simulator (harness-level, disclosed) and the server's real TCP_INFO in
   the browser? (Fugu without TCP_INFO would be `puffer_ttp_no_tcp_info`, which needs its own 17-input model, not published.)
5. **Fugu out of range:** accept the released Fugu on 4 s / 16 Mb/s chunks as is (disclosed), rather than any re-training
   (which would make it ours)?
6. **dash.js in the player:** whole dash.js player at its defaults (buffer target 18 s / 30 s at top quality, its own startup,
   its own scheduling), or dash.js with the harness's 15 s cap and 6 s startup set through its documented settings
   (harness-level, but non-default settings)? The first is "as released", the second keeps stalls comparable.
7. **dash.js version:** 5.2.1 (latest stable) or 4.7.4 (the version our earlier transcription and audit used)?
8. **Which dash.js arms:** only the default (dynamic) player, or also BOLA-only / Throughput-only via dash.js's documented rule
   switches (non-default settings, so "dash.js configured", not "default")?
9. **Puffer-family abandonment:** confirm "none" (their published behaviour), which removes A1 from Fugu/BBA/MPC.
10. **Pensieve:** confirm it leaves the registered pool (the released model is for a 6-rung 300-4300 kb/s video), rather than
    moving the whole study to Pensieve's media (would require re-training the ML).
11. **Harness rules shared by all arms:** keep chunk 0 forced to rung 0 and the decide-then-idle timing as harness-level, or let
    each comparator decide chunk 0 (Puffer's `is_init_`) and schedule as released? Remove StartupLowest from every
    comparator (it is a decision change).
12. **Shim headers:** accept that Puffer's media-server classes (`WebSocketClient`, `Channel`) are replaced by I/O-only shim
    headers while the ABR `.cc`/`.hh` files stay byte-identical?
13. **Continuity:** keep R13's re-implemented pool as a descriptive block so that R14 numbers can be compared with R13?

---------------------------------------------------------------------------------------------------------------------------

## 6. Code changes for the implementer (Sonnet), in order

All new files; nothing locked is edited (check `lock_rp10/s11/r13 check` before and after).

1. `third_party/manifest14.json` (from `comparator_defaults14.draft.json["vendor"]`) and `pipeline/r14/vendor14.py`:
   `fetch(manifest)` downloads each file from `raw.githubusercontent.com/<repo>/<commit>/<path>`, the npm tarball
   (`registry.npmjs.org/dashjs/-/dashjs-5.2.1.tgz`, check `dist.integrity`), and the TTP tarball from
   `storage.googleapis.com/puffer-models/puffer-ttp/<name>`; writes them under `third_party/<repo>@<commit>/<path>`;
   `verify()` recomputes sha256. Commands (to run only after the owner's yes):
   `python pipeline/r14/vendor14.py fetch && python pipeline/r14/vendor14.py verify`.
2. `pipeline/r14/test_vendor14.py`: fails on any missing/extra/changed vendored file (local sha256), and an optional
   `--online` mode that re-downloads from upstream and compares bytes.
3. `third_party/puffer_shim/` (headers `ws_client.hh`, `channel.hh`, `media_formats.hh`, `yaml.hh`, `filesystem.hh`) and
   `third_party/puffer_shim/adapter.cc` + `CMakeLists.txt` (Torch from `python -c 'import torch;print(torch.utils.cmake_prefix_path)'`,
   yaml-cpp, nlohmann-json): builds `puffer_adapter` from the vendored `.cc` files unchanged. apt: `libyaml-cpp-dev`,
   `nlohmann-json3-dev` (add to `pipeline/rp14_machine_setup.sh`).
4. `pipeline/r14/released14.py`: `class PufferArm` (Policy protocol: `reset`, `decide(state)`, `ack(...)`) talking to
   `puffer_adapter`; `build_released(name)` reading only `comparator_defaults14.json`; no fetch rule (no abandonment);
   `observation_from_state(state, sim)` / `observation_from_browser(download, tcp)` (unit conversion only).
5. `pipeline/comparator14.py` / gate: `claim14.comparators()` returns the registered names from the defaults table;
   `gate_r14.pool_specs()` (`pipeline/gate_r14.py:362`) builds through `released14.build_released`; the gate refuses a pool whose
   table or manifest hashes differ from the lock.
6. `realplayer14/control.py`: `make_policy(name)` for a registered comparator returns `released14.build_released(name)`; the
   decider passes `last` + server TCP_INFO to `ack`; rule for these arms is `null` (no A1). `_specs()`/`FALLBACK_COMPARATORS`
   (`control.py:39-84`) move to the defaults table.
7. `realplayer14/player_dashjs.html` + MPD generator `realplayer14/mpd14.py` + harness switch (`harness.py` run_session picks
   the page by arm); `realplayer14/tests/test_dashjs_page.py` (MPD validity, log schema equals player.html's).
8. Tests: `pipeline/r14/test_released14.py` (pass-through, parity replay harness on fixtures, prohibited-wrapper check: no
   StartupLowest/SendTimeBuffer/fetch_rule on registered arms), `test_defaults14.py` (every parameter has value, source, class;
   each `published_default` value is found at its cited line in the vendored file).
9. `from_findings14.arms_def`: add the released arms, keep the old ones labelled `desc_*`.
10. PREREG_R14 pool section text (draft only) from section 5 above, after the owner's answers.

Draft LEDGER hypothesis lines are not written here: the first runs (parity replay, simulator dev run) are T2's next step and
need the coordinator's committed lines first.

---------------------------------------------------------------------------------------------------------------------------

## 7. Owner's 20:34Z addendum: simulator-only margins, freeze Tue 4 Nov 08:00 UTC

Binding changes: margins are measured in the SIMULATOR only (rp9 + the burned RP13 week, 5 ML seeds, runner slices as in D3),
discounted by T3's browser-vs-simulator shrinkage from RP13's burned rows; no browser pilot; the browser only needs a 20-window
smoke of the new comparator code on a burned week with one worker. So the simulator adapter is the critical path.

### 7.1 Feasibility ranking (now ~20:40Z Mon -> 08:00Z Tue = ~11 h)

| rank | comparator | released code | simulator path | in the registered pool by 08:00? |
|---|---|---|---|---|
| 1 | bba (Puffer `linear_bba`) | yes, runnable unmodified | shim + adapter, no libtorch | **yes** (high) |
| 2 | robustmpc (Puffer `robust_mpc`) | yes | same build | **yes** (high), if Q2 is answered "Puffer's counts" |
| 3 | mpc (Puffer `mpc`) | yes | same build (abr_name switch) | **yes** (high), same condition |
| 4 | fugu (Puffer `puffer_ttp` + released TTP) | yes | needs libtorch from the torch wheel (CXX11 ABI flags) + model tarball | **likely** (medium); fallback: if the build fails by ~03:00Z, Fugu leaves the registered pool (no substitute: our port stays descriptive) |
| 5 | dashjs (5.2.1 defaults) | yes | Node shim with the REAL AbrController, ThroughputController/Model, Settings, rules; fakes only for metrics/stream/playback objects; 16-24 h | **no** (cannot have simulator margins in time); descriptive later, or the freeze moves (Q14) |
| - | pensieve (released) | yes, but 6-rung model | not runnable on our media | **no** (leaves the pool, section 2.5) |

### 7.2 Minimal browser adapter

The Puffer arms are decided on the host, so the existing loop works: `decider.py` -> `control.make_policy(name)` returns
`released14.build_released(name)`; `MeasuredSession.record` forwards the last download (bytes, fetch_s, final_s, ttfb) plus the
server TCP_INFO to `ack`. One page change is unavoidable: `player.html:156` applies A1 to every non-ML arm
(`d.rule === "ml" ? ... : (r > 0 ? "a1" : null)`); add a rule value `"none"` that maps to `null` (no abandonment), returned by
the decider for Puffer arms. Smoke: 20 RP9-week (or RP13-week) windows x 4 arms on one worker, acceptance = every window
completes, decided == played rung for every segment, zero abandonments on Puffer arms, the decider's per-decision latency below
100 ms (logged by `RP14_CHECKLOG`). No dash.js page before the freeze.

### 7.3 Ordered implementation plan (hours are wall-clock for one Sonnet implementer; CPU-heavy steps nice 19, <= 2 at once)

| # | UTC (target) | h | step | done when |
|---|---|---|---|---|
| 0 | 20:45-21:00 | 0.25 | owner answers Q1, Q2, Q3, Q9, Q11, Q12 (defaults in brackets are used if no answer: Puffer linear_bba; Puffer mpc/robust_mpc; `bbr-20220115-1`; no abandonment; chunk 0 forced to rung 0 for all, StartupLowest removed; shim headers OK) | answers in DECISIONS |
| 1 | 21:00-21:45 | 0.75 | `vendor14.py fetch/verify`, `third_party/manifest14.json`, `test_vendor14.py`; apt `libyaml-cpp-dev nlohmann-json3-dev` | hash test passes; flipping one byte fails it |
| 2 | 21:45-23:15 | 1.5 | Puffer shim headers + `adapter.cc` + CMake; build `linear_bba`, `mpc`, `robust_mpc` first, then `puffer_ttp` with torch's libtorch | `puffer_adapter --selftest` decides on a canned observation for all four |
| 3 | 23:15-00:15 | 1.0 | `released14.py` (PufferArm, build_released, observation_from_state, SimTCP binding for Fugu) + `comparator_defaults14.json` (from the draft, owner answers applied) + `test_defaults14.py` + pass-through test | tests pass |
| 4 | 00:15-01:00 | 0.75 | parity replay (port vs released) on 200 rp9 windows: BBA (expect 0), Fugu (released weights in both); coordinator commits the LEDGER hypothesis line BEFORE (draft below) | disagreement counts written; not an acceptance gate for the pool |
| 5 | 01:00-01:30 | 0.5 | wire into `from_findings14.arms_def` / a new `exp_released14.py play/score` (D3-style slices, resumable), `claim14.comparators()` from the table, `gate_r14.pool_specs` via `build_released`; LEDGER hypothesis for the margin run committed by the coordinator | dry run on 5 windows |
| 6 | 01:30-05:30 | 4.0 (CPU) | simulator margin run: r11c 5 seeds vs bba, mpc, robustmpc, fugu on rp9 (3000) + RP13 week (its windows), as runner slices; Fugu C++ ~ms per decision, so ~4 arms x 2 splits fits on 3-4 runners | rows + score with the R14 primary design |
| 7 | 02:00-03:00 (parallel to 6) | 1.0 | `control.py`/`decider.py` binding + `player.html` rule "none" + `realplayer14/tests` update | tests pass |
| 8 | 03:00-04:00 (parallel) | 1.0 | browser smoke, 20 windows x 4 arms, one worker, burned week (LEDGER line first) | acceptance of 7.2 |
| 9 | 05:30-07:00 | 1.5 | T3 applies the shrinkage, sets n and margins; PREREG_R14 pool section; lock covers `third_party/**`, the adapter binary's build recipe and the defaults table | prereg14_check passes |
| 10 | 07:00-08:00 | 1.0 | gate self-test, lock checks, owner review | freeze-ready |

Slack: ~1 h. Critical path: steps 1-6. Decision point 03:00Z: if `puffer_ttp` is not built and parity-checked, Fugu is
dropped from the registered pool (disclosed) and the margin run proceeds with three arms.

### 7.4 Draft LEDGER hypothesis lines (for the coordinator to commit before each run; not committed by T2)

- R14F-dev-pool-parity: "run: pipeline/r14/released14.py parity --split rp9 --n 200 (released puffer_adapter vs the fugu13/LinearBBA
  ports, released TTP weights in both; development data). Acceptance: none (descriptive); reported: disagreements per 1000
  decisions per arm, with every Fugu disagreement's Q-value gap. The released binary is the registered arm whatever the count."
- R14F-dev-released-margins: "run: exp_released14.py play+score on rp9 (3000) and the burned RP13 week, r11c 5 seeds vs the
  released bba, mpc, robustmpc, fugu (no abandonment for them), physics v5, R14 primary design (claim14, seed i%5 unit).
  Acceptance: none (margins for T3's power analysis); reported per comparator and metric: mean diff, CI, p in the registered
  unit. Nothing here selects any comparator parameter (all come from the committed defaults table)."
- R14F-smoke-released: "run: realplayer14 pilot, one worker, 20 burned-week windows x {bba, mpc, robustmpc, fugu}. Acceptance:
  every window completes; decided == played for every segment; 0 abandonments on these arms; decider latency < 100 ms."

### 7.5 Added owner question

14. **dash.js in R14:** with simulator-only margins and the 08:00Z freeze, dash.js (BOLA/Throughput/Dynamic +
    AbandonRequestsRule) cannot be in the registered pool. Accept an R14 pool of the Puffer-released arms only (dash.js
    descriptive or absent), or move the freeze by about one day to build and parity-test the Node shim?
