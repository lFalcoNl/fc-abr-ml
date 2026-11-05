#!/bin/sh
# After runner_setup.sh: materialise W6's fcabr network weights (npz are not in git) from the training checkpoints and verify they are the pinned bytes.
set -e
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")/../.."
cp pipeline/r14/fcabr/fcabr/models/PROVENANCE.json /tmp/fcabr_PROV.json
LADDER14_BASE=$PWD python3 -I pipeline/r14/fcabr/tools/export_models.py > /tmp/fcabr_export.log 2>&1
cmp pipeline/r14/fcabr/fcabr/models/PROVENANCE.json /tmp/fcabr_PROV.json || { echo "fcabr weights differ from PROVENANCE: FATAL"; exit 1; }
git diff --quiet -- pipeline/r14/fcabr/fcabr/models/PROVENANCE.json
echo "fcabr weights OK"
