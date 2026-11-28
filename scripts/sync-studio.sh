#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENGINE="$ROOT/engine"
[ -f "$ENGINE/package.json" ] || { echo "Engine not found. Run scripts/bootstrap-engine.sh first." >&2; exit 2; }
mkdir -p "$ENGINE/public"
cp "$ROOT/web/index.html" "$ENGINE/public/docuforge.html"
cp "$ROOT/web/app.js" "$ENGINE/public/docuforge.js"
echo "DocuForge studio installed: $ENGINE/public/docuforge.html"
