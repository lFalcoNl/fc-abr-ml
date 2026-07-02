export class WorkerRuntime {

    constructor (modelPath) {

        this.worker = new Worker("/abr/rlWorker.js", { type: "module" });

        this.ready = false;

        this.callbacks = [];

        this.worker.onmessage = (e) => {

            const { type, data } = e.data;

            if (type === "ready") {
                this.ready = true;
                return;
            }

            if (type === "result") {

                const cb = this.callbacks.shift();

                if (cb) cb(data);

            }

        };

        this.worker.postMessage({
            type: "init",
            model: modelPath
        });

    }

    run(input, shape) {

        return new Promise(resolve => {

            this.callbacks.push(resolve);

            this.worker.postMessage({
                type: "infer",
                input,
                shape
            });

        });

    }

}