#!/usr/bin/env bash
# Mandatory repository quality gate — validation surface matches CI
# (.github/workflows/tests.yml: Python 3.12 runs the static checks and the
# coverage gates; Python 3.10 runs the same tests without coverage).
# Run before every git commit. Writes .git/quality-gate.stamp on success.
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage: scripts/quality_gate.sh [-h|--help]

Runs the 8-step repository quality gate that mirrors CI: policy consistency,
compileall, Ruff lint and format, mypy, both 100% statement+branch coverage
suites, and both dry runs. On success it writes .git/quality-gate.stamp; a
later run with an unchanged tree skips the checks.

Environment:
  QUALITY_GATE_FORCE=1  re-run every check even when the stamp is current
USAGE
}

case "${1:-}" in
  "") ;;
  -h|--help) usage; exit 0 ;;
  *) echo "ERROR: unexpected argument: $1" >&2; usage >&2; exit 2 ;;
esac

ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
cd "$ROOT"

# Interpreter order: an active conda/micromamba environment (the documented
# locked setup in docs/ENVIRONMENT_LOCK.md), then a repository .venv, then the
# first python3 on PATH.
if [[ -n "${CONDA_PREFIX:-}" && -x "$CONDA_PREFIX/bin/python" ]]; then
  PYTHON="$CONDA_PREFIX/bin/python"
elif [[ -x "$ROOT/.venv/bin/python" ]]; then
  PYTHON="$ROOT/.venv/bin/python"
elif command -v python3 >/dev/null 2>&1; then
  PYTHON="$(command -v python3)"
else
  echo "ERROR: no Python interpreter found (conda env, .venv/bin/python, or python3)" >&2
  exit 1
fi
echo "Using Python: $PYTHON"

stamp_payload() {
  git ls-files -co --exclude-standard -z | sort -z | while IFS= read -r -d '' f; do
    if [[ -f "$f" || -L "$f" ]]; then
      shasum -a 256 -- "$f"
    fi
  done
}

current_stamp() {
  stamp_payload | shasum -a 256 | awk '{print $1}'
}

STAMP_FILE="$ROOT/.git/quality-gate.stamp"
if [[ "${QUALITY_GATE_FORCE:-}" != "1" && -f "$STAMP_FILE" ]]; then
  expected="$(tr -d '[:space:]' < "$STAMP_FILE")"
  actual="$(current_stamp)"
  if [[ "$expected" == "$actual" ]]; then
    echo "Quality gate stamp is current — skipping full re-run."
    echo "Set QUALITY_GATE_FORCE=1 to force a full re-run."
    exit 0
  fi
fi

echo "════════════════════════════════════════════════════════════"
echo " Quality gate (mirrors CI) — policy, lint, types, coverage, dry-run"
echo "════════════════════════════════════════════════════════════"

echo ""
echo "[1/8] Policy / documentation consistency"
"$PYTHON" scripts/check_policy_consistency.py

echo ""
echo "[2/8] Syntax check (compileall)"
"$PYTHON" -m compileall -q run_pipeline.py scripts aws/run_pipeline_aws.py aws/gucm_aws

echo ""
echo "[3/8] Ruff lint and format"
"$PYTHON" -m ruff check .
"$PYTHON" -m ruff format --check .

echo ""
echo "[4/8] Static type check (mypy)"
"$PYTHON" -m mypy run_pipeline.py scripts aws/run_pipeline_aws.py aws/gucm_aws

echo ""
echo "[5/8] Unit tests + 100% coverage (scripts + run_pipeline)"
OPENBLAS_NUM_THREADS=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  "$PYTHON" -m pytest -q tests -p pytest_cov \
  -m "not integration and not regression and not slow" \
  --cov=scripts --cov=run_pipeline \
  --cov-report=term-missing:skip-covered \
  --cov-fail-under=100

echo ""
echo "[6/8] AWS adapter tests + 100% coverage"
PYTHONPATH=aws OPENBLAS_NUM_THREADS=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  "$PYTHON" -m pytest -q aws/tests -m 'not localstack' \
  -p pytest_cov \
  --cov=gucm_aws --cov=run_pipeline_aws \
  --cov-report=term-missing:skip-covered \
  --cov-fail-under=100

echo ""
echo "[7/8] Pipeline dry-run"
"$PYTHON" run_pipeline.py --dry-run

echo ""
echo "[8/8] AWS adapter dry-run"
PYTHONPATH=aws "$PYTHON" aws/run_pipeline_aws.py --dry-run

current_stamp > "$STAMP_FILE"
echo ""
echo "Quality gate PASSED — stamp written to .git/quality-gate.stamp"
