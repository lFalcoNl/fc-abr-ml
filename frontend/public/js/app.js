import { mlPolicy }
    from '../abr/ml.js';

import { traceReplay }
    from './network/traceReplay.js';

import { startPlayback }
    from './player/player.js';

import { startTelemetry }
    from './player/telemetry.js';

import {
    state,
    resetState
}
    from './core/state.js';

const startBtn =
    document.getElementById(
        'startBtn'
    );

const algorithmSelect =
    document.getElementById(
        'algorithmSelect'
    );

/* =====================================================
   LOAD DEFAULT TRACE
===================================================== */

async function loadDefaultTrace() {

    try {

        const res =
            await fetch(
                '/api/defaultTrace',
                {
                    cache: 'no-store'
                }
            );

        if (!res.ok) {

            throw new Error(
                `Trace HTTP ${res.status}`
            );
        }

        const trace =
            await res.json();

        traceReplay.load(trace);

        window.traceReplay =
            traceReplay;

        window.isAppReady =
            true;

        console.log(
            '✅ Deterministic trace loaded'
        );

    } catch (err) {

        console.error(
            '❌ Failed loading trace:',
            err
        );

        window.isAppReady =
            false;
    }
}

window.loadDeterministicTrace = (trace) => {

    traceReplay.load(trace);

    window.traceReplay =
        traceReplay;

    window.isAppReady =
        true;
};

/* =====================================================
   START EXPERIMENT
===================================================== */

async function startExperiment() {

    resetState();

    mlPolicy.reset();

    const runnerConfig =
        window.__EXPERIMENT_CONFIG__ || {};

    state.sessionId =
        runnerConfig.experiment_id ||
        (
            'manual_run_' +
            Date.now()
        );

    try {

        const res =
            await fetch(
                '/api/experiment/start',
                {

                    method: 'POST',

                    headers: {
                        'Content-Type':
                            'application/json'
                    },

                    body: JSON.stringify({

                        experiment_id:
                            state.sessionId
                    })
                }
            );

        if (!res.ok) {

            throw new Error(
                'Experiment start failed'
            );
        }

    } catch (err) {

        console.error(
            '❌ Failed to start experiment:',
            err
        );

        return;
    }

    const success =
        await mlPolicy.init(
            algorithmSelect.value
        );

    if (!success) {

        console.error(
            '❌ Policy initialization failed'
        );

        return;
    }

    if (!traceReplay.loaded()) {

        console.error(
            '❌ Cannot start stream: deterministic trace is not loaded'
        );

        return;
    }

    traceReplay.restart();

    startPlayback();

    startTelemetry();

    console.log(
        '🚀 Streaming started'
    );
}

/* =====================================================
   EVENTS
===================================================== */

startBtn.addEventListener(
    'click',
    async () => {

        startBtn.disabled = true;

        try {

            await startExperiment();

        } finally {

            setTimeout(() => {

                startBtn.disabled = false;

            }, 2000);
        }
    }
);

/* =====================================================
   INIT
===================================================== */

const params =
    new URLSearchParams(window.location.search);

if (params.get('auto') === '1') {

    window.isAppReady =
        true;

} else {

    loadDefaultTrace();
}
