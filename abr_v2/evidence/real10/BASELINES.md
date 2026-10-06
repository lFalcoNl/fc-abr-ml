# Real-world competitors and their parameters (fixed before any real-scenario scoring)

Every competitor runs with its published default. The only adaptation rule: a buffer threshold given
for a different buffer size keeps its SHARE of the buffer, applied to this testbed's 15 s buffer.
Ladder: 200, 400, 800, 1500, 3000, 6000, 10000, 16000 kbit/s, 4.004 s segments, startup at 6 s.

| name in reports | algorithm | source | parameters |
|---|---|---|---|
| dashjs_throughput | dash.js ThroughputRule | dash.js reference player; Spiteri, Sitaraman, Sparacio, ACM MMSys 2018 | harmonic mean of the last 5 segment throughputs, safety factor 0.9 (`classics.EWMAPolicy`) |
| bola | BOLA with the dash.js throughput safeguard | Spiteri, Urgaonkar, Sitaraman, IEEE INFOCOM 2016 | buffer target 12 s (the dash.js default stableBufferTime); log utility; capped by 0.9 x the harmonic-mean throughput (`classics.BOLAPolicy`) |
| dashjs_dynamic | dash.js DYNAMIC (the dash.js default) | Spiteri et al., MMSys 2018 | ThroughputRule until the buffer reaches 10 s, then BOLA until it falls below 5 s (published thresholds, inside the 15 s buffer unchanged) |
| bba0 | BBA-0 | Huang, Johnson, Mullen, McKeown, Watson, ACM SIGCOMM 2014 | reservoir 90/240 and cushion 126/240 of the buffer: 5.625 s and 7.875 s; the paper's rate-crossing rule |
| hlsjs | hls.js default ABR (EwmaBandWidthEstimator) | hls.js | fast and slow EWMA half-lives 3 s and 9 s (abrEwmaFastVoD, abrEwmaSlowVoD), estimate = min, abrBandWidthFactor 0.95, abrBandWidthUpFactor 0.7, default estimate 500 kbit/s |
| festive | FESTIVE | Jiang, Sekar, Zhang, ACM CoNEXT 2012 | harmonic mean of the last 20 throughputs, target 0.85 x estimate, up one level after k segments on level k, stability 2^switches + 12 x efficiency |
| robustmpc | RobustMPC | Yin, Jindal, Sekar, Sinopoli, ACM SIGCOMM 2015 | horizon 5, harmonic-mean forecast divided by (1 + max recent error), rebuffer weight mu = R_max = 16 (`classics.RobustMPCPolicy`) |

Simplifications, stated so a reader can judge them:
* **hls.js:** the full player also caps by the buffer starvation delay. Here only the
  estimator and the two factors are modelled.
* **FESTIVE:** the randomized request scheduling has no effect with one player, so it is omitted.
* **DYNAMIC:** the switch uses the published buffer thresholds only. The dash.js "insufficient
  buffer" and "abandon request" rules are not modelled, and none of the other controllers abandon
  requests either.

Not competitors: the repository's older controllers (fcabr_safe) and learned academic controllers
(Pensieve). Only the proposed controller is learned.
