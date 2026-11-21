# FC-ABR v2 developer tasks. Uses the project ML venv; override with `make PY=/path/to/python`.
PY ?= ../.venv-ml/bin/python3
ART ?= artifacts/run
DURATION ?= 240
EPOCHS ?= 0            # 0 = TrainConfig default (60)
export OMP_NUM_THREADS ?= 6
export PYTHONPATH := src

.PHONY: help install lint type test check build-data train export eval pipeline clean

help:            ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN{FS=":.*?## "}{printf "  %-12s %s\n",$$1,$$2}'

install:         ## Editable install with dev extras
	$(PY) -m pip install -e ".[dev]"

lint:            ## ruff (src + tests)
	$(PY) -m ruff check src tests

type:            ## mypy --strict on src
	$(PY) -m mypy src

test:            ## unit tests (single-threaded: torch LSTM is flaky under thread oversubscription)
	OMP_NUM_THREADS=1 $(PY) -m pytest tests/unit -q -p no:warnings

check: lint type test  ## the full gate: lint + type + test

build-data:      ## build train/val imitation datasets -> $(ART)
	$(PY) -m abr.cli --artifacts $(ART) --trace-duration $(DURATION) build-data

train:           ## imitation-train + val selection -> $(ART)/model.pt
	$(PY) -m abr.cli --artifacts $(ART) --trace-duration $(DURATION) --epochs $(EPOCHS) train

export:          ## ONNX + serve contract, gated by parity -> $(ART)
	$(PY) -m abr.cli --artifacts $(ART) export

eval:            ## held-out roster eval -> $(ART)/report.txt
	$(PY) -m abr.cli --artifacts $(ART) --trace-duration $(DURATION) eval

pipeline:        ## build-data -> train -> export -> eval, end to end
	$(PY) -m abr.cli --artifacts $(ART) --trace-duration $(DURATION) --epochs $(EPOCHS) pipeline

clean:           ## remove generated artifacts and caches
	rm -rf artifacts .pytest_cache .mypy_cache .ruff_cache
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
