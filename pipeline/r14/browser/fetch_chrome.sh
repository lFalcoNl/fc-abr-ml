#!/bin/sh
# R14 browser pin (owner-approved 2026-11-03 23:05Z): Google Chrome for Testing 141.0.7390.37 linux64.
# Chosen because open-source Chromium builds lack H.264 (avc1); real viewers' Chrome plays it.
# Verified on the coordinator: MediaSource.isTypeSupported avc1.640028 = true, vp9 = true.
set -e
OUT=${OUT:-/home/user/chrome-cft}
URL=https://storage.googleapis.com/chrome-for-testing-public/141.0.7390.37/linux64/chrome-linux64.zip
SHA=128b0505afabfa89660842aa0a33a1bd5949244a7027f8b44d1d2fd8f23d7669
[ -x "$OUT/chrome-linux64/chrome" ] && { echo "chrome ok $OUT/chrome-linux64/chrome"; exit 0; }
mkdir -p "$OUT"; curl -sSL -o "$OUT/chrome.zip" "$URL"
echo "$SHA  $OUT/chrome.zip" | sha256sum -c - >/dev/null || { echo "SHA MISMATCH"; rm -f "$OUT/chrome.zip"; exit 1; }
python3 -I -c "import zipfile,sys;zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])" "$OUT/chrome.zip" "$OUT"
rm -f "$OUT/chrome.zip"; chmod +x "$OUT/chrome-linux64/chrome" "$OUT/chrome-linux64/chrome_crashpad_handler" 2>/dev/null || true
echo "chrome ok $OUT/chrome-linux64/chrome"
