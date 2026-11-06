#!/bin/sh
# R17: fresh worker containers are cloned with a blob size limit, so large tracked inputs are absent from the working tree. This fetches exactly the large tracked inputs the screen, Step 0 and the confirmation read
# (git checkout HEAD -- <files>), then asserts that each exists and matches its pinned sha256. Extra repo-relative files (e.g. a tier list prefix .npz) may be given as arguments (checked for existence only).
#   sh pipeline/realdash14/materialize_r17.sh [extra/file ...]        exits 1 with a clear message if anything is missing or differs
cd "$(dirname "$0")/../.." || exit 1
PINNED='90dceff009d566006e1396e335337d4eb12023c11ce5f3b8303be5844816c9f7  datasets/puffer/windows6_rp13.npz
92b8f9d58d0869d4e765a7d7a3010842f667199ff8535e926c9383b96b3f70d9  datasets/puffer/windows6_rp13.json
b770f70e28cbc2d0f2ba5c02344dc600ce7a98bf3c6868ff879a014861ea43b3  datasets/puffer/windows6_rp9.npz
3e4699caac46ed6d2597c4e0cf3dbf331cbb0f80a21ce72d28b9199560122f0c  datasets/puffer/windows6_rp9.json
ec18663fe224ebd0ecb51e9dba29c811421b7a933f4002510dd7ae9303934f75  datasets/puffer/windows4_dev.npz
7b5815eff723aea70a8e8329376dc6c6ccf153c83d8909a6b8caa03fc70546fb  datasets/puffer/windows4_dev.json'
FILES=$(echo "$PINNED" | awk '{print $2}')
# the session clone may be SPARSE (skip-worktree for big files): add the exact inputs to the sparse set first (non-destructive), then check them out
if git sparse-checkout list >/dev/null 2>&1; then
  if [ "$(git config --get core.sparseCheckoutCone)" = "true" ]; then
    DIRS=$(for f in $FILES "$@"; do dirname "$f"; done | sort -u)
    git sparse-checkout add $DIRS 2>/dev/null || true
  else
    PATS=$(for f in $FILES "$@"; do echo "/$f"; done)
    git sparse-checkout add $PATS 2>/dev/null || { printf '%s\n' $PATS | git sparse-checkout add --stdin 2>/dev/null || true; }
  fi
  git sparse-checkout reapply 2>/dev/null || true
fi
# fresh session clones are NOT sparse: big files just carry the skip-worktree bit in the index (git ls-files -t shows S) and `git checkout HEAD -- f` fails until it is cleared
for f in $FILES "$@"; do
  if git ls-files -t -- "$f" 2>/dev/null | grep -q '^S'; then git update-index --no-skip-worktree -- "$f" 2>/dev/null || true; fi
  [ -f "$f" ] || git checkout HEAD -- "$f" 2>/dev/null || true
done
bad=0
echo "$PINNED" | while read -r sum f; do
  [ -f "$f" ] || { echo "MATERIALIZE FAILED: $f is missing (git checkout HEAD -- $f failed: is the blob reachable?)"; exit 1; }
  got=$(sha256sum "$f" | cut -d' ' -f1)
  [ "$got" = "$sum" ] || { echo "MATERIALIZE FAILED: $f sha256 $got != pinned $sum"; exit 1; }
done || exit 1
for f in "$@"; do [ -f "$f" ] || { echo "MATERIALIZE FAILED: extra input $f is missing"; exit 1; }; done
echo "materialize_r17: all large inputs present and verified"
