// abr/dpReplay.js
//
// =====================================================
//  DP-REPLAY — DIAGNOSTIC UPPER-BOUND POLICY (NOT AN ABR ALGORITHM)
// =====================================================
//
// Replays a precomputed clairvoyant exact-DP rung schedule
// (from _work/feasibility/dp_trajectories, baked into
// /abr/dp_schedules.json) inside the real HLS.js testbed.
//
// PURPOSE: measure the BROWSER-reality upper bound of the deployed
// testbed — i.e. what QoE even a clairvoyant optimal controller can
// achieve once real HLS fragment delivery, buffer dynamics, and
// switch latency are in the loop.
//
// INTEGRITY: this policy is trace-aware BY DESIGN (it knows the
// profile+seed and the offline-optimal schedule). It must NEVER be
// included in any paper roster, comparison table, or training data.
// It exists only to decide whether best-classic x1.25 is physically
// reachable in the deployed browser testbed.
//
// Mechanism:
//  - init(): loads /abr/dp_schedules.json once.
//  - decide(): resolves the current experiment's (profile, seed) from
//    window.__EXPERIMENT_CONFIG__ (set by researchRunner before the
//    run starts), maps the current 1 s tick via
//    window.traceReplay.position() (the runner restarts the trace
//    clock at measurement start, so position() is the DP tick index),
//    and returns the scheduled rung for that tick.
//  - Schedule exhausted -> hold the last rung.
//  - (profile, seed) missing -> hold 3000 kbps and log once.

import { BasePolicy } from "./basePolicy.js";

const SCHEDULES_URL = "/abr/dp_schedules.json";

const FALLBACK_KBPS = 3000;

export class DpReplayPolicy extends BasePolicy {

    constructor () {

        super();

        this.schedules = null;

        this.scheduleKey = null;

        this.schedule = null;

        this.missingLogged = false;

        this.lastTick = -1;
    }

    reset() {

        /*
           Keep the loaded schedule file (it is static), but re-resolve
           the (profile, seed) key on the next decision so a new
           experiment in the same page picks up its own schedule.
        */
        this.scheduleKey = null;

        this.schedule = null;

        this.missingLogged = false;

        this.lastTick = -1;
    }

    async init() {

        if (this.schedules) {
            return true;
        }

        try {

            const res =
                await fetch(
                    SCHEDULES_URL,
                    { cache: "no-store" }
                );

            if (!res.ok) {

                throw new Error(
                    `HTTP ${res.status}`
                );
            }

            const payload =
                await res.json();

            this.schedules = payload;

            const keys =
                Object.keys(payload).filter(
                    key => key !== "_meta"
                );

            console.log(
                `✅ dp_replay: loaded ${keys.length} clairvoyant schedules (DIAGNOSTIC ONLY)`
            );

        } catch (err) {

            this.schedules = null;

            console.error(
                "❌ dp_replay: failed to load " +
                SCHEDULES_URL +
                "; will hold " +
                FALLBACK_KBPS +
                " kbps:",
                err
            );
        }

        /*
           Never block experiment startup: a missing schedule file
           degrades to the constant fallback, which the tracking-
           fidelity check will expose immediately.
        */
        return true;
    }

    resolveSchedule() {

        if (this.schedule) {
            return this.schedule;
        }

        if (!this.schedules) {
            return null;
        }

        const cfg =
            window.__EXPERIMENT_CONFIG__ || {};

        const profile =
            cfg.profile;

        const seed =
            cfg.seed;

        if (
            !profile ||
            seed === undefined ||
            seed === null
        ) {
            return null;
        }

        const key =
            `${profile}_seed${seed}`;

        const schedule =
            this.schedules[key];

        if (
            Array.isArray(schedule) &&
            schedule.length > 0
        ) {

            this.scheduleKey = key;

            this.schedule = schedule;

            console.log(
                `✅ dp_replay: schedule active ${key} (${schedule.length} ticks)`
            );

            return schedule;
        }

        return null;
    }

    async decide(metrics, bitrates) {

        if (
            !bitrates ||
            bitrates.length === 0
        ) {
            return FALLBACK_KBPS;
        }

        const schedule =
            this.resolveSchedule();

        if (!schedule) {

            if (!this.missingLogged) {

                this.missingLogged = true;

                const cfg =
                    window.__EXPERIMENT_CONFIG__ || {};

                console.error(
                    `❌ dp_replay: no schedule for profile=${cfg.profile} seed=${cfg.seed}; holding ${FALLBACK_KBPS} kbps`
                );
            }

            return this.closestBitrate(
                FALLBACK_KBPS,
                bitrates
            );
        }

        /*
           Tick index = deterministic trace replay position. The
           research runner restarts the trace clock right before the
           measured window, so position() maps 1:1 onto the DP
           schedule's 1 s ticks (0..119). Startup decisions made
           before the restart simply read the early schedule entries,
           which is the correct clairvoyant behavior for second ~0.
        */
        const rawTick =
            Number(
                window.traceReplay?.position?.()
            );

        const tick =
            Number.isFinite(rawTick) && rawTick >= 0
                ? Math.floor(rawTick)
                : 0;

        const idx =
            Math.min(
                tick,
                schedule.length - 1
            );

        this.lastTick = idx;

        const target =
            Number(schedule[idx]);

        if (
            !Number.isFinite(target) ||
            target <= 0
        ) {

            return this.closestBitrate(
                FALLBACK_KBPS,
                bitrates
            );
        }

        /*
           No cooldown, no smoothing, no safety gates: the replay must
           track the clairvoyant schedule exactly; any residual gap vs
           the idealized simulation is then attributable to the real
           testbed (HLS switch latency, fragment quantization, buffer
           dynamics), which is precisely what this diagnostic measures.
        */
        return this.closestBitrate(
            target,
            bitrates
        );
    }
}
