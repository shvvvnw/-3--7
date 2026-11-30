#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
COMMAND=${1:-help}
if [ "$#" -gt 0 ]; then shift; fi
PYTHON=${PYTHON:-python3}
case "$COMMAND" in
  assemble) exec "$PYTHON" "$ROOT/src/assembler.py" "$@" ;;
  interpret) exec "$PYTHON" "$ROOT/src/interpreter.py" "$@" ;;
  test) exec "$PYTHON" -B -m unittest discover -s "$ROOT/tests" -v ;;
  *) echo 'Usage: sh run.sh assemble|interpret|test [arguments]' ;;
esac
