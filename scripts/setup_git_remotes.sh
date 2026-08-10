#!/usr/bin/env bash
# Enforce sole remote: origin → cmelhauser/global-unified-cat-model
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
cd "$ROOT"
git remote remove origin 2>/dev/null || true
git remote add origin https://github.com/cmelhauser/global-unified-cat-model.git
git config remote.pushDefault origin
echo "origin set to https://github.com/cmelhauser/global-unified-cat-model.git"
git remote -v
