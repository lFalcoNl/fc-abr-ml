# Hostile reviewer panel on R14 (wf_46868e05-0a6; 117 agents; objections verified by 2 skeptics)

**Must-fix list before freeze, ranked**

**Fatal (each one favours the ML, and a reviewer reading the artifact will find it)**

1. **The ML starts at a better rung than the Puffer arms** (S1, F4, R3). In realdash14/arms.js:19, the ML's first segment is rung 2 and RobustMPC and Fugu start at rung 0. PREREG:47-49 says all three start at rung 0. Segment 0 scores VMAF 16.2 at rung 0 and 66.6 at rung 2, so the head start is worth about 1 VMAF point. That is more than the ML's normal-window lead over Fugu.
   - *Owner:* W1 + coordinator.
   - *Action:*
     - Remove the per-arm initialBitrate override so all 5 arms start at dash.js's default rung 2. The frozen ML does not change.
     - Add a DECISIONS entry that also records the missing 03:03Z approval, and fix PREREG §3.
     - Re-run Puffer parity and power14 on burned rows only, and add a first-segment-rung check to the gate.
     - Register a sensitivity analysis on segments 1..49.
   - *Cost:* about 4 h plus one burned browser recheck.

2. **The scorer credits re-downloads that may never have been shown** (R1, M2, EV4, N5). score_rows.py:82-84 and cta2066.py:48 count the last copy of each segment, whenever it arrived. sim15 credits a copy only if it lands in time. About 40% of replacements arrive after playback reached the segment, and this favours the ML by +0.03 to +0.25 VMAF.
   - *Owner:* analysis/prereg + W1.
   - *Action:*
     - Make the primary rule a time-weighted "copy on screen" rule. The playhead is rebuilt from first_frame and waiting/playing events, and it matches session_end to about 1 ms.
     - Apply it to VMAF, the Yin bitrate term and P.1203.
     - Register two sensitivities that bracket it: last-download, and strict in-time.
     - Re-score the burned rows, report the change per arm, and rehash.
   - *Cost:* 4-6 h.

3. **Only the ML is built around the player's fastSwitch behaviour** (F1, R2, M7, N2, S12, EV3). RobustMPC and Fugu go through a bridge that asks them once per new segment, hides re-download throughput and gives them no abandonment (arms.js:56, 61-86). Only the ML's planner models the re-download bursts. In the simulator with replacement off, RobustMPC's slow-window rebuffer is 0.0056 against the ML's 0.0047.
   - *Owner:* W1 + prereg.
   - *Action:*
     - Register a descriptive replicate with fastSwitchEnabled=false: all 5 arms, the frozen ML unchanged, a fixed 250 slow + 250 normal windows, run in the same look, outside the Holm family, reported whatever it shows.
     - Also report, per arm, the stall seconds inside replacement bursts.
   - *Cost:* about 100 browser-hours (2-3 h on 50 machines).
   - *Disclosure if not run:* "RobustMPC and Fugu run inside dash.js 4.7.4 through a once-per-new-segment bridge with no re-download feedback and no abandonment; only the ML planner models fastSwitch. Without replacement, RobustMPC's slow-window rebuffer (0.0056) is level with the ML's (0.0047)."

4. **The "no comparator better on any secondary" clause is not registered** (S2, EV10, M5). PREREG:125 says secondaries are reported, not claimed. The precheck already had 19 Holm-significant losses, and P.1203 favoured both dash.js arms.
   - *Owner:* coordinator.
   - *Action:* drop the clause and report the full secondary table, losses included.
   - *Cost:* zero.

**Major**

5. **Code and prereg disagree** (R9, R4, S9, S8, R8).
   - *Owner:* analysis/prereg.
   - *Action:*
     - Add redownload_bytes (registered but missing from analysis14.SECONDARY) and total bytes.
     - Fix the family label at analysis14.py:408 to the 14:50Z family.
     - Change PREREG §6 to 0.99 / 12000, and rewrite §7 to the actual SEL → CONF → reserve_fresh path.
     - Settle the conflict between the brief (CONF fails → stop) and DECISIONS:188 (back to the lever loop).
     - Make freeze14 refuse simulator power rows, and refuse effect_scale ≥ 1 for any source.
   - *Cost:* 3 h.

6. **Metric fidelity** (M3, M4, F5/M6).
   - *Owner:* analysis + W1.
   - *Action:*
     - Use the nominal ladder rate as Yin's q.
     - Pre-register a Yin weight sensitivity table that includes mu = mu_s = 6000. On the precheck, the wins over the dash.js arms disappear at that weight (z 0.17 and 1.03).
     - Add SSIM-dB, |ΔSSIM-dB| and Puffer's own objective (coefficients 1 and 20) to the secondary family.
     - Check that the Puffer arms receive the r14 SSIM table, not the p13 one (comparator_defaults14.json:73-77).
   - *Cost:* 3 h.

7. **Population and practical relevance** (EV1, S3, S4, F7, EV9).
   - *Owner:* prereg.
   - *Action:*
     - Put the enriched-sample population in the claim.
     - Show per-stratum and natural-mix estimates in the main table and the abstract.
     - Fix smallest effects of interest from the literature (VMAF 2 points, with 6 points ≈ 1 JND; rebuffer in s/h; Yin in %) as interpretive labels only.
     - Fix the wording rules now.
   - *Cost:* 1 h.

8. **Nothing isolates the learned parts** (N1).
   - *Owner:* W3.
   - *Action:*
     - Run an ablation table on SEL only, never CONF: harmonic-mean forecaster, TTP off, stall nets replaced by a buffer check, abandonment rule A1, and sw15.
     - Commit in advance the title rule that follows from the result.
   - *Cost:* 4-6 h of simulation.

9. **The dash.js default (Dynamic) is missing** (F8, EV5, N4).
   - *Owner:* W1.
   - *Action:* add a dashjs_dynamic arm with abrDynamic set explicitly, as a descriptive arm outside Holm.
   - *Cost:* about +20% browser time.
   - *Disclosure if not added:* name the two rules; never write "dash.js" alone.

10. **Run integrity** (S10, S11, R7, R6, F2).
    - *Owner:* coordinator + W1.
    - *Action:*
      - An incomplete run is void, and analysis14 refuses any N other than the frozen N.
      - Push only metric-free, hashed rows during the run.
      - Deposit the prereg with OpenTimestamps or Zenodo before the seed, and derive the seed from a pre-named drand round.
      - Fetch the media by pinned commit and check it against the repo's VMAF table.
      - Assert tcp_congestion_control=bbr on every session, and remove the apt mahimahi fallback.
    - *Cost:* 3 h.

**Disclose only (no fix possible):**
- All 13 earlier registrations and 22 result events from TEST_LOOKS, with a robustness line at 0.05/14.
- The tuning budget: 42 SEL variants, the rounds, and 89% of SEL/CONF slow windows coming from train6 (in-sample for the nets).
- One film, whose per-segment VMAF the planner reads.
- Fugu runs its released 2022 model, not retrained in situ.
- The switch from dash.js 5.2.1 to 4.7.4 (commit 71a9f839).
- Emulation, not real-world networks: fixed RTT, capacity rebuilt from Puffer chunks, windows of at least 240 s.
- The "parity" result is a determinism check on 4 windows.

**Defensibility verdict**

As designed, the claim is not defensible. Items 1-3 each bias the comparison toward the ML, and item 4 states a claim the prereg did not register. A 12-of-12 pass under the current setup would be read as a harness effect, not as a better algorithm.

After the fixes, the full 12-of-12 is at real risk:
- The best SEL cell is still -0.56 VMAF behind Fugu, and that is with the rung-2 head start that item 1 removes.
- Under mu = 6000 the QoE wins over the dash.js arms vanish.
- The precheck already lost rebuffer ratio to both dash.js arms.

Do not re-select the ML to win back cells; reviewers will treat that as a forking path. If a cell is underpowered after the fixes, narrow the registered family now, before the look, and report whatever comes out.

If it passes, this wording holds up: "Within unmodified dash.js 4.7.4 at its default settings, on recorded Puffer throughput replayed with mahimahi and enriched to 50% constrained windows (natural share ≈5%), a frozen player-aware model-predictive controller with learned predictors was significantly better than dash.js's ThroughputRule and BOLA rules and than Puffer's released RobustMPC and Fugu (run through a once-per-segment bridge) on Yin linear QoE, rebuffer ratio and mean VMAF. This was a pre-registered single look with 12 one-sided Holm-corrected tests." Report the natural-mix effects, which effects clear the smallest effect of interest, and the fastSwitch-off result alongside it.

With that framing and the ablation, ACM MMSys or Computer Networks is realistic. IEEE TMM is not without the ablation.
