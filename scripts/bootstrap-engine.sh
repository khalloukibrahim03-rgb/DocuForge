#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENGINE="$ROOT/engine"
REPO="https://github.com/itsPremkumar/Automated-Video-Generator.git"
PIN="68db464f03761ec7a2def2d722931dd636280ddb"
command -v git >/dev/null 2>&1 || { echo "ERROR: Git is required." >&2; exit 1; }
if [ ! -d "$ENGINE/.git" ]; then git clone --filter=blob:none --no-checkout "$REPO" "$ENGINE"; fi
git -C "$ENGINE" fetch --depth 1 origin "$PIN"
git -C "$ENGINE" checkout --detach "$PIN"
[ -f "$ENGINE/.env" ] || cp "$ENGINE/.env.example" "$ENGINE/.env"
set_env() {
  local key="$1" value="$2"
  if grep -qE "^#?${key}=" "$ENGINE/.env"; then
    sed -i.bak -E "s|^#?${key}=.*|${key}=${value}|" "$ENGINE/.env"
  else printf '\n%s=%s\n' "$key" "$value" >> "$ENGINE/.env"; fi
}
set_env MUSIC_ENABLED false
set_env AUTO_FREE_MUSIC false
set_env VIDEO_ORIENTATION landscape
set_env VIDEO_RESOLUTION landscape_1080
echo "Pinned engine at $PIN"
echo "Install: cd engine && npm install && pip install -r requirements.txt"
echo "Run: ../scripts/run-documentary.sh \"Your documentary topic\""
