#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

function usage() {
    console.error(
        "Usage: node scripts/compare_ablation_results.js " +
        "advanced_basic=path/to/results advanced_full=path/to/results"
    );
}

function readJson(file) {
    return JSON.parse(
        fs.readFileSync(file, "utf8")
    );
}

function mean(values) {
    const clean = values
        .map(Number)
        .filter(Number.isFinite);

    if (!clean.length) {
        return 0;
    }

    return clean.reduce(
        (sum, value) => sum + value,
        0
    ) / clean.length;
}

function collectVariant(name, dir) {
    const absDir = path.resolve(dir);

    if (!fs.existsSync(absDir)) {
        throw new Error(`Result directory does not exist: ${absDir}`);
    }

    const files = fs.readdirSync(absDir)
        .filter(file => file.endsWith(".json"))
        .map(file => path.join(absDir, file));

    const rows = [];

    for (const file of files) {
        const payload = readJson(file);
        const metadata = payload.metadata || {};
        const summary = payload.summary || {};
        const records = payload.results || [];
        const algorithm =
            metadata.algorithm ||
            metadata.algo ||
            "";

        if (
            algorithm &&
            algorithm !== "advanced" &&
            algorithm !== "advanced_full" &&
            algorithm !== name
        ) {
            continue;
        }

        rows.push({
            variant: name,
            file: path.basename(file),
            profile:
                metadata.profile ||
                metadata.trace ||
                "unknown",
            seed:
                metadata.seed,
            qoe:
                Number(
                    summary.mean_qoe ??
                    summary.avgQoe ??
                    mean(records.map(item => item.qoe))
                ) || 0,
            intervalQoe:
                Number(
                    summary.mean_interval_qoe ??
                    summary.avgQoe ??
                    mean(records.map(item => item.qoe))
                ) || 0,
            bitrate:
                Number(
                    summary.mean_bitrate ??
                    summary.avgBitrate ??
                    mean(records.map(item => item.bitrate))
                ) || 0,
            buffer:
                Number(
                    summary.mean_buffer ??
                    summary.avgBuffer ??
                    mean(records.map(item => item.buffer))
                ) || 0,
            stalls:
                Number(
                    summary.total_stalls ??
                    summary.stalls ??
                    0
                ) || 0,
            stallS:
                Number(
                    summary.total_stall_duration_s ??
                    summary.stallDuration ??
                    0
                ) || 0,
            switches:
                Number(
                    summary.total_switches ??
                    summary.switches ??
                    0
                ) || 0,
            hlsFatal:
                Number(
                    metadata.hls_fatal_errors ??
                    0
                ) || 0
        });
    }

    return rows;
}

function aggregate(rows) {
    const byKey = new Map();

    for (const row of rows) {
        const key = `${row.variant}::${row.profile}`;

        if (!byKey.has(key)) {
            byKey.set(key, []);
        }

        byKey.get(key).push(row);
    }

    return Array.from(byKey.entries())
        .map(([key, items]) => {
            const [variant, profile] = key.split("::");

            return {
                variant,
                profile,
                runs: items.length,
                meanQoe: mean(items.map(item => item.qoe)),
                intervalQoe: mean(items.map(item => item.intervalQoe)),
                bitrate: mean(items.map(item => item.bitrate)),
                buffer: mean(items.map(item => item.buffer)),
                stalls: mean(items.map(item => item.stalls)),
                stallS: mean(items.map(item => item.stallS)),
                switches: mean(items.map(item => item.switches)),
                hlsFatal: mean(items.map(item => item.hlsFatal))
            };
        })
        .sort((a, b) =>
            a.profile.localeCompare(b.profile) ||
            a.variant.localeCompare(b.variant)
        );
}

function pct(current, base) {
    if (!Number.isFinite(base) || Math.abs(base) < 1e-9) {
        return 0;
    }

    return ((current - base) / Math.abs(base)) * 100;
}

const args = process.argv.slice(2);

if (!args.length) {
    usage();
    process.exit(2);
}

const allRows = [];

for (const arg of args) {
    const [name, ...rest] = arg.split("=");
    const dir = rest.join("=");

    if (!name || !dir) {
        usage();
        process.exit(2);
    }

    allRows.push(
        ...collectVariant(name, dir)
    );
}

const aggregated = aggregate(allRows);
const fullByProfile = new Map(
    aggregated
        .filter(row => row.variant === "advanced_full")
        .map(row => [row.profile, row])
);

const comparison = aggregated.map(row => {
    const full = fullByProfile.get(row.profile);

    return {
        ...row,
        improvementVsFull:
            full && row.variant !== "advanced_full"
                ? pct(full.meanQoe, row.meanQoe)
                : 0
    };
});

console.log(
    [
        "profile",
        "variant",
        "runs",
        "mean_qoe",
        "bitrate",
        "buffer",
        "stalls",
        "stall_s",
        "switches",
        "hls_fatal",
        "full_vs_variant_%"
    ].join("\t")
);

for (const row of comparison) {
    console.log(
        [
            row.profile,
            row.variant,
            row.runs,
            row.meanQoe.toFixed(2),
            row.bitrate.toFixed(0),
            row.buffer.toFixed(2),
            row.stalls.toFixed(2),
            row.stallS.toFixed(2),
            row.switches.toFixed(2),
            row.hlsFatal.toFixed(2),
            row.improvementVsFull.toFixed(2)
        ].join("\t")
    );
}

const outputDir = path.join(
    process.cwd(),
    "results"
);

fs.mkdirSync(
    outputDir,
    { recursive: true }
);

const outputFile = path.join(
    outputDir,
    "ablation_summary.json"
);

fs.writeFileSync(
    outputFile,
    JSON.stringify(
        {
            generated_at:
                new Date().toISOString(),
            source_args: args,
            rows: comparison
        },
        null,
        2
    )
);

console.log(`\nSaved ${outputFile}`);
