#!/usr/bin/env bash
# Build third_party/puffer_shim/build/puffer_adapter (TTP on unless PUFFER_TTP=OFF). Prints the selftest.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
ttp="${PUFFER_TTP:-ON}"
torch_dir="$(python3 -c 'import torch,os;print(os.path.dirname(torch.__file__))')"
cmake -S "$here" -B "$here/build" -DPUFFER_TTP="$ttp" -DTORCH_DIR="$torch_dir" >/dev/null
nice -n 19 cmake --build "$here/build" -j2
"$here/build/puffer_adapter" --selftest "$here/../puffer-models/puffer-ttp/bbr-20220115-1"
