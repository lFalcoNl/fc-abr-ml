#!/bin/bash
# Re-download the two core datasets (Norway 3G eval logs in mobile_3g_fade/ and the Belgium 4G
# release) byte-identically, then verify them against MANIFEST.sha256. These are what
# abr.data.real_traces.DATASETS loads; the raw files are gitignored, so CI fetches them here.
# Each mobile_3g_fade log is the byte-identical member of the full Simula release that has the
# same sha256 in MANIFEST.sha256. Run from anywhere.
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

BASE=https://datasets.simula.no/downloads/hsdpa-tcp-logs
grep '  mobile_3g_fade/' MANIFEST.sha256 | while read -r sha path; do
  src=$(grep "^$sha  norway_hsdpa_full/" MANIFEST.sha256 | head -1 | awk '{print $2}')
  src=${src#norway_hsdpa_full/}
  mkdir -p "$(dirname "$path")"
  [ -s "$path" ] || get "$BASE/$src" "$path"
done

mkdir -p mobile_4g_lte
[ -s mobile_4g_lte/logs_all.zip ] || \
  get https://users.ugent.be/~jvdrhoof/dataset-4g/logs/logs_all.zip mobile_4g_lte/logs_all.zip

grep -E '  (mobile_3g_fade/|mobile_4g_lte/)' MANIFEST.sha256 | sha256sum -c -
