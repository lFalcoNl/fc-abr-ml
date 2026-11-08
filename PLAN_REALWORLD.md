# Plan: a real-world, fair, significant win for the ML (draft for the owner, 2026-11-03)

Goal: show, in a test that industry and reviewers accept as real-world and fair, that our ML streams video significantly better than the strongest real comparators. A win counts only if it is pre-registered and measured once on never-read data.

## 1. Test setup: how it works in the real world

| Element | Choice | Why |
|---|---|---|
| Player | **dash.js, unmodified** (pinned official release), in Chromium | DASH-IF reference player; open source; the player real services build on. One player for every arm, so only the bitrate logic differs. |
| How the ML plugs in | dash.js's **official custom ABR-rule API** (bitrate rule + abandonment rule); the ML runs **in the browser** (ONNX Runtime Web), as it would ship | No edits to dash.js; no lab-only side service for the ML. We built this path once (v2.2 browser port, commit 01befe6). |
| Network | Real recorded throughput traces (Puffer real-user sessions; never-read week for the test), replayed with mahimahi | The accepted professional lab standard (trace-driven, real player, real browser), disclosed as such. |
| Video | Our existing real content and ladder (8 rungs) | Already validated; changing it costs days. |
| Metrics | See section 2b: every metric from a trusted, citable source | No home-made metric decides anything. |

## 2. The 4 comparators: one per approach, no overlap (owner, 2026-11-03)

| Family | Comparator | How it decides | Source | How it runs |
|---|---|---|---|---|
| Throughput-based | **dash.js ThroughputRule** | bitrate from measured network speed | dash.js, pinned | native in the player |
| Buffer-based | **dash.js BOLA** | bitrate from buffer level (Lyapunov optimisation); production form of buffer-based ABR | dash.js, pinned | native in the player |
| Model-predictive | **RobustMPC** | plans several segments ahead from a cautious throughput forecast | Puffer released code, pin 7694567 (vendored, upstream-diff test, C++ I/O-only shim) | through a dash.js custom rule that only passes inputs and outputs |
| Learned | **Fugu** | MPC driven by a neural transmission-time predictor trained on real users (Puffer real-user trial) | Puffer released code + released TTP model bbr-20220115-1 | same as RobustMPC |

Dropped to avoid overlap: dash.js Dynamic (it only switches between ThroughputRule and BOLA, both included), BBA (buffer-based like BOLA; BOLA is the production form), plain MPC (RobustMPC is its robust form). Not available unmodified: Pensieve (released model built for a 6-rung ladder).

Each comparator keeps its own published defaults, including its own abandonment behaviour (dash.js rules: dash.js's AbandonRequestsRule; Puffer's algorithms: none). No tuning on our data. Our earlier ports (RP13's pool) are not used: parity against Puffer's released code showed our MPC and RobustMPC ports disagreed on 41% and 51% of decisions.

Fairness controls: identical video, traces and player for all arms; paired design (every window played by every arm); arm order randomised per window; comparator code pinned with a manifest of upstream URL, commit and sha256 per file plus a test that fails on any difference; the adapter only passes data and never changes a decision.

## 2b. Metrics from trusted sources (owner, 2026-11-03)

| Metric | Trusted source | How it is computed here |
|---|---|---|
| Perceptual quality: **VMAF** | Netflix libvmaf (official release, pinned), model vmaf_v0.6.1 | Precomputed once per segment and rung against the source with ffmpeg + libvmaf; per-session mean over the segments actually played; files and hashes committed |
| Overall QoE score: **ITU-T P.1203 MOS** | ITU-T Rec. P.1203 reference implementation (itu-p1203, pinned) | Real inputs: actual codec, frame rate, resolution, delivered bitrate, stall events; 1080p display; audio stated explicitly |
| Rebuffering: **rebuffer ratio, stall count, stall time** | CTA-2066 (CTA/WAVE "Streaming Quality of Experience Events, Properties and Metrics") | From dash.js's public playback events (no player modification) |
| **Startup time** | CTA-2066 | From dash.js events: play request to first frame |
| **Delivered bitrate, switches** | CTA-2066 | Delivered bytes / media duration (not nominal rung rates); count and size of switches |
| Composite QoE (literature) | Yin et al., SIGCOMM 2015 (the linear QoE used by MPC, Pensieve, Puffer) | Published formula and weights; also a variant with VMAF as the quality term |

Each metric's source, version and formula are fixed in the pre-registration. SSIM is secondary only (for continuity with earlier results).

## 2c. Models per workstream (owner, token-optimal)

| Workstream | Model |
|---|---|
| W1 dash.js harness | Sonnet 5.5 session (fresh, from the Fable handoff) |
| W2 trusted metrics | Sonnet 5.5 session; Haiku for batch jobs |
| W3 stronger ML | Opus 5.5 session (ex-T1), Sonnet subagents for code |
| W4 power analysis + pre-registration | Opus 5.5, short session |
| Workers, runners, checks | Haiku 5.5 |
| Verification | one Sonnet verifier; Opus only for freeze-deciding items |

## 3. Making the ML stronger (development data only, before the freeze)

Each step has its acceptance rule committed in the LEDGER before it runs; anything that fails stays out.

1. **Real-browser calibration (T1, running now).** Retrain or recalibrate the abandonment trigger and the throughput predictor on RP13's burned real-browser logs (4900 windows x 7 policies, per-second). Fixes the known weakness: the trigger fires about 2x as often in the browser as in the simulator.
2. **Optimise what is measured.** Precompute VMAF for every segment and rung; switch the planner's quality term from bitrate utility to VMAF, so the ML aims at perceived quality, the metric where it is weakest today.
3. **Uncertainty-aware planning.** Quantile (probabilistic) throughput prediction, with the planner hedging against the low quantile only when the buffer is short: fewer stalls without giving up quality when the network is stable.
4. **Validate in the real setup.** Browser pilots in the dash.js harness on burned weeks (rp9 and the RP13 week), against the 4 comparators, 5 seeds.

## 4. How the fair, significant win is shown

- **Pre-registration (frozen before any test data exists):** candidate (frozen model files and hashes), comparators (pinned), metrics, tests, sample size, analysis code, random seeds. Timestamped (git push events; OSF if the owner allows the upload).
- **Primary hypotheses, per comparator (owner, 22:20Z):** H1 composite QoE (Yin et al. 2015) superiority; H2 rebuffer ratio superiority; H3 mean VMAF superiority. 12 tests, Holm-corrected, one-sided alpha 0.05. All other metrics of 2b are secondary: reported for every arm to show each comparator's behaviour, not part of the claim.
- **Sample size:** smallest N giving >= 90% power for every primary hypothesis, from the development browser-pilot margins; capped at 6000 windows (about 6-8 h on 50 machines: coordinator plus 49 workers).
- **Data:** a never-read Puffer week, drawn with a seed committed before the draw.
- **Analysis:** one look; paired, recording-clustered bootstrap; all secondary metrics and ablations reported (planner-only and trigger-only contributions, comparators given the ML's trigger), plus every earlier result (RP10 pass, RP13 fail). Nothing re-run, nothing re-chosen after the look.
- **Reproducibility:** code, traces, manifests and model files released with the paper.

## 5. Timeline (estimate, UTC+2)

| Phase | Work | Duration |
|---|---|---|
| A | dash.js harness: unmodified player, custom-rule bridge, ONNX ML in the browser, decision services for RobustMPC/Fugu, VMAF precompute, parity tests | about 2 days |
| B | ML improvements 1-3 on dev data (parallel with A), then 4 (browser pilots) | about 2 days, overlapping A |
| C | Power analysis, pre-registration, freeze and draw (owner pre-approved) | half a day |
| D | Browser test on 50 machines | 6-8 h |
| E | Analysis, report, paper tables | half a day |

Result in about 4-5 days. What decides it: the dash.js bridge for the decision services (A) and whether the ML improvements pass their gates (B). Usage limits add delays; work is checkpointed so nothing is lost.

## 6. What happens to the current R14

R14 as designed (Puffer code inside our own minimal player) is a lab test the owner does not want as the final word. Proposal: stop R14 before its freeze, so its never-read week is not spent, and redirect its work: T1 (trigger calibration) and the Puffer vendoring (Fugu, RobustMPC) carry straight into this plan.

## 7. What cannot be promised

That the ML wins. The registered test decides, and it is reported whatever it shows. This plan makes a real win likely if the ML is genuinely better, and makes the result credible either way.
