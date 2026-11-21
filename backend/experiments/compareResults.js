const fs = require("fs");
const path = require("path");

const CONFIG = require("./config");
const {
    evaluateTarget,
    orderedProfiles,
    TARGETS
} = require("./benchmarkTargets");

const CLASSIC_ALGORITHMS = [
    "ewma_throughput",
    "hybrid_buffer_throughput"
];

const ADVANCED_ALGORITHMS = [
    "advanced_full",
    "advanced"
];

const EPSILON = 1e-6;

const EASY_PROFILES = new Set(
    orderedProfiles().filter(profile =>
        evaluateTarget(profile, 0).difficulty === "easy"
    )
);

function mean(values) {

    return values.length
        ? values.reduce(
            (a, b) => a + b,
            0
        ) / values.length
        : 0;
}

function improvementPct(advanced, comparator) {

    if (
        !Number.isFinite(advanced) ||
        !Number.isFinite(comparator) ||
        comparator <= 0
    ) {
        return null;
    }

    return (
        (advanced - comparator) /
        Math.max(Math.abs(comparator), EPSILON)
    ) * 100;
}

function bestOf(row, algorithms) {

    return algorithms
        .map(algo => ({
            algo,
            qoe: row[algo]
        }))
        .filter(item =>
            Number.isFinite(item.qoe) &&
            item.qoe > 0
        )
        .sort((a, b) => b.qoe - a.qoe)[0] || null;
}

function readResults(dir) {

    if (!fs.existsSync(dir)) {
        return [];
    }

    return fs.readdirSync(dir)
        .filter(name =>
            name.endsWith(".json") &&
            name.startsWith("R")
        )
        .map(name => {

            const fullPath =
                path.join(dir, name);

            return JSON.parse(
                fs.readFileSync(
                    fullPath,
                    "utf8"
                )
            );
        })
        .filter(item =>
            item.metadata &&
            item.summary
        );
}

function compare(results) {

    const buckets = new Map();
    const fullBuckets = new Map();

    for (const result of results) {

        const profile =
            result.metadata.profile;

        const algo =
            result.metadata.algo ||
            result.metadata.algorithm;

        const qoe =
            Number(
                result.summary.mean_qoe ??
                result.summary.avgQoe
            );

        if (!Number.isFinite(qoe)) {
            continue;
        }

        const key =
            `${profile}:${algo}`;

        if (!buckets.has(key)) {
            buckets.set(key, []);
        }

        buckets.get(key).push(qoe);

        if (!fullBuckets.has(key)) {
            fullBuckets.set(key, []);
        }

        fullBuckets.get(key).push(result);
    }

    const profiles =
        [...new Set(
            [...buckets.keys()].map(
                key => key.split(":")[0]
            )
        )].sort();

    const algorithms =
        [
            ...new Set([
                ...CONFIG.ALGORITHMS,
                ...[...buckets.keys()].map(
                    key => key.split(":")[1]
                )
            ])
        ];

    const rows =
        profiles.map(profile => {

            const row = {
                profile
            };

            for (const algo of algorithms) {

                row[algo] =
                    mean(
                        buckets.get(
                            `${profile}:${algo}`
                        ) || []
                    );
            }

            const classicValues =
                CLASSIC_ALGORITHMS
                    .map(algo => ({
                        algo,
                        qoe: row[algo]
                    }))
                    .filter(item =>
                        Number.isFinite(item.qoe) &&
                        item.qoe > 0
                    )
                    .sort((a, b) => b.qoe - a.qoe);

            const bestClassic =
                bestOf(row, CLASSIC_ALGORITHMS);

            row.best_classic_algo =
                classicValues[0]?.algo || bestClassic?.algo || "";

            row.best_classic_qoe =
                classicValues[0]?.qoe || bestClassic?.qoe || 0;

            row.has_classic_comparator =
                row.best_classic_qoe > 0;

            const proposedAlgorithm =
                ADVANCED_ALGORITHMS.find(algo =>
                    Number.isFinite(row[algo]) &&
                    row[algo] > 0
                );

            const proposedQoe =
                proposedAlgorithm
                    ? row[proposedAlgorithm]
                    : null;

            row.proposed_algorithm =
                proposedAlgorithm || "";

            row.advanced_full =
                proposedQoe;

            row.ml_improvement_pct =
                improvementPct(
                    proposedQoe,
                    row.best_classic_qoe
                );

            row.advanced_vs_best_classic_percent =
                bestClassic
                    ? improvementPct(proposedQoe, bestClassic.qoe)
                    : null;

            const target =
                evaluateTarget(
                    profile,
                    row.ml_improvement_pct
                );

            row.difficulty =
                target.difficulty;

            row.target =
                target.label;

            row.required_improvement_pct =
                target.requiredImprovementPct;

            row.pass_classic_gate =
                row.has_classic_comparator &&
                target.difficulty === "easy"
                    ? true
                    : Number.isFinite(row.advanced_vs_best_classic_percent) &&
                        row.advanced_vs_best_classic_percent >=
                        (target.requiredClassicImprovementPct ?? 20);

            row.target_pass =
                row.pass_classic_gate;

            row.easy_close =
                row.has_classic_comparator
                    ? target.close
                    : false;

            return row;
        });

    const detailed = [];

    for (const profile of profiles) {

        const classicQoes =
            CLASSIC_ALGORITHMS
                .map(algo =>
                    rowMean(
                        fullBuckets.get(`${profile}:${algo}`) || [],
                        "mean_qoe"
                    )
                )
                .filter(value =>
                    Number.isFinite(value) &&
                    value > 0
                );

        const bestClassicQoe =
            classicQoes.length
                ? Math.max(...classicQoes)
                : null;

        for (const algo of algorithms) {

            const values =
                fullBuckets.get(
                    `${profile}:${algo}`
                ) || [];

            if (!values.length) {
                continue;
            }

            const qoe =
                rowMean(values, "mean_qoe");

            detailed.push({
                profile,
                algorithm: algo,
                mean_qoe: qoe,
                avg_bitrate:
                    rowMean(
                        values,
                        "mean_bitrate"
                    ),
                avg_buffer:
                    rowMean(
                        values,
                        "mean_buffer"
                    ),
                stalls:
                    rowMean(
                        values,
                        "total_stalls"
                    ),
                stall_duration_s:
                    rowMean(
                        values,
                        "total_stall_duration_s"
                    ),
                rebuffer_ratio:
                    rowMean(
                        values,
                        "rebuffer_ratio"
                    ),
                switches:
                    rowMean(
                        values,
                        "total_switches"
                    ),
                inference_latency_ms:
                    rowMean(
                        values,
                        "mean_inference_latency"
                    ),
                improvement_vs_best_classic_pct:
                    bestClassicQoe
                        ? (
                            (qoe - bestClassicQoe) /
                            bestClassicQoe
                        ) * 100
                        : null
            });
        }
    }

    return {
        rows,
        detailed
    };
}

function rowMean(values, key) {

    const nums =
        values
            .map(item =>
                key === "mean_qoe"
                    ? Number(
                        item.summary.mean_qoe ??
                        item.summary.avgQoe
                    )
                    : key === "rebuffer_ratio"
                        ? Number(
                            item.summary.rebuffer_ratio ??
                            (
                                (
                                    item.summary.total_stall_duration_s ||
                                    item.summary.stallDuration ||
                                    0
                                ) /
                                Math.max(
                                    1,
                                    item.summary.samples || 1
                                )
                            )
                        )
                        : Number(item.summary[key])
            )
            .filter(Number.isFinite);

    return mean(nums);
}

const results =
    readResults(CONFIG.FINAL_RESULTS_DIR);

const rows =
    compare(results);

console.table(
    rows.rows.map(row => ({
        profile:
            row.profile,
        difficulty:
            row.difficulty,
        ewma_qoe:
            Number.isFinite(row.ewma_throughput)
                ? row.ewma_throughput.toFixed(2)
                : "",
        hybrid_qoe:
            Number.isFinite(row.hybrid_buffer_throughput)
                ? row.hybrid_buffer_throughput.toFixed(2)
                : "",
        advanced_full:
            Number.isFinite(row.advanced_full)
                ? row.advanced_full.toFixed(2)
                : "",
        best_classic_algo:
            row.best_classic_algo,
        best_classic_qoe:
            Number.isFinite(row.best_classic_qoe)
                ? row.best_classic_qoe.toFixed(2)
                : "",
        advanced_vs_best_classic_percent:
            Number.isFinite(row.advanced_vs_best_classic_percent)
                ? row.advanced_vs_best_classic_percent.toFixed(2)
                : "",
        pass_classic_gate:
            row.pass_classic_gate ? "yes" : "no",
        easy_close:
            row.easy_close == null
                ? ""
                : row.easy_close
                    ? "yes"
                    : "no"
    }))
);

console.table(
    rows.detailed.map(row => ({
        profile:
            row.profile,
        algorithm:
            row.algorithm,
        mean_qoe:
            row.mean_qoe.toFixed(2),
        avg_bitrate:
            row.avg_bitrate.toFixed(0),
        avg_buffer:
            row.avg_buffer.toFixed(2),
        stalls:
            row.stalls.toFixed(1),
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

const difficult =
    rows.rows.filter(row =>
        !EASY_PROFILES.has(row.profile)
    );

const aggregateRows =
    difficult.length
        ? difficult
        : rows.rows;

const aggregateClassic =
    mean(
        aggregateRows.map(row => row.best_classic_qoe)
            .filter(Number.isFinite)
    );

const aggregateAdvanced =
    mean(
        aggregateRows.map(row => row.advanced_full)
            .filter(Number.isFinite)
    );

console.log({
    aggregateClassic,
    aggregateAdvanced,
    mlImprovementPct:
        aggregateClassic > 0
            ? (
                (aggregateAdvanced - aggregateClassic) /
                aggregateClassic
            ) * 100
            : null
});

const aggregateGateRows =
    ["medium", "hard"].map(difficulty => {
        const groupRows =
            rows.rows.filter(row =>
                row.difficulty === difficulty &&
                Number.isFinite(row.advanced_full)
            );

        const advancedMean =
            mean(
                groupRows
                    .map(row => row.advanced_full)
                    .filter(Number.isFinite)
            );

        const bestClassicMean =
            mean(
                groupRows
                    .map(row => row.best_classic_qoe)
                    .filter(Number.isFinite)
            );

        const classicPct =
            improvementPct(advancedMean, bestClassicMean);

        const requiredPct =
            TARGETS[difficulty]?.requiredImprovementPct ??
            groupRows[0]?.required_improvement_pct ??
            20;

        return {
            difficulty,
            required_improvement_pct:
                requiredPct,
            traces:
                groupRows.length,
            advanced_avg_qoe:
                advancedMean.toFixed(2),
            best_classic_avg_qoe:
                bestClassicMean.toFixed(2),
            advanced_vs_best_classic_percent:
                Number.isFinite(classicPct)
                    ? classicPct.toFixed(2)
                    : "",
            aggregate_classic_gate:
                classicPct >= requiredPct ? "yes" : "no",
            per_trace_passes:
                `${groupRows.filter(row =>
                    row.pass_classic_gate
                ).length}/${groupRows.length}`
        };
    });

console.log("\nScopus gate aggregate summary");
console.table(aggregateGateRows);

const targetSummary =
    ["easy", "medium", "hard"].map(difficulty => {
        const groupRows =
            rows.rows.filter(row =>
                row.difficulty === difficulty &&
                Number.isFinite(row.ml_improvement_pct)
            );

        const passing =
            groupRows.filter(row => row.target_pass).length;

        return {
            difficulty,
            traces:
                groupRows.length,
            target:
                groupRows[0]?.target || "",
            passing,
            pass_rate_pct:
                groupRows.length
                    ? ((passing / groupRows.length) * 100).toFixed(1)
                    : "",
            mean_ml_vs_best_pct:
                groupRows.length
                    ? mean(
                        groupRows.map(row => row.ml_improvement_pct)
                    ).toFixed(2)
                    : ""
        };
    });

console.log("\nBenchmark target summary");
console.table(targetSummary);
