#!/usr/bin/env node

const fs = require('fs');
const path = require('path');

const projectRoot = path.resolve(__dirname, '..');
const fallbackArchiveDir = path.join(projectRoot, 'scopus_json');
const resultDir = path.join(projectRoot, 'backend', 'final_results');
const outDir = path.join(projectRoot, 'paper_assets', 'charts', 'readable_bitrate_timelines');

const traces = [
  'stable_wifi_easy',
  'office_wifi_easy',
  'home_evening_mild_congestion',
  'fake_recovery_mobile',
  'lte_5g_handover',
  'train_tunnel_fades',
  'stadium_congestion_collapse',
  'docsis_bufferbloat_upload',
  'competing_video_call',
  'starlink_jitter_dropouts',
];

const traceGroups = {
  easy: ['stable_wifi_easy', 'office_wifi_easy'],
  medium: ['home_evening_mild_congestion', 'fake_recovery_mobile', 'lte_5g_handover'],
  hard: [
    'train_tunnel_fades',
    'stadium_congestion_collapse',
    'docsis_bufferbloat_upload',
    'competing_video_call',
    'starlink_jitter_dropouts',
  ],
};

const algorithms = [
  ['ewma_throughput', 'EWMA throughput', '#ed7d31'],
  ['hybrid_buffer_throughput', 'Hybrid buffer-throughput', '#70ad47'],
  ['advanced_full', 'Advanced-full', '#c00000'],
];

const START_SKIP_S = 10;
const END_S = 120;
const MAX_BITRATE = 8000;

function ensureDir(dir) {
  fs.mkdirSync(dir, { recursive: true });
}

function readJson(file) {
  return JSON.parse(fs.readFileSync(file, 'utf8'));
}

function resultPath(algorithm, trace, seed = 7) {
  const primary = path.join(resultDir, `R1_${algorithm}_${trace}_seed${seed}.json`);
  if (fs.existsSync(primary)) return primary;
  return path.join(fallbackArchiveDir, `R1_${algorithm}_${trace}_seed${seed}.json`);
}

function summaryValue(result, keys, fallback = 0) {
  const summary = result.summary || {};
  for (const key of keys) {
    if (summary[key] !== undefined && summary[key] !== null) return Number(summary[key]);
  }
  return fallback;
}

function samples(result) {
  return (result.results || []).filter((row) => {
    const t = Number(row.expTime ?? row.runnerTime ?? 0);
    return Number.isFinite(t) && t >= START_SKIP_S && t <= END_S;
  });
}

function seriesFromRows(rows, field) {
  return rows
    .map((row) => ({
      x: Number(row.expTime ?? row.runnerTime ?? 0),
      y: Number(row[field] ?? row.currentBitrate ?? row.bitrate ?? 0),
    }))
    .filter((point) => Number.isFinite(point.x) && Number.isFinite(point.y) && point.y > 0);
}

function esc(value) {
  return String(value).replace(/[&<>"]/g, (char) => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
  }[char]));
}

function niceTraceName(trace) {
  return trace.replace(/_/g, ' ');
}

function svg(w, h, body) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">
<style>
text{font-family:Arial,Helvetica,sans-serif;fill:#222}
.title{font-size:28px;font-weight:700}
.subtitle{font-size:15px;fill:#555}
.panelTitle{font-size:18px;font-weight:700}
.axis{font-size:13px;fill:#555}
.small{font-size:12px;fill:#555}
.legend{font-size:14px;fill:#222}
.grid{stroke:#e5e5e5;stroke-width:1}
.axisLine{stroke:#555;stroke-width:1.2}
.line{fill:none;stroke-width:2.3;stroke-linecap:round;stroke-linejoin:round}
.oldAdvanced{fill:none;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.newAdvanced{fill:none;stroke-width:4.3;stroke-linecap:round;stroke-linejoin:round}
.targetLine{fill:none;stroke-width:3.6;stroke-dasharray:9 6;stroke-linecap:round;stroke-linejoin:round}
.note{font-size:13px;fill:#444}
</style>
<rect width="100%" height="100%" fill="#fff"/>
${body}
</svg>`;
}

function line(points, sx, sy) {
  return points.map((p) => `${sx(p.x).toFixed(1)},${sy(Math.min(p.y, MAX_BITRATE)).toFixed(1)}`).join(' ');
}

function drawLegend(items, x, y) {
  let body = '';
  let cursor = x;
  for (const item of items) {
    const [label, color, cls = 'line', width = 32] = item;
    body += `<line x1="${cursor}" x2="${cursor + width}" y1="${y - 5}" y2="${y - 5}" class="${cls}" stroke="${color}"/>`;
    body += `<text x="${cursor + width + 9}" y="${y}" class="legend">${esc(label)}</text>`;
    cursor += Math.max(145, label.length * 8.2 + width + 42);
  }
  return body;
}

function drawAxes(x0, y0, w, h, showXLabel = true) {
  let body = '';
  const sx = (t) => x0 + ((t - START_SKIP_S) / (END_S - START_SKIP_S)) * w;
  const sy = (v) => y0 + h - (v / MAX_BITRATE) * h;
  [0, 1000, 2000, 4000, 6000, 8000].forEach((v) => {
    const y = sy(v);
    body += `<line x1="${x0}" x2="${x0 + w}" y1="${y}" y2="${y}" class="grid"/>`;
    body += `<text x="${x0 - 12}" y="${y + 4}" text-anchor="end" class="axis">${v >= 1000 ? `${v / 1000}M` : '0'}</text>`;
  });
  [10, 30, 60, 90, 120].forEach((t) => {
    const x = sx(t);
    body += `<line x1="${x}" x2="${x}" y1="${y0}" y2="${y0 + h}" class="grid"/>`;
    if (showXLabel) body += `<text x="${x}" y="${y0 + h + 22}" text-anchor="middle" class="axis">${t}s</text>`;
  });
  body += `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="none" class="axisLine"/>`;
  return { body, sx, sy };
}

function buildPerTraceDelivered(trace) {
  const width = 1600;
  const height = 820;
  const x0 = 105;
  const y0 = 118;
  const plotW = 1430;
  const plotH = 520;

  let body = `<text x="${x0}" y="42" class="title">Delivered bitrate timeline: ${esc(niceTraceName(trace))}</text>`;
  body += `<text x="${x0}" y="70" class="subtitle">Seed 7. First 10 seconds omitted. Source preference: backend/final_results, with scopus_json only as fallback for missing classic runs.</text>`;
  const axes = drawAxes(x0, y0, plotW, plotH, true);
  body += axes.body;
  body += `<text x="28" y="${y0 + plotH / 2}" transform="rotate(-90 28 ${y0 + plotH / 2})" class="axis">Delivered bitrate (kbps)</text>`;

  const metrics = [];
  for (const [algorithm, label, color] of algorithms) {
    const file = resultPath(algorithm, trace);
    if (!fs.existsSync(file)) continue;
    const result = readJson(file);
    const pts = seriesFromRows(samples(result), 'bitrate');
    if (pts.length < 2) continue;
    const cls = algorithm === 'advanced_full' ? 'newAdvanced' : 'line';
    const opacity = algorithm === 'advanced_full' ? 1 : 0.72;
    body += `<polyline points="${line(pts, axes.sx, axes.sy)}" class="${cls}" stroke="${color}" opacity="${opacity}"/>`;
    metrics.push({
      label,
      qoe: summaryValue(result, ['mean_qoe', 'final_qoe', 'avgQoe']),
      bitrate: summaryValue(result, ['avgBitrate', 'mean_bitrate']),
      stalls: summaryValue(result, ['stalls', 'total_stalls']),
    });
  }

  body += drawLegend(algorithms.map(([, label, color]) => [
    label,
    color,
    label === 'Advanced-full' ? 'newAdvanced' : 'line',
  ]), x0, 705);

  body += `<text x="${x0}" y="765" class="note">QoE / average bitrate / stalls: ${esc(metrics.map((m) => `${m.label}: ${m.qoe.toFixed(1)} / ${Math.round(m.bitrate)} / ${m.stalls}`).join('    '))}</text>`;

  return svg(width, height, body);
}

function buildPerTraceAdvanced(trace) {
  const width = 1500;
  const height = 720;
  const x0 = 105;
  const y0 = 112;
  const plotW = 1325;
  const plotH = 430;

  const file = resultPath('advanced_full', trace);
  if (!fs.existsSync(file)) return null;
  const result = readJson(file);
  const rows = samples(result);
  const delivered = seriesFromRows(rows, 'bitrate');
  const target = seriesFromRows(rows, 'targetBitrate');
  const qoe = summaryValue(result, ['mean_qoe', 'final_qoe', 'avgQoe']);
  const avgBitrate = summaryValue(result, ['avgBitrate', 'mean_bitrate']);
  const stalls = summaryValue(result, ['stalls', 'total_stalls']);
  const stallDuration = summaryValue(result, ['stallDuration', 'total_stall_duration_s']);

  let body = `<text x="${x0}" y="42" class="title">Advanced-full target vs delivered bitrate: ${esc(niceTraceName(trace))}</text>`;
  body += `<text x="${x0}" y="70" class="subtitle">Seed 7. First 10 seconds omitted. Dashed line is algorithm target; solid line is delivered/current bitrate.</text>`;
  const axes = drawAxes(x0, y0, plotW, plotH, true);
  body += axes.body;
  body += `<text x="28" y="${y0 + plotH / 2}" transform="rotate(-90 28 ${y0 + plotH / 2})" class="axis">Bitrate (kbps)</text>`;
  if (delivered.length > 1) body += `<polyline points="${line(delivered, axes.sx, axes.sy)}" class="newAdvanced" stroke="#c00000"/>`;
  if (target.length > 1) body += `<polyline points="${line(target, axes.sx, axes.sy)}" class="targetLine" stroke="#1f4e79"/>`;
  body += drawLegend([
    ['Delivered bitrate', '#c00000', 'newAdvanced'],
    ['Target bitrate requested by Advanced-full', '#1f4e79', 'targetLine'],
  ], x0, 615);
  body += `<text x="${x0}" y="670" class="note">Summary: QoE ${qoe.toFixed(2)}, average delivered bitrate ${Math.round(avgBitrate)} kbps, stalls ${stalls}, stall duration ${stallDuration.toFixed(2)}s.</text>`;
  return svg(width, height, body);
}

function buildGroupChart(groupName, groupTraces) {
  const width = 1700;
  const panelH = 215;
  const top = 110;
  const gap = 50;
  const bottom = 120;
  const height = top + groupTraces.length * panelH + (groupTraces.length - 1) * gap + bottom;
  const x0 = 115;
  const plotW = 1500;

  let body = `<text x="${x0}" y="42" class="title">Delivered bitrate timelines: ${esc(groupName)} traces</text>`;
  body += `<text x="${x0}" y="70" class="subtitle">Seed 7, first 10 seconds omitted. Panels are stacked to avoid label and line collisions.</text>`;

  groupTraces.forEach((trace, idx) => {
    const y0 = top + idx * (panelH + gap);
    body += `<text x="${x0}" y="${y0 - 14}" class="panelTitle">${esc(niceTraceName(trace))}</text>`;
    const axes = drawAxes(x0, y0, plotW, panelH, idx === groupTraces.length - 1);
    body += axes.body;
    for (const [algorithm, , color] of algorithms) {
    const file = resultPath(algorithm, trace);
      if (!fs.existsSync(file)) continue;
      const pts = seriesFromRows(samples(readJson(file)), 'bitrate');
      if (pts.length < 2) continue;
      const cls = algorithm === 'advanced_full' ? 'newAdvanced' : 'line';
      const opacity = algorithm === 'advanced_full' ? 1 : 0.7;
      body += `<polyline points="${line(pts, axes.sx, axes.sy)}" class="${cls}" stroke="${color}" opacity="${opacity}"/>`;
    }
  });

  body += drawLegend(algorithms.map(([, label, color]) => [
    label,
    color,
    label === 'Advanced-full' ? 'newAdvanced' : 'line',
  ]), x0, height - 38);
  body += `<text x="28" y="${top + (height - top - bottom) / 2}" transform="rotate(-90 28 ${top + (height - top - bottom) / 2})" class="axis">Delivered bitrate (kbps)</text>`;
  return svg(width, height, body);
}

function buildManifest() {
  const manifest = {
    generated_at: new Date().toISOString(),
    source: {
      primary_results: path.relative(projectRoot, resultDir),
      fallback_archive_for_missing_classics: path.relative(projectRoot, fallbackArchiveDir),
      seed: 7,
      startup_omitted_seconds: START_SKIP_S,
    },
    files: [],
  };
  for (const trace of traces) {
    manifest.files.push(`seed7_delivered_bitrate_${trace}.svg`);
    manifest.files.push(`seed7_advanced_full_target_vs_delivered_${trace}.svg`);
  }
  manifest.files.push('seed7_delivered_bitrate_easy_readable.svg');
  manifest.files.push('seed7_delivered_bitrate_medium_readable.svg');
  manifest.files.push('seed7_delivered_bitrate_hard_readable.svg');
  return manifest;
}

function main() {
  fs.rmSync(outDir, { recursive: true, force: true });
  ensureDir(outDir);
  for (const trace of traces) {
    fs.writeFileSync(path.join(outDir, `seed7_delivered_bitrate_${trace}.svg`), buildPerTraceDelivered(trace));
    const advanced = buildPerTraceAdvanced(trace);
    if (advanced) fs.writeFileSync(path.join(outDir, `seed7_advanced_full_target_vs_delivered_${trace}.svg`), advanced);
  }
  for (const [groupName, groupTraces] of Object.entries(traceGroups)) {
    fs.writeFileSync(
      path.join(outDir, `seed7_delivered_bitrate_${groupName}_readable.svg`),
      buildGroupChart(groupName, groupTraces),
    );
  }
  fs.writeFileSync(path.join(outDir, 'manifest.json'), JSON.stringify(buildManifest(), null, 2));
  console.log(`Readable bitrate charts written to ${outDir}`);
}

main();
