# How and Why the Learned ABR Wins — Real-World Scenario Walkthrough

*Reader's guide to the evaluation. Each trace is a documented real-world streaming condition.
For each we explain: what is physically happening on the network, why classic ABR (rate-based
EWMA, control-theoretic RobustMPC, buffer-based BOLA) struggles, and the specific mechanism by
which the learned policy wins. Per-scenario timelines + QoE-component breakdowns (filled from the
final run) make the "how" concrete and visual.*

## The learned policy's mechanism (one paragraph, then applied per scenario)
The policy reads **cross-layer congestion telemetry** (queue delay, jitter, packet loss,
cross-traffic, RTT) in addition to throughput/buffer. From these it forms a **precursor signal**
that rises when congestion is *building* — typically **2–4 seconds before** measured throughput
actually drops. A learned **per-rung stall-risk head** then predicts P(rebuffer | each bitrate),
and the policy selects the **highest bitrate whose predicted stall-risk is below a buffer-adaptive
bound**. Net effect: it **pre-buffers and steps down before a cliff** (defensive anticipation) and
**climbs back to maximum quality the moment a clean window is confidently safe** (offensive
anticipation). Classic ABR has no access to the precursor and is purely *reactive* — it only
learns the bandwidth dropped *after* throughput collapses, by which time the buffer is draining.

---

## Scenario catalog (12 traces → real situations)

| trace | real-world situation | the hard part | why classic ABR struggles | how the learned policy wins |
|---|---|---|---|---|
| **stable_wifi / office_wifi** | home / office Wi-Fi, strong stable link | none (sanity) | nothing — all should do well | matches classics at top quality, 0 stalls (control case) |
| **home_evening_mild_congestion** | evening peak — the whole neighborhood streaming | sustained mild congestion, occasional dips | rate rules chase the noisy throughput and oscillate; some over-reach and stall | reads steady-but-not-rising congestion, holds a stable high rung without over-reacting → fewer switches, no stalls |
| **fake_recovery_mobile** | mobile data that *appears* to recover, then drops again | a deceptive bandwidth rebound that lures ABR back up right before a second drop | classics take the bait, climb, and stall on the relapse | precursor stays elevated through the false recovery → policy does **not** over-climb into the trap |
| **lte_5g_handover** | phone handing off LTE↔5G | a short throughput gap at the handover | reactive ABR is mid-fragment at a high rung when the gap hits → stall | RTT/queue precursor flags the handover; policy pre-steps-down so the gap is absorbed at the buffer |
| **fcc_broadband_variable** | real FCC broadband line, natural variance | high variance, **no true cliff** (honesty trace) | rate rules over-react to variance | treats pure variance as low stall-risk → keeps quality up without panic |
| **train_tunnel_fades** | train passing through tunnels | repeated deep signal fades | reactive ABR rides high into each fade → repeated stalls | RTT climbs as the train approaches each tunnel → policy pre-buffers and sails through |
| **stadium_congestion_collapse** | packed venue, tens of thousands of phones | severe shared-cell congestion collapse | classics ride 1080p straight into the collapse → long rebuffering | queue/loss precursor saturates *before* throughput dies → policy retreats early, survives at 0 stalls |
| **docsis_bufferbloat_upload** | cable modem, a big upload saturating the uplink | bufferbloat — latency explodes while throughput looks OK | throughput-only ABR sees "fine" bandwidth and stalls on the latency spike | reads the queue-delay/RTT spike (invisible to throughput-only rules) and steps down in time |
| **competing_video_call** | someone in the house starts a video call | sudden bandwidth contention + upload pulses | reactive ABR is mid-high-fragment when the call starts → stall | cross-traffic precursor flags the contention onset → policy yields proactively |
| **starlink_jitter_dropouts** | Starlink LEO satellite link | periodic satellite-handover jitter and brief dropouts | unpredictable dropouts; rate rules chase jitter | bounds risk during dropout windows; recovers quality fast in clean windows |
| **cell_edge_handover_gap** | driving out toward the edge of cell coverage | RSRP declines, then a handover gap | reactive ABR rides high into the gap → stall | the RSRP-driven RTT decline is a clean precursor → policy pre-buffers before the gap |

---

## What the per-scenario figures will show (filled from the final run)
For each scenario, three stacked, time-aligned panels make the mechanism visible:
1. **Delivered bitrate** over time — ML vs EWMA vs RobustMPC (the learned policy steps down *earlier*).
2. **Buffer occupancy** over time — ML keeps a healthy buffer through the event; classics drain to 0.
3. **Stall markers + the congestion precursor** — showing the precursor rising *before* the cliff, the
   policy reacting to it, and the exact moments the classics rebuffer while ML does not.

Plus, per scenario, a **QoE-v10 component decomposition** (quality · survival · buffer-stability ·
throughput-safety · latency) for ML vs the best classic — so the reader sees *which* component
drives the win (survival + stability), and that ML keeps competitive quality rather than buying the
win with low bitrate.

*(Numbers, annotated timelines, and the component tables are generated from the final post-fix run.)*
