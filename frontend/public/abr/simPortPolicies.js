// Exact JavaScript ports of the Python classics in abr_v2/src/abr/policy/classics.py, so the real
// player runs the SAME algorithms the trace-level evaluation reports (not the older, differently
// tuned browser rules in throughputPolicy.js / bolaPolicy.js / mpcPolicy.js).
//
//   ewma_sim        EWMAPolicy:      harmonic mean of the last 5 segment goodputs x 0.9
//   bola_sim        BOLAPolicy:      Lyapunov rule, buffer target 11 s (cli.BOLA_TARGET_S,
//                                    selected on validation), with the dash.js throughput cap
//   robust_mpc_sim  RobustMPCPolicy: harmonic-mean forecast / (1 + max recent relative error),
//                                    exact DP over (step, buffer grid 0.25 s, last rung), horizon 5,
//                                    mu 16
//
// Decision cadence and inputs mirror the simulator: ONE decision per downloaded segment
// (metrics.segments_buffered), the goodput of the segment just downloaded, the player's buffer,
// and this controller's own previous rung. Parity with Python is checked by
// abr_v2/scripts_browser_parity.py + abr_v2/browser_parity.mjs on recorded decision sequences.
// Ladder: the 8-rung ladder of abr.config (kbps), segment 4.004 s, buffer cap 15 s.

import { BasePolicy } from "./basePolicy.js";

export const SIM_LADDER = {
    bitrates_kbps: [200, 400, 800, 1500, 3000, 6000, 10000, 16000],
    segment_duration_s: 4.004,
    buffer_cap_s: 15.0
};

function harmonic(vals) {
    let s = 0;
    for (const v of vals) s += 1.0 / v;
    return vals.length / s;
}

function topUnder(budget, lad) {
    let chosen = 0;
    for (let r = 0; r < lad.bitrates_kbps.length; r += 1) if (lad.bitrates_kbps[r] <= budget) chosen = r;
    return chosen;
}

// ---- pure decision cores (also used by the parity harness under node) -------------------------

export class EwmaCore {
    constructor(lad = SIM_LADDER, window = 5, safety = 0.9) {
        this.lad = lad; this.window = window; this.safety = safety; this.hist = [];
    }
    reset() { this.hist = []; }
    decide(s) {                                   // s: {throughput_kbps, history_kbps, buffer_s, last_rung}
        if (s.throughput_kbps > 1e-9) {
            this.hist.push(s.throughput_kbps);
            if (this.hist.length > this.window) this.hist.shift();
        }
        const vals = this.hist.length ? this.hist : s.history_kbps.filter((x) => x > 1e-9);
        if (!vals.length) return 0;
        return topUnder(this.safety * harmonic(vals), this.lad);
    }
}

export class BolaCore {
    constructor(lad = SIM_LADDER, targetS = 11.0, safety = 0.9, tpWindow = 5) {
        this.lad = lad; this.safety = safety; this.tpWindow = tpWindow;
        const seg = lad.segment_duration_s;
        this.sizes = lad.bitrates_kbps.map((b) => b * seg);
        this.util = this.sizes.map((sz) => Math.log(sz / this.sizes[0]) + 1.0);
        const nTarget = targetS / seg;
        const uMax = this.util[this.util.length - 1];
        this.gp = (uMax - 1.0) / Math.max(1e-6, nTarget - 1.0);
        this.vp = 1.0 / this.gp;
    }
    reset() {}
    tpCap(s) {
        let hist = s.history_kbps.filter((x) => x > 1e-9).slice(-this.tpWindow);
        if (!hist.length) hist = s.throughput_kbps > 1e-9 ? [s.throughput_kbps] : [];
        if (!hist.length) return 0;
        return topUnder(this.safety * harmonic(hist), this.lad);
    }
    decide(s) {
        const nBuf = s.buffer_s / this.lad.segment_duration_s;
        let best = 0; let bestScore = -Infinity;
        for (let r = 0; r < this.lad.bitrates_kbps.length; r += 1) {
            const score = (this.vp * (this.util[r] + this.gp) - nBuf) / this.sizes[r];
            if (score > bestScore) { bestScore = score; best = r; }
        }
        return Math.min(best, this.tpCap(s));
    }
}

export class RobustMpcCore {
    constructor(lad = SIM_LADDER, horizon = 5, mu = 16.0, grid = 0.25) {
        this.lad = lad; this.h = horizon; this.mu = mu; this.grid = grid;
        this.errors = []; this.lastPred = null;
    }
    reset() { this.errors = []; this.lastPred = null; }
    robustTp(s) {
        let hist = s.history_kbps.filter((x) => x > 1e-9);
        if (!hist.length) hist = s.throughput_kbps > 1e-9 ? [s.throughput_kbps] : [];
        if (!hist.length) return 0.0;
        if (this.lastPred !== null && s.throughput_kbps > 1e-9) {
            this.errors.push(Math.abs(this.lastPred - s.throughput_kbps) / s.throughput_kbps);
            if (this.errors.length > hist.length) this.errors.shift();
        }
        const h = harmonic(hist);
        this.lastPred = h;
        const maxErr = this.errors.length ? Math.max(...this.errors) : 0.0;
        return h / (1.0 + maxErr);
    }
    decide(s) {
        const tp = this.robustTp(s);
        if (tp <= 1e-9) return 0;
        const seg = this.lad.segment_duration_s; const cap = this.lad.buffer_cap_s;
        const rates = this.lad.bitrates_kbps; const nR = rates.length;
        const dl = rates.map((r) => (r * seg) / tp);
        const q = rates.map((r) => r / 1000.0);
        const memo = new Map();
        const value = (step, bufQ, last) => {
            if (step === this.h) return 0.0;
            const key = `${step},${bufQ},${last}`;
            const hit = memo.get(key);
            if (hit !== undefined) return hit;
            const buf = bufQ * this.grid;
            let best = -1e18;
            for (let r = 0; r < nR; r += 1) {
                const rebuf = Math.max(0.0, dl[r] - buf);
                const nxt = Math.min(cap, Math.max(0.0, buf - dl[r]) + seg);
                const reward = q[r] - this.mu * rebuf - Math.abs(q[r] - q[last]);
                // Python's round() is round-half-to-even; match it exactly
                const tot = reward + value(step + 1, pyRound(nxt / this.grid), r);
                if (tot > best) best = tot;
            }
            memo.set(key, best);
            return best;
        };
        let bestR = 0; let bestV = -1e18;
        for (let r = 0; r < nR; r += 1) {
            const rebuf = Math.max(0.0, dl[r] - s.buffer_s);
            const nxt = Math.min(cap, Math.max(0.0, s.buffer_s - dl[r]) + seg);
            const reward = q[r] - this.mu * rebuf - Math.abs(q[r] - q[s.last_rung]);
            const tot = reward + value(1, pyRound(nxt / this.grid), r);
            if (tot > bestV) { bestV = tot; bestR = r; }
        }
        return bestR;
    }
}

export function pyRound(x) {                     // Python 3 round(): half to even
    const f = Math.floor(x); const d = x - f;
    if (d > 0.5) return f + 1;
    if (d < 0.5) return f;
    return f % 2 === 0 ? f : f + 1;
}

// ---- player adapter ---------------------------------------------------------------------------

export class SimPortPolicy extends BasePolicy {
    /** @param {"ewma"|"bola"|"robust_mpc"} kind */
    constructor(kind) {
        super();
        this.kind = kind;
        this.core = kind === "ewma" ? new EwmaCore() : kind === "bola" ? new BolaCore() : new RobustMpcCore();
        this.reset();
    }
    reset() {
        super.reset();
        if (this.core) this.core.reset();
        this.history = []; this.lastRung = 0; this.lastSegDone = null; this.lastWant = null;
    }
    async decide(metrics, bitrates) {
        const num = (v, d = 0) => (Number.isFinite(Number(v)) ? Number(v) : d);
        const lad = SIM_LADDER.bitrates_kbps;
        const snap = (wantKbps) => {
            let best = bitrates[0];
            for (const b of bitrates) if (Math.abs(b - wantKbps) < Math.abs(best - wantKbps)) best = b;
            return best;
        };
        // one decision per downloaded segment, as in the simulator
        const segDone = Number(metrics.segments_buffered);
        if (Number.isFinite(segDone) && this.lastSegDone !== null && segDone === this.lastSegDone
            && this.lastWant !== null) {
            return snap(this.lastWant);
        }
        this.lastSegDone = Number.isFinite(segDone) ? segDone : null;
        const tp = num(metrics.segment_throughput_kbps) > 0 ? num(metrics.segment_throughput_kbps) : 0;
        if (tp > 0) {
            this.history.push(tp);
            if (this.history.length > 10) this.history.shift();   // simulator feature window = 10
        }
        const s = { throughput_kbps: tp, history_kbps: this.history.slice(),
                    buffer_s: Math.max(0, num(metrics.buffer_s)), last_rung: this.lastRung };
        const rung = Math.max(0, Math.min(lad.length - 1, this.core.decide(s)));
        this.lastRung = rung;
        this.lastWant = lad[rung];
        return snap(this.lastWant);
    }
}
