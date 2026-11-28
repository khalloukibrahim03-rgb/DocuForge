#!/usr/bin/env python3
"""Fail-closed MP4 validation for silent DocuForge exports. Requires ffprobe."""
import json
import shutil
import subprocess
import sys
from pathlib import Path


def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


if len(sys.argv) != 2:
    fail("usage: python scripts/verify-mp4.py path/to/video.mp4")

path = Path(sys.argv[1]).expanduser().resolve()
if not path.is_file() or path.stat().st_size < 1024:
    fail("file is missing or suspiciously small")

ffprobe = shutil.which("ffprobe")
if not ffprobe:
    fail("ffprobe is not installed or not on PATH")

try:
    result = subprocess.run(
        [ffprobe, "-v", "error", "-show_entries",
         "format=format_name,duration,size:stream=codec_type,codec_name,width,height",
         "-of", "json", str(path)],
        check=True, capture_output=True, text=True, timeout=30
    )
    data = json.loads(result.stdout)
except (subprocess.CalledProcessError, subprocess.TimeoutExpired, json.JSONDecodeError) as exc:
    fail(f"ffprobe failed: {exc}")

streams = data.get("streams", [])
video = next((stream for stream in streams if stream.get("codec_type") == "video"), None)
audio = next((stream for stream in streams if stream.get("codec_type") == "audio"), None)
fmt = data.get("format", {})

if "mp4" not in fmt.get("format_name", ""):
    fail(f"container is not MP4: {fmt.get('format_name')}")
if not video:
    fail("no video stream found")
if audio:
    fail(f"silent output must not contain an audio stream (found {audio.get('codec_name')})")
if float(fmt.get("duration", 0)) <= 1:
    fail("duration missing or too short")
if video.get("codec_name") not in {"h264", "hevc", "av1"}:
    fail(f"unexpected video codec: {video.get('codec_name')}")

print("PASS: valid silent MP4 container")
print(f"Duration: {float(fmt['duration']):.2f}s")
print(f"Video: {video.get('codec_name')} {video.get('width')}x{video.get('height')}")
print("Audio: none (verified)")
