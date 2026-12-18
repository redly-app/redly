#!/bin/sh
# Runs the tests of every example. Needs Python 3.10+.
set -e
cd "$(dirname "$0")"
for dir in funnel-drop-off flow-map-mermaid contrast-check; do
  echo "== $dir"
  (cd "$dir" && python3 -I -m unittest -q)
done
