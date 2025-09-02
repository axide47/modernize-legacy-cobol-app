#!/usr/bin/env bash
set -eu

# Compare generated expected outputs (COBOL) with actual outputs produced by a
# Python implementation. This script expects the Python runner to write outputs
# into perso/cli_python_actual/<TC>.actual.txt

ROOT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
EXPECTED_DIR="$ROOT_DIR/tests/cli_expected"
ACTUAL_DIR="$ROOT_DIR/tests/cli_python_actual"

if [ ! -d "$EXPECTED_DIR" ]; then
  echo "Expected dir missing: $EXPECTED_DIR" >&2
  exit 2
fi

mkdir -p "$ACTUAL_DIR"

for f in "$EXPECTED_DIR"/*.expected.txt; do
  name=$(basename "$f" .expected.txt)
  if [ ! -f "$ACTUAL_DIR/${name}.actual.txt" ]; then
    echo "Missing actual output for $name: $ACTUAL_DIR/${name}.actual.txt"
    continue
  fi
  echo "Comparing $name"
  if diff -u "$f" "$ACTUAL_DIR/${name}.actual.txt" >/dev/null; then
    echo "  OK"
  else
    echo "  DIFF for $name"
    diff -u "$f" "$ACTUAL_DIR/${name}.actual.txt" || true
  fi
done
