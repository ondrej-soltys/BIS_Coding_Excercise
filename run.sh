#!/usr/bin/env bash
# -----------------------------------------------------------------------------
# Runner for the online-retail medallion pipeline.
#
#   ./run.sh setup       create .venv and install requirements
#   ./run.sh test        run unit tests (tests/)
#   ./run.sh explore     explore the raw CSVs (data analysis)
#   ./run.sh pipeline    build Bronze -> Silver -> Gold
#   ./run.sh analytics   run the 4 analytics queries on Gold
#   ./run.sh clean       delete data/lake (rebuildable from data/raw)
#   ./run.sh all         setup + test + pipeline + analytics (default)
#
# Requirements: Python 3.9+, Java 17 (for Spark).
# [AI-assisted] Written with help of Claude (Anthropic).
# -----------------------------------------------------------------------------
set -euo pipefail
cd "$(dirname "$0")"

PY=".venv/bin/python"
export PYTHONPATH="src${PYTHONPATH:+:$PYTHONPATH}"

setup()   { [ -x "$PY" ] || python3 -m venv .venv
            "$PY" -m pip install -q --upgrade pip
            "$PY" -m pip install -q -r requirements.txt; }
tests()   { "$PY" -m pytest -v tests; }
run()     { "$PY" src/main.py "$1"; }
clean()   { rm -rf data/lake spark-warehouse metastore_db derby.log; }

cmd="${1:-all}"
case "$cmd" in
  setup)     setup ;;
  test)      tests ;;
  explore)   run explore ;;
  pipeline)  run pipeline ;;
  analytics) run analytics ;;
  clean)     clean ;;
  all)       setup; tests; run all ;;
  *) echo "unknown command: $cmd"; sed -n '3,12p' "$0"; exit 1 ;;
esac