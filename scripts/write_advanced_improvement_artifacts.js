#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const projectRoot = path.resolve(__dirname, "..");

const baselineDir =
    process.env.BASELINE_RESULTS_DIR ||
    path.join(projectRoot, "scopus_json");

const advancedDirs =
    (
        process.env.ADVANCED_RESULTS_DIRS ||
        path.join(projectRoot, "backend", "final_results")
    )
        .split(",")
        .map(item => item.trim())
        .filter(Boolean)
        .map(item => path.resolve(projectRoot, item));

const outDir =
    path.resolve(
        projectRoot,
        process.env.ARTIFACT_OUT_DIR || "results"
    );

const chartDir =
    path.resolve(
        projectRoot,
        process.env.CHART_OUT_DIR || "paper_assets/charts"
    );

const commandLog =
    (process.env.COMMANDS_RUN || "")
        .split("\n")
        .map(item => item.trim())
        .filter(Boolean);

const seedFilters =
    (process.env.SEED_FILTERS || process.env.SEED_FILTER || "")
        .split(",")
        .map(item => item.trim())
        .filter(Boolean);

const traces = [
    "stable_wifi_easy",
    "office_wifi_easy",
    "home_evening_mild_congestion",
    "fake_recovery_mobile",
    "lte_5g_handover",
    "train_tunnel_fades",
    "stadium_congestion_collapse",
    "docsis_bufferbloat_upload",
    "competing_video_call",
    "starlink_jitter_dropouts"
];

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

const algorithms = [
    "buffer_basic",
    "throughput_basic",
    "ewma_throughput",
    "hybrid_buffer_throughput",
    "advanced_full"
];

const basicAlgorithms = [
    "buffer_basic",
    "throughput_basic"
];

const classicAlgorithms = [
    "ewma_throughput",
    "hybrid_buffer_throughput"
];

const colors = {
    buffer_basic: "#6b6b6b",
    throughput_basic: "#4472c4",
    ewma_throughput: "#ed7d31",
    hybrid_buffer_throughput: "#70ad47",
    advanced_full: "#c00000",
    old_advanced_full: "#8064a2"
};

const labels = {
    buffer_basic: "Buffer basic",
    throughput_basic: "Throughput basic",
    ewma_throughput: "EWMA throughput",
    hybrid_buffer_throughput: "Hybrid buffer-throughput",
    advanced_full: "Advanced-full",
    old_advanced_full: "Old Advanced-full"
};

function ensureDir(dir) {
    fs.mkdirSync(dir, { recursive: true });
}

function readJson(file) {
    return JSON.parse(fs.readFileSync(file, "utf8"));
}

function collectJsonFiles(dir) {
    if (!fs.existsSync(dir)) {
        return [];
    }

    const out = [];

    for (const entry of fs.readdirSync(dir)) {
        const full = path.join(dir, entry);
        const stat = fs.statSync(full);

        if (stat.isDirectory()) {
            out.push(...collectJsonFiles(full));
        } else if (
            entry.endsWith(".json") &&
            entry !== "run_manifest.json"
        ) {
            out.push(full);
        }
    }

    return out;
}

function profileOf(result) {
    return (
        result.metadata?.profile ||
        result.metadata?.trace ||
        result.profile ||
        result.trace ||
        ""
    );
}

function algorithmOf(result) {
    return (
        result.metadata?.algorithm ||
        result.metadata?.algo ||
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

function summaryNumber(result, keys, fallback = 0) {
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

function samples(result) {
    return Array.isArray(result.results)
        ? result.results
        : [];
}

function avg(values) {
    const clean = values
        .map(Number)
        .filter(Number.isFinite);

    return clean.length
        ? clean.reduce((sum, value) => sum + value, 0) / clean.length
        : 0;
}

function distribution(rows, field) {
    const out = {};

    for (const row of rows) {
        const value = Math.round(Number(row[field]) || 0);
        if (value > 0) {
            out[value] = (out[value] || 0) + 1;
        }
    }

    return out;
}

function runFromFile(file) {
    const result = readJson(file);
    const rows = samples(result);
    const profile = profileOf(result);
    const algorithm = algorithmOf(result);
    const seed = seedOf(result);

    return {
        file,
        profile,
        difficulty:
            difficultyByTrace[profile] || "unknown",
        algorithm,
        seed,
        samples:
            rows.length,
        qoe:
            summaryNumber(result, [
                "mean_qoe",
                "final_qoe",
                "session_qoe",
                "avgQoe"
            ], avg(rows.map(row => row.qoe))),
        interval_qoe:
            summaryNumber(result, [
                "mean_interval_qoe",
                "avgQoe"
            ], avg(rows.map(row => row.qoe))),
        avg_bitrate:
            summaryNumber(result, [
                "avgBitrate",
                "mean_bitrate",
                "avg_bitrate"
            ], avg(rows.map(row => row.bitrate))),
        avg_target_bitrate:
            avg(rows.map(row => row.targetBitrate)),
        avg_buffer:
            summaryNumber(result, [
                "avgBuffer",
                "mean_buffer",
                "avg_buffer"
            ], avg(rows.map(row => row.buffer))),
        stalls:
            summaryNumber(result, [
                "total_stalls",
                "stalls"
            ], 0),
        stall_s:
            summaryNumber(result, [
                "total_stall_duration_s",
                "stallDuration"
            ], 0),
        rebuffer_ratio:
            summaryNumber(result, [
                "rebuffer_ratio"
            ], 0),
        switches:
            summaryNumber(result, [
                "total_switches",
                "switches"
            ], 0),
        hls_fatal:
            Number(result.metadata?.hls_fatal_errors || 0),
        hls_warnings:
            Number(result.metadata?.hls_warnings || 0),
        hls_default_abr_overrides:
            Number(result.metadata?.hls_default_abr_overrides || 0),
        hls_level_drift_guards:
            Number(result.metadata?.hls_level_drift_guards || 0),
        trace_hash:
            result.metadata?.trace_hash || "",
        qoe_version:
            result.metadata?.qoe_objective_version ||
            result.summary?.qoe_objective_version ||
            "",
        generated_at:
            result.metadata?.generatedAt || "",
        delivered_distribution:
            distribution(rows, "bitrate"),
        target_distribution:
            distribution(rows, "targetBitrate"),
        rows
    };
}

function key(run) {
    return `${run.profile}::${run.algorithm}::${run.seed}`;
}

function loadRuns() {
    const map = new Map();
    const oldAdvanced = new Map();

    for (const file of collectJsonFiles(baselineDir)) {
        const run = runFromFile(file);
        if (seedFilters.length && !seedFilters.includes(run.seed)) {
            continue;
        }
        if (!traces.includes(run.profile) || !algorithms.includes(run.algorithm)) {
            continue;
        }

        if (run.algorithm === "advanced_full") {
            oldAdvanced.set(`${run.profile}::${run.seed}`, {
                ...run,
                algorithm: "old_advanced_full"
            });
            continue;
        }

        map.set(key(run), run);
    }

    for (const dir of advancedDirs) {
        for (const file of collectJsonFiles(dir)) {
            const run = runFromFile(file);
            if (seedFilters.length && !seedFilters.includes(run.seed)) {
                continue;
            }
            if (
                run.algorithm !== "advanced_full" ||
                !traces.includes(run.profile)
            ) {
                continue;
            }
            map.set(key(run), run);
        }
    }

    return {
        runs:
            Array.from(map.values()),
        oldAdvanced:
            Array.from(oldAdvanced.values())
    };
}

function improvement(advanced, comparator) {
    const denom = Math.max(Math.abs(comparator), 1e-6);
    return ((advanced - comparator) / denom) * 100;
}

function meanByTraceAlgorithm(runs) {
    const groups = new Map();

    for (const run of runs) {
        const groupKey = `${run.profile}::${run.algorithm}`;
        if (!groups.has(groupKey)) {
            groups.set(groupKey, []);
        }
        groups.get(groupKey).push(run);
    }

    const out = new Map();

    for (const [groupKey, items] of groups.entries()) {
        out.set(groupKey, {
            profile:
                items[0].profile,
            difficulty:
                items[0].difficulty,
            algorithm:
                items[0].algorithm,
            seeds:
                [...new Set(items.map(item => item.seed))],
            qoe:
                avg(items.map(item => item.qoe)),
            avg_bitrate:
                avg(items.map(item => item.avg_bitrate)),
            avg_target_bitrate:
                avg(items.map(item => item.avg_target_bitrate)),
            avg_buffer:
                avg(items.map(item => item.avg_buffer)),
            stalls:
                avg(items.map(item => item.stalls)),
            stall_s:
                avg(items.map(item => item.stall_s)),
            rebuffer_ratio:
                avg(items.map(item => item.rebuffer_ratio)),
            switches:
                avg(items.map(item => item.switches)),
            hls_fatal:
                avg(items.map(item => item.hls_fatal)),
            hls_warnings:
                avg(items.map(item => item.hls_warnings)),
            hls_default_abr_overrides:
                avg(items.map(item => item.hls_default_abr_overrides))
        });
    }

    return out;
}

function buildComparison(runs, oldAdvanced) {
    const means = meanByTraceAlgorithm(runs);
    const oldMeans = meanByTraceAlgorithm(oldAdvanced);
    const rows = [];

    for (const trace of traces) {
        const byAlgorithm = {};
        for (const algorithm of algorithms) {
            byAlgorithm[algorithm] =
                means.get(`${trace}::${algorithm}`) || null;
        }

        const advanced = byAlgorithm.advanced_full;
        const bestBasic = basicAlgorithms
            .map(algorithm => byAlgorithm[algorithm])
            .filter(Boolean)
            .sort((a, b) => b.qoe - a.qoe)[0] || null;
        const bestClassic = classicAlgorithms
            .map(algorithm => byAlgorithm[algorithm])
            .filter(Boolean)
            .sort((a, b) => b.qoe - a.qoe)[0] || null;
        const old = oldMeans.get(`${trace}::old_advanced_full`) || null;

        rows.push({
            trace,
            difficulty:
                difficultyByTrace[trace],
            seeds:
                advanced?.seeds || [],
            qoe: Object.fromEntries(
                algorithms.map(algorithm => [
                    algorithm,
                    byAlgorithm[algorithm]?.qoe ?? null
                ])
            ),
            avg_bitrate: Object.fromEntries(
                algorithms.map(algorithm => [
                    algorithm,
                    byAlgorithm[algorithm]?.avg_bitrate ?? null
                ])
            ),
            avg_target_bitrate:
                advanced?.avg_target_bitrate ?? null,
            stalls:
                advanced?.stalls ?? null,
            stall_s:
                advanced?.stall_s ?? null,
            switches:
                advanced?.switches ?? null,
            hls_default_abr_overrides:
                advanced?.hls_default_abr_overrides ?? null,
            best_basic:
                bestBasic
                    ? {
                        algorithm:
                            bestBasic.algorithm,
                        qoe:
                            bestBasic.qoe,
                        improvement_percent:
                            advanced
                                ? improvement(advanced.qoe, bestBasic.qoe)
                                : null
                    }
                    : null,
            best_classic:
                bestClassic
                    ? {
                        algorithm:
                            bestClassic.algorithm,
                        qoe:
                            bestClassic.qoe,
                        improvement_percent:
                            advanced
                                ? improvement(advanced.qoe, bestClassic.qoe)
                                : null
                    }
                    : null,
            old_advanced:
                old
                    ? {
                        qoe:
                            old.qoe,
                        avg_bitrate:
                            old.avg_bitrate,
                        avg_target_bitrate:
                            old.avg_target_bitrate,
                        stall_s:
                            old.stall_s,
                        improvement_qoe:
                            advanced
                                ? advanced.qoe - old.qoe
                                : null,
                        improvement_bitrate:
                            advanced
                                ? advanced.avg_bitrate - old.avg_bitrate
                                : null
                    }
                    : null,
            pass_basic_30:
                !!(
                    advanced &&
                    bestBasic &&
                    advanced.qoe >= bestBasic.qoe * 1.30
                ),
            pass_classic_20:
                !!(
                    advanced &&
                    bestClassic &&
                    advanced.qoe >= bestClassic.qoe * 1.20
                )
        });
    }

    return rows;
}

function aggregate(rows, difficulty) {
    const subset = rows.filter(row => row.difficulty === difficulty);

    return {
        difficulty,
        traces:
            subset.length,
        advanced_avg_qoe:
            avg(subset.map(row => row.qoe.advanced_full)),
        advanced_avg_bitrate:
            avg(subset.map(row => row.avg_bitrate.advanced_full)),
        best_basic_avg_qoe:
            avg(subset.map(row => row.best_basic?.qoe)),
        best_classic_avg_qoe:
            avg(subset.map(row => row.best_classic?.qoe)),
        improvement_vs_best_basic_percent:
            improvement(
                avg(subset.map(row => row.qoe.advanced_full)),
                avg(subset.map(row => row.best_basic?.qoe))
            ),
        improvement_vs_best_classic_percent:
            improvement(
                avg(subset.map(row => row.qoe.advanced_full)),
                avg(subset.map(row => row.best_classic?.qoe))
            ),
        pass_basic_30_count:
            subset.filter(row => row.pass_basic_30).length,
        pass_classic_20_count:
            subset.filter(row => row.pass_classic_20).length
    };
}

function svgText(value) {
    return String(value).replace(/[&<>"]/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;"
    }[char]));
}

function svg(width, height, body) {
    return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}">
<style>
text{font-family:Arial,Helvetica,sans-serif;fill:#222}
.title{font-size:28px;font-weight:700}
.subtitle{font-size:15px;fill:#555}
.axis{font-size:12px;fill:#555}
.grid{stroke:#e8e8e8;stroke-width:1}
.axisLine{stroke:#555;stroke-width:1.1}
.line{fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.target{fill:none;stroke-width:3;stroke-dasharray:8 6;stroke-linecap:round;stroke-linejoin:round}
.small{font-size:12px;fill:#555}
.legend{font-size:13px}
</style>
<rect width="100%" height="100%" fill="#fff"/>
${body}
</svg>`;
}

async function maybeWritePng(svgPath, pngPath) {
    try {
        const sharpPath = path.join(
            "/Users/makohon/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules",
            "sharp"
        );
        const sharp = require(sharpPath);
        await sharp(svgPath).png().toFile(pngPath);
        return true;
    } catch {
        return false;
    }
}

function timelinePoints(run, field, skipSeconds = 10) {
    return run.rows
        .map(row => ({
            x:
                Number(row.expTime ?? row.runnerTime ?? 0),
            y:
                Number(row[field] ?? 0)
        }))
        .filter(point =>
            Number.isFinite(point.x) &&
            Number.isFinite(point.y) &&
            point.x >= skipSeconds
        );
}

function makeTimelineChart(run, trace) {
    const width = 1500;
    const height = 720;
    const x0 = 105;
    const y0 = 110;
    const plotW = 1325;
    const plotH = 430;
    const tMin = 10;
    const tMax = 120;
    const yMax = 8000;
    const sx = t => x0 + ((t - tMin) / (tMax - tMin)) * plotW;
    const sy = v => y0 + plotH - (Math.min(v, yMax) / yMax) * plotH;
    let body = `<text x="${x0}" y="42" class="title">Advanced-full target vs delivered bitrate: ${svgText(trace.replace(/_/g, " "))}</text>`;
    body += `<text x="${x0}" y="70" class="subtitle">Seed ${svgText(run.seed)}. First 10 seconds omitted. Dashed line is requested target; solid line is delivered/current bitrate.</text>`;

    for (const value of [0, 1000, 2000, 4000, 6000, 8000]) {
        const y = sy(value);
        body += `<line x1="${x0}" x2="${x0 + plotW}" y1="${y}" y2="${y}" class="grid"/>`;
        body += `<text x="${x0 - 10}" y="${y + 4}" text-anchor="end" class="axis">${value >= 1000 ? `${value / 1000}M` : "0"}</text>`;
    }
    for (const t of [10, 30, 60, 90, 120]) {
        const x = sx(t);
        body += `<line x1="${x}" x2="${x}" y1="${y0}" y2="${y0 + plotH}" class="grid"/>`;
        body += `<text x="${x}" y="${y0 + plotH + 22}" text-anchor="middle" class="axis">${t}s</text>`;
    }
    body += `<rect x="${x0}" y="${y0}" width="${plotW}" height="${plotH}" fill="none" class="axisLine"/>`;
    body += `<text x="28" y="${y0 + plotH / 2}" transform="rotate(-90 28 ${y0 + plotH / 2})" class="axis">Bitrate (kbps)</text>`;

    const delivered = timelinePoints(run, "bitrate");
    const target = timelinePoints(run, "targetBitrate");
    const line = points => points.map(point => `${sx(point.x).toFixed(1)},${sy(point.y).toFixed(1)}`).join(" ");

    if (delivered.length > 1) {
        body += `<polyline points="${line(delivered)}" class="line" stroke="${colors.advanced_full}"/>`;
    }
    if (target.length > 1) {
        body += `<polyline points="${line(target)}" class="target" stroke="#1f4e79"/>`;
    }

    body += `<line x1="${x0}" x2="${x0 + 42}" y1="610" y2="610" class="line" stroke="${colors.advanced_full}"/><text x="${x0 + 54}" y="615" class="legend">Delivered bitrate</text>`;
    body += `<line x1="${x0 + 260}" x2="${x0 + 302}" y1="610" y2="610" class="target" stroke="#1f4e79"/><text x="${x0 + 314}" y="615" class="legend">Target bitrate</text>`;
    body += `<text x="${x0}" y="668" class="small">QoE ${run.qoe.toFixed(2)}; avg delivered ${Math.round(run.avg_bitrate)} kbps; avg target ${Math.round(run.avg_target_bitrate)} kbps; stalls ${run.stalls}; stall duration ${run.stall_s.toFixed(2)}s.</text>`;

    return svg(width, height, body);
}

function makeScatterChart(runs) {
    const width = 1200;
    const height = 820;
    const x0 = 90;
    const y0 = 90;
    const plotW = 1030;
    const plotH = 590;
    const xMax = 8000;
    const yMax = 100;
    const sx = value => x0 + (Math.min(value, xMax) / xMax) * plotW;
    const sy = value => y0 + plotH - (Math.max(0, Math.min(value, yMax)) / yMax) * plotH;
    let body = `<text x="${x0}" y="38" class="title">QoE vs average delivered bitrate</text>`;
    body += `<text x="${x0}" y="64" class="subtitle">Each point is one trace/seed/algorithm result. Advanced-full should move up and right when safe, not only down-left.</text>`;

    for (const v of [0, 2000, 4000, 6000, 8000]) {
        const x = sx(v);
        body += `<line x1="${x}" x2="${x}" y1="${y0}" y2="${y0 + plotH}" class="grid"/>`;
        body += `<text x="${x}" y="${y0 + plotH + 24}" text-anchor="middle" class="axis">${v}</text>`;
    }
    for (const v of [0, 20, 40, 60, 80, 100]) {
        const y = sy(v);
        body += `<line x1="${x0}" x2="${x0 + plotW}" y1="${y}" y2="${y}" class="grid"/>`;
        body += `<text x="${x0 - 10}" y="${y + 4}" text-anchor="end" class="axis">${v}</text>`;
    }
    body += `<rect x="${x0}" y="${y0}" width="${plotW}" height="${plotH}" fill="none" class="axisLine"/>`;
    body += `<text x="${x0 + plotW / 2}" y="${height - 50}" text-anchor="middle" class="axis">Average delivered bitrate (kbps)</text>`;
    body += `<text x="28" y="${y0 + plotH / 2}" transform="rotate(-90 28 ${y0 + plotH / 2})" class="axis">QoE</text>`;

    for (const run of runs) {
        if (!algorithms.includes(run.algorithm)) {
            continue;
        }
        body += `<circle cx="${sx(run.avg_bitrate).toFixed(1)}" cy="${sy(run.qoe).toFixed(1)}" r="${run.algorithm === "advanced_full" ? 6.5 : 4.5}" fill="${colors[run.algorithm]}" opacity="${run.algorithm === "advanced_full" ? 0.92 : 0.48}"/>`;
    }

    let x = x0;
    for (const algorithm of algorithms) {
        body += `<circle cx="${x}" cy="735" r="6" fill="${colors[algorithm]}"/><text x="${x + 12}" y="740" class="legend">${labels[algorithm]}</text>`;
        x += algorithm === "hybrid_buffer_throughput" ? 250 : 190;
    }

    return svg(width, height, body);
}

function makeActionDistributionChart(advancedRuns) {
    const width = 1700;
    const height = 820;
    const x0 = 90;
    const y0 = 92;
    const plotW = 1450;
    const rowH = 52;
    let body = `<text x="${x0}" y="38" class="title">Advanced-full target bitrate distribution</text>`;
    body += `<text x="${x0}" y="64" class="subtitle">Counts are per-second target decisions from measured JSON telemetry. More than one color indicates real adaptation.</text>`;
    const ladder = [707, 1390, 3937, 7435];
    const ladderColors = {
        707: "#a6a6a6",
        1390: "#5b9bd5",
        3937: "#70ad47",
        7435: "#c00000"
    };

    advancedRuns
        .sort((a, b) => traces.indexOf(a.profile) - traces.indexOf(b.profile))
        .forEach((run, index) => {
            const y = y0 + index * rowH;
            const total = Object.values(run.target_distribution)
                .reduce((sum, value) => sum + value, 0) || 1;
            body += `<text x="${x0}" y="${y + 22}" class="axis">${svgText(run.profile.replace(/_/g, " "))}</text>`;
            let cursor = x0 + 285;
            for (const bitrate of ladder) {
                const count = run.target_distribution[String(bitrate)] || 0;
                const w = (count / total) * (plotW - 285);
                if (w > 0) {
                    body += `<rect x="${cursor.toFixed(1)}" y="${y}" width="${w.toFixed(1)}" height="32" fill="${ladderColors[bitrate]}"/>`;
                }
                cursor += w;
            }
            body += `<text x="${x0 + plotW + 14}" y="${y + 22}" class="small">QoE ${run.qoe.toFixed(1)}, BR ${Math.round(run.avg_bitrate)}</text>`;
        });

    let lx = x0 + 285;
    for (const bitrate of ladder) {
        body += `<rect x="${lx}" y="720" width="24" height="18" fill="${ladderColors[bitrate]}"/><text x="${lx + 32}" y="735" class="legend">${bitrate} kbps</text>`;
        lx += 145;
    }

    return svg(width, height, body);
}

async function writeChart(name, svgContent) {
    const svgPath = path.join(chartDir, `${name}.svg`);
    const pngPath = path.join(chartDir, `${name}.png`);
    fs.writeFileSync(svgPath, svgContent);
    const pngOk = await maybeWritePng(svgPath, pngPath);
    return pngOk ? pngPath : svgPath;
}

async function main() {
    ensureDir(outDir);
    ensureDir(chartDir);

    const {
        runs,
        oldAdvanced
    } = loadRuns();

    const comparison = buildComparison(runs, oldAdvanced);
    const advancedRuns = runs
        .filter(run => run.algorithm === "advanced_full")
        .sort((a, b) =>
            traces.indexOf(a.profile) - traces.indexOf(b.profile) ||
            Number(a.seed) - Number(b.seed)
        );

    const now = new Date().toISOString();
    const report = {
        generated_at: now,
        baseline_results_dir: baselineDir,
        advanced_results_dirs: advancedDirs,
        seed_filters:
            seedFilters,
        commands_run: commandLog,
        estimated: true,
        validation_scope:
            "short-run/overlay comparison unless ADVANCED_RESULTS_DIRS contains all four seeds",
        algorithms,
        traces,
        comparison,
        aggregates: [
            aggregate(comparison, "easy"),
            aggregate(comparison, "medium"),
            aggregate(comparison, "hard")
        ],
        notes: [
            "Baseline and classic algorithms are loaded from the saved scopus_json comparator matrix.",
            "Advanced-full is loaded from ADVANCED_RESULTS_DIRS, with later directories overriding earlier duplicate trace/seed files.",
            "No result metrics are modified; this script only summarizes measured JSON telemetry."
        ]
    };

    const bitrateUtilization = {
        generated_at: now,
        advanced_results_dirs: advancedDirs,
        estimated: true,
        runs: advancedRuns.map(run => ({
            trace:
                run.profile,
            difficulty:
                run.difficulty,
            seed:
                run.seed,
            qoe:
                run.qoe,
            avg_delivered_bitrate:
                run.avg_bitrate,
            avg_target_bitrate:
                run.avg_target_bitrate,
            avg_buffer:
                run.avg_buffer,
            stalls:
                run.stalls,
            stall_s:
                run.stall_s,
            switches:
                run.switches,
            delivered_distribution:
                run.delivered_distribution,
            target_distribution:
                run.target_distribution,
            hls_fatal:
                run.hls_fatal,
            hls_warnings:
                run.hls_warnings,
            hls_default_abr_overrides:
                run.hls_default_abr_overrides,
            source_file:
                run.file
        }))
    };

    const seed7 = {
        generated_at: now,
        estimated: true,
        seed:
            "7",
        comparison:
            comparison.map(row => ({
                ...row,
                old_advanced:
                    row.old_advanced || null
            })),
        pass_summary: {
            medium_basic_30:
                comparison
                    .filter(row => row.difficulty === "medium")
                    .every(row => row.pass_basic_30),
            medium_classic_20:
                comparison
                    .filter(row => row.difficulty === "medium")
                    .every(row => row.pass_classic_20),
            hard_basic_30:
                comparison
                    .filter(row => row.difficulty === "hard")
                    .every(row => row.pass_basic_30),
            hard_classic_20:
                comparison
                    .filter(row => row.difficulty === "hard")
                    .every(row => row.pass_classic_20)
        }
    };

    const charts = [];
    for (const run of advancedRuns.filter(run => run.seed === "7")) {
        charts.push(await writeChart(
            `advanced_target_vs_delivered_${run.profile}`,
            makeTimelineChart(run, run.profile)
        ));
    }
    charts.push(await writeChart(
        "qoe_vs_bitrate_tradeoff",
        makeScatterChart(runs)
    ));
    charts.push(await writeChart(
        "advanced_action_distribution",
        makeActionDistributionChart(advancedRuns.filter(run => run.seed === "7"))
    ));

    report.charts = charts;

    fs.writeFileSync(
        path.join(outDir, "ml_improvement_report.json"),
        `${JSON.stringify(report, null, 2)}\n`
    );
    fs.writeFileSync(
        path.join(outDir, "advanced_bitrate_utilization.json"),
        `${JSON.stringify(bitrateUtilization, null, 2)}\n`
    );
    fs.writeFileSync(
        path.join(outDir, "seed7_short_test_comparison.json"),
        `${JSON.stringify(seed7, null, 2)}\n`
    );

    console.table(
        comparison.map(row => ({
            trace: row.trace,
            difficulty: row.difficulty,
            advanced_qoe:
                row.qoe.advanced_full?.toFixed(2) || "",
            advanced_bitrate:
                row.avg_bitrate.advanced_full
                    ? Math.round(row.avg_bitrate.advanced_full)
                    : "",
            best_basic:
                row.best_basic?.qoe.toFixed(2) || "",
            best_classic:
                row.best_classic?.qoe.toFixed(2) || "",
            vs_basic_pct:
                row.best_basic?.improvement_percent.toFixed(2) || "",
            vs_classic_pct:
                row.best_classic?.improvement_percent.toFixed(2) || "",
            pass:
                row.difficulty === "easy"
                    ? "sanity"
                    : row.pass_basic_30 && row.pass_classic_20
                        ? "PASS"
                        : "FAIL"
        }))
    );

    console.log(
        `Wrote ${path.join(outDir, "ml_improvement_report.json")}`
    );
    console.log(
        `Wrote ${path.join(outDir, "advanced_bitrate_utilization.json")}`
    );
    console.log(
        `Wrote ${path.join(outDir, "seed7_short_test_comparison.json")}`
    );
    console.log(`Charts: ${charts.join(", ")}`);
}

main().catch(error => {
    console.error(error);
    process.exit(1);
});
