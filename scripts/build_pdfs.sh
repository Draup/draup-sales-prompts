#!/usr/bin/env bash
# Render the print HTML (made by build.py) to PDFs with headless Chrome.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
command -v google-chrome >/dev/null 2>&1 && CHROME="${CHROME_BIN:-google-chrome}"
python3 "$ROOT/scripts/build.py"
rm -rf "$ROOT/pdf/roles"; mkdir -p "$ROOT/pdf/teams"
PROFILE="$(mktemp -d)"; trap 'rm -rf "$PROFILE"' EXIT
render() { "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --generate-pdf-document-outline --user-data-dir="$PROFILE" --print-to-pdf="$2" "file://$1" >/dev/null 2>&1; echo "wrote ${2#$ROOT/}"; }
render "$ROOT/build/print/quick-start.html" "$ROOT/pdf/draup-sales-prompts-quick-start.pdf"
render "$ROOT/build/print/catalogue.html"   "$ROOT/pdf/draup-sales-prompts-catalogue.pdf"
[ -f "$ROOT/build/print/playbooks.html" ] && render "$ROOT/build/print/playbooks.html" "$ROOT/pdf/draup-sales-prompts-playbooks.pdf"
for f in "$ROOT"/build/print/teams/*.html; do render "$f" "$ROOT/pdf/teams/$(basename "${f%.html}").pdf"; done
