import { ThroughputBasicPolicy } from "./throughputBasicPolicy.js";
import { BufferBasicPolicy } from "./bufferBasicPolicy.js";
import { ThroughputPolicy as EnhancedThroughputPolicy } from "./enhanced/throughputPolicy.js";
import { BufferPolicy as EnhancedBufferPolicy } from "./enhanced/bufferPolicy.js";
import { AdvancedPolicy } from "./advancedPolicy.js";
import { MpcPolicy } from "./mpcPolicy.js";
import { BolaPolicy } from "./bolaPolicy.js";
import { BolaPolicy as BolaEnhancedPolicy } from "./bolaPolicy.enhanced.js";
import { PolicyController } from "./policyController.js";
import { FcabrPolicy } from "./fcabrPolicy.js";
import { PensieveTrainedPolicy } from "./pensieveTrainedPolicy.js";

/*
=====================================================
 RL-ABR v4 Policy Manager
=====================================================

Features:
- deterministic-safe
- async-safe
- ML-safe
- runtime fallback protection
- hybrid controller support
- inference timeout protection
- safe bitrate validation

=====================================================
*/

class PolicyManager {

    constructor () {

        this.policy = null;

        this.type = null;

        this.initialized = false;

        this.controller = null;

        this.busy = false;

        this.lastDecision = null;

        this.lastDecisionTime = 0;

        this.fallbackThroughput =
            new ThroughputBasicPolicy();

        this.fallbackBuffer =
            new BufferBasicPolicy();
    }

    /* =====================================================
       INIT
    ===================================================== */

    async init(type) {

        this.type = type;

        this.policy = null;

        this.controller = null;

        this.initialized = false;

        this.busy = false;

        this.lastDecision = null;

        console.log(
            `🔄 Switching ABR algorithm → ${type}`
        );

        try {

            switch (type) {

                case "throughput":
                case "throughput_basic":

                    this.policy =
                        new ThroughputBasicPolicy();

                    break;

                case "buffer":
                case "buffer_basic":

                    this.policy =
                        new BufferBasicPolicy();

                    break;

                case "ewma_throughput":
                case "throughput_enhanced":

                    this.policy =
                        new EnhancedThroughputPolicy();

                    break;

                case "hybrid_buffer_throughput":
                case "buffer_enhanced":

                    this.policy =
                        new EnhancedBufferPolicy();

                    break;

                // Strong literature baselines (Yin'15 MPC, Spiteri'16 BOLA).
                // Required for a fair, defensible comparison — beating only the
                // rate/buffer heuristics above would overstate the ML advantage.
                case "mpc":
                case "robust_mpc":

                    this.policy =
                        new MpcPolicy();

                    break;

                case "bola":

                    this.policy =
                        new BolaPolicy();

                    break;

                // Telemetry-aware BOLA (non-standard, augmented): uses the SAME
                // congestion telemetry (RTT/queue/jitter/loss) the learned policy
                // sees. Serves as the ablation isolating the LEARNING contribution
                // from the telemetry-access contribution. Labeled non-standard in
                // the publication; canonical "bola" remains the standard reference.
                case "bola_enhanced":

                    this.policy =
                        new BolaEnhancedPolicy();

                    break;

                case "advanced":
                case "advanced_full":

                    this.policy =
                        new AdvancedPolicy(
                            "/models/v1/advanced_lstm.onnx",
                            "advanced_full"
                        );

                    break;

                case "advanced_basic":
                case "advanced_telemetry":
                case "advanced_teacher":
                case "advanced_action_value":

                    this.policy =
                        new AdvancedPolicy(
                            `/models/ablation_deploy/${type}/advanced_lstm.onnx`,
                            type
                        );

                    break;

                // FC-ABR: feasibility-certified ABR (buffer-reachability
                // certificate + precursor-aware conformal LCB). Pure-JS policy,
                // no ONNX; weights inlined in fcabrWeights.js. Given the
                // advanced-class inference deadline below (not the 150ms floor).
                case "fcabr":

                    this.policy =
                        new FcabrPolicy();

                    break;

                // Trained Pensieve baseline (Scopus Ф2, added 2026-07-21): the
                // GENUINE A2C-learned actor of Mao et al. (SIGCOMM 2017), exported
                // to ONNX (sha256 9459886b...), loaded from /models/pensieve/. This
                // is the fair fifth controller for the 5-controller campaign — a
                // learned baseline, not the weights-free receding-horizon stand-in
                // in pensievePolicy.js. It is DELIBERATELY not named advanced_* so
                // abrController's single-owner / no-upward-promotion privilege does
                // NOT apply: Pensieve runs in the identical player environment as
                // the EWMA/BOLA/RobustMPC baselines. See pensieveTrainedPolicy.js.
                case "pensieve_trained":

                    this.policy =
                        new PensieveTrainedPolicy();

                    break;

                case "hybrid":

                    this.controller =
                        new PolicyController();

                    break;

                default:

                    console.error(
                        "Unknown policy:",
                        type
                    );

                    return false;
            }

            /* =====================================
               HYBRID CONTROLLER
            ===================================== */

            if (this.controller) {

                if (this.controller.init) {

                    await this.controller.init();
                }

                this.initialized = true;

                console.log(
                    "✅ Hybrid RL controller ready"
                );

                return true;
            }

            /* =====================================
               SINGLE POLICY
            ===================================== */

            if (

                this.policy &&

                this.policy.init

            ) {

                const advancedRuntime =
                    type === "advanced" ||
                    type === "advanced_full" ||
                    type === "advanced_basic" ||
                    type === "advanced_telemetry" ||
                    type === "advanced_teacher" ||
                    type === "advanced_action_value" ||
                    // Pensieve baseline (Scopus Ф2): SAME non-blocking background
                    // init as the learned controller so ONNX/WASM warmup does not
                    // block HLS startup or trip a cold-model timeout before the
                    // first fragment. RUNTIME treatment only — this flag governs
                    // init + inference deadline in ml.js; it does NOT route
                    // pensieve_trained through abrController's advanced_*
                    // no-upward-promotion path (that keys off the name prefix).
                    type === "pensieve_trained";

                if (advancedRuntime) {

                    /*
                       Advanced-full has a causal startup/partial-window path.
                       Do not block playback on ONNX WASM/model warmup; browser
                       inference joins as soon as the model is ready. This keeps
                       deterministic HLS startup comparable while avoiding a
                       cold-model timeout before the first fragment.
                    */
                    this.policy
                        .init()
                        .then(ok => {

                            if (ok === false) {

                                console.error(
                                    `❌ Background model init failed for ${type}; using causal fallback`
                                );
                            } else {

                                console.log(
                                    `✅ Background model ready: ${type}`
                                );
                            }
                        })
                        .catch(err => {

                            console.error(
                                `❌ Background model init error for ${type}:`,
                                err
                            );
                        });

                } else {

                    const ok =
                        await this.policy.init();

                    if (ok === false) {

                        console.error(
                            `❌ Failed to initialize policy ${type}`
                        );

                        return false;
                    }
                }
            }

            this.initialized = true;

            console.log(
                `✅ Policy ready: ${type}`
            );

            return true;

        } catch (e) {

            console.error(
                "Policy init failed:",
                e
            );

            this.initialized = false;

            return false;
        }
    }

    /* =====================================================
       RESET
    ===================================================== */

    reset() {

        this.busy = false;

        this.lastDecision = null;

        this.lastDecisionTime = 0;

        if (

            this.policy &&

            this.policy.reset

        ) {

            this.policy.reset();
        }

        if (

            this.controller &&

            this.controller.reset

        ) {

            this.controller.reset();
        }
    }

    /* =====================================================
       SAFE BITRATE
    ===================================================== */

    validateBitrate(
        bitrate,
        bitrates
    ) {

        if (

            !isFinite(bitrate) ||

            bitrate <= 0

        ) {

            return bitrates[0];
        }

        const nearest = bitrates.reduce(

            (prev, curr) =>

                Math.abs(curr - bitrate) <

                    Math.abs(prev - bitrate)

                    ? curr
                    : prev
        );

        return nearest;
    }

    /* =====================================================
       DECIDE
    ===================================================== */

    async decide(
        metrics,
        bitrates
    ) {

        /* =====================================
           VALIDATION
        ===================================== */

        if (

            !bitrates ||

            bitrates.length === 0

        ) {

            return 0;
        }

        if (!metrics) {

            return bitrates[0];
        }

        /* =====================================
           INITIALIZATION SAFETY
        ===================================== */

        if (!this.initialized) {

            return this.fallbackThroughput
                .decide(
                    metrics,
                    bitrates
                );
        }

        /* =====================================
           OVERLAP PROTECTION
        ===================================== */

        if (this.busy) {

            return (

                this.lastDecision ||

                bitrates[0]
            );
        }

        this.busy = true;

        try {

            let result =
                bitrates[0];

            const advancedRuntime =
                this.type === "advanced" ||
                this.type === "advanced_full" ||
                this.type === "advanced_basic" ||
                this.type === "advanced_telemetry" ||
                this.type === "advanced_teacher" ||
                this.type === "advanced_action_value" ||
                // FAIRNESS FIX (Ф2): the trained Pensieve baseline is put on the
                // advanced (non-blocking init + sane lastDecision fallback) runtime
                // path, and additionally given a GENEROUS 2000 ms inference budget
                // below. The default 150 ms + bitrates[0] (floor) fallback for
                // non-advanced names would silently fabricate a floor-locked straw-man
                // Pensieve on any slow tick. Measured decide latency is ~1.4 ms median
                // / 285 ms worst-case (smoke), so 2000 ms guarantees the deadline never
                // trips across the campaign and Pensieve is judged on its OWN decisions.
                this.type === "pensieve_trained";

            // FC-ABR runs a tiny MLP + certificate in JS (sub-ms), but give it
            // the advanced-class deadline (not the 150ms floor) so a GC/JIT pause
            // never truncates a certified decision into a cold fallback.
            const deadlineRuntime =
                advancedRuntime ||
                this.type === "fcabr";

            const timeoutMs =
                this.type === "pensieve_trained"
                    ? 2000                 // generous budget for the trained baseline
                    : deadlineRuntime
                        ? 420
                        : 150;

            const timeoutFallback =
                deadlineRuntime
                    ? (
                        this.lastDecision ||
                        Number(metrics.target_bitrate) ||
                        Number(metrics.bitrate) ||
                        bitrates[0]
                    )
                    : bitrates[0];

            /* =====================================
               HYBRID CONTROLLER
            ===================================== */

            if (this.controller) {

                result =
                    await Promise.race([

                        this.controller.decide(
                            metrics,
                            bitrates
                        ),

                        new Promise(resolve =>

                            setTimeout(() =>

                                resolve(
                                    timeoutFallback
                                ),

                                timeoutMs
                            )
                        )
                    ]);

            }

            /* =====================================
               SINGLE POLICY
            ===================================== */

            else if (this.policy) {

                result =
                    await Promise.race([

                        this.policy.decide(
                            metrics,
                            bitrates
                        ),

                        new Promise(resolve =>

                            setTimeout(() =>

                                resolve(
                                    timeoutFallback
                                ),

                                timeoutMs
                            )
                        )
                    ]);
            }

            /* =====================================
               VALIDATE RESULT
            ===================================== */

            result = this.validateBitrate(
                result,
                bitrates
            );

            this.lastDecision =
                result;

            this.lastDecisionTime =
                performance.now();

            return result;

        } catch (e) {

            console.error(
                "Policy runtime error:",
                e
            );

            return this.fallbackThroughput
                .decide(
                    metrics,
                    bitrates
                );

        } finally {

            this.busy = false;
        }
    }
}

/* =====================================================
   SINGLETON
===================================================== */

export const mlPolicy =
    new PolicyManager();
