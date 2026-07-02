importScripts(
    "https://cdn.jsdelivr.net/npm/onnxruntime-web/dist/ort.min.js"
);

let session = null;

let inputName = null;

let outputName = null;

self.onmessage = async (e) => {

    const { type, model, input, shape } = e.data;

    if (type === "init") {

        session = await ort.InferenceSession.create(model, {
            executionProviders: ["wasm"],
            graphOptimizationLevel: "all"
        });

        inputName = session.inputNames[0];

        outputName = session.outputNames[0];

        self.postMessage({ type: "ready" });

    }

    if (type === "infer") {

        const tensor = new ort.Tensor(
            "float32",
            new Float32Array(input),
            shape
        );

        const feeds = {};
        feeds[inputName] = tensor;

        const results = await session.run(feeds);

        const output = Array.from(results[outputName].data);

        self.postMessage({
            type: "result",
            data: output
        });

    }

};