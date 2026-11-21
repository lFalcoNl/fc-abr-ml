const express = require("express");
const cors = require("cors");
const fs = require("fs");
const path = require("path");
const os = require("os");
const { spawn, spawnSync } = require("child_process");
const { performance } = require("perf_hooks");

require("dotenv").config();

const telemetryManager =
    require("./services/telemetryManager");

const app = express();

app.disable("etag");

const PORT =
    process.env.PORT || 4000;

const FRONTEND_PUBLIC_PATH =
    process.env.FRONTEND_PATH ||

    path.join(
        __dirname,
        "../frontend/public"
    );

/* =====================================================
   MIDDLEWARE
===================================================== */

app.use(cors());

app.use(express.json({
    limit: "5mb"
}));

/* =====================================================
   CSP
===================================================== */

app.use((req, res, next) => {

    res.setHeader(

        "Content-Security-Policy",

        "default-src 'self'; " +

        "script-src 'self' https://cdn.jsdelivr.net 'unsafe-inline' 'unsafe-eval'; " +

        "worker-src 'self' blob:; " +

        "style-src 'self' 'unsafe-inline'; " +

        "connect-src 'self' https://cdn.jsdelivr.net http://localhost:* ws://localhost:*; " +

        "img-src 'self' data:; " +

        "media-src 'self' blob:;"
    );

    next();
});

/* =====================================================
   HELPERS
===================================================== */

function sanitizeMetric(
    value,
    fallback = 0
) {

    const n = Number(value);

    if (!isFinite(n)) {
        return fallback;
    }

    return n;
}

function sanitizeJsonObject(
    value,
    maxChars = 12000
) {

    if (
        !value ||
        typeof value !== "object"
    ) {
        return null;
    }

    try {

        const encoded =
            JSON.stringify(value);

        if (encoded.length > maxChars) {
            return {
                truncated: true,
                bytes: encoded.length
            };
        }

        return JSON.parse(encoded);

    } catch {

        return null;
    }
}

function safeString(
    value,
    fallback = ""
) {

    if (
        typeof value !== "string"
    ) {

        return fallback;
    }

    return value;
}

/* =====================================================
   EXPERIMENT STATE
===================================================== */

const experimentState =
    new Map();

/* =====================================================
   CLEANUP STALE EXPERIMENTS
===================================================== */

setInterval(() => {

    const now = Date.now();

    for (
        const [id, exp]
        of experimentState.entries()
    ) {

        if (
            now - exp.lastSeen >

            5 * 60 * 1000
        ) {

            console.log(
                `🧹 Cleaning stale experiment ${id}`
            );

            experimentState.delete(id);
        }
    }

}, 60 * 1000);

/* =====================================================
   START EXPERIMENT
===================================================== */

app.post(
    "/api/experiment/start",

    (req, res) => {

        try {

            const experiment_id =
                safeString(
                    req.body.experiment_id
                );

            if (!experiment_id) {

                return res.status(400).json({

                    error:
                        "experiment_id required"
                });
            }

            telemetryManager.startExperiment(
                experiment_id
            );

            experimentState.set(

                experiment_id,

                {

                    lastTimestamp: -1,

                    finalized: false,

                    lastSeen: Date.now()
                }
            );

            res.json({

                ok: true,

                experiment_id
            });

        } catch (err) {

            console.error(
                "Experiment start failed:",
                err
            );

            res.status(500).json({

                error:
                    "experiment start failed"
            });
        }
    }
);

/* =====================================================
   CLIENT METRICS
===================================================== */

app.get(
    "/api/clientMetrics",

    (req, res) => {

        const experimentId =
            safeString(
                req.query.experiment_id
            );

        const payload =
            experimentId

                ? telemetryManager.getSession(
                    experimentId
                )

                : telemetryManager.getStatus();

        if (experimentId && !payload) {

            return res.status(404).json({

                error:
                    "experiment not active"
            });
        }

        res.set({

            "Cache-Control":
                "no-store, no-cache, must-revalidate",

            "Pragma":
                "no-cache",

            "Expires":
                "0"
        });

        return res.json(payload);
    }
);

app.post(
    "/api/clientMetrics",

    (req, res) => {

        try {

            const experiment_id =
                safeString(
                    req.body.experiment_id
                );

            if (!experiment_id) {

                return res.status(400).json({

                    error:
                        "experiment_id missing"
                });
            }

            const exp =
                experimentState.get(
                    experiment_id
                );

            if (!exp) {

                return res.status(404).json({

                    error:
                        "experiment not active"
                });
            }

            exp.lastSeen =
                Date.now();

            const payload = {

                schema_version: 3,

                experiment_id,

                timestamp:
                    Date.now(),

                server_timestamp:
                    Date.now(),

                backend_receive_time:
                    Date.now(),

                monotonic_timestamp:
                    performance.now(),

                sample_timestamp:
                    sanitizeMetric(
                        req.body.sample_timestamp ??
                        req.body.client_send_time
                    ),

                t:
                    sanitizeMetric(
                        req.body.t
                    ),

                trace_index:
                    sanitizeMetric(
                        req.body.trace_index
                    ),

                trace_elapsed_sec:
                    sanitizeMetric(
                        req.body.trace_elapsed_sec ??
                        req.body.t
                    ),

                throughput:
                    sanitizeMetric(
                        req.body.throughput
                    ),

                trace_bw:
                    sanitizeMetric(
                        req.body.trace_bw
                    ),

                trace_latency:
                    sanitizeMetric(
                        req.body.trace_latency
                    ),

                queue_delay_ms:
                    sanitizeMetric(
                        req.body.queue_delay_ms
                    ),

                jitter_ms:
                    sanitizeMetric(
                        req.body.jitter_ms
                    ),

                packet_loss:
                    sanitizeMetric(
                        req.body.packet_loss
                    ),

                cross_traffic:
                    sanitizeMetric(
                        req.body.cross_traffic
                    ),

                bandwidth_est:
                    sanitizeMetric(
                        req.body.bandwidth_est
                    ),

                buffer_s:
                    sanitizeMetric(
                        req.body.buffer_s
                    ),

                raw_buffer_s:
                    sanitizeMetric(
                        req.body.raw_buffer_s ??
                        req.body.buffer_s
                    ),

                rtt_ms:
                    sanitizeMetric(
                        req.body.rtt_ms
                    ),

                bitrate:
                    sanitizeMetric(
                        req.body.bitrate
                    ),

                delivered_bitrate:
                    sanitizeMetric(
                        req.body.delivered_bitrate ??
                        req.body.bitrate
                    ),

                current_bitrate:
                    sanitizeMetric(
                        req.body.current_bitrate ??
                        req.body.bitrate
                    ),

                target_bitrate:
                    sanitizeMetric(
                        req.body.target_bitrate
                    ),

                algorithm_target_bitrate:
                    sanitizeMetric(
                        req.body.algorithm_target_bitrate ??
                        req.body.target_bitrate
                    ),

                target_delivered_gap_kbps:
                    sanitizeMetric(
                        req.body.target_delivered_gap_kbps
                    ),

                switches:
                    sanitizeMetric(
                        req.body.switches
                    ),

                total_stall_events:
                    sanitizeMetric(
                        req.body.total_stall_events
                    ),

                total_stall_duration_s:
                    sanitizeMetric(
                        req.body.total_stall_duration_s
                    ),

                current_stall_chain_s:
                    sanitizeMetric(
                        req.body.current_stall_chain_s
                    ),

                cpu_percent:
                    sanitizeMetric(
                        req.body.cpu_percent
                    ),

                ram_percent:
                    sanitizeMetric(
                        req.body.ram_percent
                    ),

                inference_latency_ms:
                    sanitizeMetric(
                        req.body.inference_latency_ms
                    ),

                tp_trend:
                    sanitizeMetric(
                        req.body.tp_trend
                    ),

                buffer_trend:
                    sanitizeMetric(
                        req.body.buffer_trend
                    ),

                rtt_trend:
                    sanitizeMetric(
                        req.body.rtt_trend
                    ),

                qoe:
                    sanitizeMetric(
                        req.body.qoe
                    ),

                qoe_rolling_5s:
                    sanitizeMetric(
                        req.body.qoe_rolling_5s
                    ),

                qoe_trend:
                    sanitizeMetric(
                        req.body.qoe_trend
                    ),

                active_buffer_gap_s:
                    sanitizeMetric(
                        req.body.active_buffer_gap_s
                    ),

                buffered_range_count:
                    sanitizeMetric(
                        req.body.buffered_range_count
                    ),

                video_ready_state:
                    sanitizeMetric(
                        req.body.video_ready_state
                    ),

                startup_completed:
                    req.body.startup_completed ? 1 : 0,

                hls_warning_count:
                    sanitizeMetric(
                        req.body.hls_warning_count
                    ),

                hls_fatal_count:
                    sanitizeMetric(
                        req.body.hls_fatal_count
                    ),

                hls_emergency_recovery_count:
                    sanitizeMetric(
                        req.body.hls_emergency_recovery_count
                    ),

                hls_default_abr_override_count:
                    sanitizeMetric(
                        req.body.hls_default_abr_override_count
                    ),

                hls_level_drift_guard_count:
                    sanitizeMetric(
                        req.body.hls_level_drift_guard_count
                    ),

                hls_manual_level_drift_count:
                    sanitizeMetric(
                        req.body.hls_manual_level_drift_count
                    ),

                hls_auto_level_enabled:
                    sanitizeMetric(
                        req.body.hls_auto_level_enabled
                    ),

                hls_manual_level:
                    sanitizeMetric(
                        req.body.hls_manual_level
                    ),

                hls_load_level:
                    sanitizeMetric(
                        req.body.hls_load_level
                    ),

                hls_next_load_level:
                    sanitizeMetric(
                        req.body.hls_next_load_level
                    ),

                hls_current_level:
                    sanitizeMetric(
                        req.body.hls_current_level
                    ),

                last_algorithm_level:
                    sanitizeMetric(
                        req.body.last_algorithm_level
                    ),

                last_algorithm_bitrate:
                    sanitizeMetric(
                        req.body.last_algorithm_bitrate
                    ),

                last_algorithm_decision_source:
                    safeString(
                        req.body.last_algorithm_decision_source
                    ),

                last_advanced_policy_bitrate:
                    sanitizeMetric(
                        req.body.last_advanced_policy_bitrate
                    ),

                last_advanced_policy_level:
                    sanitizeMetric(
                        req.body.last_advanced_policy_level
                    ),

                last_advanced_projected_download_time:
                    sanitizeMetric(
                        req.body.last_advanced_projected_download_time
                    ),

                client_send_time:
                    sanitizeMetric(
                        req.body.client_send_time
                    ),

                client_monotonic_ms:
                    sanitizeMetric(
                        req.body.client_monotonic_ms ??
                        req.body.telemetry_sample_perf_ms
                    ),

                telemetry_sample_perf_ms:
                    sanitizeMetric(
                        req.body.telemetry_sample_perf_ms
                    ),

                playback_progress_rate:
                    sanitizeMetric(
                        req.body.playback_progress_rate,
                        1
                    ),

                active_buffer_start:
                    sanitizeMetric(
                        req.body.active_buffer_start
                    ),

                active_buffer_end:
                    sanitizeMetric(
                        req.body.active_buffer_end
                    ),

                video_current_time:
                    sanitizeMetric(
                        req.body.video_current_time
                    ),

                video_paused:
                    sanitizeMetric(
                        req.body.video_paused
                    ),

                last_level_switch_source:
                    safeString(
                        req.body.last_level_switch_source
                    ),

                level_switch_source_counts:
                    sanitizeJsonObject(
                        req.body.level_switch_source_counts
                    ),

                hls_warning_class_counts:
                    sanitizeJsonObject(
                        req.body.hls_warning_class_counts
                    ),

                last_hls_control_drift:
                    sanitizeJsonObject(
                        req.body.last_hls_control_drift
                    ),

                advanced_startup_bootstrap:
                    sanitizeJsonObject(
                        req.body.advanced_startup_bootstrap
                    ),

                ml_decision:
                    sanitizeJsonObject(
                        req.body.ml_decision
                    )
            };

            /* =====================================
               DUPLICATE PREVENTION
            ===================================== */

            if (
                payload.t <=
                exp.lastTimestamp
            ) {

                return res.sendStatus(202);
            }

            exp.lastTimestamp =
                payload.t;

            /* =====================================
               VALIDATION
            ===================================== */

            if (

                payload.t > 100000 ||

                payload.buffer_s < 0 ||

                payload.buffer_s > 100 ||

                payload.bitrate < 0 ||

                payload.bitrate > 100000 ||

                payload.throughput < 0 ||

                payload.throughput > 500000 ||

                payload.rtt_ms < 0 ||

                payload.rtt_ms > 5000 ||

                payload.queue_delay_ms < 0 ||

                payload.queue_delay_ms > 5000 ||

                payload.jitter_ms < 0 ||

                payload.jitter_ms > 5000 ||

                payload.packet_loss < 0 ||

                payload.packet_loss > 100 ||

                payload.cross_traffic < 0 ||

                payload.cross_traffic > 1
            ) {

                return res.status(400).json({

                    error:
                        "invalid telemetry"
                });
            }

            const accepted =
                telemetryManager.addClient(

                    experiment_id,

                    payload
                );

            if (!accepted) {

                return res.status(202).json({
                    accepted: false,
                    reason:
                        "duplicate_or_rejected_sample"
                });
            }

            res.sendStatus(200);

        } catch (err) {

            console.error(
                "Telemetry error:",
                err
            );

            res.status(500).json({

                error:
                    "telemetry failure"
            });
        }
    }
);

/* =====================================================
   FINALIZE
===================================================== */

app.post(
    "/api/experiment/finalize",

    (req, res) => {

        try {

            const experiment_id =
                safeString(
                    req.body.experiment_id
                );

            const exp =
                experimentState.get(
                    experiment_id
                );

            if (!exp) {

                return res.status(404).json({

                    error:
                        "experiment not found"
                });
            }

            if (exp.finalized) {

                return res.status(409).json({

                    error:
                        "already finalized"
                });
            }

            exp.finalized = true;

            const result =
                telemetryManager.finalize(
                    experiment_id
                );

            if (!result) {

                return res.status(404).json({

                    error:
                        "finalization failed"
                });
            }

            res.json(result);

        } catch (err) {

            console.error(
                "Finalize error:",
                err
            );

            res.status(500).json({

                error:
                    "finalize failure"
            });
        }
    }
);

/* =====================================================
   DEFAULT TRACE
===================================================== */

app.get(
    "/api/defaultTrace",

    (req, res) => {

        try {

            const cleanToken = (value, fallback) => {
                const text =
                    String(value || fallback || "")
                        .trim();

                return /^[A-Za-z0-9_.-]+$/.test(text)
                    ? text
                    : fallback;
            };

            const profile =
                cleanToken(
                    req.query.profile ||
                    process.env.DEFAULT_TRACE_PROFILE,
                    "stable_wifi_easy"
                );

            const seed =
                cleanToken(
                    req.query.seed ||
                    process.env.DEFAULT_TRACE_SEED,
                    "42"
                );

            const tracesRoot =
                process.env.TRACES_ROOT ||
                path.join(
                    __dirname,
                    "experiments",
                    "traces",
                    "generated"
                );

            let resolvedProfile =
                profile;

            let resolvedSeed =
                seed;

            let tracePath = path.join(
                tracesRoot,
                resolvedProfile,
                `${resolvedProfile}_seed${resolvedSeed}.json`
            );

            if (!fs.existsSync(tracePath)) {

                const generatorPath =
                    path.join(
                        __dirname,
                        "experiments",
                        "traces",
                        "generate_traces.py"
                    );

                if (fs.existsSync(generatorPath)) {

                    try {

                        const generated =
                            spawnSync(
                                "python3",
                                [
                                    generatorPath,
                                    "--output-root",
                                    tracesRoot,
                                    "--seeds",
                                    resolvedSeed
                                ],
                                {
                                    cwd:
                                        path.join(
                                            __dirname,
                                            ".."
                                        ),
                                    encoding:
                                        "utf8",
                                    timeout:
                                        15000
                                }
                            );

                        if (generated.status !== 0) {

                            console.warn(
                                "Default trace self-generation failed:",
                                generated.stderr || generated.stdout
                            );
                        }

                    } catch (generateErr) {

                        console.warn(
                            "Default trace self-generation error:",
                            generateErr.message
                        );
                    }
                }

                tracePath = path.join(
                    tracesRoot,
                    resolvedProfile,
                    `${resolvedProfile}_seed${resolvedSeed}.json`
                );
            }

            if (!fs.existsSync(tracePath)) {

                const pickFirstGeneratedTrace = () => {

                    if (!fs.existsSync(tracesRoot)) {

                        return null;
                    }

                    const profileDirs =
                        fs.readdirSync(
                            tracesRoot,
                            {
                                withFileTypes:
                                    true
                            }
                        )
                            .filter((entry) => entry.isDirectory())
                            .map((entry) => entry.name)
                            .sort();

                    const orderedProfiles = [

                        resolvedProfile,

                        ...profileDirs.filter(
                            (entry) => entry !== resolvedProfile
                        )
                    ];

                    for (const candidateProfile of orderedProfiles) {

                        const candidateDir = path.join(
                            tracesRoot,
                            candidateProfile
                        );

                        if (!fs.existsSync(candidateDir)) {

                            continue;
                        }

                        const traceFile =
                            fs.readdirSync(candidateDir)
                                .filter((file) =>
                                    file.startsWith(
                                        `${candidateProfile}_seed`
                                    ) &&
                                    file.endsWith(".json")
                                )
                                .sort()[0];

                        if (!traceFile) {

                            continue;
                        }

                        const seedMatch =
                            traceFile.match(/_seed([^.]+)\.json$/);

                        return {

                            profile:
                                candidateProfile,

                            seed:
                                seedMatch
                                    ? seedMatch[1]
                                    : resolvedSeed,

                            path:
                                path.join(
                                    candidateDir,
                                    traceFile
                                )
                        };
                    }

                    return null;
                };

                const fallbackTrace =
                    pickFirstGeneratedTrace();

                if (!fallbackTrace) {

                    return res.status(404).json({

                        error:
                            "trace missing",

                        profile,

                        seed,

                        tracePath
                    });
                }

                resolvedProfile =
                    fallbackTrace.profile;

                resolvedSeed =
                    fallbackTrace.seed;

                tracePath =
                    fallbackTrace.path;
            }

            const trace = JSON.parse(

                fs.readFileSync(
                    tracePath,
                    "utf8"
                )
            );

            res.set({

                "Cache-Control":
                    "no-store, no-cache, must-revalidate",

                "Pragma":
                    "no-cache",

                "Expires":
                    "0"
            });

            res.json(trace);

        } catch (err) {

            console.error(
                "Default trace error:",
                err
            );

            res.status(500).json({

                error:
                    "trace failure"
            });
        }
    }
);

/* =====================================================
   STRESS-NG
===================================================== */

let currentStressProcess =
    null;

function cleanupStress() {

    if (currentStressProcess) {

        console.log(
            "🛑 Cleaning stress-ng"
        );

        currentStressProcess.kill();

        currentStressProcess = null;
    }
}

process.on(
    "exit",
    cleanupStress
);

process.on(
    "SIGINT",
    () => {

        cleanupStress();

        process.exit(0);
    }
);

process.on(
    "SIGTERM",
    () => {

        cleanupStress();

        process.exit(0);
    }
);

app.post(
    "/api/stress",

    (req, res) => {

        try {

            const action =
                safeString(
                    req.body.action
                );

            const cpuLoad =
                sanitizeMetric(
                    req.body.cpuLoad,
                    0
                );

            const ramLoad =
                sanitizeMetric(
                    req.body.ramLoad,
                    0
                );

            const timeout =
                sanitizeMetric(
                    req.body.timeout,
                    120
                );

            if (action === "start") {

                cleanupStress();

                const args = [

                    "--cpu",
                    "0",

                    "--cpu-load",
                    cpuLoad.toString(),

                    "--timeout",
                    `${timeout}s`
                ];

                if (ramLoad > 0) {

                    args.push(

                        "--vm",
                        "1",

                        "--vm-bytes",
                        `${ramLoad}%`
                    );
                }

                currentStressProcess =
                    spawn(
                        "stress-ng",
                        args
                    );

                currentStressProcess.on(
                    "error",
                    err => {

                        console.error(
                            "stress-ng error:",
                            err.message
                        );
                    }
                );

                return res.json({
                    status: "started"
                });
            }

            if (action === "stop") {

                cleanupStress();

                return res.json({
                    status: "stopped"
                });
            }

            res.status(400).json({
                error:
                    "invalid action"
            });

        } catch (err) {

            console.error(
                "Stress route failed:",
                err
            );

            res.status(500).json({

                error:
                    "stress failure"
            });
        }
    }
);

/* =====================================================
   CPU
===================================================== */

let lastLinuxSnapshot =
    null;

function getCpuPercentLinux() {

    try {

        const stat =
            fs.readFileSync(
                "/proc/stat",
                "utf8"
            );

        const cpuLine =
            stat.split("\n")[0];

        const parts =
            cpuLine

                .trim()

                .split(/\s+/)

                .slice(1)

                .map(Number);

        const idle =
            parts[3];

        const total =
            parts.reduce(
                (a, b) => a + b,
                0
            );

        if (!lastLinuxSnapshot) {

            lastLinuxSnapshot = {
                idle,
                total
            };

            return 0;
        }

        const idleDelta =

            idle -
            lastLinuxSnapshot.idle;

        const totalDelta =

            total -
            lastLinuxSnapshot.total;

        lastLinuxSnapshot = {
            idle,
            total
        };

        if (totalDelta <= 0) {
            return 0;
        }

        const usage =

            100 *

            (
                1 -
                idleDelta / totalDelta
            );

        return Math.max(
            0,
            Math.min(
                usage,
                100
            )
        );

    } catch {

        return 0;
    }
}

/* =====================================================
   MEMORY
===================================================== */

function getMemoryStats() {

    const totalMem =
        os.totalmem();

    const freeMem =
        os.freemem();

    const usedMem =
        totalMem - freeMem;

    const ramPercent =

        100 *

        (
            usedMem / totalMem
        );

    return {

        ramPercent,

        usedMem,

        totalMem
    };
}

/* =====================================================
   SERVER STATUS
===================================================== */

app.get(
    "/api/server-status",

    (req, res) => {

        try {

            let cpuPercent = 0;

            if (
                process.platform === "linux"
            ) {

                cpuPercent =
                    getCpuPercentLinux();

            } else {

                cpuPercent =
                    Math.max(
                        0,
                        Math.min(
                            os.loadavg()[0] * 100,
                            100
                        )
                    );
            }

            const mem =
                getMemoryStats();

            res.json({

                cpu_percent:
                    Number(
                        cpuPercent.toFixed(2)
                    ),

                load_avg:
                    os.loadavg()[0] || 0,

                ram_percent:
                    Number(
                        mem.ramPercent.toFixed(2)
                    ),

                ram_used_mb:
                    Number(
                        (
                            mem.usedMem /
                            1024 /
                            1024
                        ).toFixed(2)
                    ),

                ram_total_mb:
                    Number(
                        (
                            mem.totalMem /
                            1024 /
                            1024
                        ).toFixed(2)
                    )
            });

        } catch (err) {

            console.error(
                "Server status error:",
                err
            );

            res.status(500).json({

                cpu_percent: 0,

                load_avg: 0,

                ram_percent: 0,

                ram_used_mb: 0,

                ram_total_mb: 0
            });
        }
    }
);

/* =====================================================
   STATIC
===================================================== */

app.use(
    express.static(
        FRONTEND_PUBLIC_PATH,
        {

            etag: false,

            lastModified: false,

            setHeaders: res => {

                res.setHeader(
                    "Cache-Control",
                    "no-store"
                );
            }
        }
    )
);

app.use(
    "/vendor/hls.js",

    express.static(
        path.join(
            __dirname,
            "node_modules",
            "hls.js",
            "dist"
        ),
        {
            etag: false,

            lastModified: false,

            setHeaders: res => {

                res.setHeader(
                    "Cache-Control",
                    "no-store"
                );
            }
        }
    )
);

app.use(
    "/hls",

    express.static(

        process.env.HLS_PATH ||

        path.join(
            __dirname,
            "hls"
        ),

        {
            etag: false,

            lastModified: false,

            setHeaders: res => {

                res.setHeader(
                    "Cache-Control",
                    "no-store"
                );
            }
        }
    )
);

app.use(

    "/abr",

    express.static(

        path.join(
            FRONTEND_PUBLIC_PATH,
            "abr"
        ),

        {

            etag: false,

            setHeaders: (
                res,
                filePath
            ) => {

                res.setHeader(
                    "Cache-Control",
                    "no-store"
                );

                if (
                    filePath.endsWith(".js")
                ) {

                    res.set(
                        "Content-Type",
                        "application/javascript"
                    );
                }

                if (
                    filePath.endsWith(".onnx")
                ) {

                    res.set(
                        "Content-Type",
                        "application/octet-stream"
                    );
                }
            }
        }
    )
);

/* =====================================================
   ROUTES
===================================================== */

app.get("/", (req, res) => {

    res.sendFile(

        path.join(
            FRONTEND_PUBLIC_PATH,
            "index.html"
        )
    );
});

app.get("/favicon.ico", (req, res) => {

    res.status(204).end();
});

app.get("/health", (req, res) => {

    res.json({

        status: "OK",

        uptime_sec:
            Math.round(
                process.uptime()
            ),

        active_experiments:
            experimentState.size,

        memory_mb:
            Math.round(

                process.memoryUsage().rss /

                1024 /

                1024
            ),

        timestamp:
            Date.now()
    });
});

/* =====================================================
   GLOBAL ERROR HANDLER
===================================================== */

app.use((err, req, res, next) => {

    console.error(
        "Unhandled Express error:",
        err
    );

    res.status(500).json({

        error:
            "internal server error"
    });
});

/* =====================================================
   START
===================================================== */

app.listen(
    PORT,
    "0.0.0.0",

    () => {

        console.log(
            "=================================="
        );

        console.log(
            "🚀 ML Streaming Backend Running"
        );

        console.log(
            `📂 Frontend Path: ${FRONTEND_PUBLIC_PATH}`
        );

        console.log(
            `🌐 Port: ${PORT}`
        );

        console.log(
            "=================================="
        );
    }
);
