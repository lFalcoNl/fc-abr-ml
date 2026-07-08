#!/bin/bash
# Leakage-free dataset rebuild + retrain + auto-deploy.
# Usage:  ./run_pipeline.sh        (foreground, shows progress)
#    or:  nohup ./run_pipeline.sh > /tmp/pipeline.log 2>&1 &   (background)
set -e
cd "$(dirname "$0")"

export RESULTS_DIRS=../backend/teacher_results
export USE_RETROSPECTIVE_LABELS=1
export RETROSPECTIVE_BLEND=0.80

echo "=== [1/2] Dataset rebuild ==="
.venv-ml/bin/python3 ml/dataset_builder.py

echo "=== [2/2] Train + deploy ==="
.venv-ml/bin/python3 ml/train_models.py

echo "=== PIPELINE DONE ==="
