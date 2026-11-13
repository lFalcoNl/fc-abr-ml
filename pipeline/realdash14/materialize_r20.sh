#!/bin/sh
# R20: materialize_r19.sh for the draw20 outputs (and, for the local self-test only, the already-used draw19 files). Each blob is written with
# `git cat-file -p HEAD:<path>` into a data dir OUTSIDE the repo (default /home/user/r17data, override RD17_DATA); index and working tree untouched.
#   sh pipeline/realdash14/materialize_r20.sh pipeline/r20/draw/draw20.json pipeline/r20/draw/draw20_windows.npz pipeline/r20/draw/draw20_windows.sha256 pipeline/r20/draw/DRAW20.json
cd "$(dirname "$0")/../.." || exit 1
D=${RD17_DATA:-/home/user/r17data}
mkdir -p "$D" || { echo "MATERIALIZE FAILED: cannot create $D"; exit 1; }
for f in "$@"; do
  b=$(basename "$f")
  case "$b" in draw20.json|draw20_windows.npz|draw20_windows.sha256|DRAW20.json|draw19.json|draw19_windows.npz|draw19_windows.sha256|DRAW19.json) ;; *) echo "MATERIALIZE REFUSED: $f is not a draw20 (or draw19 self-test) file"; exit 1;; esac
  git cat-file -p "HEAD:$f" > "$D/$b.tmp" 2>/dev/null && [ -s "$D/$b.tmp" ] && mv "$D/$b.tmp" "$D/$b" || { rm -f "$D/$b.tmp"; echo "MATERIALIZE FAILED: $f is not readable from HEAD"; exit 1; }
done
echo "materialize_r20: inputs present in $D"
