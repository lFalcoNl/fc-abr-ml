const puppeteer = require("puppeteer");
const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");

const CONFIG = require("./config");

/* =====================================================
   EXPERIMENT STATS
===================================================== */

const EXPERIMENT = {

    total: 0,

    completed: 0,

    failed: 0,

    started: null,

    init() {

        this.total =

            CONFIG.NETWORK_PROFILES.length *

            CONFIG.ALGORITHMS.length *

            CONFIG.MAX_ROUNDS;

        this.started =
            Date.now();

        console.log("\n========================================");
        console.log(`🧪 Total Experiments: ${this.total}`);
        console.log("========================================\n");
    },

    markCompleted() {

        this.completed++;

        this.printProgress();
    },

    markFailed() {

        this.failed++;

        this.printProgress();
    },

    printProgress() {

        const elapsed =
            (Date.now() - this.started) / 1000;

        const done =
            this.completed + this.failed;

        const avg =
            elapsed / Math.max(done, 1);

        const remaining =
            avg * (
                this.total -
                done
            );

        console.log("\n========================================");

        console.log(
            `📊 Progress: ${done}/${this.total}`
        );

        console.log(
            `✅ Completed: ${this.completed}`
        );

        console.log(
            `❌ Failed: ${this.failed}`
        );

        console.log(
            `⏱ Elapsed: ${elapsed.toFixed(0)}s`
        );

        console.log(
            `⏳ Remaining: ${remaining.toFixed(0)}s`
        );

        console.log("========================================\n");
    }
};

/* =====================================================
   RESULTS
===================================================== */

function ensureDir(dir) {

    if (!fs.existsSync(dir)) {

        fs.mkdirSync(
            dir,
            { recursive: true }
        );
    }
}

function saveResults(
    filename,
    payload
) {

    ensureDir(
        CONFIG.RESULTS_LOCAL_DIR
    );

    const fullPath =
        path.join(
            CONFIG.RESULTS_LOCAL_DIR,
            filename
        );

    fs.writeFileSync(
        fullPath,
        JSON.stringify(
            payload,
            null,
            2
        )
    );

    console.log(
        `\n✅ Saved: ${filename}`
    );
}

/* =====================================================
   TRACE LOADING
===================================================== */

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

    return JSON.parse(
        fs.readFileSync(
            tracePath,
            "utf8"
        )
    );
}

/* =====================================================
   SUMMARY
===================================================== */

function computeSummary(results) {

    if (!results.length) {

        return {

            avgQoe: 0,

            avgBitrate: 0,

            avgBuffer: 0,

            avgLatency: 0,

            avgPressure: 0,

            avgInference: 0,

            stalls: 0,

            switches: 0
        };
    }

    const sum = (k) =>

        results.reduce(
            (a, r) => a + (r[k] || 0),
            0
        );

    return {

        avgQoe:
            sum("qoe") /
            results.length,

        avgBitrate:
            sum("bitrate") /
            results.length,

        avgBuffer:
            sum("buffer") /
            results.length,

        avgLatency:
            sum("rtt_latency") /
            results.length,

        avgPressure:
            sum("pressure") /
            results.length,

        avgInference:
            sum("inference") /
            results.length,

        stalls:
            Math.max(
                ...results.map(
                    r => r.stalls || 0
                )
            ),

        switches:
            Math.max(
                ...results.map(
                    r => r.switches || 0
                )
            )
    };
}

/* =====================================================
   HELPERS
===================================================== */

function sleep(ms) {

    return new Promise(
        r => setTimeout(r, ms)
    );
}

async function withTimeout(
    promise,
    ms,
    label
) {

    let timeoutId;

    const timeout = new Promise((_, reject) => {

        timeoutId = setTimeout(() => {

            reject(
                new Error(
                    `Timeout: ${label}`
                )
            );

        }, ms);
    });

    try {

        return await Promise.race([
            promise,
            timeout
        ]);

    } finally {

        clearTimeout(timeoutId);
    }
}

/* =====================================================
   TELEMETRY
===================================================== */

async function readTelemetry(page) {

    return await page.evaluate(() => {

        const getNum = (id) => {

            const el =
                document.getElementById(id);

            if (!el)
                return 0;

            return parseFloat(

                el.innerText.replace(
                    /[^0-9.-]/g,
                    ""
                )

            ) || 0;
        };

        const video =
            document.querySelector(
                "video"
            );

        const playerState =
            window.__PLAYER_STATE__ || {};

        return {

            videoTime:
                video
                    ? video.currentTime
                    : 0,

            bitrate:
                getNum("bitrateVal"),

            targetBitrate:
                Number(
                    playerState.targetBitrate ||
                    playerState.lastAlgorithmBitrate ||
                    playerState.mlDecisionDebug?.finalDecision ||
                    getNum("targetBitrateVal") ||
                    0
                ),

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

            qoe:
                getNum("qoeVal"),

            inference:
                getNum("inferenceVal"),

            tpTrend:
                window.__tpTrend || 0,

            bufferTrend:
                window.__bufferTrend || 0,

            rttTrend:
                window.__rttTrend || 0,

            hlsWarningCount:
                window.__PLAYER_STATE__?.hlsWarningCount || 0,

            hlsFatalCount:
                window.__PLAYER_STATE__?.hlsFatalCount || 0,

            hlsEmergencyRecoveryCount:
                window.__PLAYER_STATE__?.hlsEmergencyRecoveryCount || 0,

            hlsDefaultAbrOverrideCount:
                window.__PLAYER_STATE__?.hlsDefaultAbrOverrideCount || 0,

            hlsStartupManualAlignmentCount:
                window.__PLAYER_STATE__?.hlsStartupManualAlignmentCount || 0,

            hlsLevelDriftGuardCount:
                window.__PLAYER_STATE__?.hlsLevelDriftGuardCount || 0,

            hlsManualLevelDriftCount:
                window.__PLAYER_STATE__?.hlsManualLevelDriftCount || 0,

            hlsAutoLevelEnabled:
                window.__PLAYER_STATE__?.hlsAutoLevelEnabled ? 1 : 0,

            hlsManualLevel:
                window.__PLAYER_STATE__?.hlsManualLevel ?? -2,

            lastHlsControlDrift:
                window.__PLAYER_STATE__?.lastHlsControlDrift || null,

            lastLevelSwitchSource:
                window.__PLAYER_STATE__?.lastLevelSwitchSource || "",

            levelSwitchSourceCounts:
                window.__PLAYER_STATE__?.levelSwitchSourceCounts || {},

            hlsWarningClassCounts:
                window.__PLAYER_STATE__?.hlsWarningClassCounts || {},

            advancedStartupBootstrap:
                window.__PLAYER_STATE__?.advancedStartupBootstrap || null,

            mlDecision:
                window.__PLAYER_STATE__?.mlDecisionDebug || null,
            // Model's own forecast head (future_prediction): collapseRisk =
            // P(drop) and recoveryChance = P(recovery), now calibrated. Set by
            // mlRuntime.run() every inference; observational only.
            mlFuture:
                window.lastMLFuture || null
        };
    });
}

/* =====================================================
   TRACE EXECUTION
===================================================== */

async function executeTrace(
    page,
    trace,
    metadata
) {

    const results = [];

    const started =
        Date.now();

    const totalSeconds =
        trace.data.length;

    for (
        let t = 0;
        t < totalSeconds;
        t++
    ) {

        const current =
            trace.data[t];

        /* =================================
           EXACT TIMING
        ================================= */

        const elapsed =
            Date.now() - started;

        const target =
            (t + 1) * 1000;

        const wait =
            target - elapsed;

        if (wait > 0) {

            await sleep(wait);
        }

        /* =================================
           READ TELEMETRY
        ================================= */

        const telemetry =
            await readTelemetry(page);

        if (
            telemetry.videoTime < 0.25 &&
            t < 10
        ) {

            process.stdout.write(

                `\r⏳ Warming up playback... ` +

                `${t}s/${totalSeconds}s`
            );

            continue;
        }

        /* =================================
           RECORD
        ================================= */

        const record = {

            expTime: t,

            traceBw:
                current.bw,

            traceLatency:
                current.latency,

            tracePhase:
                current.phase || "",

            bitrate:
                telemetry.bitrate,

            targetBitrate:
                telemetry.targetBitrate ||
                telemetry.bitrate,

            currentBitrate:
                telemetry.bitrate,

            throughput:
                telemetry.throughput,

            buffer:
                telemetry.buffer,
            raw_buffer_s:
                telemetry.rawBuffer,

            rtt_latency:
                telemetry.rtt,

            stalls:
                telemetry.stalls,

            switches:
                telemetry.switches,

            stallChain:
                telemetry.stallChain,

            qoe:
                telemetry.qoe,

            inference:
                telemetry.inference,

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

            hlsWarningCount:
                telemetry.hlsWarningCount,

            hlsFatalCount:
                telemetry.hlsFatalCount,

            hlsEmergencyRecoveryCount:
                telemetry.hlsEmergencyRecoveryCount,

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

            lastLevelSwitchSource:
                telemetry.lastLevelSwitchSource,

            levelSwitchSourceCounts:
                telemetry.levelSwitchSourceCounts,

            hlsWarningClassCounts:
                telemetry.hlsWarningClassCounts,

            advancedStartupBootstrap:
                telemetry.advancedStartupBootstrap,

            mlDecision:
                telemetry.mlDecision,
            mlFuture:
                telemetry.mlFuture
        };

        /* =================================
           VALIDATION
        ================================= */

        if (

            !isFinite(record.qoe) ||

            !isFinite(record.bitrate) ||

            !isFinite(record.buffer) ||

            !isFinite(record.throughput)

        ) {

            console.warn(
                "\n⚠ Invalid telemetry skipped"
            );

            continue;
        }

        results.push(record);

        /* =================================
           DASHBOARD
        ================================= */

        const experimentElapsed =
            (
                Date.now() -
                started
            ) / 1000;

        const progress =
            (
                ((t + 1) / totalSeconds) *
                100
            ).toFixed(1);

        const globalElapsed =
            (
                Date.now() -
                EXPERIMENT.started
            ) / 1000;

        const completedTotal =

            EXPERIMENT.completed +

            EXPERIMENT.failed;

        const globalAvg =
            globalElapsed /

            Math.max(
                completedTotal,
                1
            );

        const remainingExperiments =

            EXPERIMENT.total -

            completedTotal;

        const globalRemaining =
            (
                globalAvg *
                remainingExperiments
            );

        process.stdout.write(

            `\r` +

            `[${metadata.profile}] ` +

            `[${metadata.algo}] ` +

            `${t}s/${totalSeconds}s | ` +

            `BW=${current.bw.toFixed(0)}kbps | ` +

            `RTT=${current.latency.toFixed(0)}ms | ` +

            `BR=${telemetry.bitrate.toFixed(0)}kbps | ` +

            `BUF=${telemetry.buffer.toFixed(1)}s | ` +

            `QoE=${telemetry.qoe.toFixed(2)} | ` +

            `INF=${telemetry.inference.toFixed(2)}ms | ` +

            `Stalls=${telemetry.stalls} | ` +

            `Progress=${progress}% | ` +

            `Exp=${experimentElapsed.toFixed(0)}s | ` +

            `SuiteETA=${(globalRemaining / 60).toFixed(1)}m      `
        );
    }

    console.log("\n");

    return results;
}

/* =====================================================
   SINGLE RUN
===================================================== */

async function runExperiment(
    browser,
    profile,
    algo,
    seed,
    round
) {

    const page =
        await browser.newPage();

    try {

        await page.setViewport({

            width: 1280,

            height: 720
        });

        /* =====================================
           DEBUG LOGGING
        ===================================== */

        page.on("console", msg => {

            console.log(
                "\n🌐 BROWSER:",
                msg.text()
            );
        });

        page.on("pageerror", err => {

            console.error(
                "\n❌ PAGE ERROR:",
                err
            );
        });

        page.on("requestfailed", req => {

            const ignored = [
                "favicon.ico"
            ];

            if (

                !ignored.some(x =>
                    req.url().includes(x)
                )

            ) {

                console.warn(
                    "\n⚠ REQUEST FAILED:",
                    req.url()
                );
            }
        });

        const trace =
            loadTrace(
                profile,
                seed
            );

        /* =====================================
           OPEN PLAYER
        ===================================== */

        console.log(
            `\n🚀 ${profile} | ${algo} | seed=${seed} | round=${round}`
        );

        await page.goto(
            CONFIG.BASE_URL,
            {
                waitUntil:
                    "domcontentloaded",

                timeout: 30000
            }
        );

        /* =====================================
           WAIT APP READY
        ===================================== */

        await page.waitForFunction(
            () => (
                window.isAppReady === true
            ),
            {
                timeout: 30000
            }
        );

        /* =====================================
           ENABLE HEADLESS MODE
        ===================================== */

        await page.evaluate(() => {

            window.__HEADLESS_RUNNER__ = true;

            if (
                window.traceReplay &&
                window.traceReplay.reset
            ) {

                window.traceReplay.reset();
            }

        });

        /* =====================================
           LOAD TRACE
        ===================================== */

        await page.evaluate((payload) => {

            window.loadDeterministicTrace(
                payload
            );

        }, trace);

        await page.waitForFunction(
            () => (

                window.traceReplay &&

                window.traceReplay.info().loaded
            ),
            {
                timeout: 30000
            }
        );

        /* =====================================
           SET ALGORITHM
        ===================================== */

        await page.select(
            "#algorithmSelect",
            algo
        );

        /* =====================================
           START PLAYBACK
        ===================================== */

        await page.click(
            "#startBtn"
        );

        await page.waitForFunction(() => {

            const v =
                document.querySelector(
                    "video"
                );

            return (

                v &&

                !v.paused &&

                v.currentTime > 0.5 &&

                v.readyState >= 2
            );

        }, {
            timeout: 30000
        });

        /* =====================================
           WARMUP
        ===================================== */

        await sleep(
            CONFIG.WARMUP_SECONDS * 1000
        );

        /* =====================================
           EXECUTE TRACE
        ===================================== */

        const results =
            await executeTrace(
                page,
                trace,
                {
                    profile,
                    algo,
                    seed
                }
            );

        /* =====================================
           TELEMETRY FLUSH
        ===================================== */

        await sleep(1500);

        const summary =
            computeSummary(results);

        /* =====================================
           SAVE RESULTS
        ===================================== */

        const filename =

            `R${round}_` +

            `${algo}_` +

            `${profile}_` +

            `seed${seed}.json`;

        saveResults(
            filename,
            {
                metadata: {

                    profile,

                    algo,

                    seed,

                    round,

                    generatedAt:
                        new Date().toISOString()
                },

                summary,

                results
            }
        );

        EXPERIMENT.markCompleted();

    } finally {

        try {

            await page.evaluate(() => {

                if (
                    window.gc
                ) {

                    window.gc();
                }

            });

        } catch { }

        await page.close();
    }
}

/* =====================================================
   MAIN
===================================================== */

async function main() {

    EXPERIMENT.init();

    const browser =
        await puppeteer.launch({

            headless: "new",

            args: [

                "--no-sandbox",

                "--disable-setuid-sandbox",

                "--disable-dev-shm-usage",

                "--disable-gpu",

                "--disable-features=site-per-process",

                "--autoplay-policy=no-user-gesture-required"
            ]
        });

    /* =====================================
       CLEANUP
    ===================================== */

    const cleanup = async () => {

        try {

            await browser.close();

        } catch { }

        process.exit(0);
    };

    process.on(
        "SIGINT",
        cleanup
    );

    process.on(
        "SIGTERM",
        cleanup
    );

    try {

        for (
            let round = 1;
            round <= CONFIG.MAX_ROUNDS;
            round++
        ) {

            /* =====================================
               ROTATE ALGORITHMS
            ===================================== */

            const algorithms = [

                ...CONFIG.ALGORITHMS
            ];

            const rotateBy =
                (round - 1) %
                algorithms.length;

            const rotatedAlgorithms = [

                ...algorithms.slice(
                    rotateBy
                ),

                ...algorithms.slice(
                    0,
                    rotateBy
                )
            ];

            for (
                const profile
                of CONFIG.NETWORK_PROFILES
            ) {

                const seed =
                    CONFIG.TRACE_SEED;

                for (
                    const algo
                    of rotatedAlgorithms
                ) {

                    try {

                        await withTimeout(

                            runExperiment(
                                browser,
                                profile,
                                algo,
                                seed,
                                round
                            ),

                            (
                                CONFIG.EXPERIMENT_DURATION_SEC +
                                90
                            ) * 1000,

                            `${profile}/${algo}`
                        );

                    } catch (e) {

                        EXPERIMENT.markFailed();

                        console.error(
                            `\n❌ Experiment failed: ${profile} | ${algo}`
                        );

                        console.error(e);
                    }

                    await sleep(
                        CONFIG.COOLDOWN_BETWEEN_ALGO
                    );
                }
            }
        }

    } finally {

        await browser.close();
    }

    console.log(
        "\n🔥 ALL EXPERIMENTS COMPLETE"
    );
}

main().catch(err => {

    console.error(err);

    process.exit(1);
});
