#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENGINE="$ROOT/engine"
TOPIC="${*:-}"
[ -n "$TOPIC" ] || { echo 'Usage: scripts/run-documentary.sh "Your documentary topic"' >&2; exit 2; }
[ -f "$ENGINE/bin/agentic-auto.ts" ] || { echo "Run scripts/bootstrap-engine.sh first." >&2; exit 2; }
[ -d "$ENGINE/node_modules" ] || { echo "Install dependencies in engine first: npm install && pip install -r requirements.txt" >&2; exit 2; }
cd "$ENGINE"
export MUSIC_ENABLED=false AUTO_FREE_MUSIC=false BACKGROUND_MUSIC=false
export VIDEO_ORIENTATION=landscape VIDEO_RESOLUTION=landscape_1080
npx tsx bin/agentic-auto.ts --topic "$TOPIC" --config ../config/docuforge-job.json --landscape --captions burned --sfx
