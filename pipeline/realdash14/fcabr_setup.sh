#!/bin/sh
# After runner_setup.sh: the ML arm (W6 fcabr, frozen R15 config) must verify against its committed manifest. The weights (npz) are NOT regenerated here: W6 commits them (hash-pinned);
# a worker whose tree differs stops here.
set -e
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")/../.."
. pipeline/realdash14/ml_env.sh
NAME=$(basename "$RD14_FCABR_CONFIG" .json)
python3 -I pipeline/r14/fcabr/tools/freeze.py "$NAME" --check | grep -q "FROZEN OK" || { echo "fcabr tree differs from the frozen manifest of $NAME: FATAL"; exit 1; }
echo "fcabr weights OK ($NAME)"
