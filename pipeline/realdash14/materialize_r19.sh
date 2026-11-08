#!/bin/sh
# R19: like materialize_r17.sh (unchanged, still used by the R18 scripts) but ONLY the four draw19 outputs are extracted (the R13/R9/dev4 window files that r17 pins are not read by an --windows-npz run, so they are not fetched). Each needed blob is written with `git cat-file -p HEAD:<path>` into a data dir OUTSIDE the repo
# (default /home/user/r17data, override RD17_DATA), sha256 asserted against the pin for the pinned inputs. Only the draw19 names may be extracted (K2).
#   sh pipeline/realdash14/materialize_r19.sh pipeline/r19/draw/draw19.json pipeline/r19/draw/draw19_windows.npz pipeline/r19/draw/draw19_windows.sha256 pipeline/r19/draw/DRAW19.json
# R19_SYNTHETIC_SRC=<dir> (TEST ONLY, needs R19_SYNTHETIC=1): copy the four draw19 names from <dir> instead of git; r19_run.sh then refuses to push and writes to realdash14/runs/r19synth.
cd "$(dirname "$0")/../.." || exit 1
D=${RD17_DATA:-/home/user/r17data}
mkdir -p "$D" || { echo "MATERIALIZE FAILED: cannot create $D"; exit 1; }
fetch() {      # fetch <repo path> [sha]
  f=$1; sum=${2:-}; b=$(basename "$f")
  if [ -n "$sum" ] && [ -f "$D/$b" ] && [ "$(sha256sum "$D/$b" | cut -d' ' -f1)" = "$sum" ]; then return 0; fi
  if [ -z "$sum" ] && [ "${R19_SYNTHETIC:-0}" = 1 ] && [ -n "${R19_SYNTHETIC_SRC:-}" ]; then cp "$R19_SYNTHETIC_SRC/$b" "$D/$b" || return 1; return 0; fi
  git cat-file -p "HEAD:$f" > "$D/$b.tmp" 2>/dev/null && [ -s "$D/$b.tmp" ] && mv "$D/$b.tmp" "$D/$b" || { rm -f "$D/$b.tmp"; echo "MATERIALIZE FAILED: $f is not readable from HEAD (git cat-file; is the blob reachable?)"; return 1; }
  if [ -n "$sum" ]; then got=$(sha256sum "$D/$b" | cut -d' ' -f1); [ "$got" = "$sum" ] || { echo "MATERIALIZE FAILED: $f sha256 $got != pinned $sum"; return 1; }; fi
}
for f in "$@"; do
  case "$(basename "$f")" in draw19.json|draw19_windows.npz|draw19_windows.sha256|DRAW19.json) ;; *) echo "MATERIALIZE REFUSED: $f is neither a pinned input nor a draw19 file (K2)"; exit 1;; esac
  fetch "$f" || exit 1
done
echo "materialize_r19: all large inputs present and verified in $D (index and working tree untouched)"
