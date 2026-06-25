/* =====================================================================
   Feature parity test: in-browser inference vs. training feature build.

   Proves that the 44-feature WINDOW vectors produced by the JS inference
   path (frontend/public/abr/advancedPolicy.js :: recordPublicationWindowState)
   are bit-compatible with the canonical training pipeline
   (ml/dataset_builder.py, replicated by scripts/feature_parity_ref.py).

   How it works:
     1. For each fixture (a real results JSON tick stream), run the Python
        reference (feature_parity_ref.py) to emit per-tick {raw_metrics,
        state_unnorm[44], state_norm[44]}.
     2. Feed the SAME per-tick raw_metrics, in order, through the JS feature
        builder (mapping fields exactly as advancedPolicy.decide() does).
     3. Assert max abs diff per NORMALIZED feature <= TOL (default 1e-3),
        and also report unnormalized diffs. Reports the worst (tick, feature).

   Run:  node scripts/test_feature_parity.mjs
   ===================================================================== */

import { execFileSync } from "node:child_process";
import { readFileSync, existsSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const ROOT = resolve(__dirname, "..");
const PY = join(ROOT, ".venv-ml", "bin", "python3");
const REF = join(ROOT, "scripts", "feature_parity_ref.py");
const POLICY = join(ROOT, "frontend", "public", "abr", "advancedPolicy.js");
const META = join(ROOT, "ml", "model_metadata.json");

const TOL_NORM = Number(process.env.PARITY_TOL || 1e-3);

const FIXTURES = [
    // span easy + congested links so smoothing, cv, queue_pressure,
    // fake_recovery_risk all exercise nonzero paths.
    "backend/results_final_4algo/R1_advanced_full_fcc_broadband_variable_seed19.json",
    "backend/results_final_4algo/R1_advanced_full_fake_recovery_mobile_seed5.json",
    "backend/results_final_4algo/R1_advanced_full_office_wifi_easy_seed31.json",
].map(p => join(ROOT, p)).filter(existsSync);

if (FIXTURES.length === 0) {
    console.error("No fixtures found under backend/results_final_4algo/");
    process.exit(2);
}

/* ---- dynamically import the policy. It transitively imports mlRuntime.js,
        which reads `window.ort` at module top-level, and uses performance.now()
        at runtime. We are exercising ONLY the feature builder (no ONNX), so
        stub the minimum browser globals for a Node context. ---- */
globalThis.window = globalThis.window || { ort: undefined };
globalThis.performance = globalThis.performance || { now: () => 0 };
let AdvancedPolicy;
try {
    ({ AdvancedPolicy } = await import(pathToFileURL(POLICY).href));
} catch (e) {
    console.error("Failed to import advancedPolicy.js:", e);
    process.exit(2);
}

const FEATURE_NAMES = JSON.parse(readFileSync(META, "utf8")).feature_order;

/* Map a Python-reference raw_metrics row into the `values` object that
   advancedPolicy.decide() passes to recordPublicationWindowState. This mirrors
   decide() lines 801-879 exactly (using bitrate as both currentBitrate source
   and activePlaybackBitrate, matching the canonical 'bitrate' feature). */
function mapValues(m) {
    const rawTp = Math.max(120, Number(m.throughput) || 0);
    const rawRtt = Math.max(0, Number(m.rtt_ms) || 0);
    const buffer = Math.max(0, Number(m.buffer_s) || 0);
    const rawQueueDelay = Math.max(0, Number(m.queue_delay_ms) || 0);
    const rawJitter = Math.max(0, Number(m.jitter_ms) || 0);
    const rawPlv = Math.max(0, Number(m.packet_loss) || 0);
    const rawPacketLoss = rawPlv > 1 ? rawPlv / 100 : rawPlv;
    const rawCrossTraffic = Math.max(0, Number(m.cross_traffic) || 0);
    const currentBitrate =
        Number(m.target_bitrate) || Number(m.bitrate) || 707;
    const activePlaybackBitrate = Number(m.bitrate) || currentBitrate;

    return {
        throughput: rawTp,
        buffer,
        realPlaybackBuffer: buffer,
        rtt: rawRtt,
        queueDelay: rawQueueDelay,
        jitter: rawJitter,
        packetLoss: rawPacketLoss,
        crossTraffic: rawCrossTraffic,
        currentBitrate,
        activePlaybackBitrate,
        currentStallChain: m.current_stall_chain_s,
        totalStallDuration: Math.max(0, Number(m.total_stall_duration_s) || 0),
        totalStallEvents: Math.max(0, Number(m.total_stall_events) || 0),
        switchCountTotal: Math.max(0, Number(m.switch_count) || 0),
        // missing-aware defaults (preserve a legitimate present 0), mirroring
        // decide(): default 30/60 only when the field is absent.
        timeSinceLastSwitch: Math.max(
            0,
            Number.isFinite(Number(m.time_since_last_switch_s))
                ? Number(m.time_since_last_switch_s) : 30),
        timeSinceLastStall: Math.max(
            0,
            Number.isFinite(Number(m.time_since_last_stall_s))
                ? Number(m.time_since_last_stall_s) : 60),
        hlsWarningCount: 0,
        hlsFatalCount: Math.max(0, Number(m.hls_fatal_count) || 0),
        activeBufferGap: Math.max(0, Number(m.active_buffer_gap_s) || 0),
        bufferedRangeCount: Math.max(0, Number(m.buffered_range_count) || 0),
        videoReadyState: Math.max(0, Number(m.video_ready_state) || 0),
        startupCompleted: m.startup_completed ? 1 : 0,
        expTime: Number(m.exp_time),
        qoeSample: Math.max(0, Math.min(100, Number(m.qoe) || 0)),
        cpuPercent: Math.max(0, Math.min(100, Number(m.cpu_percent) || 0)),
        ramPercent: Math.max(0, Math.min(100, Number(m.ram_percent) || 0)),
        inferenceLatency: Math.max(0, Number(m.inference_latency_ms) || 0),
    };
}

let globalMaxNorm = 0;
let globalMaxUnnorm = 0;
let worstNorm = null;
const perFeatureMaxNorm = new Array(44).fill(0);
let allPassed = true;
let totalTicks = 0;

const workdir = mkdtempSync(join(tmpdir(), "parity-"));

for (const fixture of FIXTURES) {
    const refOut = join(workdir, "ref.json");
    execFileSync(PY, [REF, fixture, refOut], { stdio: "pipe" });
    const ref = JSON.parse(readFileSync(refOut, "utf8"));

    /* --- regression guard: featureScales / featureNames vs metadata --- */
    const policyForSchema = new AdvancedPolicy();
    if (JSON.stringify(policyForSchema.featureNames) !== JSON.stringify(FEATURE_NAMES)) {
        console.error("FAIL: featureNames != model_metadata.feature_order");
        allPassed = false;
    }

    const policy = new AdvancedPolicy();
    policy.resetState();

    for (let t = 0; t < ref.length; t++) {
        const values = mapValues(ref[t].raw_metrics);
        policy.recordPublicationWindowState(values);

        // The just-pushed normalized vector and the stored unnormalized state.
        const jsNorm = policy.window[policy.window.length - 1];
        const jsUnnorm = policy.featStateHistory[policy.featStateHistory.length - 1];

        const pyNorm = ref[t].state_norm;
        const pyUnnorm = ref[t].state_unnorm;

        totalTicks++;

        for (let i = 0; i < 44; i++) {
            const dn = Math.abs(jsNorm[i] - pyNorm[i]);
            const du = Math.abs(jsUnnorm[i] - pyUnnorm[i]);
            if (dn > perFeatureMaxNorm[i]) perFeatureMaxNorm[i] = dn;
            if (du > globalMaxUnnorm) globalMaxUnnorm = du;
            if (dn > globalMaxNorm) {
                globalMaxNorm = dn;
                worstNorm = {
                    fixture: fixture.split("/").pop(),
                    tick: t,
                    feature: FEATURE_NAMES[i],
                    idx: i,
                    js: jsNorm[i],
                    py: pyNorm[i],
                    diff: dn,
                    jsUnnorm: jsUnnorm[i],
                    pyUnnorm: pyUnnorm[i],
                };
            }
        }
    }
}

/* ---------------- report ---------------- */
console.log(`Fixtures: ${FIXTURES.length}, ticks compared: ${totalTicks}`);
console.log(`Tolerance (normalized abs diff): ${TOL_NORM}`);
console.log(`Max abs diff  (normalized)  : ${globalMaxNorm.toExponential(3)}`);
console.log(`Max abs diff  (unnormalized): ${globalMaxUnnorm.toExponential(3)}`);

// per-feature offenders above a tight 1e-5 to show where any residual lives
const offenders = perFeatureMaxNorm
    .map((d, i) => ({ name: FEATURE_NAMES[i], idx: i, d }))
    .filter(o => o.d > 1e-5)
    .sort((a, b) => b.d - a.d);
if (offenders.length) {
    console.log("\nPer-feature max normalized diff (> 1e-5):");
    for (const o of offenders) {
        console.log(`  [${String(o.idx).padStart(2)}] ${o.name.padEnd(26)} ${o.d.toExponential(3)}`);
    }
} else {
    console.log("\nAll features exact to < 1e-5 (normalized).");
}

if (worstNorm) {
    console.log("\nWorst normalized feature:");
    console.log(`  ${worstNorm.feature} (idx ${worstNorm.idx}) @ ${worstNorm.fixture} tick ${worstNorm.tick}`);
    console.log(`  js=${worstNorm.js}  py=${worstNorm.py}  diff=${worstNorm.diff.toExponential(3)}`);
    console.log(`  unnorm js=${worstNorm.jsUnnorm}  py=${worstNorm.pyUnnorm}`);
}

if (globalMaxNorm <= TOL_NORM && allPassed) {
    console.log(`\nPARITY PASS (max ${globalMaxNorm.toExponential(3)} <= ${TOL_NORM})`);
    process.exit(0);
} else {
    console.log(`\nPARITY FAIL (max ${globalMaxNorm.toExponential(3)} > ${TOL_NORM})`);
    process.exit(1);
}
