#!/bin/bash
# Re-download the 2026-10-03 expansion datasets byte-identically, then verify them.
# Raw logs are gitignored (*.log, *.zip); MANIFEST.sha256 is the committed record of exactly
# which bytes the expanded split was built from. Run from datasets/real_traces/.
set -euo pipefail
cd "$(dirname "$0")"

# Norway/Telenor 3G-HSDPA, complete release (Simula; free access, citation requested)
BASE=https://datasets.simula.no/downloads/hsdpa-tcp-logs
for r in bus.ljansbakken-oslo metro.kalbakken-jernbanetorget tram.ljabru-jernbanetorget \
         tram.jernbanetorget-ljabru tram.jernbanetorget-universitetssykehuset ferry.nesoddtangen-oslo \
         car.aarnes-elverum car.oslo-grimstad car.snaroya-smestad train.oslo-vestby train.vestby-oslo; do
  mkdir -p "norway_hsdpa_full/$r"
  for f in $(curl -sL "$BASE/$r/" | grep -oE 'href="[^"?/]+\.log"' | cut -d'"' -f2); do
    [ -s "norway_hsdpa_full/$r/$f" ] || curl -sL --fail -o "norway_hsdpa_full/$r/$f" "$BASE/$r/$f"
  done
done

# Irish 5G production dataset (UCC; GPL-3.0 repository)
mkdir -p ireland_5g
[ -s ireland_5g/5G-production-dataset.zip ] || \
  curl -sL --fail -o ireland_5g/5G-production-dataset.zip \
  https://github.com/uccmisl/5Gdataset/raw/master/5G-production-dataset.zip

shasum -a 256 -c MANIFEST.sha256
