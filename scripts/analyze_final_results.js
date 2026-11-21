#!/usr/bin/env node

const fs = require("fs");
const path = require("path");
const {
    QOE_OBJECTIVE_VERSION,
    summarizeQoE
} = require("../backend/experiments/qoe");
const {
    evaluateTarget
} = require("../backend/experiments/benchmarkTargets");

const recomputeQoE =
    process.argv.includes("--recompute-qoe");

const baselineAlgorithms = [
    "throughput_basic",
    "buffer_basic",
    "ewma_throughput",
    "hybrid_buffer_throughput",
    // Strong literature baselines (fair-comparison requirement):
    // beating only the rate/buffer heuristics would overstate ML's advantage.
    "mpc",
    "robust_mpc",
    "bola",
    // Legacy aliases are retained so older archives remain analyzable.
    "throughput",
    "buffer",
    "throughput_enhanced",
    "buffer_enhanced"
];

const advancedAlgorithms = [
    "advanced_full",
    "advanced"
];

const resultsDir =
    process.argv
        .slice(2)
        .find(arg => !arg.startsWith("--")) ||
    path.join(
        process.cwd(),
        "backend",
        "final_results"
    );

function readJson(file) {
    return JSON.parse(
        fs.readFileSync(file, "utf8")
    );
}

function avg(items, field) {
    if (!items.length) {
        return 0;
    }

    return items.reduce(
        (sum, item) =>
            sum + (Number(item[field]) || 0),
        0
    ) / items.length;
}

function max(items, field) {
    if (!items.length) {
        return 0;
    }

    return Math.max(
        ...items.map(item =>
            Number(item[field]) || 0
        )
    );
}

function summaryFromFile(file) {
    const payload = readJson(file);
    const metadata = payload.metadata || {};
    const records = payload.results || [];
    const summary = payload.summary || {};
    const recomputed =
        recomputeQoE
            ? summarizeQoE(
                records.map((item, index) => ({
                    qoe:
                        Number(item.qoe) || 0,
                    bitrate:
                        Number(item.bitrate) || 0,
                    buffer:
                        Number(item.buffer) || 0,
                    throughput:
                        Number(item.throughput) || 0,
                    stalls:
                        Number(
                            item.total_stall_events ??
                            item.stalls
                        ) || 0,
                    switches:
                        Number(item.switches) || 0,
                    stallDuration:
                        Number(
                            item.total_stall_duration_s ??
                            item.stallDuration
                        ) || 0,
                    runnerTime:
                        Number(
                            item.runnerTime ??
                            item.expTime ??
                            index
                        ) || index
                }))
            )
            : null;

    return {
        file:
            path.basename(file),
        qoeVersion:
            recomputed
                ? QOE_OBJECTIVE_VERSION
                : metadata.qoe_objective_version ||
            summary.qoe_objective_version ||
            "",
        profile:
            metadata.profile ||
            metadata.trace ||
            "",
        algorithm:
            metadata.algo ||
            metadata.algorithm ||
            "",
        seed:
            metadata.seed,
        samples:
            records.length,
        meanQoe:
            Number(
                recomputed?.mean_qoe ??
                summary.mean_qoe ??
                summary.meanQoE ??
                avg(records, "qoe")
            ),
        intervalQoe:
            Number(
                recomputed?.mean_interval_qoe ??
                summary.mean_interval_qoe ??
                avg(records, "qoe")
            ),
        bitrate:
            Number(
                summary.avg_bitrate ??
                summary.mean_bitrate ??
                avg(records, "bitrate")
            ),
        buffer:
            Number(
                summary.avg_buffer ??
                summary.mean_buffer ??
                avg(records, "buffer")
            ),
        stalls:
            Number(
                recomputed?.total_stalls ??
                summary.total_stalls ??
                summary.stalls ??
                max(records, "stalls")
            ),
        stallS:
            Number(
                recomputed?.total_stall_duration_s ??
                summary.total_stall_duration_s ??
                summary.stallDuration ??
                max(records, "stallDuration")
            ),
        switches:
            Number(
                recomputed?.total_switches ??
                summary.total_switches ??
                summary.switches ??
                max(records, "switches")
            ),
        hlsWarnings:
            Number(
                metadata.hls_warnings ??
                max(records, "hlsWarningCount")
            ),
        hlsFatal:
            Number(
                metadata.hls_fatal_errors ??
                max(records, "hlsFatalCount")
            ),
        hlsEmergency:
            Number(
                metadata.hls_emergency_recoveries ??
                max(records, "hlsEmergencyRecoveryCount")
            ),
        hlsAbrOverrides:
            Number(
                metadata.hls_default_abr_overrides ??
                max(records, "hlsDefaultAbrOverrideCount")
            )
    };
}

function groupBy(items, keyFn) {
    const groups = new Map();

    for (const item of items) {
        const key = keyFn(item);

        if (!groups.has(key)) {
            groups.set(key, []);
        }

        groups.get(key).push(item);
    }

    return groups;
}

function main() {
    if (!fs.existsSync(resultsDir)) {
        throw new Error(
            `Missing results directory: ${resultsDir}`
        );
    }

    const files = fs.readdirSync(resultsDir)
        .filter(file => file.endsWith(".json"))
        .map(file => path.join(resultsDir, file))
        .sort();

    if (!files.length) {
        throw new Error(
            `No JSON result files in ${resultsDir}`
        );
    }

    const allRows = files.map(summaryFromFile);

    const rows = allRows.filter(row =>
        row.profile &&
        row.algorithm &&
        row.samples > 0
    );

    const versions = [
        ...new Set(rows.map(row => row.qoeVersion))
    ];

    console.log(`Results directory: ${resultsDir}`);
    console.log(`JSON files: ${files.length}`);
    console.log(`Run result files: ${rows.length}`);
    console.log(`QoE versions: ${versions.join(", ")}`);

    const byTraceAlgorithm = groupBy(
        rows,
        row => `${row.profile}|${row.algorithm}`
    );

    const aggregates = [];

    for (const [key, items] of byTraceAlgorithm) {
        const [profile, algorithm] = key.split("|");

        aggregates.push({
            profile,
            algorithm,
            runs:
                items.length,
            seeds:
                items.map(item => item.seed)
                    .sort((a, b) => a - b)
                    .join(","),
            mean_qoe:
                avg(items, "meanQoe"),
            interval_qoe:
                avg(items, "intervalQoe"),
            bitrate:
                avg(items, "bitrate"),
            buffer:
                avg(items, "buffer"),
            stalls:
                avg(items, "stalls"),
            stall_s:
                avg(items, "stallS"),
            switches:
                avg(items, "switches"),
            hls_warnings:
                avg(items, "hlsWarnings"),
            hls_fatal:
                avg(items, "hlsFatal"),
            hls_emergency:
                avg(items, "hlsEmergency"),
            hls_abr_overrides:
                avg(items, "hlsAbrOverrides")
        });
    }

    aggregates.sort(
        (a, b) =>
            a.profile.localeCompare(b.profile) ||
            a.algorithm.localeCompare(b.algorithm)
    );

    console.log("\nAggregate by trace and algorithm");
    console.table(
        aggregates.map(row => ({
            profile:
                row.profile,
            algorithm:
                row.algorithm,
            runs:
                row.runs,
            seeds:
                row.seeds,
            mean_qoe:
                row.mean_qoe.toFixed(2),
            interval_qoe:
                row.interval_qoe.toFixed(2),
            bitrate:
                row.bitrate.toFixed(0),
            buffer:
                row.buffer.toFixed(2),
            stalls:
                row.stalls.toFixed(2),
            stall_s:
                row.stall_s.toFixed(2),
            switches:
                row.switches.toFixed(2),
            hls_warnings:
                row.hls_warnings.toFixed(2),
            hls_fatal:
                row.hls_fatal.toFixed(2),
            hls_emergency:
                row.hls_emergency.toFixed(2),
            hls_abr_overrides:
                row.hls_abr_overrides.toFixed(2)
        }))
    );

    const profiles = [
        ...new Set(aggregates.map(row => row.profile))
    ].sort();

    const comparisons = [];

    for (const profile of profiles) {
        const byAlgorithm = Object.fromEntries(
            aggregates
                .filter(row => row.profile === profile)
                .map(row => [row.algorithm, row])
        );

        const throughputBasic =
            byAlgorithm.throughput_basic?.mean_qoe ??
            byAlgorithm.throughput?.mean_qoe;
        const bufferBasic =
            byAlgorithm.buffer_basic?.mean_qoe ??
            byAlgorithm.buffer?.mean_qoe;
        const ewmaThroughput =
            byAlgorithm.ewma_throughput?.mean_qoe ??
            byAlgorithm.throughput_enhanced?.mean_qoe;
        const hybridBufferThroughput =
            byAlgorithm.hybrid_buffer_throughput?.mean_qoe ??
            byAlgorithm.buffer_enhanced?.mean_qoe;
        const advancedBasic =
            byAlgorithm.advanced_basic?.mean_qoe;
        const advancedTelemetry =
            byAlgorithm.advanced_telemetry?.mean_qoe;
        const advancedTeacher =
            byAlgorithm.advanced_teacher?.mean_qoe;
        const advancedActionValue =
            byAlgorithm.advanced_action_value?.mean_qoe;
        const advancedFullRow =
            advancedAlgorithms
                .map(name => byAlgorithm[name])
                .find(Boolean);
        const advanced =
            advancedFullRow?.mean_qoe;
        const baselineRows = baselineAlgorithms
            .map(name => byAlgorithm[name])
            .filter(Boolean);
        const bestBaselineRow = baselineRows
            .sort((a, b) => b.mean_qoe - a.mean_qoe)[0];
        const bestBaseline =
            bestBaselineRow?.mean_qoe ?? null;

        const mlImprovement =
            advanced != null &&
            bestBaseline != null &&
            bestBaseline > 0
                ? ((advanced - bestBaseline) /
                    bestBaseline) * 100
                : null;

        const benchmarkTarget =
            evaluateTarget(
                profile,
                mlImprovement
            );

        comparisons.push({
            profile,
            difficulty:
                benchmarkTarget.difficulty,
            targetLabel:
                benchmarkTarget.label,
            targetPass:
                benchmarkTarget.pass,
            targetRequiredPct:
                benchmarkTarget.requiredImprovementPct,
            easyClose:
                benchmarkTarget.close,
            throughputBasic,
            bufferBasic,
            ewmaThroughput,
            hybridBufferThroughput,
            advancedBasic,
            advancedTelemetry,
            advancedTeacher,
            advancedActionValue,
            advanced,
            advancedAlgorithm:
                advancedFullRow?.algorithm ?? null,
            bestBaselineAlgorithm:
                bestBaselineRow?.algorithm ?? null,
            bestBaseline:
                bestBaseline,
            mlImprovement,
            mlExtraStalls:
                advancedFullRow &&
                (byAlgorithm.buffer_basic || byAlgorithm.buffer)
                    ? advancedFullRow.stalls -
                        (byAlgorithm.buffer_basic || byAlgorithm.buffer).stalls
                    : null,
            mlExtraStallS:
                advancedFullRow &&
                (byAlgorithm.buffer_basic || byAlgorithm.buffer)
                    ? advancedFullRow.stall_s -
                        (byAlgorithm.buffer_basic || byAlgorithm.buffer).stall_s
                    : null,
            mlSwitchDelta:
                advancedFullRow &&
                (byAlgorithm.buffer_basic || byAlgorithm.buffer)
                    ? advancedFullRow.switches -
                        (byAlgorithm.buffer_basic || byAlgorithm.buffer).switches
                    : null,
            mlWarningDelta:
                advancedFullRow &&
                (byAlgorithm.buffer_basic || byAlgorithm.buffer)
                    ? advancedFullRow.hls_warnings -
                        (byAlgorithm.buffer_basic || byAlgorithm.buffer).hls_warnings
                    : null,
            mlFatal:
                advancedFullRow?.hls_fatal ?? null,
            mlEmergency:
                advancedFullRow?.hls_emergency ?? null,
            mlAbrOverrides:
                advancedFullRow?.hls_abr_overrides ?? null,
            mlAtLeast30:
                mlImprovement != null &&
                mlImprovement >= 30
        });
    }

    console.log("\nML vs best baseline");
    console.table(
        comparisons.map(row => ({
            profile:
                row.profile,
            difficulty:
                row.difficulty,
            target:
                row.targetLabel,
            throughput_basic:
                row.throughputBasic?.toFixed(2) ?? "",
            buffer_basic:
                row.bufferBasic?.toFixed(2) ?? "",
            ewma_throughput:
                row.ewmaThroughput?.toFixed(2) ?? "",
            hybrid_buffer_throughput:
                row.hybridBufferThroughput?.toFixed(2) ?? "",
            advanced_basic:
                row.advancedBasic?.toFixed(2) ?? "",
            advanced_telemetry:
                row.advancedTelemetry?.toFixed(2) ?? "",
            advanced_teacher:
                row.advancedTeacher?.toFixed(2) ?? "",
            advanced_action_value:
                row.advancedActionValue?.toFixed(2) ?? "",
            advanced_full:
                row.advanced?.toFixed(2) ?? "",
            advanced_algo:
                row.advancedAlgorithm ?? "",
            best_baseline_algo:
                row.bestBaselineAlgorithm ?? "",
            best_baseline:
                row.bestBaseline?.toFixed(2) ?? "",
            ml_vs_best_pct:
                row.mlImprovement?.toFixed(2) ?? "",
            required_pct:
                row.targetRequiredPct,
            target_pass:
                row.targetPass ? "yes" : "no",
            easy_close:
                row.easyClose == null
                    ? ""
                    : row.easyClose
                        ? "yes"
                        : "no",
            ml_extra_stalls_vs_buffer:
                row.mlExtraStalls?.toFixed(2) ?? "",
            ml_extra_stall_s_vs_buffer:
                row.mlExtraStallS?.toFixed(2) ?? "",
            ml_switch_delta_vs_buffer:
                row.mlSwitchDelta?.toFixed(2) ?? "",
            ml_hls_warning_delta_vs_buffer:
                row.mlWarningDelta?.toFixed(2) ?? "",
            ml_hls_fatal:
                row.mlFatal?.toFixed(2) ?? "",
            ml_hls_emergency:
                row.mlEmergency?.toFixed(2) ?? "",
            ml_hls_abr_overrides:
                row.mlAbrOverrides?.toFixed(2) ?? "",
            ml_plus_30:
                row.mlAtLeast30 ? "yes" : "no"
        }))
    );

    const scoredComparisons = comparisons.filter(row =>
        row.mlImprovement != null
    );
    const wins = scoredComparisons.filter(row =>
        row.mlImprovement >= 0
    ).length;
    const plus30 = scoredComparisons.filter(row =>
        row.mlAtLeast30
    ).length;
    const avgImprovement = avg(
        scoredComparisons.map(row => ({
            value: row.mlImprovement
        })),
        "value"
    );

    console.log("\nPublication checklist");
    console.table([{
        traces_compared:
            scoredComparisons.length,
        advanced_not_worse:
            wins,
        advanced_plus_30:
            plus30,
        mean_improvement_vs_best_pct:
            avgImprovement.toFixed(2),
        note:
            "Measured only from these result JSONs"
    }]);

    console.log("\nBenchmark target checklist");
    console.table(
        ["easy", "medium", "hard"].map(difficulty => {
            const group =
                scoredComparisons.filter(row =>
                    row.difficulty === difficulty
                );
            const pass =
                group.filter(row => row.targetPass).length;

            return {
                difficulty,
                traces:
                    group.length,
                target:
                    group[0]?.targetLabel ?? "",
                passing:
                    pass,
                pass_rate_pct:
                    group.length
                        ? ((pass / group.length) * 100).toFixed(1)
                        : "",
                mean_ml_vs_best_pct:
                    group.length
                        ? avg(
                            group.map(row => ({
                                value: row.mlImprovement
                            })),
                            "value"
                        ).toFixed(2)
                        : ""
            };
        })
    );

    const worst = comparisons
        .filter(row => row.mlImprovement != null)
        .sort((a, b) => a.mlImprovement - b.mlImprovement)
        .slice(0, 5);

    console.log("\nWorst ML gaps");
    console.table(
        worst.map(row => ({
            profile:
                row.profile,
            ml_vs_best_pct:
                row.mlImprovement.toFixed(2),
            reason_hint:
                row.mlExtraStallS > 0
                    ? "ML has more stall duration than buffer baseline"
                    : row.mlSwitchDelta > 0
                        ? "ML switches more than buffer baseline"
                        : "ML bitrate/buffer tradeoff underperforms"
        }))
    );
}

main();
