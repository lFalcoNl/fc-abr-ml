#!/usr/bin/env node

const fs = require("fs");
const path = require("path");
const {
    difficultyForProfile
} = require("../backend/experiments/benchmarkTargets");

const resultsDir =
    process.argv[2] ||
    path.join(process.cwd(), "backend", "final_results");

const GROUPS = {
    basic: [
        "throughput_basic",
        "buffer_basic",
        "throughput",
        "buffer"
    ],
    practical: [
        "ewma_throughput",
        "hybrid_buffer_throughput",
        "throughput_enhanced",
        "buffer_enhanced"
    ],
    advanced_variants: [
        "advanced_basic",
        "advanced_telemetry",
        "advanced_teacher",
        "advanced_action_value"
    ],
    proposed: [
        "advanced_full",
        "advanced"
    ]
};

function readJson(file) {
    return JSON.parse(
        fs.readFileSync(file, "utf8")
    );
}

function mean(values) {
    const clean =
        values
            .filter(value => value !== null && value !== undefined)
            .map(Number)
            .filter(Number.isFinite);

    return clean.length
        ? clean.reduce((a, b) => a + b, 0) / clean.length
        : null;
}

function pct(current, baseline) {
    if (!Number.isFinite(current) || !Number.isFinite(baseline) || baseline <= 0) {
        return null;
    }

    return ((current - baseline) / baseline) * 100;
}

function rowFromFile(file) {
    const payload = readJson(file);
    const metadata = payload.metadata || {};
    const summary = payload.summary || {};
    const records = payload.results || [];

    return {
        file: path.basename(file),
        profile:
            metadata.profile ||
            metadata.trace ||
            "",
        algorithm:
            metadata.algo ||
            metadata.algorithm ||
            "",
        seed:
            Number(metadata.seed),
        samples:
            records.length,
        mean_qoe:
            Number(
                summary.mean_qoe ??
                summary.avgQoe ??
                mean(records.map(item => item.qoe))
            ),
        mean_bitrate:
            Number(
                summary.mean_bitrate ??
                summary.avgBitrate ??
                mean(records.map(item => item.bitrate))
            ),
        stalls:
            Number(summary.total_stalls ?? summary.stalls ?? 0),
        stall_s:
            Number(summary.total_stall_duration_s ?? summary.stallDuration ?? 0),
        switches:
            Number(summary.total_switches ?? summary.switches ?? 0),
        hls_fatal:
            Number(metadata.hls_fatal_errors ?? 0)
    };
}

function aggregate(rows) {
    const groups = new Map();

    for (const row of rows) {
        if (!row.profile || !row.algorithm) {
            continue;
        }

        const key = `${row.profile}|${row.algorithm}`;

        if (!groups.has(key)) {
            groups.set(key, []);
        }

        groups.get(key).push(row);
    }

    return Array.from(groups.entries())
        .map(([key, items]) => {
            const [profile, algorithm] = key.split("|");

            return {
                profile,
                algorithm,
                runs: items.length,
                seeds: [...new Set(items.map(item => item.seed))]
                    .filter(Number.isFinite)
                    .sort((a, b) => a - b),
                mean_qoe: mean(items.map(item => item.mean_qoe)),
                mean_bitrate: mean(items.map(item => item.mean_bitrate)),
                stalls: mean(items.map(item => item.stalls)),
                stall_s: mean(items.map(item => item.stall_s)),
                switches: mean(items.map(item => item.switches)),
                hls_fatal: mean(items.map(item => item.hls_fatal))
            };
        });
}

function bestOf(byAlgorithm, names) {
    return names
        .map(name => byAlgorithm.get(name))
        .filter(Boolean)
        .sort((a, b) => (b.mean_qoe || 0) - (a.mean_qoe || 0))[0] ||
        null;
}

function main() {
    if (!fs.existsSync(resultsDir)) {
        throw new Error(`missing results directory: ${resultsDir}`);
    }

    const files = fs.readdirSync(resultsDir)
        .filter(file => /^R.*\.json$/.test(file))
        .map(file => path.join(resultsDir, file));

    const rows = files.map(rowFromFile);
    const aggregates = aggregate(rows);
    const profiles = [...new Set(aggregates.map(row => row.profile))].sort();
    const comparisons = [];

    for (const profile of profiles) {
        const byAlgorithm = new Map(
            aggregates
                .filter(row => row.profile === profile)
                .map(row => [row.algorithm, row])
        );
        const proposed = bestOf(byAlgorithm, GROUPS.proposed);
        const bestBasic = bestOf(byAlgorithm, GROUPS.basic);
        const bestPractical = bestOf(byAlgorithm, GROUPS.practical);
        const bestAblation = bestOf(byAlgorithm, GROUPS.advanced_variants);

        comparisons.push({
            profile,
            difficulty:
                difficultyForProfile(profile),
            proposed_algorithm:
                proposed?.algorithm ?? "",
            proposed_qoe:
                proposed?.mean_qoe ?? null,
            best_basic_algorithm:
                bestBasic?.algorithm ?? "",
            best_basic_qoe:
                bestBasic?.mean_qoe ?? null,
            vs_basic_pct:
                pct(proposed?.mean_qoe, bestBasic?.mean_qoe),
            best_practical_algorithm:
                bestPractical?.algorithm ?? "",
            best_practical_qoe:
                bestPractical?.mean_qoe ?? null,
            vs_practical_pct:
                pct(proposed?.mean_qoe, bestPractical?.mean_qoe),
            best_ablation_algorithm:
                bestAblation?.algorithm ?? "",
            best_ablation_qoe:
                bestAblation?.mean_qoe ?? null,
            vs_best_ablation_pct:
                pct(proposed?.mean_qoe, bestAblation?.mean_qoe),
            proposed_stall_s:
                proposed?.stall_s ?? null,
            proposed_switches:
                proposed?.switches ?? null,
            hls_fatal:
                proposed?.hls_fatal ?? null
        });
    }

    console.log(`Algorithm group analysis: ${resultsDir}`);
    console.table(
        comparisons.map(row => ({
            profile: row.profile,
            difficulty: row.difficulty,
            proposed: row.proposed_algorithm,
            proposed_qoe: row.proposed_qoe?.toFixed(2) ?? "",
            best_basic: row.best_basic_algorithm,
            vs_basic_pct: row.vs_basic_pct?.toFixed(2) ?? "",
            best_practical: row.best_practical_algorithm,
            vs_practical_pct: row.vs_practical_pct?.toFixed(2) ?? "",
            best_ablation: row.best_ablation_algorithm,
            vs_best_ablation_pct: row.vs_best_ablation_pct?.toFixed(2) ?? "",
            stall_s: row.proposed_stall_s?.toFixed(2) ?? "",
            switches: row.proposed_switches?.toFixed(2) ?? "",
            hls_fatal: row.hls_fatal?.toFixed(2) ?? ""
        }))
    );

    const summaryRows = [];

    for (const difficulty of ["easy", "medium", "hard"]) {
        const groupRows = comparisons.filter(row =>
            row.difficulty === difficulty &&
            row.proposed_qoe != null
        );

        summaryRows.push({
            difficulty,
            traces: groupRows.length,
            plus30_vs_basic:
                groupRows.filter(row =>
                    Number.isFinite(row.vs_basic_pct) &&
                    row.vs_basic_pct >= 30
                ).length,
            plus20_vs_practical:
                groupRows.filter(row =>
                    Number.isFinite(row.vs_practical_pct) &&
                    row.vs_practical_pct >= 20
                ).length,
            mean_vs_basic_pct:
                mean(groupRows.map(row => row.vs_basic_pct))?.toFixed(2) ?? "",
            mean_vs_practical_pct:
                mean(groupRows.map(row => row.vs_practical_pct))?.toFixed(2) ?? "",
            measured_only:
                "yes"
        });
    }

    console.log("Target summary");
    console.table(summaryRows);
}

main();
