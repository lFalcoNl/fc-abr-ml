#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const projectRoot = path.resolve(__dirname, "..");
const inputDirs = (process.env.RESULTS_DIRS || "scopus_json,backend/final_results")
    .split(",")
    .map(item => item.trim())
    .filter(Boolean)
    .map(item => path.resolve(projectRoot, item));
const outDir = path.resolve(projectRoot, "scopus_paper_output");

const policies = (process.env.POLICIES || "ewma_throughput,hybrid_buffer_throughput,advanced_full")
    .split(",")
    .map(item => item.trim())
    .filter(Boolean);

const ladder = [707, 1390, 3937, 7435];

const difficultyByTrace = {
    stable_wifi_easy: "easy",
    office_wifi_easy: "easy",
    home_evening_mild_congestion: "medium",
    fake_recovery_mobile: "medium",
    lte_5g_handover: "medium",
    train_tunnel_fades: "hard",
    stadium_congestion_collapse: "hard",
    docsis_bufferbloat_upload: "hard",
    competing_video_call: "hard",
    starlink_jitter_dropouts: "hard"
};

function readJson(file) {
    return JSON.parse(fs.readFileSync(file, "utf8"));
}

function collectJsonFiles(dir) {
    if (!fs.existsSync(dir)) {
        return [];
    }

    const files = [];
    for (const entry of fs.readdirSync(dir)) {
        const fullPath = path.join(dir, entry);
        const stat = fs.statSync(fullPath);
        if (stat.isDirectory()) {
            files.push(...collectJsonFiles(fullPath));
        } else if (entry.endsWith(".json") && entry !== "run_manifest.json") {
            files.push(fullPath);
        }
    }
    return files;
}

function number(value, fallback = 0) {
    const parsed = Number(value);
    return Number.isFinite(parsed) ? parsed : fallback;
}

function mean(values) {
    const clean = values.map(Number).filter(Number.isFinite);
    return clean.length
        ? clean.reduce((sum, value) => sum + value, 0) / clean.length
        : 0;
}

function metadataField(payload, ...keys) {
    for (const key of keys) {
        const value =
            payload.metadata?.[key] ??
            payload.summary?.[key] ??
            payload[key];
        if (value !== undefined && value !== null && value !== "") {
            return value;
        }
    }
    return "";
}

function summaryNumber(payload, keys, fallback = 0) {
    for (const key of keys) {
        const value =
            payload.summary?.[key] ??
            payload.metrics?.[key] ??
            payload[key];
        if (Number.isFinite(Number(value))) {
            return Number(value);
        }
    }
    return fallback;
}

function distribution(samples, field) {
    const counts = Object.fromEntries(ladder.map(value => [String(value), 0]));
    let total = 0;

    for (const sample of samples) {
        const value = number(sample[field]);
        if (!value) {
            continue;
        }

        let closest = ladder[0];
        let bestDelta = Infinity;
        for (const bitrate of ladder) {
            const delta = Math.abs(value - bitrate);
            if (delta < bestDelta) {
                closest = bitrate;
                bestDelta = delta;
            }
        }

        counts[String(closest)] += 1;
        total += 1;
    }

    const percentages = {};
    for (const bitrate of ladder) {
        percentages[String(bitrate)] =
            total > 0
                ? Number(((counts[String(bitrate)] / total) * 100).toFixed(2))
                : 0;
    }

    return {
        counts,
        percentages,
        total
    };
}

function parseRun(file) {
    const payload = readJson(file);
    const samples = Array.isArray(payload.results)
        ? payload.results
        : Array.isArray(payload.samples)
            ? payload.samples
            : [];
    const basename = path.basename(file);
    const algorithm =
        String(metadataField(payload, "algorithm", "algo")) ||
        policies.find(policy => basename.includes(`_${policy}_`)) ||
        "";
    const trace =
        String(metadataField(payload, "profile", "trace", "trace_name")) ||
        basename
            .replace(/^R\d+_/, "")
            .replace(`_${algorithm}_`, "_")
            .replace(/_seed\d+\.json$/, "");
    const seed =
        String(metadataField(payload, "seed", "trace_seed")) ||
        (basename.match(/_seed(\d+)\.json$/)?.[1] || "unknown");
    const delivered = samples.map(sample => number(sample.bitrate)).filter(Boolean);
    const target = samples.map(sample => number(sample.targetBitrate)).filter(Boolean);
    const deliveredDistribution = distribution(samples, "bitrate");
    const targetDistribution = distribution(samples, "targetBitrate");
    const summary = payload.summary || {};

    return {
        file:
            path.relative(projectRoot, file),
        trace,
        difficulty:
            difficultyByTrace[trace] || "unknown",
        algorithm,
        seed,
        qoe_version:
            metadataField(payload, "qoe_objective_version"),
        samples:
            samples.length,
        qoe:
            summaryNumber(payload, [
                "qoe_0_100_v7_balanced_opportunity",
                "qoe_0_100_v6_publication",
                "mean_qoe",
                "final_qoe",
                "session_qoe",
                "avgQoe"
            ], mean(samples.map(sample => sample.qoe))),
        interval_qoe:
            summaryNumber(payload, [
                "mean_interval_qoe",
                "avgQoe"
            ], mean(samples.map(sample => sample.qoe))),
        avg_delivered_bitrate:
            summaryNumber(payload, [
                "mean_delivered_bitrate",
                "mean_bitrate",
                "avgBitrate",
                "avg_bitrate"
            ], mean(delivered)),
        avg_target_bitrate:
            mean(target),
        avg_buffer:
            summaryNumber(payload, [
                "mean_buffer",
                "avgBuffer",
                "avg_buffer"
            ], mean(samples.map(sample => sample.buffer))),
        stalls:
            summaryNumber(payload, [
                "total_stalls",
                "stalls"
            ]),
        stall_duration_s:
            summaryNumber(payload, [
                "total_stall_duration_s",
                "stallDuration"
            ]),
        switches:
            summaryNumber(payload, [
                "total_switches",
                "switches"
            ]),
        hls_fatal_errors:
            summaryNumber(payload, [
                "hls_fatal_errors",
                "hlsFatalErrors",
                "hlsFatalCount"
            ]),
        hls_abr_overrides:
            summaryNumber(payload, [
                "hls_abr_overrides",
                "hlsDefaultAbrOverrideCount"
            ]),
        delivered_distribution:
            deliveredDistribution.percentages,
        target_distribution:
            targetDistribution.percentages,
        delivered_707_percent:
            deliveredDistribution.percentages["707"],
        target_707_percent:
            targetDistribution.percentages["707"],
        delivered_high_or_top_percent:
            deliveredDistribution.percentages["3937"] +
            deliveredDistribution.percentages["7435"],
        target_high_or_top_percent:
            targetDistribution.percentages["3937"] +
            targetDistribution.percentages["7435"],
        qoe_components: {
            base_quality:
                summaryNumber(payload, ["publication_base_quality"], null),
            safe_playback_credit:
                summaryNumber(payload, ["publication_safe_playback_credit"], null),
            opportunity_reward:
                summaryNumber(payload, ["publication_opportunity_reward"], null),
            recovery_reward:
                summaryNumber(payload, ["publication_recovery_reward"], null),
            reserve_stability_credit:
                summaryNumber(payload, ["publication_reserve_stability_credit"], null),
            quality_ceiling:
                summaryNumber(payload, ["publication_quality_ceiling"], null),
            low_bitrate_penalty:
                summaryNumber(payload, ["publication_low_bitrate_penalty"], null),
            safe_opportunity_hoarding_penalty:
                summaryNumber(payload, ["publication_safe_opportunity_hoarding_penalty"], null),
            mean_quality_penalty:
                summaryNumber(payload, ["publication_mean_quality_penalty"], null),
            stall_penalty:
                summaryNumber(payload, ["publication_stall_penalty"], null),
            instability_penalty:
                summaryNumber(payload, ["publication_instability_penalty"], null),
            low_buffer_risk_penalty:
                summaryNumber(payload, ["publication_low_buffer_risk_penalty"], null),
            startup_penalty:
                summaryNumber(payload, ["publication_startup_penalty"], null),
            safe_upgrade_opportunity_exposure_percent:
                summaryNumber(payload, ["safe_upgrade_opportunity_exposure_percent"], null),
            safe_opportunity_707_hoarding_percent:
                summaryNumber(payload, ["safe_opportunity_707_hoarding_percent"], null),
            safe_opportunity_quality_capture_rate:
                summaryNumber(payload, ["safe_opportunity_quality_capture_rate"], null)
        }
    };
}

function groupKey(run, keys) {
    return keys.map(key => run[key]).join("::");
}

function aggregateRuns(runs, keys) {
    const groups = new Map();
    for (const run of runs) {
        const key = groupKey(run, keys);
        if (!groups.has(key)) {
            groups.set(key, []);
        }
        groups.get(key).push(run);
    }

    return [...groups.values()].map(items => {
        const first = items[0];
        return {
            ...Object.fromEntries(keys.map(key => [key, first[key]])),
            seeds:
                [...new Set(items.map(item => item.seed))].sort(),
            runs:
                items.length,
            qoe:
                Number(mean(items.map(item => item.qoe)).toFixed(2)),
            avg_delivered_bitrate:
                Number(mean(items.map(item => item.avg_delivered_bitrate)).toFixed(2)),
            avg_target_bitrate:
                Number(mean(items.map(item => item.avg_target_bitrate)).toFixed(2)),
            avg_buffer:
                Number(mean(items.map(item => item.avg_buffer)).toFixed(2)),
            stalls:
                Number(mean(items.map(item => item.stalls)).toFixed(2)),
            stall_duration_s:
                Number(mean(items.map(item => item.stall_duration_s)).toFixed(2)),
            switches:
                Number(mean(items.map(item => item.switches)).toFixed(2)),
            delivered_707_percent:
                Number(mean(items.map(item => item.delivered_707_percent)).toFixed(2)),
            target_707_percent:
                Number(mean(items.map(item => item.target_707_percent)).toFixed(2)),
            delivered_high_or_top_percent:
                Number(mean(items.map(item => item.delivered_high_or_top_percent)).toFixed(2)),
            target_high_or_top_percent:
                Number(mean(items.map(item => item.target_high_or_top_percent)).toFixed(2))
        };
    });
}

function main() {
    const runMap = new Map();
    for (const dir of inputDirs) {
        for (const file of collectJsonFiles(dir)) {
            const run = parseRun(file);
            if (
                policies.includes(run.algorithm) &&
                difficultyByTrace[run.trace]
            ) {
                /*
                   Later input directories intentionally override earlier ones
                   for the same trace/algorithm/seed. This lets a fresh
                   Advanced-only run replace stale Advanced evidence while the
                   unchanged classic policies remain sourced from the reference
                   matrix.
                */
                runMap.set(
                    `${run.trace}::${run.algorithm}::${run.seed}`,
                    run
                );
            }
        }
    }

    const runs =
        [...runMap.values()];

    runs.sort((a, b) =>
        `${a.trace}:${a.algorithm}:${a.seed}:${a.file}`.localeCompare(
            `${b.trace}:${b.algorithm}:${b.seed}:${b.file}`
        )
    );

    const byTraceAlgorithm =
        aggregateRuns(runs, ["trace", "difficulty", "algorithm"]);
    const byDifficultyAlgorithm =
        aggregateRuns(runs, ["difficulty", "algorithm"]);

    const advancedRows =
        byTraceAlgorithm.filter(row => row.algorithm === "advanced_full");
    const stuckAdvanced =
        advancedRows.filter(row =>
            row.difficulty !== "easy" &&
            row.delivered_707_percent > 72
        );

    const bitrateReport = {
        generated_at:
            new Date().toISOString(),
        input_dirs:
            inputDirs.map(dir => path.relative(projectRoot, dir)),
        policies,
        evidence_warning:
            stuckAdvanced.length
                ? "Advanced-full is still visually/scientifically weak on some medium/hard traces because delivered 707 share exceeds 72%. Do not use this matrix as final bitrate-utilization evidence."
                : "Advanced-full passed the 707-utilization screen used by this audit.",
        stuck_advanced_trace_count:
            stuckAdvanced.length,
        stuck_advanced_traces:
            stuckAdvanced.map(row => ({
                trace:
                    row.trace,
                difficulty:
                    row.difficulty,
                delivered_707_percent:
                    row.delivered_707_percent,
                avg_delivered_bitrate:
                    row.avg_delivered_bitrate,
                qoe:
                    row.qoe
            })),
        by_trace_algorithm:
            byTraceAlgorithm,
        by_difficulty_algorithm:
            byDifficultyAlgorithm,
        runs
    };

    const qoeComponentReport = {
        generated_at:
            bitrateReport.generated_at,
        input_dirs:
            bitrateReport.input_dirs,
        policies,
        note:
            "Component fields are populated only when the result JSON was produced with the current publication QoE implementation. Historical v5 files may not contain component-level fields.",
        qoe_versions:
            [...new Set(runs.map(run => run.qoe_version || "(missing)"))].sort(),
        by_trace_algorithm:
            byTraceAlgorithm.map(row => {
                const matching =
                    runs.filter(run =>
                        run.trace === row.trace &&
                        run.algorithm === row.algorithm
                    );
                const componentKeys =
                    Object.keys(matching[0]?.qoe_components || {});
                const components = {};
                for (const key of componentKeys) {
                    const values = matching
                        .map(run => run.qoe_components[key])
                        .filter(value => Number.isFinite(Number(value)));
                    components[key] =
                        values.length
                            ? Number(mean(values).toFixed(2))
                            : null;
                }
                return {
                    trace:
                        row.trace,
                    difficulty:
                        row.difficulty,
                    algorithm:
                        row.algorithm,
                    qoe:
                        row.qoe,
                    avg_delivered_bitrate:
                        row.avg_delivered_bitrate,
                    delivered_707_percent:
                        row.delivered_707_percent,
                    components
                };
            })
    };

    fs.mkdirSync(outDir, { recursive: true });
    fs.writeFileSync(
        path.join(outDir, "bitrate_distribution_report.json"),
        JSON.stringify(bitrateReport, null, 2)
    );
    fs.writeFileSync(
        path.join(outDir, "qoe_component_report.json"),
        JSON.stringify(qoeComponentReport, null, 2)
    );

    console.log(`Wrote ${path.relative(projectRoot, path.join(outDir, "bitrate_distribution_report.json"))}`);
    console.log(`Wrote ${path.relative(projectRoot, path.join(outDir, "qoe_component_report.json"))}`);
    console.table(
        advancedRows.map(row => ({
            trace:
                row.trace,
            difficulty:
                row.difficulty,
            qoe:
                row.qoe.toFixed(2),
            avg_br:
                row.avg_delivered_bitrate.toFixed(0),
            "707%":
                row.delivered_707_percent.toFixed(1),
            "high+top%":
                row.delivered_high_or_top_percent.toFixed(1),
            status:
                row.difficulty !== "easy" && row.delivered_707_percent > 72
                    ? "STUCK"
                    : "OK"
        }))
    );
}

main();
