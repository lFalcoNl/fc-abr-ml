const crypto = require("crypto");
const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");

const puppeteer = require("puppeteer");

const CONFIG = require("./config");
const {
    QOE_OBJECTIVE_VERSION,
    summarizeQoE
} = require("./qoe");

const BITRATE_LADDER =
    [200, 400, 800, 1500, 3000, 6000, 10000, 16000];

// ---- FC-ABR browser-calibration knobs (env -> window global injection) ----
// Read once at startup; injected into every page BEFORE app scripts run, so the
// FcabrPolicy constructor sees the calibrated kappa / bFloor (and delta/H/max_up).
// Absent/empty env vars are left undefined so the policy keeps its sim defaults.
const FCABR_KNOBS = (() => {
    const pick = k => {
        const v = process.env[k];
        return (v === undefined || v === "") ? undefined : Number(v);
    };
    return {
        kappa: pick("FCABR_KAPPA"),
        bfloor: pick("FCABR_BFLOOR"),
        bufaware: pick("FCABR_BUFAWARE"),
        delta: pick("FCABR_DELTA"),
        h: pick("FCABR_H"),
        maxup: pick("FCABR_MAXUP")
    };
})();

function ensureDir(dir) {

    if (!fs.existsSync(dir)) {

        fs.mkdirSync(
            dir,
            { recursive: true }
        );
    }
}

function sleep(ms) {

    return new Promise(
        resolve => setTimeout(resolve, ms)
    );
}

function sha256(buffer) {

    return crypto
        .createHash("sha256")
        .update(buffer)
        .digest("hex");
}

async function httpJson(
    url,
    options = {}
) {

    const response =
        await fetch(url, {

            ...options,

            headers: {
                "Content-Type": "application/json",
                ...(options.headers || {})
            }
        });

    const text =
        await response.text();

    let body = null;

    if (text) {

        try {
            body = JSON.parse(text);
        } catch {
            body = { raw: text };
        }
    }

    if (!response.ok) {

        const error =
            new Error(
                `HTTP ${response.status} ${url}`
            );

        error.status =
            response.status;

        error.body =
            body;

        throw error;
    }

    return body;
}

function loadTrace(
    profile,
    seed
) {

    const tracesRoot =
        process.env.TRACES_ROOT ||
        path.join(
            __dirname,
            "traces",
            "generated"
        );

    const tracePath =
        path.join(
            tracesRoot,
            profile,
            `${profile}_seed${seed}.json`
        );

    if (!fs.existsSync(tracePath)) {
        const generatorPath =
            path.join(
                __dirname,
                "traces",
                "generate_traces.py"
            );

        if (fs.existsSync(generatorPath)) {
            const generated =
                spawnSync(
                    "python3",
                    [
                        generatorPath,
                        "--output-root",
                        tracesRoot,
                        "--seeds",
                        String(seed),
                        "--duration",
                        String(CONFIG.RUN_DURATION_SEC > 0
                            ? CONFIG.RUN_DURATION_SEC
                            : 120)
                    ],
                    {
                        cwd:
                            path.join(__dirname, "..", ".."),
                        encoding:
                            "utf8",
                        timeout:
                            30000
                    }
                );

            if (generated.status !== 0) {
                throw new Error(
                    `Missing trace and generation failed for ${profile} seed ${seed}: ` +
                    (generated.stderr || generated.stdout || "unknown generator failure")
                );
            }
        }
    }

    if (!fs.existsSync(tracePath)) {

        throw new Error(
            `Missing trace after preflight generation: ${tracePath}`
        );
    }

    const raw =
        fs.readFileSync(tracePath);

    const trace =
        JSON.parse(raw.toString("utf8"));

    return {
        trace,
        tracePath,
        traceHash:
            sha256(raw)
    };
}

function summarize(results) {

    const finite =
        results.filter(r =>
            Number.isFinite(r.qoe) &&
            Number.isFinite(r.bitrate) &&
            Number.isFinite(r.buffer) &&
            Number.isFinite(r.throughput)
        );

    const avg = key => {

        if (!finite.length) {
            return 0;
        }

        return finite.reduce(
            (sum, item) =>
                sum + (Number(item[key]) || 0),
            0
        ) / finite.length;
    };

    const nearestLadderBitrate = value => {
        const numeric =
            Number(value) || 0;

        return BITRATE_LADDER.reduce(
            (best, candidate) =>
                Math.abs(candidate - numeric) <
                Math.abs(best - numeric)
                    ? candidate
                    : best,
            BITRATE_LADDER[0]
        );
    };

    const percentAt = (key, bitrate) => {
        if (!finite.length) {
            return 0;
        }

        const count =
            finite.filter(item =>
                nearestLadderBitrate(item[key]) === bitrate
            ).length;

        return Number(
            ((count / finite.length) * 100).toFixed(4)
        );
    };

    const qoeSummary =
        summarizeQoE(finite);

    return {
        samples:
            finite.length,

        avgQoe:
            qoeSummary.mean_interval_qoe,

        mean_qoe:
            qoeSummary.mean_qoe,

        final_qoe:
            qoeSummary.final_qoe,

        session_qoe:
            qoeSummary.session_qoe,

        mean_interval_qoe:
            qoeSummary.mean_interval_qoe,

        qoe_objective_version:
            QOE_OBJECTIVE_VERSION,

        qoe_penalties:
            qoeSummary.qoe_penalties,

        ...qoeSummary,

        avgBitrate:
            avg("bitrate"),

        mean_bitrate:
            avg("bitrate"),

        mean_delivered_bitrate:
            avg("delivered_bitrate") || avg("bitrate"),

        mean_target_bitrate:
            avg("target_bitrate") || avg("targetBitrate"),

        mean_target_delivered_gap_kbps:
            avg("target_delivered_gap_kbps") ||
            avg("targetDeliveredGapKbps"),

        // Diagnostic per-rung occupancy. Key names are stable labels meaning
        // lowest / near-lowest / high / top rung; probe values track the
        // 8-rung 144p->4K ladder (lowest=200, near-lowest=400, high=6000,
        // top=16000).
        percent_time_at_707:
            percentAt("delivered_bitrate", 200),

        percent_time_at_1390:
            percentAt("delivered_bitrate", 400),

        percent_time_at_3937:
            percentAt("delivered_bitrate", 6000),

        percent_time_at_7435:
            percentAt("delivered_bitrate", 16000),

        percent_target_at_707:
            percentAt("target_bitrate", 200),

        percent_target_at_1390:
            percentAt("target_bitrate", 400),

        percent_target_at_3937:
            percentAt("target_bitrate", 6000),

        percent_target_at_7435:
            percentAt("target_bitrate", 16000),

        avgBuffer:
            avg("buffer"),

        mean_buffer:
            avg("buffer"),

        avgThroughput:
            avg("throughput"),

        mean_throughput:
            avg("throughput"),

        avgLatency:
            avg("rtt_latency"),

        mean_rtt:
            avg("rtt_latency"),

        avgInference:
            avg("inference"),

        mean_inference_latency:
            avg("inference"),

        avgCpu:
            avg("cpu"),

        avgRam:
            avg("ram"),

        stalls:
            qoeSummary.total_stalls,

        total_stalls:
            qoeSummary.total_stalls,

        stallDuration:
            qoeSummary.total_stall_duration_s,

        total_stall_duration_s:
            qoeSummary.total_stall_duration_s,

        rebuffer_ratio:
            qoeSummary.rebuffer_ratio,

        switches:
            qoeSummary.total_switches,

        total_switches:
            qoeSummary.total_switches
    };
}

function writeJson(
    dir,
    filename,
    payload
) {

    ensureDir(dir);

    const fullPath =
        path.join(dir, filename);

    fs.writeFileSync(
        fullPath,
        JSON.stringify(payload, null, 2)
    );

    return fullPath;
}

function formatCell(value, width) {

    const text =
        String(value ?? "");

    return text.length > width
        ? text.slice(0, width - 1) + "…"
        : text.padEnd(width, " ");
}

function clearConsole() {

    if (process.env.LIVE_TABLE === "0") {

        return;
    }

    process.stdout.write("\x1b[2J\x1b[H");
}

function printLiveTable(
    active,
    completed,
    failed,
    total
) {

    clearConsole();

    const columns = [
        ["experiment", 28],
        ["algorithm", 10],
        ["trace", 20],
        ["seed", 6],
        ["elapsed", 8],
        ["tp", 8],
        ["rtt", 7],
        ["br", 8],
        ["buf", 7],
        ["qoe", 7],
        ["stalls", 7],
        ["stall_s", 8],
        ["sw", 4],
        ["cpu", 6],
        ["ram", 6],
        ["inf", 7],
        ["state", 9],
        ["hls", 18]
    ];

    const header =
        columns.map(([name, width]) =>
            formatCell(name, width)
        ).join(" ");

    const sep =
        columns.map(([, width]) =>
            "-".repeat(width)
        ).join(" ");

    const rowValues = [
        active.experiment || "",
        active.algo || "",
        active.profile || "",
        active.seed || "",
        `${active.elapsed || 0}/${active.duration || 0}`,
        Number(active.throughput || 0).toFixed(0),
        Number(active.rtt || 0).toFixed(0),
        Number(active.bitrate || 0).toFixed(0),
        Number(active.buffer || 0).toFixed(1),
        Number(active.qoe || 0).toFixed(1),
        active.stalls || 0,
        Number(active.stallDuration || 0).toFixed(1),
        active.switches || 0,
        Number(active.cpu || 0).toFixed(0),
        Number(active.ram || 0).toFixed(0),
        Number(active.inference || 0).toFixed(2),
        active.playbackState || "",
        active.hlsStatus || ""
    ];

    const row =
        rowValues.map((value, index) =>
            formatCell(
                value,
                columns[index][1]
            )
        ).join(" ");

    process.stdout.write(
        [
            `Research suite ${completed}/${total} completed, ${failed} failed`,
            header,
            sep,
            row,
            "",
            "Recent completed runs:"
        ].join("\n")
    );

    const recent =
        active.recent || [];

    for (const item of recent.slice(-8)) {

        process.stdout.write(
            `\n${item.experiment} | QoE=${item.qoe.toFixed(2)} ` +
            `BR=${item.bitrate.toFixed(0)} ` +
            `stall=${item.stalls}/${item.stallDuration.toFixed(1)}s ` +
            `sw=${item.switches}`
        );
    }

    process.stdout.write("\n");
}

async function setStress(
    action,
    timeout
) {

    try {

        await httpJson(
            `${CONFIG.BASE_URL}/api/stress`,
            {
                method: "POST",
                body: JSON.stringify({
                    action,
                    cpuLoad:
                        CONFIG.STRESS_CPU_LOAD,
                    ramLoad:
                        CONFIG.STRESS_RAM_LOAD,
                    timeout
                })
            }
        );

    } catch (err) {

        console.warn(
            `stress-ng ${action} failed:`,
            err.message
        );
    }
}

async function waitForServer() {

    const deadline =
        Date.now() + 60000;

    while (Date.now() < deadline) {

        try {

            await httpJson(
                `${CONFIG.BASE_URL}/health`
            );

            return;

        } catch {

            await sleep(1000);
        }
    }

    throw new Error(
        `Backend not healthy: ${CONFIG.BASE_URL}`
    );
}

async function readTelemetry(page) {

    return page.evaluate(() => {

        const getNum = id => {

            const el =
                document.getElementById(id);

            if (!el) {
                return 0;
            }

            return parseFloat(
                el.innerText.replace(
                    /[^0-9.-]/g,
                    ""
                )
            ) || 0;
        };

        const video =
            document.querySelector("video");

        const playerState =
            window.__PLAYER_STATE__ || {};

        const traceInfo =
            window.traceReplay?.info?.() || {};

        const traceSample =
            window.traceReplay?.current?.() || {};

        return {
            videoTime:
                video ? video.currentTime : 0,
            readyState:
                video ? video.readyState : 0,
            paused:
                video ? video.paused : true,
            elapsed:
                playerState.elapsedTestSec || 0,
            bitrate:
                getNum("bitrateVal"),
            targetBitrate:
                getNum("targetBitrateVal"),
            buffer:
                getNum("bufferVal"),
            rawBuffer:
                playerState.rawBuffer || 0,
            throughput:
                getNum("throughputVal"),
            rtt:
                getNum("pingVal"),
            stalls:
                getNum("stallVal"),
            switches:
                getNum("switchVal"),
            stallChain:
                getNum("stallChainVal"),
            stallDuration:
                playerState.totalStallDuration || 0,
            qoe:
                getNum("qoeVal"),
            qoeRolling5:
                Array.isArray(playerState.qoeHistory) &&
                playerState.qoeHistory.length
                    ? playerState.qoeHistory
                        .slice(-5)
                        .reduce((sum, item) => sum + item, 0) /
                        playerState.qoeHistory.slice(-5).length
                    : getNum("qoeVal"),
            qoeTrend:
                Array.isArray(playerState.qoeHistory) &&
                playerState.qoeHistory.length >= 2
                    ? playerState.qoeHistory[
                        playerState.qoeHistory.length - 1
                    ] - playerState.qoeHistory[
                        Math.max(
                            0,
                            playerState.qoeHistory.length - 5
                        )
                    ]
                    : 0,
            inference:
                getNum("inferenceVal"),
            cpu:
                getNum("cpuVal"),
            ram:
                getNum("ramVal"),
            tpTrend:
                window.__tpTrend || 0,
            bufferTrend:
                window.__bufferTrend || 0,
            rttTrend:
                window.__rttTrend || 0,
            traceIndex:
                traceInfo.index || 0,
            traceBw:
                traceSample.bw || 0,
            traceLatency:
                traceSample.latency || 0,
            traceQueueDelay:
                traceSample.queue_delay || 0,
            traceJitter:
                traceSample.jitter || 0,
            tracePacketLoss:
                traceSample.packet_loss || 0,
            traceCrossTraffic:
                traceSample.cross_traffic || 0,
            tracePhase:
                traceSample.phase || "",
            manifestParsed:
                !!playerState.manifestParsed,
            firstFragmentBuffered:
                !!playerState.firstFragmentBuffered,
            bufferedRanges:
                playerState.bufferedRanges || [],
            activeBufferStart:
                playerState.activeBufferStart || 0,
            activeBufferEnd:
                playerState.activeBufferEnd || 0,
            activeBufferGap:
                playerState.activeBufferGap || 0,
            bufferedRangeCount:
                Array.isArray(playerState.bufferedRanges)
                    ? playerState.bufferedRanges.length
                    : 0,
            lastHlsWarning:
                playerState.lastHlsWarning || "",
            hlsWarningCount:
                playerState.hlsWarningCount || 0,
            hlsWarningClassCounts:
                playerState.hlsWarningClassCounts || {},
            hlsFatalCount:
                playerState.hlsFatalCount || 0,
            timeSinceLastSwitch:
                playerState.lastSwitchAt
                    ? (Date.now() - playerState.lastSwitchAt) / 1000
                    : 30,
            timeSinceLastStall:
                playerState.lastStallAt
                    ? (Date.now() - playerState.lastStallAt) / 1000
                    : 60,
            startupCompleted:
                !!(
                    playerState.manifestParsed &&
                    playerState.firstFragmentBuffered &&
                    playerState.playbackStartedAt
                ),
            hlsEmergencyRecoveryCount:
                playerState.hlsEmergencyRecoveryCount || 0,
            fastAlgorithmUpgradeCount:
                playerState.fastAlgorithmUpgradeCount || 0,
            hlsDefaultAbrOverrideCount:
                playerState.hlsDefaultAbrOverrideCount || 0,
            hlsStartupManualAlignmentCount:
                playerState.hlsStartupManualAlignmentCount || 0,
            hlsLevelDriftGuardCount:
                playerState.hlsLevelDriftGuardCount || 0,
            hlsManualLevelDriftCount:
                playerState.hlsManualLevelDriftCount || 0,
            hlsAutoLevelEnabled:
                playerState.hlsAutoLevelEnabled ? 1 : 0,
            hlsManualLevel:
                playerState.hlsManualLevel ?? -2,
            lastHlsControlDrift:
                playerState.lastHlsControlDrift || null,
            lastAlgorithmLevel:
                playerState.lastAlgorithmLevel,
            lastAlgorithmBitrate:
                playerState.lastAlgorithmBitrate || 0,
            lastAlgorithmDecisionSource:
                playerState.lastAlgorithmDecisionSource || "",
            lastLevelSwitchSource:
                playerState.lastLevelSwitchSource || "",
            levelSwitchSourceCounts:
                playerState.levelSwitchSourceCounts || {},
            advancedStartupBootstrap:
                playerState.advancedStartupBootstrap || null,
            lastLoaderDebug:
                playerState.lastLoaderDebug || null,
            lastFragmentDebug:
                playerState.lastFragmentDebug || null,
            mlDecision:
                playerState.mlDecisionDebug ||
                window.lastMLDecision ||
                null
        };
    });
}

async function executeTrace(
    page,
    trace,
    metadata,
    progress
) {

    const results = [];

    const started =
        Date.now();

    const duration =
        CONFIG.RUN_DURATION_SEC > 0
            ? Math.min(
                trace.data.length,
                CONFIG.RUN_DURATION_SEC
            )
            : trace.data.length;

    for (let t = 0; t < duration; t++) {

        const target =
            started + ((t + 1) * 1000);

        const wait =
            target - Date.now();

        if (wait > 0) {
            await sleep(wait);
        }

        const telemetry =
            await readTelemetry(page);

        const record = {
            sample_index:
                t,

            sample_time_s:
                t + 1,

            expTime:
                telemetry.elapsed || t,
            runnerTime:
                t,
            traceIndex:
                telemetry.traceIndex,
            traceBw:
                telemetry.traceBw,
            traceLatency:
                telemetry.traceLatency,
            tracePhase:
                telemetry.tracePhase,
            queue_delay_ms:
                telemetry.traceQueueDelay,
            jitter_ms:
                telemetry.traceJitter,
            packet_loss:
                telemetry.tracePacketLoss,
            cross_traffic:
                telemetry.traceCrossTraffic,
            bitrate:
                telemetry.bitrate,
            delivered_bitrate:
                telemetry.bitrate,
            deliveredBitrate:
                telemetry.bitrate,
            targetBitrate:
                telemetry.targetBitrate,
            target_bitrate:
                telemetry.targetBitrate ||
                telemetry.lastAlgorithmBitrate ||
                telemetry.bitrate,
            algorithm_target_bitrate:
                telemetry.lastAlgorithmBitrate ||
                telemetry.targetBitrate ||
                telemetry.bitrate,
            algorithmTargetBitrate:
                telemetry.lastAlgorithmBitrate ||
                telemetry.targetBitrate ||
                telemetry.bitrate,
            target_delivered_gap_kbps:
                (
                    telemetry.targetBitrate ||
                    telemetry.lastAlgorithmBitrate ||
                    telemetry.bitrate
                ) -
                telemetry.bitrate,
            targetDeliveredGapKbps:
                (
                    telemetry.targetBitrate ||
                    telemetry.lastAlgorithmBitrate ||
                    telemetry.bitrate
                ) -
                telemetry.bitrate,
            currentBitrate:
                telemetry.bitrate,
            current_bitrate:
                telemetry.bitrate,
            throughput:
                telemetry.throughput,
            buffer:
                telemetry.buffer,
            raw_buffer_s:
                telemetry.rawBuffer,
            rtt_latency:
                telemetry.rtt,
            latency:
                telemetry.rtt,
            stalls:
                telemetry.stalls,
            switches:
                telemetry.switches,
            stallChain:
                telemetry.stallChain,
            stallDuration:
                telemetry.stallDuration,
            qoe:
                telemetry.qoe,
            qoe_rolling_5s:
                telemetry.qoeRolling5,
            qoe_trend:
                telemetry.qoeTrend,
            inference:
                telemetry.inference,
            inference_latency_ms:
                telemetry.inference,
            cpu:
                telemetry.cpu,
            cpu_percent:
                telemetry.cpu,
            ram:
                telemetry.ram,
            ram_percent:
                telemetry.ram,
            pressure:
                telemetry.bitrate /
                Math.max(
                    telemetry.throughput,
                    1
                ),
            tpTrend:
                telemetry.tpTrend,
            bufferTrend:
                telemetry.bufferTrend,
            rttTrend:
                telemetry.rttTrend,
            videoTime:
                telemetry.videoTime,
            readyState:
                telemetry.readyState,
            paused:
                telemetry.paused,
            playbackState:
                telemetry.paused
                    ? "PAUSED"
                    : telemetry.readyState < 2
                        ? "STALL"
                        : "PLAYING",
            bufferedRanges:
                telemetry.bufferedRanges,
            activeBufferStart:
                telemetry.activeBufferStart,
            activeBufferEnd:
                telemetry.activeBufferEnd,
            activeBufferGap:
                telemetry.activeBufferGap,
            active_buffer_gap_s:
                telemetry.activeBufferGap,
            buffered_range_count:
                telemetry.bufferedRangeCount,
            video_ready_state:
                telemetry.readyState,
            startup_completed:
                telemetry.startupCompleted,
            time_since_last_switch_s:
                telemetry.timeSinceLastSwitch,
            time_since_last_stall_s:
                telemetry.timeSinceLastStall,
            hlsWarningCount:
                telemetry.hlsWarningCount,
            hls_warning_count:
                telemetry.hlsWarningCount,
            hlsWarningClassCounts:
                telemetry.hlsWarningClassCounts,
            hlsFatalCount:
                telemetry.hlsFatalCount,
            hls_fatal_count:
                telemetry.hlsFatalCount,
            hlsEmergencyRecoveryCount:
                telemetry.hlsEmergencyRecoveryCount,
            fastAlgorithmUpgradeCount:
                telemetry.fastAlgorithmUpgradeCount,
            hlsDefaultAbrOverrideCount:
                telemetry.hlsDefaultAbrOverrideCount,
            hlsStartupManualAlignmentCount:
                telemetry.hlsStartupManualAlignmentCount,
            hlsLevelDriftGuardCount:
                telemetry.hlsLevelDriftGuardCount,
            hlsManualLevelDriftCount:
                telemetry.hlsManualLevelDriftCount,
            hlsAutoLevelEnabled:
                telemetry.hlsAutoLevelEnabled,
            hlsManualLevel:
                telemetry.hlsManualLevel,
            lastHlsControlDrift:
                telemetry.lastHlsControlDrift,
            lastAlgorithmLevel:
                telemetry.lastAlgorithmLevel,
            lastAlgorithmBitrate:
                telemetry.lastAlgorithmBitrate,
            lastAlgorithmDecisionSource:
                telemetry.lastAlgorithmDecisionSource,
            lastLevelSwitchSource:
                telemetry.lastLevelSwitchSource,
            levelSwitchSourceCounts:
                telemetry.levelSwitchSourceCounts,
            advancedStartupBootstrap:
                telemetry.advancedStartupBootstrap,
            lastHlsWarning:
                telemetry.lastHlsWarning,
            lastLoaderDebug:
                telemetry.lastLoaderDebug,
            lastFragmentDebug:
                telemetry.lastFragmentDebug,
            mlDecision:
                telemetry.mlDecision
        };

        if (
            Number.isFinite(record.qoe) &&
            Number.isFinite(record.bitrate) &&
            Number.isFinite(record.buffer) &&
            Number.isFinite(record.throughput)
        ) {
            results.push(record);
        }

        printLiveTable(
            {
                experiment:
                    metadata.experimentId,
                algo:
                    metadata.algo,
                profile:
                    metadata.profile,
                seed:
                    metadata.seed,
                elapsed:
                    t + 1,
                duration,
                throughput:
                    record.throughput,
                rtt:
                    record.rtt_latency,
                bitrate:
                    record.bitrate,
                buffer:
                    record.buffer,
                qoe:
                    record.qoe,
                stalls:
                    record.stalls,
                stallDuration:
                    record.stallDuration,
                switches:
                    record.switches,
                cpu:
                    record.cpu,
                ram:
                    record.ram,
                inference:
                    record.inference,
                playbackState:
                    record.playbackState,
                hlsStatus:
                    record.hlsFatalCount > 0
                        ? `fatal:${record.hlsFatalCount}`
                        : record.hlsWarningCount > 0
                            ? `warn:${record.hlsWarningCount}`
                            : "ok",
                recent:
                    progress.recent
            },
            progress.completed,
            progress.failed,
            progress.total
        );
    }

    return results;
}

async function runExperiment(
    browser,
    profile,
    algo,
    seed,
    round,
    progress
) {

    const {
        trace,
        tracePath,
        traceHash
    } = loadTrace(profile, seed);

    const experimentId =
        `R${round}_${algo}_${profile}_seed${seed}`;

    const filename =
        `${experimentId}.json`;

    const consoleMessages = [];

    const requestFailures = [];

    const page =
        await browser.newPage();

    // Inject FC-ABR calibration knobs before any page script executes.
    await page.evaluateOnNewDocument(knobs => {
        if (knobs.kappa !== undefined && !Number.isNaN(knobs.kappa)) {
            window.__FCABR_KAPPA__ = knobs.kappa;
        }
        if (knobs.bfloor !== undefined && !Number.isNaN(knobs.bfloor)) {
            window.__FCABR_BFLOOR__ = knobs.bfloor;
        }
        if (knobs.bufaware !== undefined && !Number.isNaN(knobs.bufaware)) {
            window.__FCABR_BUFAWARE__ = knobs.bufaware;
        }
        if (knobs.delta !== undefined && !Number.isNaN(knobs.delta)) {
            window.__FCABR_DELTA__ = knobs.delta;
        }
        if (knobs.h !== undefined && !Number.isNaN(knobs.h)) {
            window.__FCABR_H__ = knobs.h;
        }
        if (knobs.maxup !== undefined && !Number.isNaN(knobs.maxup)) {
            window.__FCABR_MAXUP__ = knobs.maxup;
        }
    }, FCABR_KNOBS);

    await setStress(
        "start",
        (
            CONFIG.RUN_DURATION_SEC > 0
                ? CONFIG.RUN_DURATION_SEC
                : trace.data.length
        ) + 45
    );

    try {

        await page.setViewport({
            width: 1280,
            height: 720
        });

        page.on("console", msg => {

            const text =
                msg.text();

            consoleMessages.push({
                type: msg.type(),
                text
            });

            if (
                msg.type() === "error" ||
                text.includes("HLS error") ||
                text.includes("DeterministicLoader error")
            ) {

                console.log(
                    `\nBROWSER ${msg.type()}: ${text}`
                );
            }
        });

        page.on("pageerror", err => {

            consoleMessages.push({
                type: "pageerror",
                text: err.message
            });
        });

        page.on("requestfailed", req => {

            const failure = {
                url: req.url(),
                failure:
                    req.failure()?.errorText || ""
            };

            const expectedAbort =
                failure.failure.includes("ERR_ABORTED") &&
                (
                    failure.url.includes(".ts") ||
                    failure.url.includes(".m4s")
                );

            if (expectedAbort) {

                consoleMessages.push({
                    type: "request-abort",
                    text:
                        `${failure.url} ${failure.failure}`
                });

                return;
            }

            requestFailures.push(failure);

            if (
                !failure.url.includes("favicon.ico")
            ) {

                console.warn(
                    "\nREQUEST FAILED:",
                    failure.url,
                    failure.failure
                );
            }
        });

        printLiveTable(
            {
                experiment:
                    experimentId,
                algo,
                profile,
                seed,
                elapsed: 0,
                duration:
                    CONFIG.RUN_DURATION_SEC > 0
                        ? CONFIG.RUN_DURATION_SEC
                        : trace.data.length,
                playbackState:
                    "STARTING",
                hlsStatus:
                    "ok",
                recent:
                    progress.recent
            },
            progress.completed,
            progress.failed,
            progress.total
        );

        await page.goto(
            `${CONFIG.BASE_URL}?auto=1`,
            {
                waitUntil: "domcontentloaded",
                timeout: 45000
            }
        );

        await page.waitForFunction(
            () => window.isAppReady === true,
            { timeout: 45000 }
        );

        await page.evaluate(() => {

            window.__HEADLESS_RUNNER__ = true;

            window.traceReplay?.reset?.();
        });

        await page.evaluate(payload => {

            window.loadDeterministicTrace(payload);

        }, trace);

        await page.waitForFunction(
            () => window.traceReplay?.info?.().loaded,
            { timeout: 30000 }
        );

        await page.select(
            "#algorithmSelect",
            algo
        );

        await page.evaluate(config => {

            window.__EXPERIMENT_CONFIG__ =
                config;

        }, {
            experiment_id: experimentId,
            profile,
            algo,
            seed,
            round,
            trace_hash: traceHash
        });

        await page.click("#startBtn");

        await page.waitForFunction((minBuffer) => {

            const video =
                document.querySelector("video");

            const playerState =
                window.__PLAYER_STATE__ || {};

            return (
                video &&
                playerState.manifestParsed &&
                playerState.firstFragmentBuffered &&
                !video.paused &&
                video.currentTime > 0.25 &&
                video.readyState >= 2 &&
                Number(playerState.activeBufferGap || 0) === 0 &&
                Number(playerState.buffer || 0) >= minBuffer
            );

        }, {
            timeout: 45000
        }, CONFIG.STARTUP_BUFFER_SECONDS);

        /*
           Keep startup buffering out of the deterministic trace clock.
           Advanced/ONNX startup can take longer than classic policies; if the
           replay clock starts at page load, the measured ABR loop may begin in
           the middle of a trace for one policy and at the beginning for
           another. Restarting here makes the measured evaluation begin from
           trace second zero for every policy while preserving identical
           startup conditions.
        */
        await page.evaluate(() => {

            window.traceReplay?.restart?.();

        });

        if (CONFIG.WARMUP_SECONDS > 0) {

            await sleep(
                CONFIG.WARMUP_SECONDS * 1000
            );
        }

        const results =
            await executeTrace(
                page,
                trace,
                {
                    experimentId,
                    profile,
                    algo,
                    seed,
                    round
                },
                progress
            );

        // FC-ABR calibration sidecar: dump the per-chunk certificate decision log
        // (LCB raw/deflated, realized tp/RTT, chunk size, buffer, chosen rung) so
        // the offline analysis can measure the browser undershoot vs the LCB and
        // the realized buffer floor. Written next to the result JSON (host-mounted).
        if (algo === "fcabr") {

            let fcabrDecisions = null;

            try {

                fcabrDecisions =
                    await page.evaluate(
                        () => window.__FCABR_DECISIONS__ || []
                    );

            } catch (err) {

                console.warn(
                    "FC-ABR decision capture failed:",
                    err.message
                );
            }

            if (
                Array.isArray(fcabrDecisions) &&
                fcabrDecisions.length
            ) {

                writeJson(
                    CONFIG.FINAL_RESULTS_DIR,
                    `${experimentId}.fcabr_dec.json`,
                    {
                        experiment_id: experimentId,
                        profile,
                        algo,
                        seed,
                        round,
                        knobs: FCABR_KNOBS,
                        n_decisions: fcabrDecisions.length,
                        decisions: fcabrDecisions
                    }
                );
            }
        }

        await sleep(1600);

        let finalized = null;

        try {

            finalized =
                await httpJson(
                    `${CONFIG.BASE_URL}/api/experiment/finalize`,
                    {
                        method: "POST",
                        body: JSON.stringify({
                            experiment_id: experimentId
                        })
                    }
                );

        } catch (err) {

            console.warn(
                "Finalize failed:",
                err.message
            );
        }

        const summary =
            summarize(results);

        const finalHlsWarningClasses =
            results.reduce(
                (best, record) =>
                    (record.hlsWarningCount || 0) >
                    (best.hlsWarningCount || 0)
                        ? record
                        : best,
                {}
            ).hlsWarningClassCounts || {};

        const finalLevelSwitchSources =
            results.reduce(
                (best, record) =>
                    (record.traceIndex || 0) >
                    (best.traceIndex || 0)
                        ? record
                        : best,
                {}
            ).levelSwitchSourceCounts || {};

        const hlsEmergencyRecoveries =
            results.length
                ? Math.max(
                    ...results.map(r =>
                        r.hlsEmergencyRecoveryCount || 0
                    )
                )
                : 0;

        const hlsDefaultAbrOverrides =
            results.length
                ? Math.max(
                    ...results.map(r =>
                        r.hlsDefaultAbrOverrideCount || 0
                    )
                )
                : 0;

        const hlsStartupManualAlignments =
            results.length
                ? Math.max(
                    ...results.map(r =>
                        r.hlsStartupManualAlignmentCount || 0
                    )
                )
                : 0;

        const hlsLevelDriftGuards =
            results.length
                ? Math.max(
                    ...results.map(r =>
                        r.hlsLevelDriftGuardCount || 0
                    )
                )
                : 0;

        const hlsManualLevelDrifts =
            results.length
                ? Math.max(
                    ...results.map(r =>
                        r.hlsManualLevelDriftCount || 0
                    )
                )
                : 0;

        const hlsAutoLevelSamples =
            results.filter(r =>
                Number(r.hlsAutoLevelEnabled || 0) > 0
            ).length;

        const payload = {
            metadata: {
                schema_version: 4,
                qoe_objective_version:
                    QOE_OBJECTIVE_VERSION,
                experiment_id: experimentId,
                profile,
                algo,
                algorithm: algo,
                seed,
                round,
                duration_sec:
                    CONFIG.RUN_DURATION_SEC > 0
                        ? Math.min(
                            trace.data.length,
                            CONFIG.RUN_DURATION_SEC
                        )
                        : trace.data.length,
                trace_duration_sec:
                    trace.data.length,
                generatedAt:
                    new Date().toISOString(),
                base_url:
                    CONFIG.BASE_URL,
                trace_path:
                    path.relative(
                        path.join(__dirname, "..", ".."),
                        tracePath
                    ),
                trace_hash:
                    traceHash,
                trace_metadata: {
                    ...(trace.metadata || {}),
                    type:
                        trace.type || profile,
                    seed:
                        trace.seed || seed,
                    duration:
                        trace.duration ||
                        trace.data.length
                },
                stress: {
                    cpu_load:
                        CONFIG.STRESS_CPU_LOAD,
                    ram_load:
                        CONFIG.STRESS_RAM_LOAD
                },
                console_errors:
                    consoleMessages.filter(item =>
                        item.type === "error" ||
                        item.type === "pageerror"
                    ).length,
                request_failures:
                    requestFailures.length,
                hls_warnings:
                    results.length
                        ? Math.max(
                            ...results.map(r =>
                                r.hlsWarningCount || 0
                            )
                        )
                        : 0,
                hls_warning_classes:
                    finalHlsWarningClasses,
                hls_fatal_errors:
                    results.length
                        ? Math.max(
                            ...results.map(r =>
                                r.hlsFatalCount || 0
                            )
                        )
                        : 0,
                hls_emergency_recoveries:
                    hlsEmergencyRecoveries,
                hls_default_abr_overrides:
                    hlsDefaultAbrOverrides,
                hls_startup_manual_alignments:
                    hlsStartupManualAlignments,
                hls_level_drift_guards:
                    hlsLevelDriftGuards,
                hls_manual_level_drifts:
                    hlsManualLevelDrifts,
                hls_auto_level_samples:
                    hlsAutoLevelSamples,
                level_switch_sources:
                    finalLevelSwitchSources
            },
            summary,
            results,
            server_finalized_summary:
                finalized?.summary || null
        };

        const resultPath =
            writeJson(
                CONFIG.RESULTS_LOCAL_DIR,
                filename,
                payload
            );

        const finalPath =
            writeJson(
                CONFIG.FINAL_RESULTS_DIR,
                filename,
                payload
            );

        writeJson(
            CONFIG.ARTIFACTS_DIR,
            `${experimentId}.browser-log.json`,
            {
                experiment_id: experimentId,
                consoleMessages,
                requestFailures,
                server_finalized:
                    finalized
            }
        );

        return payload;

    } finally {

        await setStress("stop", 1);

        await page.close();
    }
}

function compareResults(results) {

    const classicAlgorithms = [
        "ewma_throughput",
        "hybrid_buffer_throughput",
        "bola",
        "mpc",
        "robust_mpc"
    ];

    const proposedAlgorithms = [
        "advanced_full",
        "advanced"
    ];

    const byProfile = new Map();

    for (const result of results) {

        const profile =
            result.metadata.profile;

        const algo =
            result.metadata.algo;

        if (!byProfile.has(profile)) {
            byProfile.set(profile, new Map());
        }

        const profileMap =
            byProfile.get(profile);

        if (!profileMap.has(algo)) {
            profileMap.set(algo, []);
        }

        profileMap
            .get(algo)
            .push(result);
    }

    const profiles = [];

    for (
        const [profile, profileMap]
        of byProfile.entries()
    ) {

        const row = {
            profile
        };

        for (
            const [algo, values]
            of profileMap.entries()
        ) {

            row[algo] =
                values.reduce(
                    (sum, item) =>
                        sum + item.summary.mean_qoe,
                    0
                ) / values.length;
        }

        let bestClassic = 0;
        let bestClassicAlgorithm = null;

        for (const algo of classicAlgorithms) {
            if (
                Number.isFinite(row[algo]) &&
                row[algo] > bestClassic
            ) {
                bestClassic = row[algo];
                bestClassicAlgorithm = algo;
            }
        }

        row.best_classic =
            bestClassic;
        row.best_classic_algorithm =
            bestClassicAlgorithm;

        const proposedAlgorithm =
            proposedAlgorithms.find(algo =>
                Number.isFinite(row[algo])
            );

        const proposedQoe =
            proposedAlgorithm
                ? row[proposedAlgorithm]
                : null;

        row.proposed_algorithm =
            proposedAlgorithm || null;

        row.advanced_full =
            proposedQoe;

        row.ml_vs_best_classic_pct =
            bestClassic > 0 && Number.isFinite(proposedQoe)
                ? (
                    (proposedQoe - bestClassic) /
                    bestClassic
                ) * 100
                : null;

        row.target_met =
            row.ml_vs_best_classic_pct !== null &&
            row.ml_vs_best_classic_pct >= 30;

        profiles.push(row);
    }

    const difficult =
        profiles.filter(row =>
            ![
                "stable_wifi"
            ].includes(row.profile)
        );

    const aggregateProfiles =
        difficult.length
            ? difficult
            : profiles;

    const mean = key => {

        const values =
            aggregateProfiles
                .map(row => row[key])
                .filter(Number.isFinite);

        return values.length
            ? values.reduce(
                (a, b) => a + b,
                0
            ) / values.length
            : 0;
    };

    const aggregateClassicValues =
        aggregateProfiles
            .map(row => row.best_classic)
            .filter(Number.isFinite);

    const aggregateClassic =
        aggregateClassicValues.length
            ? aggregateClassicValues.reduce(
                (sum, value) => sum + value,
                0
            ) / aggregateClassicValues.length
            : 0;

    const aggregateAdvanced =
        mean("advanced_full") || mean("advanced");

    const detailed = [];

    for (
        const [profile, profileMap]
        of byProfile.entries()
    ) {

        const classicQoes =
            classicAlgorithms
                .map(algo => {
                    const values =
                        profileMap.get(algo) || [];

                    if (!values.length) {
                        return null;
                    }

                    return values.reduce(
                        (sum, item) =>
                            sum + item.summary.mean_qoe,
                        0
                    ) / values.length;
                })
                .filter(Number.isFinite);

        const bestClassicQoe =
            classicQoes.length
                ? Math.max(...classicQoes)
                : null;

        for (
            const [algo, values]
            of profileMap.entries()
        ) {

            const avg = key =>
                values.reduce(
                    (sum, item) =>
                        sum + (
                            Number(item.summary[key]) || 0
                        ),
                    0
                ) / values.length;

            const meanQoe =
                avg("mean_qoe");

            detailed.push({
                profile,
                algorithm: algo,
                mean_qoe: meanQoe,
                mean_bitrate:
                    avg("mean_bitrate"),
                mean_buffer:
                    avg("mean_buffer"),
                stall_count:
                    avg("total_stalls"),
                stall_duration_s:
                    avg("total_stall_duration_s"),
                rebuffer_ratio:
                    avg("rebuffer_ratio"),
                switches:
                    avg("total_switches"),
                inference_latency_ms:
                    avg("mean_inference_latency"),
                improvement_vs_best_classic_pct:
                    bestClassicQoe
                        ? (
                            (meanQoe - bestClassicQoe) /
                            bestClassicQoe
                        ) * 100
                        : null
            });
        }
    }

    return {
        generatedAt:
            new Date().toISOString(),
        profiles,
        detailed,
        aggregate: {
            profiles:
                aggregateProfiles.map(row => row.profile),
            excludes_stable_wifi:
                difficult.length > 0,
            ewma_throughput_mean_qoe:
                mean("ewma_throughput"),
            hybrid_buffer_throughput_mean_qoe:
                mean("hybrid_buffer_throughput"),
            advanced_full_mean_qoe:
                aggregateAdvanced,
            best_classic_mean_qoe:
                aggregateClassic,
            ml_vs_best_classic_pct:
                aggregateClassic > 0
                    ? (
                        (aggregateAdvanced - aggregateClassic) /
                        aggregateClassic
                    ) * 100
                    : null,
            target_met:
                aggregateClassic > 0 &&
                (
                    (aggregateAdvanced - aggregateClassic) /
                    aggregateClassic
                ) * 100 >= 30
        }
    };
}

async function main() {

    ensureDir(CONFIG.RESULTS_LOCAL_DIR);
    ensureDir(CONFIG.FINAL_RESULTS_DIR);
    ensureDir(CONFIG.ARTIFACTS_DIR);

    await waitForServer();

    const total =
        CONFIG.MAX_ROUNDS *
        CONFIG.TRACE_SEEDS.length *
        CONFIG.NETWORK_PROFILES.length *
        CONFIG.ALGORITHMS.length;

    console.log(
        `Research suite: ${total} deterministic runs`
    );

    const progress = {
        total,
        completed: 0,
        failed: 0,
        recent: []
    };

    const browser =
        await puppeteer.launch({
            headless: "new",
            args: [
                "--no-sandbox",
                "--disable-setuid-sandbox",
                "--disable-dev-shm-usage",
                "--disable-gpu",
                "--autoplay-policy=no-user-gesture-required",
                "--js-flags=--expose-gc"
            ]
        });

    const completed = [];
    const failed = [];

    try {

        for (
            let round = 1;
            round <= CONFIG.MAX_ROUNDS;
            round++
        ) {

            const algorithms =
                [...CONFIG.ALGORITHMS];

            const rotateBy =
                (round - 1) %
                algorithms.length;

            const rotatedAlgorithms = [
                ...algorithms.slice(rotateBy),
                ...algorithms.slice(0, rotateBy)
            ];

            for (const seed of CONFIG.TRACE_SEEDS) {

                for (
                    const profile
                    of CONFIG.NETWORK_PROFILES
                ) {

                    for (
                        const algo
                        of rotatedAlgorithms
                    ) {

                        try {

                            const result =
                                await runExperiment(
                                    browser,
                                    profile,
                                    algo,
                                    seed,
                                    round,
                                    progress
                                );

                            completed.push(result);

                            progress.completed++;

                            progress.recent.push({
                                experiment:
                                    result.metadata.experiment_id,
                                qoe:
                                    result.summary.mean_qoe,
                                bitrate:
                                    result.summary.mean_bitrate,
                                stalls:
                                    result.summary.total_stalls,
                                stallDuration:
                                    result.summary.total_stall_duration_s,
                                switches:
                                    result.summary.total_switches
                            });

                        } catch (err) {

                            const failure = {
                                round,
                                seed,
                                profile,
                                algo,
                                error:
                                    err.stack ||
                                    err.message
                            };

                            failed.push(failure);

                            progress.failed++;

                            console.error(
                                "Experiment failed:",
                                failure
                            );
                        }

                        await sleep(
                            CONFIG.COOLDOWN_BETWEEN_ALGO
                        );
                    }
                }
            }
        }

    } finally {

        await setStress("stop", 1);

        await browser.close();
    }

    const comparison =
        compareResults(completed);

    const manifest = {
        generatedAt:
            new Date().toISOString(),
        config: {
            algorithms:
                CONFIG.ALGORITHMS,
            profiles:
                CONFIG.NETWORK_PROFILES,
            seeds:
                CONFIG.TRACE_SEEDS,
            rounds:
                CONFIG.MAX_ROUNDS,
            duration_sec:
                CONFIG.EXPERIMENT_DURATION_SEC,
            run_duration_sec:
                CONFIG.RUN_DURATION_SEC || null,
            stress_cpu_load:
                CONFIG.STRESS_CPU_LOAD,
            stress_ram_load:
                CONFIG.STRESS_RAM_LOAD
        },
        completed:
            completed.length,
        failed,
        comparison
    };

    writeJson(
        CONFIG.ARTIFACTS_DIR,
        "manifest.json",
        manifest
    );

    writeJson(
        CONFIG.ARTIFACTS_DIR,
        "comparison.json",
        comparison
    );

    clearConsole();

    console.log("\nResearch suite complete\n");

    const summaryRows =
        comparison.profiles.map(row => ({
            profile:
                row.profile,
            ewma_throughput:
                row.ewma_throughput
                    ? row.ewma_throughput.toFixed(2)
                    : "",
            hybrid_buffer_throughput:
                row.hybrid_buffer_throughput
                    ? row.hybrid_buffer_throughput.toFixed(2)
                    : "",
            advanced_full:
                row.advanced_full
                    ? row.advanced_full.toFixed(2)
                    : "",
            proposed_algo:
                row.proposed_algorithm || "",
            best_classic_algo:
                row.best_classic_algorithm || "",
            best_classic:
                row.best_classic
                    ? row.best_classic.toFixed(2)
                    : "",
            ml_vs_best_classic_pct:
                Number.isFinite(
                    row.ml_vs_best_classic_pct
                )
                    ? row.ml_vs_best_classic_pct.toFixed(2)
                    : ""
        }));

    console.table(summaryRows);

    console.log("Detailed metrics:");

    console.table(
        comparison.detailed.map(row => ({
            profile:
                row.profile,
            algorithm:
                row.algorithm,
            mean_qoe:
                row.mean_qoe.toFixed(2),
            avg_bitrate:
                row.mean_bitrate.toFixed(0),
            avg_buffer:
                row.mean_buffer.toFixed(2),
            stalls:
                row.stall_count.toFixed(1),
            stall_s:
                row.stall_duration_s.toFixed(2),
            rebuffer_ratio:
                row.rebuffer_ratio.toFixed(4),
            switches:
                row.switches.toFixed(1),
            inf_ms:
                row.inference_latency_ms.toFixed(2),
            vs_best_classic_pct:
                Number.isFinite(
                    row.improvement_vs_best_classic_pct
                )
                    ? row.improvement_vs_best_classic_pct
                        .toFixed(2)
                    : ""
        }))
    );

    console.log("Aggregate:");

    console.table([
        {
            ewma_throughput:
                comparison.aggregate
                    .ewma_throughput_mean_qoe
                    .toFixed(2),
            hybrid_buffer_throughput:
                comparison.aggregate
                    .hybrid_buffer_throughput_mean_qoe
                    .toFixed(2),
            advanced_full:
                comparison.aggregate
                    .advanced_full_mean_qoe
                    .toFixed(2),
            best_classic:
                comparison.aggregate
                    .best_classic_mean_qoe
                    .toFixed(2),
            ml_vs_best_classic_pct:
                Number.isFinite(
                    comparison.aggregate
                        .ml_vs_best_classic_pct
                )
                    ? comparison.aggregate
                        .ml_vs_best_classic_pct
                        .toFixed(2)
                    : "",
            target_met:
                comparison.aggregate.target_met
        }
    ]);

    if (failed.length) {

        process.exitCode = 1;
    }
}

main().catch(err => {

    console.error(err);

    process.exit(1);
});
