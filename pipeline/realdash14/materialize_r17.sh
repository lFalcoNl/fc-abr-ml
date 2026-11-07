#!/bin/sh
# R17: fresh worker clones omit large tracked blobs (skip-worktree bit). This does NOT touch the index, the working tree or any sparse setting: each needed blob is written with
# `git cat-file -p HEAD:<path>` (git fetches a missing blob on demand) into a data dir OUTSIDE the repo (default /home/user/r17data, override RD17_DATA), then its sha256 is asserted against the pin.
# The runners export RD17_DATA afterwards; play14 reads the window npz from there (puffer6.CACHE).
#   sh pipeline/realdash14/materialize_r17.sh [extra/repo-relative/file ...]     extra files (e.g. a tier list .npz/.json) are copied by basename (existence only)
cd "$(dirname "$0")/../.." || exit 1
D=${RD17_DATA:-/home/user/r17data}
mkdir -p "$D" || { echo "MATERIALIZE FAILED: cannot create $D"; exit 1; }
PINNED='90dceff009d566006e1396e335337d4eb12023c11ce5f3b8303be5844816c9f7  datasets/puffer/windows6_rp13.npz
92b8f9d58d0869d4e765a7d7a3010842f667199ff8535e926c9383b96b3f70d9  datasets/puffer/windows6_rp13.json
b770f70e28cbc2d0f2ba5c02344dc600ce7a98bf3c6868ff879a014861ea43b3  datasets/puffer/windows6_rp9.npz
3e4699caac46ed6d2597c4e0cf3dbf331cbb0f80a21ce72d28b9199560122f0c  datasets/puffer/windows6_rp9.json
ec18663fe224ebd0ecb51e9dba29c811421b7a933f4002510dd7ae9303934f75  datasets/puffer/windows4_dev.npz
7b5815eff723aea70a8e8329376dc6c6ccf153c83d8909a6b8caa03fc70546fb  datasets/puffer/windows4_dev.json'
fetch() {      # fetch <repo path> [sha]
  f=$1; sum=${2:-}; b=$(basename "$f")
  if [ -n "$sum" ] && [ -f "$D/$b" ] && [ "$(sha256sum "$D/$b" | cut -d' ' -f1)" = "$sum" ]; then return 0; fi
  git cat-file -p "HEAD:$f" > "$D/$b.tmp" 2>/dev/null && [ -s "$D/$b.tmp" ] && mv "$D/$b.tmp" "$D/$b" || { rm -f "$D/$b.tmp"; echo "MATERIALIZE FAILED: $f is not readable from HEAD (git cat-file; is the blob reachable?)"; return 1; }
  if [ -n "$sum" ]; then got=$(sha256sum "$D/$b" | cut -d' ' -f1); [ "$got" = "$sum" ] || { echo "MATERIALIZE FAILED: $f sha256 $got != pinned $sum"; return 1; }; fi
}
echo "$PINNED" | while read -r sum f; do fetch "$f" "$sum" || exit 1; done || exit 1
for f in "$@"; do          # K2: only the pinned inputs above and the NAMED tier files of the draws may be extracted from git (R18: the four draw18 output names)
  case "$(basename "$f")" in tierS.json|tierS_windows.npz|tierG.json|tierG_windows.npz|draw18.json|draw18_windows.npz|draw18_windows.sha256|DRAW18.json) ;; *) echo "MATERIALIZE REFUSED: $f is neither a pinned input nor a named tier file (K2)"; exit 1;; esac
  fetch "$f" || exit 1
done
echo "materialize_r17: all large inputs present and verified in $D (index and working tree untouched)"
