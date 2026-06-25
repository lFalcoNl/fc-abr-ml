#!/usr/bin/env node

const fs = require("fs");
const path = require("path");
const {
    DIFFICULTY_GROUPS,
    orderedProfiles,
    requiredImprovementForDifficulty
} = require("../backend/experiments/benchmarkTargets");

const resultsDirs = (process.argv[2] || "backend/final_results")
    .split(",")
    .map(item => item.trim())
    .filter(Boolean);
const epsilon = 1e-6;

const difficulties =
    Object.fromEntries(
        Object.entries(DIFFICULTY_GROUPS)
            .flatMap(([difficulty, traces]) =>
                traces.map(trace => [trace, difficulty])
            )
    );

const classicAlgorithms = [
    "ewma_throughput",
    "hybrid_buffer_throughput",
    "bola",
    "mpc",
    "robust_mpc"
];

const requiredImprovementByDifficulty =
    Object.fromEntries(
        Object.keys(DIFFICULTY_GROUPS).map(difficulty => [
            difficulty,
            requiredImprovementForDifficulty(difficulty) / 100
        ])
    );

const selectedDifficulties =
    (process.env.CHECK_DIFFICULTIES || "easy,medium,hard")
        .split(",")
        .map(item => item.trim())
        .filter(Boolean);

const selectedProfiles =
    orderedProfiles()
        .filter(profile =>
            selectedDifficulties.includes(difficulties[profile])
        );

function parseName(file) {
    const match = file.match(/^R\d+_(.+)_(.+)_seed(\d+)\.json$/);

    if (!match) {
        return null;
    }

    const [, algorithmAndMaybeTrace, maybeTrace, seed] = match;

    for (const algorithm of [
        "advanced_full",
        ...classicAlgorithms
    ]) {
        const prefix = `${algorithm}_`;
        const raw = `${algorithmAndMaybeTrace}_${maybeTrace}`;

        if (raw.startsWith(prefix)) {
            return {
                algorithm,
                trace: raw.slice(prefix.length),
                seed
            };
        }
    }

    return null;
}

function readResults(dirs) {
    const byTraceSeed = new Map();

    for (const dir of dirs) {
        if (!fs.existsSync(dir)) {
            continue;
        }

        for (const file of fs.readdirSync(dir).filter(name => name.endsWith(".json"))) {
            const parsed = parseName(file);

            if (!parsed) {
                continue;
            }

            const fullPath = path.join(dir, file);
            const json = JSON.parse(fs.readFileSync(fullPath, "utf8"));
            const summary = json.summary || {};
            const key = `${parsed.trace}::${parsed.seed}`;

            if (!byTraceSeed.has(key)) {
                byTraceSeed.set(key, {
                    trace: parsed.trace,
                    seed: parsed.seed,
                    difficulty: difficulties[parsed.trace] || "unknown",
                    algorithms: {}
                });
            }

            byTraceSeed.get(key).algorithms[parsed.algorithm] = {
                qoe: Number(
                    summary.qoe_0_100_v7_balanced_opportunity ??
                    summary.qoe_0_100_v6_publication ??
                    summary.final_qoe ??
                    summary.session_qoe ??
                    summary.mean_qoe ??
                    summary.avgQoe ??
                    0
                ),
                avg_bitrate: Number(summary.avgBitrate ?? summary.mean_bitrate ?? 0),
                avg_buffer: Number(summary.avgBuffer ?? summary.mean_buffer ?? 0),
                stalls: Number(summary.stalls ?? summary.total_stalls ?? 0),
                stall_s: Number(summary.stallDuration ?? summary.total_stall_duration_s ?? 0),
                switches: Number(summary.switches ?? summary.total_switches ?? 0),
                hls_fatal: Number(summary.hlsFatalErrors ?? summary.hls_fatal_errors ?? 0),
                hls_abr_overrides: Number(summary.hls_abr_overrides ?? 0),
                qoe_version: summary.qoe_objective_version || "",
                source: fullPath
            };
        }
    }

    return [...byTraceSeed.values()];
}

function improvementPercent(advanced, classic) {
    return ((advanced - classic) / Math.max(Math.abs(classic), epsilon)) * 100;
}

const rows = readResults(resultsDirs)
    .filter(item =>
        item.algorithms.advanced_full &&
        selectedProfiles.includes(item.trace)
    )
    .map(item => {
        const classics = classicAlgorithms
            .map(name => ({
                name,
                ...(item.algorithms[name] || {})
            }))
            .filter(item => Number.isFinite(item.qoe));

        const bestClassic = classics.reduce(
            (best, current) =>
                !best || current.qoe > best.qoe
                    ? current
                    : best,
            null
        );

        const advanced = item.algorithms.advanced_full;
        const bestClassicQoe = bestClassic ? bestClassic.qoe : 0;
        const margin = advanced.qoe - bestClassicQoe;
        const improvement = improvementPercent(advanced.qoe, bestClassicQoe);
        const requiredImprovement =
            requiredImprovementByDifficulty[item.difficulty] || 0;

        const classicQoEIsMeaningful =
            bestClassicQoe > epsilon;

        const passRequired =
            advanced.hls_fatal === 0 &&
            advanced.hls_abr_overrides === 0 &&
            classicQoEIsMeaningful &&
            margin > 0 &&
            advanced.qoe >= bestClassicQoe * (1 + requiredImprovement);

        return {
            trace: item.trace,
            seed: item.seed,
            difficulty: item.difficulty,
            best_classic: bestClassic ? bestClassic.name : "",
            best_classic_qoe: bestClassicQoe,
            advanced_qoe: advanced.qoe,
            absolute_margin: margin,
            advanced_vs_best_classic_percent: improvement,
            advanced_avg_bitrate: advanced.avg_bitrate,
            best_classic_avg_bitrate: bestClassic ? bestClassic.avg_bitrate : 0,
            advanced_stalls: advanced.stalls,
            advanced_stall_s: advanced.stall_s,
            advanced_switches: advanced.switches,
            hls_fatal: advanced.hls_fatal,
            hls_abr_overrides: advanced.hls_abr_overrides,
            qoe_version: advanced.qoe_version,
            classic_qoe_meaningful: classicQoEIsMeaningful,
            required_improvement_percent:
                requiredImprovement * 100,
            pass_required_threshold: passRequired
        };
    })
    .sort((a, b) =>
        `${a.difficulty}:${a.trace}:${a.seed}`.localeCompare(
            `${b.difficulty}:${b.trace}:${b.seed}`
        )
    );

const sourceGroups =
    readResults(resultsDirs);

const observedSeeds =
    [
        ...new Set(
            sourceGroups
                .map(item => item.seed)
                .filter(Boolean)
        )
    ].sort((a, b) => Number(a) - Number(b));

const requiredEvidenceIssues = [];

for (const seed of observedSeeds) {
    for (const trace of selectedProfiles) {
        const group =
            sourceGroups.find(item =>
                item.seed === seed &&
                item.trace === trace
            );

        if (!group) {
            requiredEvidenceIssues.push(
                `seed ${seed} ${trace}: missing all policies`
            );
            continue;
        }

        for (const algorithm of [
            "advanced_full",
            ...classicAlgorithms
        ]) {
            if (!group.algorithms[algorithm]) {
                requiredEvidenceIssues.push(
                    `seed ${seed} ${trace}: missing ${algorithm}`
                );
            }
        }
    }
}

const printable = rows.map(row => ({
    trace: row.trace,
    seed: row.seed,
    difficulty: row.difficulty,
    best_classic: row.best_classic,
    best_classic_qoe: row.best_classic_qoe.toFixed(2),
    advanced_qoe: row.advanced_qoe.toFixed(2),
    absolute_margin: row.absolute_margin.toFixed(2),
    advanced_vs_best_classic_percent:
        row.best_classic_qoe <= epsilon
            ? "classic=0; use margin"
            : row.advanced_vs_best_classic_percent.toFixed(2),
    advanced_avg_bitrate: row.advanced_avg_bitrate.toFixed(0),
    best_classic_avg_bitrate: row.best_classic_avg_bitrate.toFixed(0),
    advanced_stalls: row.advanced_stalls,
    advanced_stall_s: row.advanced_stall_s.toFixed(2),
    advanced_switches: row.advanced_switches,
    hls_fatal: row.hls_fatal,
    hls_abr_overrides: row.hls_abr_overrides,
    classic_qoe_meaningful:
        row.classic_qoe_meaningful ? "yes" : "no",
    required_improvement_percent:
        row.required_improvement_percent.toFixed(0),
    pass_required_threshold:
        row.pass_required_threshold ? "yes" : "no"
}));

console.table(printable);

console.log(
    `Checked difficulties: ${selectedDifficulties.join(",")} ` +
    `(${selectedProfiles.length} profiles)`
);

if (requiredEvidenceIssues.length) {
    console.log("\nMissing required 3-policy evidence:");
    for (const issue of requiredEvidenceIssues) {
        console.log(`- ${issue}`);
    }
}

for (const difficulty of selectedDifficulties) {
    const subset = rows.filter(row => row.difficulty === difficulty);

    if (!subset.length) {
        continue;
    }

    const advancedAvg =
        subset.reduce((sum, row) => sum + row.advanced_qoe, 0) /
        subset.length;

    const classicAvg =
        subset.reduce((sum, row) => sum + row.best_classic_qoe, 0) /
        subset.length;

    const margin =
        advancedAvg - classicAvg;

    const pass =
        margin > 0 &&
        classicAvg > epsilon &&
        advancedAvg >= classicAvg *
            (1 + requiredImprovementByDifficulty[difficulty]) &&
        subset.every(row => row.pass_required_threshold);

    console.log(
        `${difficulty}: advanced=${advancedAvg.toFixed(2)} ` +
        `best_classic=${classicAvg.toFixed(2)} ` +
        `margin=${margin.toFixed(2)} ` +
        `improvement=${
            classicAvg <= epsilon
                ? "classic=0; use margin"
                : improvementPercent(advancedAvg, classicAvg).toFixed(2) + "%"
        } pass=${pass ? "yes" : "no"}`
    );
}

const requiredRows =
    rows.filter(row =>
        selectedDifficulties.includes(row.difficulty)
    );

const finalPass =
    requiredEvidenceIssues.length === 0 &&
    requiredRows.length > 0 &&
    requiredRows.every(row => row.pass_required_threshold);

console.log(`FINAL_CLASSIC_ONLY_GATE=${finalPass ? "PASS" : "FAIL"}`);

process.exit(finalPass ? 0 : 1);
