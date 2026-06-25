const fs = require("fs");
const path = require("path");

const root = process.cwd();
const inputDir = path.join(root, "results", "seed7_current_matrix_20260602_080425");
const outDir = path.join(root, "paper_assets", "charts", "seed7_bitrate_validation");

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
    "starlink_jitter_dropouts",
];

const algorithms = [
    "buffer_basic",
    "throughput_basic",
    "ewma_throughput",
    "hybrid_buffer_throughput",
    "advanced_full",
];

const labels = {
    buffer_basic: "Buffer",
    throughput_basic: "Throughput",
    ewma_throughput: "EWMA",
    hybrid_buffer_throughput: "Hybrid",
    advanced_full: "Advanced-full",
};

const colors = {
    buffer_basic: "#7a7a7a",
    throughput_basic: "#4477aa",
    ewma_throughput: "#ee8833",
    hybrid_buffer_throughput: "#228866",
    advanced_full: "#cc3333",
};

function readRun(trace, algorithm) {
    const file = path.join(inputDir, `R1_${algorithm}_${trace}_seed7.json`);
    if (!fs.existsSync(file)) return null;
    return JSON.parse(fs.readFileSync(file, "utf8"));
}

function esc(value) {
    return String(value).replace(/[&<>"]/g, ch => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        "\"": "&quot;",
    }[ch]));
}

function points(rows, key, x0, y0, width, height, maxY) {
    const cropped = rows.slice(10);
    return cropped.map((row, idx) => {
        const x = x0 + idx * (width / Math.max(1, cropped.length - 1));
        const y = y0 + height - (Math.max(0, Number(row[key]) || 0) / maxY) * height;
        return `${x.toFixed(1)},${y.toFixed(1)}`;
    }).join(" ");
}

function drawChart(trace) {
    const runs = algorithms
        .map(algorithm => [algorithm, readRun(trace, algorithm)])
        .filter(([, run]) => run && Array.isArray(run.results));
    if (!runs.length) return null;

    const width = 1180;
    const height = 680;
    const x0 = 78;
    const y0 = 88;
    const plotW = 980;
    const plotH = 430;
    const maxY = 7600;

    let svg = `<?xml version="1.0" encoding="UTF-8"?>\n`;
    svg += `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}">`;
    svg += `<style>
        .title{font:700 25px Arial,sans-serif;fill:#18202a}
        .subtitle{font:14px Arial,sans-serif;fill:#526071}
        .axis{stroke:#4d5663;stroke-width:1.2}
        .grid{stroke:#d9dee7;stroke-width:1}
        .tick{font:12px Arial,sans-serif;fill:#526071}
        .legend{font:14px Arial,sans-serif;fill:#202a36}
        .note{font:12px Arial,sans-serif;fill:#5d6675}
    </style>`;
    svg += `<rect width="${width}" height="${height}" fill="#ffffff"/>`;
    svg += `<text x="${x0}" y="38" class="title">${esc(trace.replaceAll("_", " "))}: seed-7 bitrate timeline</text>`;
    svg += `<text x="${x0}" y="62" class="subtitle">Measured result JSONs only. First 10 seconds are omitted to avoid startup-buffer distortion.</text>`;

    [0, 1390, 3937, 7435].forEach(v => {
        const y = y0 + plotH - (v / maxY) * plotH;
        svg += `<line x1="${x0}" y1="${y.toFixed(1)}" x2="${x0 + plotW}" y2="${y.toFixed(1)}" class="grid"/>`;
        svg += `<text x="${x0 - 10}" y="${(y + 4).toFixed(1)}" class="tick" text-anchor="end">${v}</text>`;
    });
    svg += `<line x1="${x0}" y1="${y0}" x2="${x0}" y2="${y0 + plotH}" class="axis"/>`;
    svg += `<line x1="${x0}" y1="${y0 + plotH}" x2="${x0 + plotW}" y2="${y0 + plotH}" class="axis"/>`;
    svg += `<text x="${x0 + plotW / 2}" y="${y0 + plotH + 42}" class="tick" text-anchor="middle">Experiment time, seconds 10-119</text>`;
    svg += `<text x="22" y="${y0 + plotH / 2}" class="tick" transform="rotate(-90 22 ${y0 + plotH / 2})" text-anchor="middle">Delivered bitrate (kbps)</text>`;

    runs.forEach(([algorithm, run]) => {
        svg += `<polyline fill="none" stroke="${colors[algorithm]}" stroke-width="${algorithm === "advanced_full" ? 3.4 : 2.0}" opacity="${algorithm === "advanced_full" ? 0.95 : 0.72}" points="${points(run.results, "bitrate", x0, y0, plotW, plotH, maxY)}"/>`;
    });

    let legendX = x0;
    let legendY = y0 + plotH + 78;
    runs.forEach(([algorithm, run], idx) => {
        const rows = run.results || [];
        const avg = rows.reduce((sum, row) => sum + (Number(row.bitrate) || 0), 0) / Math.max(1, rows.length);
        const qoe = Number(run.summary?.mean_qoe ?? run.summary?.qoe ?? 0);
        const x = legendX + (idx % 3) * 330;
        const y = legendY + Math.floor(idx / 3) * 32;
        svg += `<line x1="${x}" y1="${y}" x2="${x + 30}" y2="${y}" stroke="${colors[algorithm]}" stroke-width="${algorithm === "advanced_full" ? 4 : 3}"/>`;
        svg += `<text x="${x + 40}" y="${y + 5}" class="legend">${labels[algorithm]}: QoE ${qoe.toFixed(2)}, avg ${avg.toFixed(0)} kbps</text>`;
    });

    const advanced = runs.find(([algorithm]) => algorithm === "advanced_full")?.[1];
    if (advanced) {
        const rows = advanced.results || [];
        const counts = {};
        rows.forEach(row => {
            const key = Math.round(Number(row.bitrate) || 0);
            counts[key] = (counts[key] || 0) + 1;
        });
        const distribution = Object.entries(counts)
            .sort((a, b) => Number(a[0]) - Number(b[0]))
            .map(([bitrate, count]) => `${bitrate}: ${(count / rows.length * 100).toFixed(1)}%`)
            .join("   ");
        svg += `<text x="${x0}" y="${height - 32}" class="note">Advanced-full delivered bitrate distribution: ${esc(distribution)}</text>`;
    }

    svg += `</svg>`;
    return svg;
}

fs.mkdirSync(outDir, { recursive: true });

const manifest = {
    source: path.relative(root, inputDir),
    note: "Seed-7 validation charts generated from measured JSON result files. First 10 seconds omitted in the visualization only.",
    files: [],
};

for (const trace of traces) {
    const svg = drawChart(trace);
    if (!svg) continue;
    const file = path.join(outDir, `seed7_bitrate_${trace}.svg`);
    fs.writeFileSync(file, svg);
    manifest.files.push(path.relative(root, file));
}

fs.writeFileSync(
    path.join(outDir, "manifest.json"),
    JSON.stringify(manifest, null, 2)
);

console.log(JSON.stringify(manifest, null, 2));
