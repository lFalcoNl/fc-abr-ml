#!/bin/bash
# Re-download the 2026-10-03 expansion datasets byte-identically, then verify them.
# Raw logs are gitignored (*.log, *.zip); MANIFEST.sha256 is the committed record of exactly
# which bytes the expanded split was built from. Run from datasets/real_traces/.
set -euo pipefail
cd "$(dirname "$0")"

# Some dataset hosts serve their TLS certificate without the intermediate, which curl cannot
# complete on its own (exit 60). Then fetch the intermediate named in the leaf certificate's
# Authority Information Access field and verify against the system roots plus that
# intermediate. Verification stays on; the sha256 check below is the final gate either way.
BUNDLES=$(mktemp -d)
trap 'rm -rf "$BUNDLES"' EXIT
SYS_CA=/etc/ssl/certs/ca-certificates.crt
bundle_for() {
  local host=$1 out="$BUNDLES/$1.pem" leaf aia
  if [ ! -s "$out" ]; then
    leaf=$(openssl s_client -connect "$host:443" -servername "$host" </dev/null 2>/dev/null | openssl x509)
    aia=$(openssl x509 -noout -ext authorityInfoAccess <<<"$leaf" | sed -n 's/.*CA Issuers - URI:\(.*\)/\1/p' | head -1)
    curl -sSL --fail --retry 3 -o "$BUNDLES/$host.int" "$aia"
    { cat "$SYS_CA"
      openssl x509 -inform DER -in "$BUNDLES/$host.int" 2>/dev/null || openssl x509 -in "$BUNDLES/$host.int"
    } > "$out"
  fi
  echo "$out"
}
get() {  # get <url> <file>
  local url=$1 file=$2 rc=0 host
  curl -sSL --fail --retry 3 -o "$file" "$url" || rc=$?
  if [ "$rc" = 60 ]; then
    host=$(sed -E 's#^https://([^/]+)/.*#\1#' <<<"$url")
    curl -sSL --fail --retry 3 --cacert "$(bundle_for "$host")" -o "$file" "$url"
  elif [ "$rc" != 0 ]; then
    return "$rc"
  fi
}

# Norway/Telenor 3G-HSDPA, complete release (Simula; free access, citation requested). The file list is
# MANIFEST.sha256 itself, so exactly the committed bytes are fetched.
BASE=https://datasets.simula.no/downloads/hsdpa-tcp-logs
grep '  norway_hsdpa_full/' MANIFEST.sha256 | while read -r sha path; do
  mkdir -p "$(dirname "$path")"
  [ -s "$path" ] || get "$BASE/${path#norway_hsdpa_full/}" "$path"
done

# Irish 5G production dataset (UCC; GPL-3.0 repository)
mkdir -p ireland_5g
[ -s ireland_5g/5G-production-dataset.zip ] || \
  get https://github.com/uccmisl/5Gdataset/raw/master/5G-production-dataset.zip ireland_5g/5G-production-dataset.zip

grep -E '  (norway_hsdpa_full/|ireland_5g/)' MANIFEST.sha256 | sha256sum -c -
