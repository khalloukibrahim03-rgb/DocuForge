#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENGINE="$ROOT/engine"
FAILED=0

check() {
  local label="$1"
  shift
  if "$@" >/dev/null 2>&1; then printf 'PASS  %s\n' "$label"
  else printf 'FAIL  %s\n' "$label"; FAILED=1
  fi
}

command -v node >/dev/null 2>&1 && check "Node.js 18+" node -e 'process.exit(Number(process.versions.node.split(".")[0]) >= 18 ? 0 : 1)' || { echo "FAIL  Node.js is missing"; FAILED=1; }
command -v npm >/dev/null 2>&1 && echo "PASS  npm available" || { echo "FAIL  npm is missing"; FAILED=1; }
[ -f "$ENGINE/bin/agentic-auto.ts" ] && echo "PASS  pinned engine present" || { echo "FAIL  engine missing; run scripts/bootstrap-engine.sh"; FAILED=1; }
[ -d "$ENGINE/node_modules" ] && echo "PASS  Node dependencies installed" || { echo "FAIL  Node dependencies missing; run scripts/install-engine.sh"; FAILED=1; }
[ -f "$ENGINE/.env" ] && echo "PASS  engine environment file exists" || { echo "FAIL  engine .env missing; run scripts/bootstrap-engine.sh"; FAILED=1; }
if [ -f "$ENGINE/.env" ]; then
  grep -q '^MUSIC_ENABLED=false$' "$ENGINE/.env" && echo "PASS  background music disabled in engine env" || { echo "FAIL  MUSIC_ENABLED must be false"; FAILED=1; }
  grep -q '^AUTO_FREE_MUSIC=false$' "$ENGINE/.env" && echo "PASS  automatic free music disabled" || { echo "FAIL  AUTO_FREE_MUSIC must be false"; FAILED=1; }
fi
python3 -c 'import json; json.load(open("'"$ROOT"'/config/docuforge-job.json"))' >/dev/null 2>&1 && echo "PASS  documentary job config valid" || { echo "FAIL  documentary job config invalid"; FAILED=1; }

if [ "$FAILED" -ne 0 ]; then
  echo
  echo "Doctor found setup problems. Fix the FAIL items above."
  exit 1
fi
echo
echo "All local setup checks passed. This does not yet prove that a full video render works."
