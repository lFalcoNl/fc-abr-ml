export const runtime = {

    telemetryInterval: null,

    abrInterval: null,

    watchdogInterval: null,

    hlsInstance: null,

    telemetryBusy: false,

    abrBusy: false,

    abrDecisionIntervalMs: 1000,

    metricsRequestBusy: false,

    telemetryExportBusy: false,

    qualityChangeHandler: null,

    initialPlayHandler: null,

    telemetryStartedAt: 0,

    lastTelemetryAt: 0,

    lastTelemetrySecond: 0,

    lastServerMetricsAt: 0
};

export const PLAYBACK_LIMITS = {

    /*
       Research buffer budget used by all policies and telemetry.

       FIX-6 (2026-06-11): raised 8 -> 60s. The old two-segment cap made the
       hard-trace outage suite physics-bound, not discriminative: 6 of 7
       sub-200kbps windows (11-56s) exceeded the best buffer EVER observed
       (11.53s raw; policy-visible buffer pinned at exactly 8.000s in 37/37
       runs), so every algorithm stalled identically and the all-zero QoE ties
       carried no information. 60s matches ABR-research practice (Pensieve-
       style 60s lookahead; hls.js production defaults are 30/600s — the old
       6/8 was 5x below even those). Symmetric by plumbing: the eval runner
       injects no buffer config, and every algorithm shares this single path.
       Duration stays clean: 180s test + 60s lookahead = 240s = exact VOD
       length. Memory at 4K (16.4 Mbps segments): ~123 MB forward + ~8 MB back
       = ~131 MB, inside the 2.5G container and under Chromium's ~150 MB
       SourceBuffer quota (backBufferS trimmed to 4 for that margin).
    */
    // 2026-06-15 UNIFIED BUFFER CEILING = 15 s. The player's forward buffer, the
    // teacher sim MAX_BUFFER_S, the dataset/policy feature clip and the
    // buffer_s/future_buffer_s feature SCALE are now all 15 so the model
    // normalizes, trains and runs in one buffer regime (train==infer). Applied
    // uniformly through this single shared path, so every algorithm (EWMA,
    // RobustMPC, BOLA, advanced) sees the identical 15 s ceiling.
    maxForwardBufferS: 15,

    /*
       HLS request buffering tracks the unified 15 s ceiling.
    */
    hlsTargetBufferS: 15,

    hlsMaxBufferS: 15,

    backBufferS: 4
};

export const state = {

    sessionId: null,

    elapsedTestSec: 0,

    currentBitrate: 0,

    targetBitrate: 0,

    deliveryRate: 3200,

    estimatedBandwidth: 3200,

    buffer: 0,

    rawBuffer: 0,

    lastVideoCurrentTime: 0,

    playbackProgressRate: 1,

    stallCandidateDuration: 0,

    totalStallEvents: 0,

    totalStallDuration: 0,

    prevTotalStallDuration: 0,

    lastStallAt: 0,

    stallChainSec: 0,

    isCurrentlyStalled: false,

    switchCount: 0,

    lastLevelIndex: null,

    lastDeliveredLevelIndex: null,

    lastHlsLevelIndex: null,

    lastSwitchAt: 0,

    lastAlgorithmLevel: null,

    lastAlgorithmBitrate: 0,

    lastAlgorithmDecisionAt: 0,

    lastAlgorithmDecisionSource: "",

    lastAdvancedPolicyBitrate: 0,

    lastAdvancedPolicyLevel: null,

    lastAdvancedProjectedDownloadTime: 0,

    lastLevelSwitchSource: "",

    levelSwitchSourceCounts: {},

    hlsEmergencyRecoveryCount: 0,

    hlsDefaultAbrOverrideCount: 0,

    hlsStartupManualAlignmentCount: 0,

    hlsLevelDriftGuardCount: 0,

    hlsManualLevelDriftCount: 0,

    urgentAlgorithmDowngradeCount: 0,

    fastAlgorithmUpgradeCount: 0,

    hlsAutoLevelEnabled: false,

    hlsManualLevel: null,

    lastHlsControlDrift: null,

    qoe: 0,

    qoeHistory: [],

    rtt: 45,

    cpu: 0,

    ram: 0,

    inferenceLatency: 0,

    prevBitrate: 0,

    prevTp: 3200,

    prevBuffer: 0,

    prevRtt: 45,

    lastFragmentTime: Date.now(),

    lastLoaderProgressTime: Date.now(),

    manifestParsed: false,

    firstFragmentBuffered: false,
    fragmentsBuffered: 0,
    lastFragmentThroughputKbps: 0,

    firstFragmentBufferedAt: 0,

    playbackStartedAt: 0,

    lastHlsWarning: "",

    hlsWarningCount: 0,

    hlsFatalCount: 0,

    hlsWarningClassCounts: {},

    bufferedRanges: [],

    activeBufferStart: 0,

    activeBufferEnd: 0,

    activeBufferGap: 0,

    lastLoaderDebug: null,

    lastFragmentDebug: null,

    mlDecisionDebug: null,

    advancedStartupBootstrap: null
};

export function resetState() {

    state.elapsedTestSec = 0;

    state.totalStallEvents = 0;

    state.totalStallDuration = 0;

    state.prevTotalStallDuration = 0;

    state.lastStallAt = 0;

    state.stallChainSec = 0;

    state.isCurrentlyStalled = false;

    state.switchCount = 0;

    state.lastLevelIndex = null;

    state.lastDeliveredLevelIndex = null;

    state.lastHlsLevelIndex = null;

    state.lastSwitchAt = 0;

    state.lastAlgorithmLevel = null;

    state.lastAlgorithmBitrate = 0;

    state.lastAlgorithmDecisionAt = 0;

    state.lastAlgorithmDecisionSource = "";

    state.lastAdvancedPolicyBitrate = 0;

    state.lastAdvancedPolicyLevel = null;

    state.lastAdvancedProjectedDownloadTime = 0;

    state.lastLevelSwitchSource = "";

    state.levelSwitchSourceCounts = {};

    state.hlsEmergencyRecoveryCount = 0;

    state.hlsDefaultAbrOverrideCount = 0;

    state.hlsStartupManualAlignmentCount = 0;

    state.hlsLevelDriftGuardCount = 0;

    state.hlsManualLevelDriftCount = 0;

    state.urgentAlgorithmDowngradeCount = 0;

    state.fastAlgorithmUpgradeCount = 0;

    state.hlsAutoLevelEnabled = false;

    state.hlsManualLevel = null;

    state.lastHlsControlDrift = null;

    state.currentBitrate = 0;

    state.targetBitrate = 0;

    state.qoe = 0;

    state.qoeHistory = [];

    state.deliveryRate = 3200;

    state.estimatedBandwidth = 3200;

    state.rtt = 45;

    state.prevTp = 3200;

    state.prevRtt = 45;

    state.prevBuffer = 0;

    state.rawBuffer = 0;

    state.lastVideoCurrentTime = 0;

    state.playbackProgressRate = 1;

    state.stallCandidateDuration = 0;

    state.prevBitrate = 0;

    state.inferenceLatency = 0;

    state.lastFragmentTime = Date.now();

    state.lastLoaderProgressTime = Date.now();

    state.manifestParsed = false;

    state.firstFragmentBuffered = false;
    state.fragmentsBuffered = 0;
    state.lastFragmentThroughputKbps = 0;

    state.firstFragmentBufferedAt = 0;

    state.playbackStartedAt = 0;

    state.lastHlsWarning = "";

    state.hlsWarningCount = 0;

    state.hlsFatalCount = 0;

    state.hlsWarningClassCounts = {};

    state.bufferedRanges = [];

    state.activeBufferStart = 0;

    state.activeBufferEnd = 0;

    state.activeBufferGap = 0;

    state.lastLoaderDebug = null;

    state.lastFragmentDebug = null;

    state.mlDecisionDebug = null;

    state.advancedStartupBootstrap = null;

    if (
        typeof window !== "undefined" &&
        window.__DETERMINISTIC_FRAGMENT_CACHE__
    ) {

        window.__DETERMINISTIC_FRAGMENT_CACHE__.clear();
    }
}
