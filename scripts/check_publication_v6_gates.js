#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const { DIFFICULTY_GROUPS } =
    require("../backend/experiments/benchmarkTargets.js");

// Accept the current canonical name and its backward-compatible aliases (all
// carry the identical multiplicative-survival value).
const ACCEPTED_QOE_VERSIONS = [
    "qoe_0_100_v9_survival",
    "qoe_0_100_v8_standard",
    "qoe_0_100_v7_balanced_opportunity",
    "qoe_0_100_v6_publication"
];
const QOE_VERSION = ACCEPTED_QOE_VERSIONS[0];

const REQUIRED_ALGORITHMS = [
    "ewma_throughput",
    "hybrid_buffer_throughput",
    "advanced_full"
];

const CLASSIC = [
    "ewma_throughput",
    "hybrid_buffer_throughput"
];

const ADVANCED =
    "advanced_full";

const REQUIRED_PROFILES = [
    ...DIFFICULTY_GROUPS.easy,
    ...DIFFICULTY_GROUPS.medium,
    ...DIFFICULTY_GROUPS.hard
];

const REQUIRED_SEEDS =
    String(process.env.REQUIRED_SEEDS || "7,42,123,999")
        .split(",")
        .map(item => item.trim())
        .filter(Boolean);

function collect(dir) {
    if (!fs.existsSync(dir)) return [];

    return fs.readdirSync(dir)
        .filter(name => name.endsWith(".json"))
        .map(name => path.join(dir, name));
}

function difficulty(profile) {
    for (const [key, values] of Object.entries(DIFFICULTY_GROUPS)) {
        if (values.includes(profile)) return key;
    }

    return "unknown";
}

function qoe(payload) {
    return Number(
        payload.summary?.qoe_0_100_v8_standard ??
        payload.summary?.mean_qoe ??
        0
    );
}

function summaryMetric(payload, ...keys) {
    for (const key of keys) {
        const value =
            payload.summary?.[key];

        if (Number.isFinite(Number(value))) {
            return Number(value);
        }
    }

    return 0;
}

function fmt(value) {
    return Number.isFinite(value)
        ? value.toFixed(2)
        : "";
}

function mean(items, field) {
    if (!items.length) return 0;

    return items.reduce(
        (sum, item) => sum + (Number(item[field]) || 0),
        0
    ) / items.length;
}

function main() {
    const dir =
        process.argv[2] ||
        "backend/final_results";

    const rows = [];
    const errors = [];
    const seen = new Map();

    for (const file of collect(dir)) {
        const payload =
            JSON.parse(fs.readFileSync(file, "utf8"));

        const metadata =
            payload.metadata || {};

        const profile =
            metadata.profile;

        const algorithm =
            metadata.algorithm;

        const seed =
            String(metadata.seed ?? "");

        if (
            !REQUIRED_PROFILES.includes(profile) ||
            !REQUIRED_ALGORITHMS.includes(algorithm) ||
            !REQUIRED_SEEDS.includes(seed)
        ) {
            continue;
        }

        const version =
            metadata.qoe_objective_version ||
            payload.summary?.qoe_objective_version ||
            "";

        if (!ACCEPTED_QOE_VERSIONS.includes(version)) {
            errors.push(
                `${path.basename(file)} has QoE ${version || "(missing)"}; expected one of ${ACCEPTED_QOE_VERSIONS.join(", ")}`
            );
        }

        const samples =
            Number(payload.summary?.samples) ||
            Number((payload.results || payload.timeline || []).length) ||
            0;

        if (samples !== 120) {
            errors.push(
                `${path.basename(file)} has ${samples} samples; expected 120`
            );
        }

        const key =
            `${profile}::${algorithm}::${seed}`;

        if (seen.has(key)) {
            errors.push(
                `duplicate result for ${key}: ${path.basename(seen.get(key))} and ${path.basename(file)}`
            );
        }

        seen.set(key, file);

        rows.push({
            file,
            profile,
            algorithm,
            seed,
            qoe: qoe(payload),
            deliveredBitrate:
                summaryMetric(payload, "mean_delivered_bitrate", "mean_bitrate", "avgBitrate"),
            targetBitrate:
                summaryMetric(payload, "mean_target_bitrate", "mean_bitrate", "avgBitrate"),
            percent707:
                summaryMetric(payload, "percent_time_at_707"),
            percentTop:
                summaryMetric(payload, "percent_time_at_7435", "percent_time_at_top_bitrate"),
            target707:
                summaryMetric(payload, "percent_target_at_707"),
            targetTop:
                summaryMetric(payload, "percent_target_at_7435"),
            stalls:
                summaryMetric(payload, "total_stalls", "stalls"),
            stallS:
                summaryMetric(payload, "total_stall_duration_s", "stallDuration"),
            fatal:
                summaryMetric(payload, "hls_fatal_errors", "hlsFatalErrors"),
            overrides:
                summaryMetric(payload, "hls_abr_overrides")
        });
    }

    for (const profile of REQUIRED_PROFILES) {
        for (const seed of REQUIRED_SEEDS) {
            for (const algorithm of REQUIRED_ALGORITHMS) {
                const key =
                    `${profile}::${algorithm}::${seed}`;

                if (!seen.has(key)) {
                    errors.push(`missing required result ${key}`);
                }
            }
        }
    }

    const table = [];
    let pass = errors.length === 0;

    for (const profile of REQUIRED_PROFILES) {
        const diff =
            difficulty(profile);

        const profileRows =
            rows.filter(row => row.profile === profile);

        const expectedProfileRows =
            REQUIRED_ALGORITHMS.length * REQUIRED_SEEDS.length;

        const profileComplete =
            profileRows.length === expectedProfileRows;

        const byAlgorithm =
            Object.fromEntries(
                REQUIRED_ALGORITHMS.map(algorithm => [
                    algorithm,
                    profileRows.filter(row => row.algorithm === algorithm)
                ])
            );

        const advancedRows =
            byAlgorithm[ADVANCED] || [];

        const classicMeans =
            CLASSIC.map(algorithm => ({
                algorithm,
                qoe: mean(byAlgorithm[algorithm] || [], "qoe"),
                bitrate: mean(byAlgorithm[algorithm] || [], "deliveredBitrate")
            }));

        const bestClassic =
            classicMeans.sort((a, b) => b.qoe - a.qoe)[0];

        const advancedQoe =
            mean(advancedRows, "qoe");

        const vsClassic =
            bestClassic && bestClassic.qoe > 0
                ? ((advancedQoe - bestClassic.qoe) /
                    Math.max(Math.abs(bestClassic.qoe), 1e-6)) * 100
                : NaN;

        const passClassic =
            profileComplete &&
            (
                diff === "easy"
                    ? advancedQoe >= (bestClassic?.qoe || 0) * 0.98
                    : diff === "medium"
                        ? advancedQoe >= (bestClassic?.qoe || 0) * 1.30
                        : advancedQoe >= (bestClassic?.qoe || 0) * 1.50
            );

        const passSafety =
            profileComplete &&
            advancedRows.every(row =>
                row.fatal === 0 &&
                row.overrides === 0
            );

        const deliveredBitrate =
            mean(advancedRows, "deliveredBitrate");

        const bestClassicBitrate =
            Math.max(
                ...classicMeans.map(item => item.bitrate || 0)
            );

        const lowShare =
            mean(advancedRows, "percent707");

        const topShare =
            mean(advancedRows, "percentTop");

        const targetLowShare =
            mean(advancedRows, "target707");

        const targetTopShare =
            mean(advancedRows, "targetTop");

        const passBehavior =
            profileComplete &&
            (
                diff === "easy"
                    ? (
                        deliveredBitrate >= bestClassicBitrate * 0.90 &&
                        topShare >= 50
                    )
                    : (
                        lowShare < 85 ||
                        targetLowShare < 70 ||
                        topShare + targetTopShare > 8
                    )
            );

        if (
            (diff === "easy" || diff === "medium" || diff === "hard") &&
            (!passClassic || !passSafety || !passBehavior)
        ) {
            pass = false;
        }

        table.push({
            trace: profile,
            difficulty: diff,
            files: `${profileRows.length}/${expectedProfileRows}`,
            complete: profileComplete,
            ewma_qoe: fmt(mean(byAlgorithm.ewma_throughput || [], "qoe")),
            hybrid_qoe: fmt(mean(byAlgorithm.hybrid_buffer_throughput || [], "qoe")),
            advanced_qoe: fmt(advancedQoe),
            best_classic_qoe: fmt(bestClassic?.qoe || 0),
            advanced_vs_best_classic_percent: fmt(vsClassic),
            advanced_avg_bitrate: fmt(deliveredBitrate),
            advanced_target_bitrate: fmt(mean(advancedRows, "targetBitrate")),
            percent_low_bitrate: fmt(lowShare),
            percent_top_bitrate: fmt(topShare),
            percent_target_low: fmt(targetLowShare),
            percent_target_top: fmt(targetTopShare),
            stalls: fmt(mean(advancedRows, "stalls")),
            stall_duration_s: fmt(mean(advancedRows, "stallS")),
            hls_fatal_errors: fmt(mean(advancedRows, "fatal")),
            hls_abr_overrides: fmt(mean(advancedRows, "overrides")),
            pass_qoe_gate: passClassic,
            pass_behavior: passBehavior,
            pass_safety: passSafety
        });
    }

    console.log(
        `Required matrix: ${REQUIRED_PROFILES.length} traces × ${REQUIRED_ALGORITHMS.length} algorithms × ${REQUIRED_SEEDS.length} seeds = ${REQUIRED_PROFILES.length * REQUIRED_ALGORITHMS.length * REQUIRED_SEEDS.length} files`
    );
    console.log(
        `Loaded matching files: ${rows.length}`
    );

    console.table(table);

    if (errors.length) {
        console.error("\nPublication evidence errors:");
        for (const error of errors.slice(0, 80)) {
            console.error(`- ${error}`);
        }
        if (errors.length > 80) {
            console.error(`- ... ${errors.length - 80} more`);
        }
    }

    console.log(pass ? "FINAL PASS" : "FINAL FAIL");
    process.exit(pass ? 0 : 1);
}

main();
