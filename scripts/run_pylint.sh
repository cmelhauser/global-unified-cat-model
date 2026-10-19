#!/usr/bin/env bash
# Pylint for the whole repository; it must score 10.00/10. The configuration is
# [tool.pylint] in pyproject.toml. The quality gate and CI both call this script,
# so they cannot drift apart.
#
#   PYLINT_PYTHON=/path/to/python scripts/run_pylint.sh   (default: python3)
#
# Source is linted with the full configuration. Tests also turn off the checks
# that fight pytest idiom: fixtures used only for their side effect, comparisons
# that deliberately spell out `== []` or `type(x) is ...`, imports inside a test,
# and near-identical fixtures across files.
set -euo pipefail

cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
PYLINT=("${PYLINT_PYTHON:-python3}" -m pylint --jobs=0 --fail-under=10)

"${PYLINT[@]}" run_pipeline.py scripts aws/run_pipeline_aws.py aws/gucm_aws
"${PYLINT[@]}" tests aws/tests \
  --disable=unused-argument,unbalanced-tuple-unpacking,use-implicit-booleaness-not-comparison,nan-comparison,unidiomatic-typecheck,import-outside-toplevel,duplicate-code
