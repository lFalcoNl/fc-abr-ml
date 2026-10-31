# R13 design note: the comparator pool, a real Fugu, and the metric set

Written 2026-10-31, before any R13 week is drawn. Research step R13 (`LEDGER.jsonl` R13-*) replaces the Fugu
approximations of PREREG4-RP10 with a port of Puffer's own Fugu, completes the pool with BBA, adds Puffer's
SSIM-based metrics and ITU-T P.1203, and then registers the claim anew. Sections 1-3 were written before the
development check; section 4 (the primary test list) is fixed before any sealed data are read.

## 1. The comparator pool

**Fugu** (Yan et al., NSDI 2020) is in because it is the strongest published learned ABR measured in the wild:
Puffer's randomized trial ran it against MPC, RobustMPC, Pensieve and BBA on real users and it won on stalls and
SSIM. Until now the study compared against TTP-MPC and TTP-MPC6, our own approximations (one MLP for all steps,
log-spaced bins, no TCP statistics, this study's QoE as the objective). A reviewer expects the real one, so R13 ports
Puffer's code (section 2), and **TTP-MPC and TTP-MPC6 leave the pool**: they were stand-ins for Fugu, and the
owner's LEDGER decision of 2026-10-30 had already dropped TTP-MPC6 as a near-duplicate.
**BOLA** stays as dash.js runs it (`abr.policy.classics.BOLAPolicy`: BOLA's Lyapunov rule in segments with dash.js's
throughput safeguard, buffer target frozen in PREREG8 on development data), because it is the default rule of the reference DASH player and the most
used buffer-based algorithm. **MPC** and **RobustMPC** (Yin et al., SIGCOMM 2015) stay at PREREG9's frozen settings
(`mpc8`, `robustmpc8`, with the audit's planning fixes A1 and A2) as the canonical control-theoretic rules; they were
both arms of Puffer's trial. **Pensieve-Puffer** stays (the PREREG4 checkpoint trained on Puffer traces): it is the
standard deep-RL baseline and the one Puffer itself deployed. **BBA** enters, as Puffer's `linear_bba.cc` runs it
(Huang et al., SIGCOMM 2014: the smallest chunk below 20% of the 15 s buffer, the largest above 80%, in between the
highest-SSIM chunk under a size that grows linearly with the buffer), because it was Puffer's control arm and is the
classic buffer-only rule; BOLA alone does not represent it. **Excluded:** TTP-MPC and TTP-MPC6 (replaced by Fugu);
the dash.js throughput rule and EWMA (dominated by RobustMPC in every earlier look and not in Puffer's trial);
Oboe, HotDASH, Comyco and other tuned or imitation learners (no released code that runs on this ladder and player
without re-engineering, which would make them our approximations again). Every comparator plays with the player's
standard abandonment rule A1, as in RP10; the ML plays with its own rule.

## 2. Fugu, as Puffer runs it (`abr_v2/src/abr/policy/fugu13.py`)

A port of `src/abr/puffer.cc`, `puffer_ttp.cc` and `src/scripts/ttp.py` from github.com/StanfordSNR/puffer
(commit 7694567, read 2026-10-31).

**a. The TTP.** Five networks, one per horizon step, each 62 -> 64 -> 64 -> 21 with ReLU, in float64, and a
softmax over 21 bins of 0.5 s (bin 0 is [0, 0.25) s, bin 20 is 9.75 s and over). Inputs, in ttp.py's raw units:
- for each of the past 8 chunks, oldest first: delivery_rate / 1500 (packets/s), cwnd, in_flight (packets), min_rtt
  and rtt (s), size / 1500 (packets) and transmission time (s; send to ack); missing past chunks are padded with the
  nearest one, whose size and time are 0 when it is the chunk about to be sent;
- the five TCP fields at the send time of the chunk about to be sent;
- the candidate chunk's size / 1500.
Each input is normalised by its step's training mean and standard deviation.

**b. Training** (`pipeline/puffer13.py`, `pipeline/fugu13_train.py`). Puffer TRAIN's 14 days (2022-01-01..14), the
`video_sent` and `video_acked` CSVs. The earlier parsers kept only size, rtt and delivery_rate, so a new module reads
every field Fugu needs and builds the rows exactly as ttp.py does (a session's first contiguous run of chunks, the
padding rule, five targets per row). A seeded uniform sample of 72,000 rows per step per day gives about 1M rows per
step, Puffer's `CL_MAX_DATA_SIZE`. ttp.py's recipe is kept: cross-entropy, Adam (learning rate 1e-4, weight decay
1e-4), batch 32. Two differences, for 4 CPUs (500 epochs of batch-32 steps would take hours per network): 5% of the
rows is held out, and each network keeps its best held-out epoch, stopping after 10 epochs without improvement or at
120 (the run stopped at 119; best epochs 102-109; held-out cross-entropy 0.355-0.420 for steps 1-5). In the simulator
the predictor under-estimates the largest chunks' download time by about 25% (1.30 s against 1.66 s for chunks over
3000 packets on 60 RP9-week windows) and matches the open bin.

**c. Stochastic MPC.** puffer.cc's value iteration, unchanged:
- horizon 5, a 0.5 s buffer grid up to the 15 s cap, a chunk worth round(4.004 / 0.5) = 8 grid steps;
- the objective is the sum of SSIM (dB) - |SSIM change| - 20 x rebuffer (s), with SSIM's terminal value at the
  last step and no switching term on a session's first chunk;
- a step's distribution comes from its own network; probabilities below 1e-5 are dropped and the last bin takes the
  rest; a format with less than 0.5 probability of arriving within 10 s is banned, and if every format is, the
  smallest is kept with the last bin certain.
Sizes are the next chunks' real ones (the state's `sizes_ahead_kbit`) and SSIM is the table of section 3. One change
follows this study's player, as for every MPC-type comparator (audit finding A1): the planning buffer is the level
at which the download will start, min(buffer, cap - segment), because the player idles with a full buffer until one
more segment fits.

**d. TCP_INFO.** *In the real browser*, the segment server reads `TCP_INFO` from its own socket (`getsockopt`; the
fields as Puffer's `TCPSocket::get_tcp_info`: `tcpi_snd_cwnd`, `unacked - sacked - lost + retrans`, `tcpi_min_rtt`,
`tcpi_rtt`, `tcpi_delivery_rate`) when each segment request arrives, and hands the record to the decider, which runs
on the same host. *In the simulator* there is no TCP stack, so Fugu gets an **estimate** from the trace
(`fugu13.SimTCP`), which we disclose as a limit of the simulator comparison:
- delivery_rate: the trace's capacity at the end of the previous download (TCP's estimate comes from the last
  acknowledged flight);
- rtt: the trace's RTT at the send time; min_rtt: the session's smallest trace RTT up to then;
- cwnd: the bandwidth-delay product (delivery_rate x min_rtt) times the median ratio of cwnd to that product in
  Puffer TRAIN, at least 10 packets;
- in_flight: cwnd times the median ratio of in_flight to cwnd in Puffer TRAIN.
The two ratios are in `p13/tcp_stats.json`. The estimate is smoother than a real TCP's, and its delivery rate is
read from the trace rather than measured, so it can only flatter Fugu's predictor in the simulator.

**e. Startup.** Fugu decides from the second chunk on (the first is the lowest rung for every controller, physics
v4). Its startup rule was chosen on development data, as for every other comparator (finding A3): "lowest until
playback starts" (linear QoE 4.56 against 4.36 for its own choice, 30 RP9-week windows).

**f. In the real browser** a request abandoned under rule A1 closes its connection, so the refetch's TCP_INFO is a
fresh connection's (cwnd 10, no delivery-rate sample); Puffer's server keeps one WebSocket connection and never
abandons. This is our transport's real state and is disclosed.

## 3. SSIM for this ladder (`pipeline/ssim13.py`)

The browser's media (`realplayer/media`) is a decode-light stand-in: a synthetic 320x180 clip whose encoder bitrate is
capped at 500 kbit/s and padded to the ladder's exact sizes, so the bytes on the wire are right but the picture is the
same from rung 3 up. Its SSIM would say that 1.5 and 16 Mb/s look alike, which would make an SSIM-driven controller
(Fugu, BBA's tie-break, the SSIM metrics) meaningless. The SSIM table is therefore measured on what these bitrates buy
on real footage:
- **Source:** 240.24 s (60 segments of 4.004 s) of 1080p camera video under CC BY 4.0 (github.com/intel-iot-devkit/
  sample-videos: `classroom`, `worker-zone-detection`, `bolt-multi-size-detection`, `driver-action-recognition` from
  60 s), at 29.97 fps, stored losslessly.
- **Encodes:** one per rung with libx264, preset medium, two-pass ABR at the rung's nominal bitrate, a keyframe every
  segment, at the resolution such a ladder uses (180p, 270p, 360p, 540p, 720p, then 1080p for 6, 10 and 16 Mb/s).
- **SSIM:** per frame, ffmpeg's `ssim` (all planes), of the encode scaled to 1080p against the source, as Puffer
  scores every format against its source. A segment's SSIM is the mean of its frames; dB = -10 log10(1 - SSIM),
  clamped to [0, 60] as Puffer's `ssim_db`.
The same table serves Fugu, BBA and the metrics, in the simulator and the browser. It is one content; the real
segment sizes come from the study's earlier VBR encode, not from these encodes, so size and SSIM are not one encode's.

## 4. Metrics and the primary test list (fixed 2026-10-31, before any R13 week is drawn)

**Primary** (`claim13.py`; every test against every comparator; intersection-union):
- superiority on linear QoE, rebuffer time, rebuffer ratio, stall count, longest stall, stalled share (Part B's six)
  and the ITU-T P.1203 score (`p1203`, mode 0 MOS, already computed for every session);
- non-inferiority on startup (margin max(10% of the comparator's mean, 0.25 s)), bitrate (2% of its mean) and mean
  SSIM (`ssim_db`, margin 0.2 dB).

**Secondary, reported in full but not decisive:** Puffer's SSIM-based QoE (`ssim_qoe`: per chunk SSIM dB - |SSIM
change| - 20 x rebuffer s, which is Fugu's own objective) and SSIM variation (`ssim_var_db`). Stall time is the primary
rebuffer time and ratio.

**Why SSIM-QoE is secondary, disclosed.** The list was fixed after the development check (LEDGER R13-dev1,
R13-ssimobj) and approved by machine 0 for the owner before any sealed week was drawn. On RP9's week r11c passed every
other test against every comparator but lost SSIM-QoE to Fugu (-0.29, p 1.0) and tied BBA (-0.002). SSIM-QoE is Fugu's
own planning objective: it rewards a flat SSIM across content, which Fugu buys with frequent bitrate changes (linear QoE
4.7 against 13.7, bitrate 10.5 against 14.3 Mb/s). An SSIM-aware ML objective (`abr.policy.rcabr13`) did not reach
Fugu's SSIM-QoE at any weight tried (up to 40), while its linear QoE fell below MPC's from weight 10: the two objectives
conflict, so no controller can be expected to win both. The claim therefore keeps the study's QoE (linear) and the
standardised P.1203 as decisive, makes SSIM a non-inferiority test (the ML must not lose picture quality on average),
and reports SSIM-QoE and SSIM variation in full, including where the ML loses them.
