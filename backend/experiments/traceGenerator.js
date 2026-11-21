const CONFIG = require("./config");

/* =====================================================
   PROFESSIONAL ABR TRACE GENERATOR
   -----------------------------------------------------
   PURPOSE:
   - Real adaptive bitrate evaluation
   - Visible bitrate switching
   - Buffer drain under long outages
   - Realistic recovery behavior
   - Greedy vs predictive adaptation
   - Professional PhD-grade scenarios

   TARGET:
   - Throughput ABR should overshoot
   - Buffer ABR should react slowly
   - ML ABR should recover smarter
   - Different traces expose different weaknesses

   IMPORTANT:
   - Designed for 20s player buffer
   - Long starvation periods
   - Partial recovery traps
   - Real adaptation pressure
===================================================== */

/* ================= RNG ================= */

function mulberry32(seed) {

    return function () {

        seed |= 0;

        seed =
            seed + 0x6D2B79F5 | 0;

        let t = Math.imul(
            seed ^ seed >>> 15,
            1 | seed
        );

        t =
            t + Math.imul(
                t ^ t >>> 7,
                61 | t
            ) ^ t;

        return (
            (
                t ^ t >>> 14
            ) >>> 0
        ) / 4294967296;
    };
}

/* ================= HELPERS ================= */

function clamp(v, min, max) {

    return Math.min(
        max,
        Math.max(min, v)
    );
}

function noise(
    rng,
    value,
    factor = 0.05
) {

    return (

        value +

        (rng() - 0.5) *

        value *

        factor
    );
}

/* ================= STATE ================= */

function createState() {

    return {

        prevBw: 4200,

        prevLatency: 80,

        queuePressure: 0,

        recoveryBias: 0
    };
}

/* ================= BASE PHASES ================= */

function getBasePhase(
    profile,
    t
) {

    switch (profile) {

        /* =====================================
           1. STABLE WIFI
           ===================================== */

        case "stable_wifi":

            return {

                bw:
                    7600 +

                    Math.sin(t * 0.04) * 350,

                latency:
                    28 +

                    Math.sin(t * 0.03) * 4
            };

        /* =====================================
           2. WIFI INTERFERENCE
           ===================================== */

        case "wifi_interference":

            if (t % 40 < 12) {

                return {

                    bw:
                        2500 +
                        Math.sin(t * 0.4) * 800,

                    latency:
                        320 +
                        Math.sin(t * 0.2) * 60
                };
            }

            return {

                bw:
                    6200 +
                    Math.sin(t * 0.12) * 1200,

                latency:
                    60 +
                    Math.sin(t * 0.08) * 18
            };

        /* =====================================
           3. MOBILE EDGE CELL
           ===================================== */

        case "mobile_edge_cell":

            if (t < 40) {

                return {
                    bw: 6800,
                    latency: 50
                };
            }

            if (t < 90) {

                return {

                    bw:
                        5200 -
                        (t - 40) * 65,

                    latency:
                        120 +
                        (t - 40) * 8
                };
            }

            return {

                bw:
                    2400 +
                    Math.sin(t * 0.18) * 700,

                latency:
                    700 +
                    Math.sin(t * 0.08) * 120
            };

        /* =====================================
           4. FALSE RECOVERY TRAP
           ===================================== */

        case "false_recovery_trap":

            if (t < 20) {

                return {
                    bw: 7600,
                    latency: 40
                };
            }

            if (t < 45) {

                return {

                    bw:
                        8200 +
                        Math.sin(t * 0.3) * 1600,

                    latency:
                        220
                };
            }

            if (t < 95) {

                return {

                    bw:
                        900 +
                        Math.sin(t * 0.15) * 250,

                    latency:
                        1800 +
                        Math.sin(t * 0.06) * 220
                };
            }

            if (t < 112) {

                return {

                    bw:
                        5200 +
                        Math.sin(t * 0.1) * 800,

                    latency:
                        260
                };
            }

            return {

                bw:
                    700 +
                    Math.sin(t * 0.2) * 200,

                latency:
                    2200
            };

        /* =====================================
           5. OSCILLATION HELL
           ===================================== */

        case "oscillation_hell":

            return {

                bw:

                    3200 +

                    Math.sin(t * 0.45) * 1800 +

                    Math.sin(t * 1.4) * 550,

                latency:

                    260 +

                    Math.sin(t * 0.4) * 120
            };

        /* =====================================
           6. QUEUE BUILDUP
           ===================================== */

        case "queue_buildup":

            if (t < 30) {

                return {
                    bw: 6200,
                    latency: 40
                };
            }

            if (t < 85) {

                return {

                    bw:
                        4200,

                    latency:
                        100 +
                        (t - 30) * 18
                };
            }

            return {

                bw:
                    2600 +
                    Math.sin(t * 0.08) * 400,

                latency:
                    1400 +
                    Math.sin(t * 0.08) * 220
            };

        /* =====================================
           7. TRAIN TUNNEL
           ===================================== */

        case "train_tunnel":

            if (

                (t > 30 && t < 72) ||

                (t > 92 && t < 138)

            ) {

                return {

                    bw:
                        280 +
                        Math.sin(t * 0.2) * 80,

                    latency:
                        2600 +
                        Math.sin(t * 0.05) * 300
                };
            }

            return {

                bw:
                    5400 +
                    Math.sin(t * 0.06) * 600,

                latency:
                    70
            };

        /* =====================================
           8. SATURATED LTE
           ===================================== */

        case "saturated_lte":

            return {

                bw:

                    2600 +

                    Math.sin(t * 0.08) * 1400 +

                    Math.sin(t * 1.1) * 650,

                latency:

                    420 +

                    Math.sin(t * 0.18) * 180
            };

        /* =====================================
           9. RECOVERY CYCLER
           ===================================== */

        case "recovery_cycler":

            if (t % 85 < 18) {

                return {

                    bw:
                        7200 +
                        Math.sin(t * 0.1) * 700,

                    latency:
                        60
                };
            }

            return {

                bw:
                    1800 +
                    Math.sin(t * 0.14) * 700,

                latency:
                    900 +
                    Math.sin(t * 0.05) * 180
            };

        /* =====================================
           10. BUFFER KILLER
           ===================================== */

        case "buffer_killer":

            return {

                bw:

                    700 +

                    Math.sin(t * 0.22) * 900 +

                    Math.sin(t * 1.4) * 300,

                latency:

                    1500 +

                    Math.sin(t * 0.12) * 260
            };

        default:

            throw new Error(
                `Unknown profile: ${profile}`
            );
    }
}

/* ================= STEP ================= */

function step(
    state,
    t,
    profile,
    rng
) {

    const phase =
        getBasePhase(
            profile,
            t
        );

    let bw =
        phase.bw;

    let latency =
        phase.latency;

    /* =====================================
       NATURAL VARIATION
    ===================================== */

    bw *= (

        1 +

        Math.sin(t * 0.14) * 0.06 +

        Math.sin(t * 0.03) * 0.03
    );

    /* =====================================
       QUEUE PRESSURE
    ===================================== */

    if (

        latency > state.prevLatency &&

        bw > state.prevBw * 0.94

    ) {

        state.queuePressure += 0.05;

    } else {

        state.queuePressure *= 0.90;
    }

    latency += Math.pow(

        state.queuePressure,

        1.25

    ) * 180;

    /* =====================================
       FALSE RECOVERY SPIKES
    ===================================== */

    if (

        t % 60 === 0 &&

        t > 20

    ) {

        bw *= 1.15;

        latency += 220;

        state.recoveryBias += 0.7;
    }

    /* =====================================
       AFTERSHOCK
    ===================================== */

    if (state.recoveryBias > 0.15) {

        bw *= 0.88;

        latency += 120;

        state.recoveryBias *= 0.72;
    }

    /* =====================================
       RANDOM MICRO FAILURES
    ===================================== */

    if (rng() < 0.02) {

        bw *=
            0.52 + rng() * 0.25;

        latency += 240;
    }

    /* =====================================
       PROPAGATION
    ===================================== */

    bw =

        bw * 0.68 +

        state.prevBw * 0.32;

    latency =

        latency * 0.82 +

        state.prevLatency * 0.18;

    state.prevBw = bw;

    state.prevLatency = latency;

    /* =====================================
       FINAL NOISE
    ===================================== */

    bw = clamp(

        noise(
            rng,
            bw,
            0.06
        ),

        120,

        12000
    );

    latency = clamp(

        noise(
            rng,
            latency,
            0.04
        ),

        20,

        4000
    );

    return {

        bw,

        latency,

        serverCpuLoad:
            CONFIG.STRESS_CPU_LOAD || 0,

        serverRamLoad:
            CONFIG.STRESS_RAM_LOAD || 0
    };
}

/* ================= MAIN ================= */

function generateTrace(
    profile,
    seed = 42
) {

    const rng =
        mulberry32(seed);

    const duration =
        CONFIG.EXPERIMENT_DURATION_SEC || 180;

    const state =
        createState();

    const trace = [];

    for (
        let t = 0;
        t < duration;
        t++
    ) {

        trace.push({

            t,

            ...step(
                state,
                t,
                profile,
                rng
            )
        });
    }

    return {

        metadata: {
            schema_version: 2,
            profile,
            seed,
            duration,
            sample_period_ms: 1000,
            stress_cpu_load:
                CONFIG.STRESS_CPU_LOAD || 0,
            stress_ram_load:
                CONFIG.STRESS_RAM_LOAD || 0,
            deterministic: true
        },

        type: profile,

        seed,

        duration,

        data: trace
    };
}

/* ================= EXECUTION ================= */

const fs = require("fs");
const path = require("path");

if (require.main === module) {

    const profiles =
        CONFIG.NETWORK_PROFILES;

    const seeds =
        CONFIG.TRACE_SEEDS || [42];

    const tracesRoot =
        path.join(
            __dirname,
            "traces"
        );

    if (!fs.existsSync(tracesRoot)) {

        fs.mkdirSync(
            tracesRoot,
            { recursive: true }
        );
    }

    console.log(
        "=================================="
    );

    console.log(
        "🌐 GENERATING NETWORK TRACES"
    );

    console.log(
        "=================================="
    );

    for (const profile of profiles) {

        const profileDir =
            path.join(
                tracesRoot,
                profile
            );

        if (!fs.existsSync(profileDir)) {

            fs.mkdirSync(
                profileDir,
                { recursive: true }
            );
        }

        for (const seed of seeds) {

            const trace =
                generateTrace(
                    profile,
                    seed
                );

            const filename =
                `${profile}_seed${seed}.json`;

            const filepath =
                path.join(
                    profileDir,
                    filename
                );

            fs.writeFileSync(
                filepath,
                JSON.stringify(
                    trace,
                    null,
                    2
                )
            );

            console.log(
                `✅ ${filename}`
            );
        }
    }

    console.log(
        "=================================="
    );

    console.log(
        "🚀 TRACE GENERATION COMPLETE"
    );

    console.log(
        "=================================="
    );
}

module.exports = {
    generateTrace
};
