#!/bin/bash
# Fetch the sealed test data (Lumos5G Verizon 4G/5G traces, SIGCOMM'21 artifact) at the pinned commit.
# Only sealed_eval.py and build_splits.py (bandwidth-only scenario rule, run once) read these files.
set -euo pipefail
cd "$(dirname "$0")/.."
DEST=datasets/real_traces/lumos5g_artifact
COMMIT=35aaf2857550c7f4c736fe9b01e894253a777e4e
if [ ! -d "$DEST/.git" ]; then
  mkdir -p "$DEST"
  git -C "$DEST" init -q
  git -C "$DEST" remote add origin https://github.com/SIGCOMM21-5G/artifact
  git -C "$DEST" config core.sparseCheckout true
  echo "Video-Streaming/Network-Traces/Lumous5G/" > "$DEST/.git/info/sparse-checkout"
fi
GIT_LFS_SKIP_SMUDGE=1 git -C "$DEST" fetch -q --depth 1 origin "$COMMIT"
git -C "$DEST" checkout -q "$COMMIT"
echo "test data at $DEST ($(git -C "$DEST" rev-parse HEAD))"
