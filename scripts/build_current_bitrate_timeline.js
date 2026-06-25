#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const root =
    path.resolve(__dirname, "..");

const resultsDir =
    path.resolve(root, process.env.RESULTS_DIR || path.join("backend", "final_results"));

const outDir =
    path.join(
        root,
        "paper_assets",
        "charts",
        process.env.CHART_OUT_DIR || "current_bitrate_timeline"
    );

const decisionFocus =
    process.env.CHART_DECISION_FOCUS === "1";

const algorithms = [
    ["ewma_throughput", "EWMA throughput", "#ed7d31"],
    ["hybrid_buffer_throughput", "Hybrid buffer-throughput", "#70ad47"],
    ["advanced_full", "Advanced-full delivered", "#c00000"],
];

const START_S =
    Number.isFinite(Number(process.env.CHART_START_S))
        ? Number(process.env.CHART_START_S)
        : 10;

const END_S =
    Number.isFinite(Number(process.env.CHART_END_S))
        ? Number(process.env.CHART_END_S)
        : 120;
const MAX_Y = 8000;

function ensureDir(dir) {
    fs.mkdirSync(dir, { recursive: true });
}

function esc(value) {
    return String(value).replace(/[&<>"]/g, ch => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        "\"": "&quot;",
    }[ch]));
}

function number(value, fallback = 0) {
    const parsed = Number(value);
    return Number.isFinite(parsed) ? parsed : fallback;
}

function readJson(file) {
    return JSON.parse(fs.readFileSync(file, "utf8"));
}

function parseFile(file) {
    const raw =
        file.replace(/^R\d+_/, "").replace(/_seed\d+\.json$/, "");

    for (const [algorithm] of algorithms) {
        const prefix = `${algorithm}_`;
        if (raw.startsWith(prefix)) {
            return {
                algorithm,
                trace: raw.slice(prefix.length)
            };
        }
    }

    return null;
}

function rowsFor(result, field) {
    return (result.results || [])
        .map((row, index) => ({
            t: number(row.runnerTime ?? row.expTime, index),
            y: number(row[field])
        }))
        .filter(point =>
            point.t >= START_S &&
            point.t <= END_S &&
            point.y > 0
        );
}

function nonFloorShare(result, field) {
    const rows =
        (result.results || [])
            .filter((row, index) => {
                const t =
                    number(row.runnerTime ?? row.expTime, index);

                return t >= START_S && t <= END_S;
            });

    if (!rows.length) {
        return 0;
    }

    const nonFloor =
        rows.filter(row =>
            number(row[field]) > 900
        ).length;

    return nonFloor / rows.length;
}

function firstDecisionTime(result, field) {
    for (let i = 0; i < (result.results || []).length; i++) {
        const row =
            result.results[i];

        const t =
            number(row.runnerTime ?? row.expTime, i);

        if (
            t >= START_S &&
            t <= END_S &&
            number(row[field]) > 900
        ) {
            return t;
        }
    }

    return null;
}

function polyline(points, sx, sy) {
    return points
        .map(point =>
            `${sx(point.t).toFixed(1)},${sy(Math.min(MAX_Y, point.y)).toFixed(1)}`
        )
        .join(" ");
}

function mean(values) {
    const clean = values.filter(Number.isFinite);
    return clean.length
        ? clean.reduce((sum, value) => sum + value, 0) / clean.length
        : 0;
}

function summarize(result) {
    const summary =
        result.summary || {};

    const bitrates =
        (result.results || []).map(row => number(row.bitrate)).filter(Boolean);

    return {
        qoe:
            number(
                summary.mean_qoe ??
                summary.final_qoe ??
                summary.avgQoe
            ),
        avgBitrate:
            number(
                summary.avgBitrate ??
                summary.mean_bitrate,
                mean(bitrates)
            ),
        stalls:
            number(summary.total_stalls ?? summary.stalls),
        stallS:
            number(summary.total_stall_duration_s ?? summary.stallDuration)
    };
}

function traceTitle(trace) {
    return trace.replace(/_/g, " ");
}

function svg(width, height, body) {
    return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}">
<style>
text{font-family:Arial,Helvetica,sans-serif;fill:#20242a}
.title{font-size:28px;font-weight:700}
.subtitle{font-size:15px;fill:#555}
.axis{font-size:13px;fill:#555}
.grid{stroke:#e6e6e6;stroke-width:1}
.axisLine{stroke:#555;stroke-width:1.1}
.line{fill:none;stroke-width:2.7;stroke-linecap:round;stroke-linejoin:round}
.advanced{fill:none;stroke-width:4.4;stroke-linecap:round;stroke-linejoin:round}
.target{fill:none;stroke-width:3.4;stroke-dasharray:9 6;stroke-linecap:round;stroke-linejoin:round}
.legend{font-size:14px}
.note{font-size:13px;fill:#444}
</style>
<rect width="100%" height="100%" fill="#fff"/>
${body}
</svg>`;
}

function axes(x0, y0, w, h) {
    const sx = t => x0 + ((t - START_S) / (END_S - START_S)) * w;
    const sy = v => y0 + h - (v / MAX_Y) * h;
    let body = "";

    for (const value of [0, 707, 1390, 3937, 7435, 8000]) {
        const y = sy(value);
        body += `<line x1="${x0}" y1="${y}" x2="${x0 + w}" y2="${y}" class="grid"/>`;
        body += `<text x="${x0 - 12}" y="${y + 4}" text-anchor="end" class="axis">${value}</text>`;
    }

    const ticks = [
        START_S,
        Math.round(START_S + (END_S - START_S) * 0.25),
        Math.round(START_S + (END_S - START_S) * 0.50),
        Math.round(START_S + (END_S - START_S) * 0.75),
        END_S
    ].filter((value, index, values) =>
        Number.isFinite(value) &&
        values.indexOf(value) === index
    );

    for (const t of ticks) {
        const x = sx(t);
        body += `<line x1="${x}" y1="${y0}" x2="${x}" y2="${y0 + h}" class="grid"/>`;
        body += `<text x="${x}" y="${y0 + h + 23}" text-anchor="middle" class="axis">${t}s</text>`;
    }

    body += `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="none" class="axisLine"/>`;

    return { sx, sy, body };
}

function buildTraceChart(trace, runs) {
    const width = 1500;
    const height = 780;
    const x0 = 105;
    const y0 = 105;
    const w = 1320;
    const h = 455;
    const ax = axes(x0, y0, w, h);
    let body = "";

    body += `<text x="${x0}" y="40" class="title">${decisionFocus ? "Decision-focused bitrate timeline" : "Current bitrate timeline"}: ${esc(traceTitle(trace))}</text>`;
    body += `<text x="${x0}" y="68" class="subtitle">Source: ${esc(path.relative(root, resultsDir) || ".")}. Visible window: ${START_S}s-${END_S}s${decisionFocus ? "; startup/initial reserve build is intentionally outside this zoom." : "."}</text>`;
    body += ax.body;
    body += `<text x="27" y="${y0 + h / 2}" transform="rotate(-90 27 ${y0 + h / 2})" class="axis">Bitrate (kbps)</text>`;

    const notes = [];
    let legendX = x0;
    let legendY = y0 + h + 75;

    for (const [algorithm, label, color] of algorithms) {
        const result = runs[algorithm];
        if (!result) {
            continue;
        }

        if (algorithm === "advanced_full") {
            const targetPoints = rowsFor(result, "targetBitrate");
            if (targetPoints.length > 1) {
                body += `<polyline points="${polyline(targetPoints, ax.sx, ax.sy)}" class="target" stroke="#1f4e79" opacity="0.95"/>`;
            }
        }

        const points = rowsFor(result, "bitrate");
        if (points.length > 1) {
            body += `<polyline points="${polyline(points, ax.sx, ax.sy)}" class="${algorithm === "advanced_full" ? "advanced" : "line"}" stroke="${color}" opacity="${algorithm === "advanced_full" ? (decisionFocus ? "0.80" : "1") : (decisionFocus ? "0.52" : "0.72")}"/>`;
        }

        const summary = summarize(result);
        const extra =
            algorithm === "advanced_full"
                ? `, target>707 ${(nonFloorShare(result, "targetBitrate") * 100).toFixed(1)}%, delivered>707 ${(nonFloorShare(result, "bitrate") * 100).toFixed(1)}%`
                : "";

        notes.push(`${label}: QoE ${summary.qoe.toFixed(2)}, avg ${summary.avgBitrate.toFixed(0)} kbps, stalls ${summary.stalls}, stall ${summary.stallS.toFixed(2)}s${extra}`);

        body += `<line x1="${legendX}" y1="${legendY}" x2="${legendX + 34}" y2="${legendY}" class="${algorithm === "advanced_full" ? "advanced" : "line"}" stroke="${color}"/>`;
        body += `<text x="${legendX + 44}" y="${legendY + 5}" class="legend">${esc(label)}</text>`;
        legendX += 330;

        if (algorithm === "advanced_full") {
            body += `<line x1="${legendX}" y1="${legendY}" x2="${legendX + 34}" y2="${legendY}" class="target" stroke="#1f4e79"/>`;
            body += `<text x="${legendX + 44}" y="${legendY + 5}" class="legend">Advanced target</text>`;
            legendX += 240;
        }
    }

    body += `<text x="${x0}" y="${height - 75}" class="note">${esc(notes.join("   "))}</text>`;

    if (runs.advanced_full) {
        const firstTarget =
            firstDecisionTime(
                runs.advanced_full,
                "targetBitrate"
            );

        if (Number.isFinite(firstTarget)) {
            body += `<text x="${x0}" y="${height - 42}" class="note">Advanced first non-707 target in visible window: ${firstTarget.toFixed(1)}s.</text>`;
        }
    }

    return svg(width, height, body);
}

function main() {
    ensureDir(outDir);

    const files = fs.existsSync(resultsDir)
        ? fs.readdirSync(resultsDir).filter(file => file.endsWith(".json"))
        : [];

    const byTrace = new Map();

    for (const file of files) {
        const parsed = parseFile(file);
        if (!parsed) {
            continue;
        }

        if (!byTrace.has(parsed.trace)) {
            byTrace.set(parsed.trace, {});
        }

        byTrace.get(parsed.trace)[parsed.algorithm] =
            readJson(path.join(resultsDir, file));
    }

    const manifest = {
        generated_at: new Date().toISOString(),
        source: path.relative(root, resultsDir) || resultsDir,
        chart_start_s: START_S,
        chart_end_s: END_S,
        decision_focus: decisionFocus,
        note: "Bitrate timelines generated from the selected result directory; no scopus_json fallback used.",
        files: []
    };

    for (const [trace, runs] of [...byTrace.entries()].sort()) {
        const file =
            path.join(outDir, `current_bitrate_${trace}.svg`);

        fs.writeFileSync(file, buildTraceChart(trace, runs));
        manifest.files.push(path.relative(root, file));
    }

    fs.writeFileSync(
        path.join(outDir, "manifest.json"),
        `${JSON.stringify(manifest, null, 2)}\n`
    );

    console.log(JSON.stringify(manifest, null, 2));
}

main();
