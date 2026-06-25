#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const {
    DIFFICULTY_GROUPS
} = require("../backend/experiments/benchmarkTargets.js");

const BASIC = [
    "throughput_basic",
    "buffer_basic"
];

const CLASSIC = [
    "ewma_throughput",
    "hybrid_buffer_throughput"
];

const ADVANCED = "advanced_full";

const EPSILON = 1e-6;

function readJson(filePath) {
    return JSON.parse(
        fs.readFileSync(filePath, "utf8")
    );
}

function qoeOf(result) {
    return Number(
        result.summary?.mean_qoe ??
        result.summary?.final_qoe ??
        result.summary?.avgQoe ??
        result.metrics?.mean_qoe ??
        result.metrics?.qoe ??
        result.qoe ??
        0
    );
}

function profileOf(result) {
    return (
        result.metadata?.profile ||
        result.metadata?.trace ||
        result.profile ||
        result.trace ||
        result.scenario ||
        ""
    );
}

function algorithmOf(result) {
    return (
        result.metadata?.algorithm ||
        result.algorithm ||
        ""
    );
}

function seedOf(result) {
    return String(
        result.metadata?.seed ??
        result.metadata?.trace_seed ??
        result.seed ??
        result.trace_seed ??
        "unknown"
    );
}

function metric(result, keys, fallback = 0) {
    for (const key of keys) {
        const value =
            result.summary?.[key] ??
            result.metrics?.[key] ??
            result[key];

        if (Number.isFinite(Number(value))) {
            return Number(value);
        }
    }

    return fallback;
}

function improvement(advanced, comparator) {
    return (
        (advanced - comparator) /
        Math.max(Math.abs(comparator), EPSILON)
    ) * 100;
}

function collectFiles(dir) {
    if (!fs.existsSync(dir)) {
        return [];
    }

    const out = [];

    for (const entry of fs.readdirSync(dir)) {
        const fullPath = path.join(dir, entry);
        const stat = fs.statSync(fullPath);

        if (stat.isDirectory()) {
            out.push(...collectFiles(fullPath));
        } else if (
            entry.endsWith(".json") &&
            entry !== "run_manifest.json"
        ) {
            out.push(fullPath);
        }
    }

    return out;
}

function difficultyOf(profile) {
    for (const [difficulty, profiles] of Object.entries(DIFFICULTY_GROUPS)) {
        if (profiles.includes(profile)) {
            return difficulty;
        }
    }

    return "unknown";
}

function fmt(value) {
    return Number.isFinite(value)
        ? value.toFixed(2)
        : "";
}

function mean(values) {
    return values.length
        ? values.reduce((sum, value) => sum + value, 0) / values.length
        : NaN;
}

function summarizeRuns(runs) {
    const numericKeys = [
        "qoe",
        "bitrate",
        "buffer",
        "stalls",
        "stall_s",
        "switches",
        "hls_fatal",
        "hls_warnings"
    ];
    const summary = {
        file: runs.map(run => run.file).join(","),
        profile: runs[0]?.profile || "",
        algorithm: runs[0]?.algorithm || "",
        seeds: [...new Set(runs.map(run => run.seed))].sort((a, b) => {
            const na = Number(a);
            const nb = Number(b);
            if (Number.isFinite(na) && Number.isFinite(nb)) {
                return na - nb;
            }
            return String(a).localeCompare(String(b));
        })
    };

    for (const key of numericKeys) {
        summary[key] = mean(
            runs
                .map(run => Number(run[key]))
                .filter(Number.isFinite)
        );
    }

    return summary;
}

function main() {
    const dirs =
        (process.env.RESULTS_DIRS || process.argv[2] || "backend/final_results")
            .split(",")
            .map(item => item.trim())
            .filter(Boolean);

    const runs = [];

    for (const dir of dirs) {
        for (const file of collectFiles(dir)) {
            const result = readJson(file);
            const profile = profileOf(result);
            const algorithm = algorithmOf(result);

            if (!profile || !algorithm) {
                continue;
            }

            runs.push({
                file,
                profile,
                algorithm,
                seed: seedOf(result),
                qoe: qoeOf(result),
                bitrate: metric(result, ["mean_bitrate", "avgBitrate"]),
                buffer: metric(result, ["mean_buffer", "avgBuffer"]),
                stalls: metric(result, ["total_stalls", "stalls"]),
                stall_s: metric(result, ["total_stall_duration_s", "stallDuration"]),
                switches: metric(result, ["total_switches", "switches"]),
                hls_fatal:
                    metric(result, ["hls_fatal_errors", "hlsFatalErrors"]),
                hls_warnings:
                    metric(result, ["hls_warnings", "hlsWarnings"])
            });
        }
    }

    const runsByProfileAlgo = new Map();

    for (const run of runs) {
        const key = `${run.profile}::${run.algorithm}`;
        if (!runsByProfileAlgo.has(key)) {
            runsByProfileAlgo.set(key, []);
        }
        runsByProfileAlgo.get(key).push(run);
    }

    const summarizedRuns = new Map();

    for (const [key, groupedRuns] of runsByProfileAlgo.entries()) {
        summarizedRuns.set(key, summarizeRuns(groupedRuns));
    }

    const rows = [];

    for (const profile of [
        ...DIFFICULTY_GROUPS.easy,
        ...DIFFICULTY_GROUPS.medium,
        ...DIFFICULTY_GROUPS.hard
    ]) {
        const byAlgo = new Map();

        for (const [key, run] of summarizedRuns.entries()) {
            if (key.startsWith(`${profile}::`)) {
                byAlgo.set(run.algorithm, run);
            }
        }

        const advanced = byAlgo.get(ADVANCED);
        const basicRuns = BASIC
            .map(algo => byAlgo.get(algo))
            .filter(Boolean);
        const classicRuns = CLASSIC
            .map(algo => byAlgo.get(algo))
            .filter(Boolean);

        const bestBasic =
            basicRuns.sort((a, b) => b.qoe - a.qoe)[0] || null;
        const bestClassic =
            classicRuns.sort((a, b) => b.qoe - a.qoe)[0] || null;

        const advQoe = advanced?.qoe;
        const basicPct =
            advanced && bestBasic
                ? improvement(advQoe, bestBasic.qoe)
                : NaN;
        const classicPct =
            advanced && bestClassic
                ? improvement(advQoe, bestClassic.qoe)
                : NaN;

        const difficulty =
            difficultyOf(profile);

        const passBasic =
            difficulty === "easy"
                ? true
                : basicPct >= 30;
        const passClassic =
            difficulty === "easy"
                ? true
                : classicPct >= 20;

        const seedSet = [
            ...new Set(
                runs
                    .filter(run => run.profile === profile)
                    .map(run => run.seed)
            )
        ].sort((a, b) => {
            const na = Number(a);
            const nb = Number(b);
            if (Number.isFinite(na) && Number.isFinite(nb)) {
                return na - nb;
            }
            return String(a).localeCompare(String(b));
        });

        let seedPasses = 0;
        const failingSeeds = [];

        for (const seed of seedSet) {
            const seedRuns = runs.filter(run =>
                run.profile === profile &&
                run.seed === seed
            );
            const seedAdvanced = seedRuns.find(run => run.algorithm === ADVANCED);
            const seedBestBasic = seedRuns
                .filter(run => BASIC.includes(run.algorithm))
                .sort((a, b) => b.qoe - a.qoe)[0] || null;
            const seedBestClassic = seedRuns
                .filter(run => CLASSIC.includes(run.algorithm))
                .sort((a, b) => b.qoe - a.qoe)[0] || null;

            const seedBasicPct =
                seedAdvanced && seedBestBasic
                    ? improvement(seedAdvanced.qoe, seedBestBasic.qoe)
                    : NaN;
            const seedClassicPct =
                seedAdvanced && seedBestClassic
                    ? improvement(seedAdvanced.qoe, seedBestClassic.qoe)
                    : NaN;
            const seedPassBasic =
                difficulty === "easy" || seedBasicPct >= 30;
            const seedPassClassic =
                difficulty === "easy" || seedClassicPct >= 20;

            if (seedPassBasic && seedPassClassic) {
                seedPasses += 1;
            } else {
                failingSeeds.push(
                    `${seed}:basic=${fmt(seedBasicPct)}%,classic=${fmt(seedClassicPct)}%`
                );
            }
        }

        rows.push({
            trace_name: profile,
            difficulty,
            seeds: seedSet.join(","),
            buffer_qoe: fmt(byAlgo.get("buffer_basic")?.qoe),
            throughput_qoe: fmt(byAlgo.get("throughput_basic")?.qoe),
            ewma_qoe: fmt(byAlgo.get("ewma_throughput")?.qoe),
            hybrid_qoe: fmt(byAlgo.get("hybrid_buffer_throughput")?.qoe),
            advanced_qoe: fmt(advQoe),
            best_basic_algo: bestBasic?.algorithm || "",
            best_basic_qoe: fmt(bestBasic?.qoe),
            best_classic_algo: bestClassic?.algorithm || "",
            best_classic_qoe: fmt(bestClassic?.qoe),
            advanced_vs_best_basic_percent: fmt(basicPct),
            advanced_vs_best_classic_percent: fmt(classicPct),
            pass_basic_30: passBasic,
            pass_classic_20: passClassic,
            seed_passes:
                `${seedPasses}/${seedSet.length}`,
            failing_seeds:
                failingSeeds.join("; ")
        });
    }

    console.table(rows);

    for (const difficulty of ["medium", "hard"]) {
        const subset =
            rows.filter(row => row.difficulty === difficulty);
        const pass =
            subset.every(row => row.pass_basic_30 && row.pass_classic_20);

        console.log(
            `${difficulty.toUpperCase()} ${pass ? "PASS" : "FAIL"} ` +
            `(${subset.filter(row => row.pass_basic_30 && row.pass_classic_20).length}/${subset.length})`
        );
    }

    const aggregateRows =
        ["medium", "hard"].map(difficulty => {
            const subset =
                rows.filter(row => row.difficulty === difficulty);

            const nums = key =>
                subset
                    .map(row => Number(row[key]))
                    .filter(Number.isFinite);

            const mean = values =>
                values.length
                    ? values.reduce((sum, value) => sum + value, 0) /
                        values.length
                    : NaN;

            const advancedAvg =
                mean(nums("advanced_qoe"));
            const bestBasicAvg =
                mean(nums("best_basic_qoe"));
            const bestClassicAvg =
                mean(nums("best_classic_qoe"));
            const basicPct =
                improvement(advancedAvg, bestBasicAvg);
            const classicPct =
                improvement(advancedAvg, bestClassicAvg);

            return {
                difficulty,
                traces:
                    subset.length,
                advanced_avg_qoe:
                    fmt(advancedAvg),
                best_basic_avg_qoe:
                    fmt(bestBasicAvg),
                best_classic_avg_qoe:
                    fmt(bestClassicAvg),
                advanced_vs_best_basic_percent:
                    fmt(basicPct),
                advanced_vs_best_classic_percent:
                    fmt(classicPct),
                aggregate_basic_30:
                    basicPct >= 30,
                aggregate_classic_20:
                    classicPct >= 20,
                per_trace_passes:
                    `${subset.filter(row =>
                        row.pass_basic_30 &&
                        row.pass_classic_20
                    ).length}/${subset.length}`
            };
        });

    console.log("\nAggregate gates");
    console.table(aggregateRows);

    const mediumHard =
        rows.filter(row =>
            row.difficulty === "medium" ||
            row.difficulty === "hard"
        );

    const finalPass =
        mediumHard.every(row =>
            row.pass_basic_30 &&
            row.pass_classic_20
        );

    const seedStrictPass =
        mediumHard.every(row =>
            row.seed_passes.split("/")[0] === row.seed_passes.split("/")[1]
        );

    console.log(
        `SEED STRICT ${seedStrictPass ? "PASS" : "WARN"} ` +
        "(reported for robustness; not part of the primary mean-trace gate)"
    );

    console.log(`FINAL ${finalPass ? "PASS" : "FAIL"}`);

    process.exitCode = finalPass ? 0 : 1;
}

main();
