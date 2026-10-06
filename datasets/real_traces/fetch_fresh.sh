#!/bin/bash
# The FRESH final-test dataset of RC-ABR v3: the Irish 4G LTE dataset of Raca, Quinlan, Zahran and
# Sreenan (ACM MMSys 2018, doi:10.1145/3204949.3208123), Zenodo record 1219679, CC BY 4.0.
# No model, controller or calibration of v1 or v2 has seen it. The zip is gitignored; its sha256 is
# recorded by the first CI inspection in abr_v2/evidence/real10/v3/fresh/ and checked by every later run.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p ireland_4g
[ -s ireland_4g/LTE_Dataset.zip ] || \
  curl -sSL --fail --retry 3 -o ireland_4g/LTE_Dataset.zip "https://zenodo.org/records/1219679/files/LTE_Dataset.zip?download=1"
sha256sum ireland_4g/LTE_Dataset.zip
