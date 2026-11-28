#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENGINE="$ROOT/engine"

if [ ! -f "$ENGINE/package.json" ]; then
  echo "Engine not found. Run bootstrap and install first." >&2
  exit 2
fi

export DOCUFORGE_SILENT_VIDEO=true
cd "$ENGINE"
exec npm run dev
