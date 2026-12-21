# FC-ABR: video bitrate control on risk-weighted scenarios of a probabilistic forecast

PhD research by **Pavlo Makohon** and **Yaroslav Pyrih**, Department of Information and Communication
Technologies, Lviv Polytechnic National University.

A video player has to choose the bitrate of each segment before it knows the future network
throughput. If the bitrate is too high, playback stalls. If it is too low, the picture suffers.
Algorithms tuned in a simulator often lose their advantage in a real player. FC-ABR is a bitrate
controller for dash.js, and the main result of this repository is that its advantage holds in a real
browser player, under a test plan fixed before the data were drawn.

**Latest paper:** "Video bitrate control based on risk-weighted scenarios of a probabilistic
forecast", prepared for *Electronics and Information Technologies* (Ivan Franko National University of
Lviv). The manuscript and its build scripts are on branch
[`claude/paper-uk-r19`](../../tree/claude/paper-uk-r19), folder `paper_uk/journals/elit/`.

## Results

FC-ABR was compared with four baselines:
- the built-in dash.js rules ThroughputRule and BOLA;
- the planning-based RobustMPC and Fugu, run from the published Puffer code.

Every algorithm played the same video on 6000 trace segments from the Puffer platform. Half of them
were low-throughput networks: the 8 s moving average fell below 1500 kbit/s, or its median was below
6000 kbit/s. Each algorithm ran in Chromium with dash.js 4.7.4 behind the mahimahi network emulator
(30 000 browser sessions in total) and in a simulator.

| | Browser | Simulator |
|---|---|---|
| Primary hypotheses (QoE, stall ratio, picture quality) | 10 of 10 confirmed | 10 of 10 confirmed |
| Non-inferiority checks (startup, stall count, worst-5% VMAF) | 12 of 12 passed | 12 of 12 passed |
| Smallest z-statistic (threshold) | 8.24 (2.81) | 11.42 (4) |

![QoE gain of FC-ABR over each baseline in the browser](docs/readme/chart_qoe_gain.png)

- **QoE.** 7.5–17.1% higher than each baseline in the browser, and 31–62% higher in low-throughput
  networks.
- **Picture quality.** Mean VMAF 2.60–4.03 points higher than ThroughputRule, BOLA and RobustMPC.
- **Fugu and RobustMPC on their own objective.** FC-ABR also scored higher on the Puffer objective,
  which these two algorithms optimise.
- **Decision time.** The median in the browser is 24 ms.

![QoE gain of FC-ABR by network type](docs/readme/chart_qoe_by_network.png)

The gain comes mostly from low-throughput networks. In the natural network mix, where they are 4.0% of
all trace segments, it is much smaller (see [Limits](#limits)).

![Picture quality of FC-ABR above each baseline](docs/readme/chart_vmaf_gain.png)

![Stalls and quality switches per session](docs/readme/chart_sessions.png)

![Share of sessions by total stall time](docs/readme/chart_stall_exposure.png)

In descriptive terms:
- 13.7% of FC-ABR sessions had at least one stall, against 29.3–46.3% for the baselines;
- FC-ABR switched quality 55–70% less often;
- it made far fewer fastSwitch re-downloads;
- stalls longer than 10 s in total were slightly rarer with BOLA (0.7% of sessions) and ThroughputRule
  (1.0%) than with FC-ABR (1.1%).

![Where the QoE advantage comes from](docs/readme/chart_qoe_terms.png)

*QoE advantage split into its four terms, over the 5969 trace segments that all algorithms finished.
Fugu picks a higher bitrate than FC-ABR and pays for it with stalls and quality switches.*

![Mean metrics in low-throughput (a) and other (b) networks](docs/readme/fig4_values.png)

*Fig. 4 of the paper: mean values of the metrics in the browser, (a) low-throughput networks,
(b) other networks; whiskers are 95% confidence intervals.*

### Limits

- **Network mix.** Low-throughput networks are half of the sample but 4.0% of all Puffer trace
  segments. With their natural share, the descriptive QoE gain over the dash.js rules is 0.7–1.1%.
- **Emulation.** The network was emulated from real traces, without packet loss, background traffic
  or variable delay.
- **Content.** One video was used.
- **Scope of the claim.** The advantage is shown for the controller as a whole, not for each
  component.
- **Startup.** The dash.js rules started slightly faster. The difference stayed within the
  pre-registered 0.25 s margin.

## How FC-ABR works

![FC-ABR controller](docs/readme/fig1_controller.png)

1. **Forecaster.** A 28-256-256-180 multilayer perceptron predicts 15 quantiles of throughput for 12
   horizons, from 1 to 48 s. The quantiles are calibrated so that their coverage matches their levels.
2. **Three scenarios.** The P05, P20 and P50 forecasts give pessimistic, cautious and typical
   throughput trajectories. They are weighted 0.5, 0.3 and 0.2, so the pessimistic one counts most.
   Fugu, by contrast, maximises the expected value.
3. **Player model.** The planner simulates each bitrate plan on a model of dash.js. The model covers
   the buffer target, request delays and fastSwitch segment replacement, and it prices the
   re-downloads that fastSwitch causes.
4. **Ramp-up rule.** TCP slow start makes the first throughput estimates too low. After the second
   download the controller checks once whether the channel is fast, and if it is, it raises quality
   earlier.

![One decision of FC-ABR](docs/readme/fig2_decision.png)

## How it was tested

![Verification protocol](docs/readme/fig3_protocol.png)

- **Pre-registration.** The hypotheses, the non-inferiority margins and the decision rule were fixed
  in the code repository before the confirmatory data were drawn at random. Every later step is logged
  in [`DECISIONS.md`](DECISIONS.md).
- **Statistics.** Bootstrap tests with the Holm correction. The criterion required every primary
  hypothesis and every non-inferiority check to pass in both environments.

![All ten primary hypotheses against their thresholds](docs/readme/chart_primary_z.png)

- **Data separation.** Development, tuning and confirmation used different Puffer months. The
  confirmation data were not seen during development.

![Timeline of the development and the confirmatory test](docs/readme/fig5_timeline.png)

## Repository map

| Path | Contents |
|---|---|
| `DECISIONS.md` | Every check, its threshold fixed in advance, and its outcome |
| `pipeline/r19/` | R19 evaluation (the result above) |
| `pipeline/r20/` | R20 work: scoping, development rounds, pilots, freeze review |
| `pipeline/` | Pre-registrations (`PREREG*.md`), lock files, ledgers and reports of earlier rounds |
| `paper_uk/` | Ukrainian article and figure data. The journal version is on `claude/paper-uk-r19` |
| `frontend/`, `backend/`, `ml/` | The earlier HLS.js player, experiment runner and training code |
| `abr_v2/`, `realplayer*/`, `analysis_nistall/` | Simulator, browser harnesses and analysis code used by `pipeline/` |
| `scopus/`, `docs/` | Earlier papers, methodology notes |
| `docs/readme/` | Figures used in this README. `make_charts.py` redraws the charts from `chart_data.json`, which `extract_data.py` builds from the committed result files |

| Branch | Purpose |
|---|---|
| `main` | Decisions, R19/R20 records |
| `archive/full-2026-12-10` | Full repository before the clean-up of 2026-12-10 (working notes, agent prompts, superseded drafts in `_work/`, `archive/`, `audit/`) |
| `claude/paper-uk-r19` | The paper (English manuscript, blind copy, Ukrainian copy) and its build scripts |
| `claude/r20-kit`, `claude/r20-prereg` | R20 confirmatory kit and pre-registration |
| `claude/r20-pensieve` | Pensieve arm (browser and simulator) and its training code |

### Building the paper

```bash
git checkout claude/paper-uk-r19
cd paper_uk/journals/elit
python3 assemble.py && python3 build_elit.py        # English manuscript and blind copy (20 pages)
python3 assemble_uk.py && python3 build_elit_uk.py  # Ukrainian copy
python3 make_upload.py                              # submission set in upload/
```

You need Python 3 with `python-docx` and `pymupdf`, plus pandoc and LibreOffice. The build fails if
the page limit is exceeded.

### Data rules

Confirmation sets stay sealed until a test plan is frozen. Do not open, list or copy paths
containing `reserve_fresh`, `holdout500`, `holdout14b`, `stageB500`, `stageB14`, `windows4_test`,
`stagedata`, `results/stage` or `runs/stage`, or the Puffer months reserved for the next
confirmation. A set that has been read can no longer confirm anything, so ask before using new data.

## Research history

The work went through several controllers. Each stage kept its negative results.

| Period | Controller and setting | Outcome |
|---|---|---|
| Jun to Jul 2026 | Five-head LSTM in an HLS.js player, ONNX inference in the browser, synthetic network scenarios, baselines EWMA, BOLA, RobustMPC | Large gains on synthetic scenarios (paper in the Herald of Khmelnytskyi National University; Scopus-style twins in `scopus/final_versions/`). Seed-disjoint retraining showed the model memorised the scenarios rather than predicted them; recorded as a limits result |
| Jul 2026 | FC-ABR v1: learned policy with a buffer certificate and a conformal throughput predictor | Beat retrained Pensieve in the simulator; in the browser it stalled 18 times less but had lower QoE. First measured sim-to-real gap |
| Oct 2026 | RC-ABR, PREREG4: learned controller, single sealed test on 3000 Puffer windows (simulator) | Passed: higher QoE and fewer stalls than TTP-MPC (Fugu approximation), retrained Pensieve and MPC ([`FINAL_RESULT.md`](FINAL_RESULT.md)). BOLA still stalled less |
| Nov 2026, R14 to R19 | FC-ABR in dash.js on real Puffer traces, browser and simulator, pre-registered confirmatory test | Passed in both environments (the result at the top of this page) |
| Nov 2026 to now, R20 | Search for an improvement over R19: buffer-dependent scenario weights, Pensieve retrained on our ladder, tail guards, forecaster retraining | Buffer-dependent weights gave about +8 to +10% QoE in low-throughput networks, but caused stalls in other networks in two browser pilots, so R19 stays the controller. See [`HANDOFF_R20.md`](HANDOFF_R20.md) |

![R20 candidate against R19 in browser pilot 3](docs/readme/chart_r20_pilot.png)

*Why R19 is still the controller: the R20 candidate gains QoE, but about 5 of 120 sessions in other
networks stalled, against none for R19. The pilot rule, fixed before the pilot, does not allow that.*

![History: PREREG4 sealed simulator test](docs/readme/chart_history_prereg4.png)

## Contact

Pavlo Makohon, Lviv Polytechnic National University, ORCID
[0009-0002-8274-3168](https://orcid.org/0009-0002-8274-3168).
