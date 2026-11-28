#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
cd "$root"
python3 -B verification/check.py
tmpdir=$(mktemp -d)
trap 'rm -rf "$tmpdir"' EXIT
python3 -B verification/thresholds.py > "$tmpdir/thresholds.txt"
awk '{print $1,$2,$3}' "$tmpdir/thresholds.txt" > "$tmpdir/actual.txt"
awk '{print $1,$2,$3}' receipts/thresholds.txt > "$tmpdir/expected.txt"
diff -u "$tmpdir/expected.txt" "$tmpdir/actual.txt"
echo 431712278365 > "$tmpdir/altered.txt"
if python3 -B verification/columns.py "$tmpdir/altered.txt" > "$tmpdir/control.txt" 2>&1; then
    echo 'altered candidate accepted' >&2
    exit 1
fi
grep -F 'rejected: observed cardinalities differ from reference' "$tmpdir/control.txt"
echo 'All three enumerations agree. Altered candidate rejected.'
