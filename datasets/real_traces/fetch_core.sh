#!/bin/bash
# Re-download the two core datasets (Norway 3G eval logs in mobile_3g_fade/ and the Belgium 4G
# release) byte-identically, then verify them against MANIFEST.sha256. These are what
# abr.data.real_traces.DATASETS loads; the raw files are gitignored, so CI fetches them here.
# Each mobile_3g_fade log is the byte-identical member of the full Simula release that has the
# same sha256 in MANIFEST.sha256. Run from anywhere.
set -euo pipefail
cd "$(dirname "$0")"

BASE=https://datasets.simula.no/downloads/hsdpa-tcp-logs
grep '  mobile_3g_fade/' MANIFEST.sha256 | while read -r sha path; do
  src=$(grep "^$sha  norway_hsdpa_full/" MANIFEST.sha256 | head -1 | awk '{print $2}')
  src=${src#norway_hsdpa_full/}
  mkdir -p "$(dirname "$path")"
  [ -s "$path" ] || curl -sSL --fail --retry 3 -o "$path" "$BASE/$src"
done

mkdir -p mobile_4g_lte
[ -s mobile_4g_lte/logs_all.zip ] || \
  curl -sSL --fail --retry 3 -o mobile_4g_lte/logs_all.zip \
  https://users.ugent.be/~jvdrhoof/dataset-4g/logs/logs_all.zip

grep -E '  (mobile_3g_fade/|mobile_4g_lte/)' MANIFEST.sha256 | sha256sum -c -
