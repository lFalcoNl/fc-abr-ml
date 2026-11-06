#!/usr/bin/env bash
# Fresh-clone CI for fcabr: clone the branch (fcabr + main's scorer only), verify the frozen R15 manifest and run the
# lint, type and test suite exactly as a new checkout sees it (no exported weights, no experimental stack).
#
#     tools/fresh_clone_check.sh [BRANCH] [REMOTE]        (default: claude/r14-w6, this checkout's origin)
set -euo pipefail
BRANCH=${1:-claude/r14-w6}
REMOTE=${2:-$(git -C "$(dirname "$0")" remote get-url origin)}
FROZEN=srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch
DIR=$(mktemp -d)
trap 'rm -rf "$DIR"' EXIT
git clone -q --filter=blob:none --no-checkout --branch "$BRANCH" --single-branch "$REMOTE" "$DIR/repo"
cd "$DIR/repo"
git sparse-checkout set pipeline/r14/fcabr pipeline/r14/w4 >/dev/null
git checkout -q "$BRANCH"
echo "commit $(git rev-parse --short HEAD)"
cd pipeline/r14/fcabr
python3 -I tools/freeze.py "$FROZEN" --check
ruff check -q . && black --check -q . && mypy fcabr >/dev/null && echo "lint OK"
env -u R15_SELNPZ -u FCABR_W3 python3 -m pytest -q -p no:cacheprovider -m "not experimental" | tail -1
