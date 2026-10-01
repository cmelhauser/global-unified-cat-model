#!/usr/bin/env bash
# Enforce sole remote: origin → cmelhauser/global-unified-cat-model
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: scripts/setup_git_remotes.sh [-h|--help]

Replaces the origin remote with https://github.com/cmelhauser/global-unified-cat-model.git
and sets remote.pushDefault to origin. Other remotes are left untouched; the
project uses origin only (see docs/GIT_REMOTES.md).
USAGE
}

case "${1:-}" in
  "") ;;
  -h|--help) usage; exit 0 ;;
  *) echo "ERROR: unexpected argument: $1" >&2; usage >&2; exit 2 ;;
esac
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
git remote remove origin 2>/dev/null || true
git remote add origin https://github.com/cmelhauser/global-unified-cat-model.git
git config remote.pushDefault origin
echo "origin set to https://github.com/cmelhauser/global-unified-cat-model.git"
git remote -v
