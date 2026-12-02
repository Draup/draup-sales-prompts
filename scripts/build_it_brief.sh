#!/usr/bin/env bash
# Render the one-page IT brief to PDF with headless Chrome.
# Writes pdf/draup-for-<product>-connector-it-brief.pdf for the product this repo covers.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
command -v google-chrome >/dev/null 2>&1 && CHROME="${CHROME_BIN:-google-chrome}"
python3 "$ROOT/scripts/it_brief.py"
PROFILE="$(mktemp -d)"; trap 'rm -rf "$PROFILE"' EXIT
render() { "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --user-data-dir="$PROFILE" --print-to-pdf="$2" "file://$1" >/dev/null 2>&1; echo "wrote $2"; }
mkdir -p "$ROOT/pdf"
KEY="$(python3 -c 'import json,sys; print("talent" if "Talent" in json.load(open(sys.argv[1]))["title"] else "sales")' "$ROOT/data/meta.json")"
render "$ROOT/build/print/it-brief-$KEY.html" "$ROOT/pdf/draup-for-$KEY-connector-it-brief.pdf"
