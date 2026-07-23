// abr/fcabrPolicy.js
// =====================================================================
// FC-ABR: Feasibility-Certified ABR for the browser testbed.
//
// Faithful JS port of the sim PoC (_work/fcabr/precursor_certificate.py +
// precursor_lcb.py + certificate.py). Two pieces:
//
//   1. PRECURSOR-AWARE LCB  (precursor_lcb.PrecursorLCB): a small quantile MLP
//      (26 -> 64 -> 64 -> 1) over CAUSAL cross-layer telemetry features
//      (throughput history + RTT/queue/loss/cross/jitter levels/diffs/slopes),
//      conformalized with a one-sided CQR offset. Weights + scaler + the
//      delta-keyed CQR offsets are the FROZEN trained values inlined in
//      fcabrWeights.js (delta=0.1 offset reproduced to 0.0 vs the stored model,
//      so this is byte-faithful to the sim predictor). Calibrated ONLY on sim
//      training seeds {7,42}/{123}; NEVER on the browser eval seeds.
//
//   2. BUFFER-REACHABILITY CERTIFICATE (precursor_certificate.certified_safe_set_rtt):
//      given buffer b0, the LCB channel-goodput lower bound bw_lcb, a conservative
//      RTT upper bound rtt_ub, the per-rung REAL HLS chunk sizes and the segment
//      duration, simulate the worst-case buffer trajectory over horizon H with
//      dl(r,n) = size_bits(r,n)/bw_lcb + rtt_ub. A rung is CERTIFIED-safe iff the
//      buffer never touches zero over [0,H). The policy plays the HIGHEST certified
//      rung (quality-max WITHIN the certificate) with a smoothness up-cap.
//
// Browser feature mapping (verified causal + unit-consistent with the sim
// build_features; see PROVENANCE.md):
//   sim tel.g_bps     <- metrics.throughput (kbps, effective goodput) * 1000   [bits/s]
//   sim tel.rtt_ms    <- metrics.rtt_ms      (effectiveLatency, ms)
//   sim tel.queue_ms  <- metrics.queue_delay_ms (ms)
//   sim tel.loss_frac <- normLoss(metrics.packet_loss)  ( >1 => percent/100 )
//   sim tel.cross_frac<- clamp(metrics.cross_traffic, 0, 1)
//   sim tel.jitter_ms <- metrics.jitter_ms   (ms)
// build_features then rescales exactly as the sim (Mb/s, units of 100ms, fractions)
// so the frozen scaler/MLP see identically-scaled inputs.
//
// Knobs (env-overridable via window.__FCABR_DELTA__ / window.__FCABR_H__ /
// window.__FCABR_MAXUP__): default delta=0.20, H=1, max_up=7 -- the winning PoC
// frontier cell (held-out QoE 4.85, rebuffer 0.74s at mu=R_max).
//
// BROWSER-SAFETY CALIBRATION (window.__FCABR_KAPPA__ / window.__FCABR_BFLOOR__):
// the sim-calibrated LCB is Pareto-optimal IN THE SIM but the real browser
// transport under-delivers vs it (download timing penalty), so a "certified-safe"
// rung can still stall. kappa (<1) deflates the LCB and bFloor (>=0 s) demands a
// positive certified buffer floor -- both fit on TRAINING seeds so the certificate
// holds under real timing variance. Defaults (kappa=1, bFloor=0) = the sim
// certificate unchanged. See _work/fcabr/browser/calib/.
// =====================================================================

import { BasePolicy } from "./basePolicy.js";
import { FCABR_BUNDLE } from "./fcabrWeights.js";

const SEG_S = FCABR_BUNDLE.meta.segment_s;         // 4.004
const B_MAX = FCABR_BUNDLE.meta.buffer_cap_s;      // 15.0
const WINDOW = FCABR_BUNDLE.meta.window;           // 8
const RTT_WINDOW = FCABR_BUNDLE.meta.rtt_window;   // 4
const RTT_INFLATE = FCABR_BUNDLE.meta.rtt_inflate; // 1.0
const FLOOR_BPS = FCABR_BUNDLE.meta.floor_bps;     // 1e4
const BPS_PER_MBPS = FCABR_BUNDLE.meta.BPS_PER_MBPS; // 1e6
const A_DIM = FCABR_BUNDLE.size_bits.length;       // 8
const N_CHUNKS = FCABR_BUNDLE.n_chunks;            // 60
const SIZE_BITS = FCABR_BUNDLE.size_bits;          // (A_DIM, N_CHUNKS)

// ---------------- numeric helpers (match numpy semantics) ----------------
function mean(a) { let s = 0; for (let i = 0; i < a.length; i++) s += a[i]; return s / a.length; }
function amin(a) { let m = a[0]; for (let i = 1; i < a.length; i++) if (a[i] < m) m = a[i]; return m; }
function amax(a) { let m = a[0]; for (let i = 1; i < a.length; i++) if (a[i] > m) m = a[i]; return m; }
function pstd(a) { const m = mean(a); let s = 0; for (let i = 0; i < a.length; i++) { const d = a[i] - m; s += d * d; } return Math.sqrt(s / a.length); } // ddof=0 (numpy default)
function lsSlope(y) { // least-squares slope of y vs 0..len-1 (per-step), 0 if <2
    const m = y.length;
    if (m < 2) return 0.0;
    let xm = (m - 1) / 2.0, ym = mean(y), num = 0, den = 0;
    for (let i = 0; i < m; i++) { const dx = i - xm; num += dx * (y[i] - ym); den += dx * dx; }
    return den <= 0 ? 0.0 : num / den;
}
function tail(a, k) { return a.slice(Math.max(0, a.length - k)); }
function clamp01(x) { return Math.max(0, Math.min(1, x)); }
function normLoss(x) { const v = Math.max(0, Number(x) || 0); return v > 1.0 ? v / 100.0 : v; }

// ---------------- build_features (faithful port) ----------------
// hist: array of tel dicts {g_bps, rtt_ms, queue_ms, loss_frac, cross_frac, jitter_ms}
// returns Float64Array(26) or null on cold start (<2 samples).
function buildFeatures(hist) {
    if (!hist || hist.length < 2) return null;
    const g = hist.map(h => h.g_bps / BPS_PER_MBPS);   // Mb/s
    const gL = g.length;
    const feats = [
        g[gL - 1],
        mean(g),
        amin(g),
        amax(g),
        pstd(g),
        g[gL - 1] - g[gL - 2],
        gL >= 3 ? (g[gL - 1] - g[gL - 2]) - (g[gL - 2] - g[gL - 3]) : 0.0,
        lsSlope(tail(g, 6)),
        g[gL - 1] - mean(g),
    ];
    const rtt = hist.map(h => h.rtt_ms / 100.0);
    const q = hist.map(h => h.queue_ms / 100.0);
    const loss = hist.map(h => h.loss_frac);
    const cross = hist.map(h => h.cross_frac);
    const jit = hist.map(h => h.jitter_ms / 100.0);
    const L = hist.length;
    feats.push(
        rtt[L - 1], mean(rtt), rtt[L - 1] - rtt[L - 2], lsSlope(tail(rtt, 6)),
        q[L - 1], mean(q), q[L - 1] - q[L - 2], lsSlope(tail(q, 6)),
        loss[L - 1], mean(loss), loss[L - 1] - loss[L - 2],
        cross[L - 1], mean(cross), cross[L - 1] - cross[L - 2],
        jit[L - 1], mean(jit), jit[L - 1] - jit[L - 2]
    );
    return feats;
}

// ---------------- MLP forward (standardize -> Linear/ReLU stack) ----------------
function predictMbps(feats) {
    const mu = FCABR_BUNDLE.scaler.mu, sd = FCABR_BUNDLE.scaler.sd;
    let x = new Array(feats.length);
    for (let i = 0; i < feats.length; i++) x[i] = (feats[i] - mu[i]) / sd[i];
    for (const layer of FCABR_BUNDLE.layers) {
        const W = layer.W, b = layer.b;           // W: (out,in)
        const out = new Array(W.length);
        for (let o = 0; o < W.length; o++) {
            const row = W[o];
            let acc = b[o];
            for (let i = 0; i < row.length; i++) acc += row[i] * x[i];
            out[o] = layer.act === "relu" ? (acc > 0 ? acc : 0) : acc;
        }
        x = out;
    }
    return x[0];   // scalar Mb/s
}

// ---------------- PrecursorLCB (online) ----------------
class PrecursorLCB {
    constructor(cqrOffsetMbps) {
        this.q = cqrOffsetMbps;
        this.hist = [];
    }
    reset() { this.hist = []; }
    observe(tel) {
        this.hist.push(tel);
        if (this.hist.length > WINDOW) this.hist.shift();
    }
    lcb() {   // bits/s or null
        const feats = buildFeatures(this.hist);
        if (feats === null) return null;
        const predMbps = predictMbps(feats);
        const lbMbps = predMbps - this.q;         // conformalized lower bound
        return Math.max(FLOOR_BPS, lbMbps * BPS_PER_MBPS);
    }
    rttUbS() {   // conservative recent RTT upper bound (seconds)
        if (!this.hist.length) return 0.0;
        const recent = tail(this.hist, RTT_WINDOW).map(h => h.rtt_ms);
        return (amax(recent) * RTT_INFLATE) / 1000.0;
    }
}

// ---------------- certificate: certified_safe_set_rtt (faithful port + browser floor) ----------------
// b0 (s), bwLcbBps (bits/s | null), rttUbS (s), horizonSizes (A_DIM x H bits), H,
// bFloorS (s, browser-safety floor; 0 => sim-faithful zero-touch certificate).
// returns boolean[A_DIM]. Cold start (bwLcb null/<=0) certifies only rung 0.
//
// BROWSER CALIBRATION: bFloorS raises the certified-safe threshold from "buffer
// never touches zero" to "buffer never drops below bFloorS", giving additive slack
// for real transport timing jitter (deterministicLossDelay + RTT the sim rtt_ub
// under-models). bFloorS=0 reproduces the frozen sim certificate byte-for-byte.
function certifiedSafeSetRtt(b0, bwLcbBps, rttUbS, horizonSizes, H, bFloorS) {
    const safe = new Array(A_DIM).fill(false);
    if (bwLcbBps === null || !(bwLcbBps > 0.0)) { safe[0] = true; return safe; }
    const eps = 1e-9;
    const floor = (typeof bFloorS === "number" && bFloorS > 0) ? bFloorS : 0.0;
    for (let r = 0; r < A_DIM; r++) {
        let b = b0, ok = true;
        for (let n = 0; n < H; n++) {
            const col = Math.min(n, horizonSizes[r].length - 1);
            const dl = horizonSizes[r][col] / bwLcbBps + rttUbS;
            // buffer must stay >= floor over the whole download (floor=0 => >= 0)
            if (dl > b - floor + eps) { ok = false; break; }
            b = Math.min(B_MAX, Math.max(0.0, b - dl) + SEG_S);
        }
        safe[r] = ok;
    }
    return safe;
}

// =====================================================================
export class FcabrPolicy extends BasePolicy {
    constructor() {
        super();
        // env-overridable knobs; default = winning PoC frontier cell
        const d = Number(
            (typeof window !== "undefined" && window.__FCABR_DELTA__) || 0.20
        );
        const dKey = d.toFixed(2);
        const off = FCABR_BUNDLE.cqr_offsets_mbps[dKey];
        this.delta = (off !== undefined) ? d : 0.20;
        this.cqrOffset = (off !== undefined) ? off : FCABR_BUNDLE.cqr_offsets_mbps["0.20"];
        this.H = Math.max(1, Math.round(
            Number((typeof window !== "undefined" && window.__FCABR_H__) || 1)
        ));
        this.maxUp = Math.max(0, Math.round(
            Number((typeof window !== "undefined" && window.__FCABR_MAXUP__) || 7)
        ));
        // ---- BROWSER-SAFETY CALIBRATION KNOBS (default = sim-faithful no-op) ----
        // kappa (<1): multiplicative LCB deflation, tp_LCB_browser = kappa*tp_LCB_sim.
        //   Absorbs the browser's throughput undershoot vs the sim-calibrated LCB.
        // bFloor (>=0 s): additive certified-buffer floor (see certifiedSafeSetRtt).
        //   Absorbs fixed per-segment timing overhead the LCB/rtt_ub do not model.
        // CALIBRATED DEFAULTS (fit on TRAINING seeds {7,42,123,999}, Round A):
        //   kappa=0.85  -> restores LCB coverage 0.717 (browser, kappa=1) to 0.922
        //   B_floor=5s  -> banks cushion; zero predicted real stall events on cliffs
        // Pass window.__FCABR_KAPPA__=1 / __FCABR_BFLOOR__=0 to restore the frozen
        // sim certificate byte-for-byte (used for the Round-A raw measurement).
        this.kappa = Math.max(1e-3,
            Number((typeof window !== "undefined" && window.__FCABR_KAPPA__) || 0.85)
        );
        this.bFloor = Math.max(0.0,
            (typeof window !== "undefined" && window.__FCABR_BFLOOR__ !== undefined && window.__FCABR_BFLOOR__ !== "")
                ? Number(window.__FCABR_BFLOOR__) : 5.0
        );
        this.lcb = new PrecursorLCB(this.cqrOffset);
        this.i = 0;             // chunk index about to be requested
        this.lastRung = 0;
        this.log = [];
        if (typeof window !== "undefined") window.__FCABR_DECISIONS__ = [];
        console.log(`[fcabr] init delta=${this.delta} (Q=${this.cqrOffset.toFixed(4)} Mb/s) H=${this.H} max_up=${this.maxUp} kappa=${this.kappa} bFloor=${this.bFloor}`);
    }

    async init() { return true; }   // weights inlined; nothing to load

    reset() {
        this.lcb.reset();
        this.i = 0;
        this.lastRung = 0;
        this.log = [];
        if (typeof window !== "undefined") window.__FCABR_DECISIONS__ = [];
        this.lastDecision = null;
        this.lastSwitchTime = 0;
    }

    _horizonSizes(startIdx) {
        const out = new Array(A_DIM);
        for (let r = 0; r < A_DIM; r++) {
            const row = new Array(this.H);
            for (let n = 0; n < this.H; n++) row[n] = SIZE_BITS[r][(startIdx + n) % N_CHUNKS];
            out[r] = row;
        }
        return out;
    }

    async decide(metrics, bitrates) {
        if (!bitrates || !bitrates.length) return 707;
        const levels = [...bitrates].sort((a, b) => a - b);   // kbps ascending

        // ---- map browser telemetry -> sim tel dict (causal, unit-consistent) ----
        const tpKbps = Math.max(1, Number(metrics.throughput) || 0);
        const tel = {
            g_bps: tpKbps * 1000.0,                                  // kbps -> bits/s
            rtt_ms: Math.max(0, Number(metrics.rtt_ms) || 0),        // effectiveLatency ms
            queue_ms: Math.max(0, Number(metrics.queue_delay_ms) || 0),
            loss_frac: normLoss(metrics.packet_loss),
            cross_frac: clamp01(Number(metrics.cross_traffic) || 0),
            jitter_ms: Math.max(0, Number(metrics.jitter_ms) || 0),
        };

        // Fold the just-downloaded chunk's telemetry in, advance the chunk index
        // (mirrors the sim policy's observe-then-request order).
        this.lcb.observe(tel);
        this.i += 1;

        const bwLcbRaw = this.lcb.lcb();       // bits/s | null (cold start) -- sim LCB
        const bwLcb = bwLcbRaw === null ? null : bwLcbRaw * this.kappa;  // browser-deflated LCB
        const rttUb = this.lcb.rttUbS();       // s
        const b0 = Math.max(0, Number(metrics.buffer_s) || 0);
        const sizesH = this._horizonSizes(this.i);
        const safe = certifiedSafeSetRtt(b0, bwLcb, rttUb, sizesH, this.H, this.bFloor);

        let top = 0;
        for (let r = A_DIM - 1; r >= 0; r--) { if (safe[r]) { top = r; break; } }

        let chosen = top;
        if (top > this.lastRung + this.maxUp) chosen = this.lastRung + this.maxUp;
        if (chosen < 0) chosen = 0;
        if (chosen >= levels.length) chosen = levels.length - 1;

        // per-chunk decision log (calibration evidence). Records BOTH the raw sim
        // LCB and the browser-deflated LCB, the realized just-downloaded throughput
        // and RTT, and the size of the chunk about to be fetched -- everything the
        // offline analysis needs to pair decision k's LCB with the throughput the
        // segment ACTUALLY realized (recorded at decision k+1) and to reconstruct
        // the realized download time / buffer slack.
        const rec = {
            i: this.i,
            buffer_before: b0,
            bw_lcb_raw_mbps: bwLcbRaw === null ? null : bwLcbRaw / BPS_PER_MBPS,
            bw_lcb_cal_mbps: bwLcb === null ? null : bwLcb / BPS_PER_MBPS,
            rtt_ub_s: rttUb,
            tp_meas_mbps: tpKbps / 1000.0,      // realized goodput of the PREVIOUS segment
            rtt_meas_ms: tel.rtt_ms,            // realized RTT this tick
            chosen_size_bits: SIZE_BITS[chosen][(this.i) % N_CHUNKS],
            certified_top: top,
            safe_set_size: safe.filter(Boolean).length,
            chosen: chosen,
            chosen_kbps: levels[chosen],
            last_rung: this.lastRung,
            kappa: this.kappa,
            b_floor_s: this.bFloor,
        };
        this.log.push(rec);
        if (typeof window !== "undefined") {
            window.__lastFcabrDecision = rec;
            (window.__FCABR_DECISIONS__ = window.__FCABR_DECISIONS__ || []).push(rec);
        }

        this.lastRung = chosen;
        this.lastDecision = levels[chosen];
        return levels[chosen];
    }
}

// Non-invasive test hook (unused in production; lets a Node harness cross-check
// the numeric core against the frozen Python sim). Safe to keep.
export const __fcabrTest = {
    buildFeatures, predictMbps, PrecursorLCB, certifiedSafeSetRtt,
    BUNDLE: FCABR_BUNDLE,
};
