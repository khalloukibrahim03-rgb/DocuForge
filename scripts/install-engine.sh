#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENGINE="$ROOT/engine"

if [ ! -f "$ENGINE/package.json" ]; then
  echo "Engine not found. Run: bash scripts/bootstrap-engine.sh" >&2
  exit 2
fi

command -v node >/dev/null 2>&1 || { echo "Node.js 18+ is required." >&2; exit 2; }
command -v npm >/dev/null 2>&1 || { echo "npm is required." >&2; exit 2; }
PYTHON_BIN="${PYTHON:-}"
if [ -z "$PYTHON_BIN" ]; then
  if command -v python3 >/dev/null 2>&1; then PYTHON_BIN=python3
  elif command -v python >/dev/null 2>&1; then PYTHON_BIN=python
  else echo "Python 3.8+ is required." >&2; exit 2
  fi
fi

NODE_MAJOR="$(node -p 'Number(process.versions.node.split(".")[0])')"
[ "$NODE_MAJOR" -ge 18 ] || { echo "Node.js 18+ is required; found $(node --version)." >&2; exit 2; }
"$PYTHON_BIN" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3,8) else 1)' || {
  echo "Python 3.8+ is required." >&2; exit 2;
}

cd "$ENGINE"
if [ -f package-lock.json ]; then
  npm ci
else
  npm install
fi

"$PYTHON_BIN" -m venv .venv
if [ -x .venv/bin/python ]; then
  VENV_PYTHON=".venv/bin/python"
elif [ -x .venv/Scripts/python.exe ]; then
  VENV_PYTHON=".venv/Scripts/python.exe"
else
  echo "Could not locate the Python virtual environment interpreter." >&2
  exit 2
fi
"$VENV_PYTHON" -m pip install --upgrade pip
"$VENV_PYTHON" -m pip install -r requirements.txt

"$PYTHON_BIN" "$ROOT/scripts/patch-engine-silent.py" "$ENGINE"

echo
mkdir -p "$ENGINE/public"
cp "$ROOT/web/index.html" "$ENGINE/public/docuforge.html"
cp "$ROOT/web/app.js" "$ENGINE/public/docuforge.js"

 echo "DocuForge studio installed at /docuforge.html."
echo "DocuForge engine dependencies installed."
echo "Next: bash scripts/doctor.sh"
echo "Then: bash scripts/start-docuforge.sh"
echo "Open the DocuForge studio at http://localhost:3001/docuforge.html"
