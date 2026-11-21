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
//
// ---------------------------------------------------------------------
// BUFFER-AWARE SAFETY CALIBRATION (calib2, default ON) -- the principled fix.
// A single GLOBAL (kappa,bFloor) fixes the cliffs but COLLAPSES abundant links:
// bFloor=5 pins rung 0 whenever the buffer < 5 s, which starves the abundant
// buffer-fill phase, and kappa=0.85 dents every LCB. calib2 makes the safety
// strength f in [0,1] a function of BUFFER DEPTH and PRECURSOR STATE, gating BOTH
// levers between two PROVEN regimes:
//     f = 0  ->  kappa_eff = 1,          bFloor_eff = 0        (sim-faithful cert)
//     f = 1  ->  kappa_eff = kappaMin,   bFloor_eff = bFloorMax (global-cal, cliff-safe)
//   kappa_eff  = 1 - (1 - kappaMin) * f
//   bFloor_eff = bFloorMax * f
// Thus the policy INTERPOLATES between the sim-faithful certificate (proven
// aggressive on abundant links: dev-4 office/stable ~14.6 Mb/s, 0 stall) and the
// global browser calibration (proven 0-stall on the cliffs). f is:
//     f = max( fLink , fBuf )
//   fLink (PRECURSOR / cliff term): from the precursor-aware LCB's certified
//     SUSTAINABLE RUNG rSus = the highest rung the certified bandwidth can deliver
//     in <= one segment (dl(r) <= SEG). fLink ramps 1 (rSus <= rLo: certified BW
//     cannot sustain even a mid rung -> a genuine capacity cliff) .. 0 (rSus >= rHi:
//     certified BW sustains a high rung -> abundant link). It is BUFFER-INDEPENDENT
//     by design, so a firing precursor deflates+floors while the buffer is STILL
//     DEEP -> the cushion is banked BEFORE the drain, not after it (the H=1 myopia
//     that caused the raw-cert cliff stalls). Ladder-relative + telemetry-only ->
//     scenario-agnostic; it is NOT keyed on any profile name.
//   fBuf (BUFFER / jitter last-resort term): ramps 1 (b <= bLo) .. 0 (b >= bHi).
//     Deliberately NARROW (near-empty only): a deep buffer absorbs the benign
//     browser transport TIMING JITTER (Round A: median penalty -2.31 s, i.e. the
//     cert is usually conservative; only the tail bites), so a deep buffer needs no
//     deflation. fBuf only re-arms the floor when the buffer is critically low, as a
//     net against a precursor MISS; it is narrow so it does NOT tax the abundant
//     buffer-fill (which clears bHi within ~1 segment).
// Corners: deep+quiet -> f=0 (abundant, keep top rung); deep+firing -> f=1 (cliff
// approach, bank cushion now); shallow+quiet -> f~fBuf~0 above bHi (abundant fill
// climbs); shallow+firing -> f=1 (mid-collapse, full safety). Fit on TRAINING seeds
// {7,42,123,999} (Round A replay + closed-loop). See _work/fcabr/browser/calib2/.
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

// ---------------- sustainable rung (link-risk signal, ladder-relative) ----------------
// rSus = the highest rung the CERTIFIED bandwidth can deliver in <= one segment,
// i.e. dl(r) = size(r)/bwLcbBps + rttUbS <= SEG_S. Continuous: interpolate into the
// gap to the next (unsustainable) rung. Buffer-INDEPENDENT and scenario-agnostic --
// it depends only on the certified channel bandwidth (precursor-aware LCB), the RTT
// bound and the real HLS chunk sizes. Returns a value in [0, A_DIM-1].
//   bwLcbBps<=0 / null (cold start) -> 0 (deepest cliff; the cert also forces rung 0).
// sizesR: length-A_DIM array of the CURRENT chunk's per-rung sizes (bits).
function sustainableRung(sizesR, bwLcbBps, rttUbS) {
    if (bwLcbBps === null || !(bwLcbBps > 0.0)) return 0.0;
    const dl = r => sizesR[r] / bwLcbBps + rttUbS;
    let r0 = -1;
    for (let r = 0; r < A_DIM; r++) { if (dl(r) <= SEG_S) r0 = r; else break; }
    if (r0 < 0) return 0.0;                 // even rung 0 drains -> deepest cliff
    if (r0 >= A_DIM - 1) return A_DIM - 1;  // top rung sustainable -> abundant
    const dl0 = dl(r0), dl1 = dl(r0 + 1);
    const frac = (dl1 > dl0) ? Math.max(0, Math.min(1, (SEG_S - dl0) / (dl1 - dl0))) : 0;
    return r0 + frac;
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
        // ---- BUFFER-AWARE SAFETY (calib2), default ON --------------------------
        // bufAware=1 => the per-tick f = max(fLink, fBuf) gates kappa & bFloor between
        // sim-faithful (f=0) and (this.kappa, this.bFloor) as the FULL-SAFETY end
        // (kappaMin, bFloorMax). Set window.__FCABR_BUFAWARE__=0 to restore the flat
        // global-cal (constant kappa/bFloor) used in calib. Params fit on TRAINING
        // seeds (calib2): rLo/rHi = sustainable-rung ramp (abundant rSus~6.7/7 -> 0;
        // cliff rSus~2-3 -> 1), bLo/bHi = narrow near-empty jitter net.
        const rd = (k, dflt) => {
            const v = (typeof window !== "undefined") ? window[k] : undefined;
            return (v === undefined || v === "" || Number.isNaN(Number(v))) ? dflt : Number(v);
        };
        this.bufAware = rd("__FCABR_BUFAWARE__", 1) ? true : false;
        this.kappaMin = this.kappa;     // full-safety LCB deflation (calib global-cal value)
        this.bFloorMax = this.bFloor;   // full-safety certified buffer floor (s)
        this.rLo = rd("__FCABR_RLO__", 4.0);   // rSus <= rLo  -> fLink = 1 (cliff)
        this.rHi = rd("__FCABR_RHI__", 6.0);   // rSus >= rHi  -> fLink = 0 (abundant)
        this.bLo = rd("__FCABR_BLO__", 1.0);   // buffer <= bLo -> fBuf = 1
        this.bHi = rd("__FCABR_BHI__", 3.0);   // buffer >= bHi -> fBuf = 0
        this.lcb = new PrecursorLCB(this.cqrOffset);
        this.i = 0;             // chunk index about to be requested
        this.lastRung = 0;
        this.log = [];
        if (typeof window !== "undefined") window.__FCABR_DECISIONS__ = [];
        console.log(`[fcabr] init delta=${this.delta} (Q=${this.cqrOffset.toFixed(4)} Mb/s) H=${this.H} max_up=${this.maxUp} bufAware=${this.bufAware} kappaMin=${this.kappaMin} bFloorMax=${this.bFloorMax} rLo=${this.rLo} rHi=${this.rHi} bLo=${this.bLo} bHi=${this.bHi}`);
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
        const rttUb = this.lcb.rttUbS();       // s
        const b0 = Math.max(0, Number(metrics.buffer_s) || 0);
        const sizesH = this._horizonSizes(this.i);

        // ---- BUFFER-AWARE safety strength f = max(fLink, fBuf) --------------------
        // fLink: from the certified SUSTAINABLE RUNG of the precursor-aware LCB
        //        (buffer-independent -> banks cushion before the drain).
        // fBuf : narrow near-empty net (deep buffer absorbs timing jitter).
        // f=0 => sim-faithful (kappa=1,floor=0); f=1 => (kappaMin,bFloorMax) global-cal.
        const sizesNow = new Array(A_DIM);     // current chunk's per-rung sizes (bits)
        for (let r = 0; r < A_DIM; r++) sizesNow[r] = SIZE_BITS[r][this.i % N_CHUNKS];
        let kappaEff, bFloorEff, fSafe, fLink, fBuf, rSus;
        if (this.bufAware) {
            rSus = sustainableRung(sizesNow, bwLcbRaw, rttUb);   // 0..A_DIM-1 (RAW LCB)
            fLink = clamp01((this.rHi - rSus) / Math.max(1e-9, this.rHi - this.rLo));
            fBuf = clamp01((this.bHi - b0) / Math.max(1e-9, this.bHi - this.bLo));
            fSafe = (bwLcbRaw === null) ? 1.0 : Math.max(fLink, fBuf);
            kappaEff = 1.0 - (1.0 - this.kappaMin) * fSafe;
            bFloorEff = this.bFloorMax * fSafe;
        } else {                               // legacy flat global-cal (calib mode)
            rSus = sustainableRung(sizesNow, bwLcbRaw, rttUb);
            fLink = fBuf = fSafe = null;
            kappaEff = this.kappa;
            bFloorEff = this.bFloor;
        }
        const bwLcb = bwLcbRaw === null ? null : bwLcbRaw * kappaEff;   // deflated LCB
        const safe = certifiedSafeSetRtt(b0, bwLcb, rttUb, sizesH, this.H, bFloorEff);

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
            // buffer-aware safety state (calib2)
            r_sus: rSus,
            f_link: fLink,
            f_buf: fBuf,
            f_safe: fSafe,
            kappa: kappaEff,          // effective (per-tick) values
            b_floor_s: bFloorEff,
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
    buildFeatures, predictMbps, PrecursorLCB, certifiedSafeSetRtt, sustainableRung,
    BUNDLE: FCABR_BUNDLE,
};
