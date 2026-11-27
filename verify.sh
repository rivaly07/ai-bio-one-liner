#!/bin/sh
# Verify the entry artifact: run main.py into a temp file and check the gate.
# Usage: ./verify.sh [out-path]
set -eu

OUT="${1:-$(mktemp -t entry.XXXXXX)}"
rm -f "$OUT"

python3 "$(dirname "$0")/main.py" --out "$OUT"

python3 - "$OUT" <<'PY'
import sys

path = sys.argv[1]
data = open(path, "rb").read()
text = data.decode("utf-8")  # must be UTF-8 text
lines = text.split("\n")

if lines and lines[-1] == "":
    lines = lines[:-1]  # the one trailing newline main.py writes

failures = []
if len(lines) != 1:
    failures.append("expected exactly 1 line, found %d" % len(lines))
if lines:
    line = lines[0]
    if not line.strip():
        failures.append("the line is only white space")
    if not 1 <= len(line) <= 180:
        failures.append("the line is %d chars, outside 1-180" % len(line))
    if line != line.rstrip():
        failures.append("the line has trailing white space")
    if not line.isascii():
        failures.append("the line has non-ASCII characters")
    print("line: %s" % line)
    print("chars: %d" % len(line))

if failures:
    for f in failures:
        print("FAIL: %s" % f, file=sys.stderr)
    sys.exit(1)

print("OK: one line, 1-180 chars")
PY
