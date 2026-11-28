#!/usr/bin/env python3
"""Apply DocuForge's silent-MP4 and long-script compatibility patches."""
from pathlib import Path
import sys

engine = Path(sys.argv[1] if len(sys.argv) > 1 else "engine")
job_service = engine / "src" / "services" / "job.service.ts"
contract = engine / "src" / "shared" / "contracts" / "job.contract.ts"

if not job_service.is_file() or not contract.is_file():
    raise SystemExit("Pinned engine source files were not found. Run bootstrap-engine.sh first.")

source = job_service.read_text(encoding="utf-8")
if "DOCUFORGE_SILENT_VIDEO" not in source:
    import_line = "import * as path from 'path';"
    if import_line not in source:
        raise SystemExit("Unsupported upstream engine version: path import marker not found.")
    source = source.replace(
        import_line,
        import_line + "\nimport { execFileSync } from 'node:child_process';\nimport ffmpegPath from 'ffmpeg-static';",
        1,
    )
    marker = """    jobStore.set(jobId, {
        status: 'completed',
        phase: 'completed',
        progress: 100,
        message: 'Video ready for playback and download.',
        outputPath: path.join(outputDir, finalVideo),"""
    replacement = """    let deliverablePath = path.join(outputDir, finalVideo);
    if (process.env.DOCUFORGE_SILENT_VIDEO === 'true') {
        const silentPath = path.join(outputDir, finalVideo.replace(/\\.mp4$/i, '') + '_silent.mp4');
        try {
            execFileSync(process.env.FFMPEG_PATH || ffmpegPath || 'ffmpeg', [
                '-y', '-i', deliverablePath, '-map', '0:v:0', '-c:v', 'copy',
                '-an', '-movflags', '+faststart', silentPath,
            ], { stdio: 'ignore' });
        } catch (error) {
            const detail = error instanceof Error ? error.message : String(error);
            throw new Error('DocuForge could not create the silent MP4: ' + detail);
        }
        if (!fs.existsSync(silentPath) || fs.statSync(silentPath).size === 0) {
            throw new Error('DocuForge silent MP4 was not created or is empty.');
        }
        fs.copyFileSync(silentPath, deliverablePath);
        fs.unlinkSync(silentPath);
    }

    jobStore.set(jobId, {
        status: 'completed',
        phase: 'completed',
        progress: 100,
        message: 'Video ready for playback and download.',
        outputPath: deliverablePath,"""
    if marker not in source:
        raise SystemExit("Unsupported upstream engine version: completion marker not found.")
    job_service.write_text(source.replace(marker, replacement, 1), encoding="utf-8")
    print("Applied silent-MP4 delivery patch.")
else:
    print("Silent-MP4 delivery patch already present.")

generator = engine / "src" / "video-generator.ts"
if not generator.is_file():
    raise SystemExit(f"Engine video generator not found: {generator}")
generator_source = generator.read_text(encoding="utf-8")
if "DOCUFORGE_SILENT_VIDEO" not in generator_source:
    voice_marker = """        } else {
            const voiceConfig = {
                ...DEFAULT_VOICE_CONFIG,
                voice: voice || DEFAULT_VOICE_CONFIG.voice,
                language,
            };
            audioFiles = await generateVoiceovers(parsed.scenes, audioDir, voiceConfig);
        }"""
    voice_replacement = """        } else if (process.env.DOCUFORGE_SILENT_VIDEO === 'true') {
            audioFiles = new Map();
            for (const scene of parsed.scenes) {
                const silencePath = await generateSilence(scene.duration, audioDir, scene.sceneNumber);
                audioFiles.set(scene.sceneNumber, { path: silencePath, duration: scene.duration });
            }
        } else {
            const voiceConfig = {
                ...DEFAULT_VOICE_CONFIG,
                voice: voice || DEFAULT_VOICE_CONFIG.voice,
                language,
            };
            audioFiles = await generateVoiceovers(parsed.scenes, audioDir, voiceConfig);
        }"""
    if voice_marker not in generator_source:
        raise SystemExit("Unsupported upstream engine version: voice generation marker not found.")
    generator_source = generator_source.replace(voice_marker, voice_replacement, 1)
    music_marker = "        if (!backgroundMusic) {"
    if music_marker not in generator_source:
        raise SystemExit("Unsupported upstream engine version: auto-music marker not found.")
    generator_source = generator_source.replace(
        music_marker,
        "        if (!backgroundMusic && process.env.DOCUFORGE_SILENT_VIDEO !== 'true') {",
        1,
    )
    generator.write_text(generator_source, encoding="utf-8")
    print("Disabled generated narration and auto-music for silent jobs.")
else:
    print("Silent generation mode already configured.")

parser = engine / "src" / "lib" / "script-parser.ts"
if not parser.is_file():
    raise SystemExit(f"Engine script parser not found: {parser}")
parser_source = parser.read_text(encoding="utf-8")
old_parser_limit = """    if (trimmedLength > 5000) {
        throw new Error('Script is too long (maximum 5000 characters)');
    }"""
new_parser_limit = """    if (trimmedLength > 50000) {
        throw new Error('Script is too long (maximum 50000 characters)');
    }"""
if new_parser_limit not in parser_source:
    if old_parser_limit not in parser_source:
        raise SystemExit("Unsupported upstream engine version: parser length marker not found.")
    parser.write_text(parser_source.replace(old_parser_limit, new_parser_limit, 1), encoding="utf-8")
    print("Raised local parser limit to 50,000 characters.")
else:
    print("Local parser limit already configured.")

contract_source = contract.read_text(encoding="utf-8")
old_limit = "script: z.string().trim().min(10).max(5000),"
new_limit = "script: z.string().trim().min(10).max(50000),"
if new_limit not in contract_source:
    if old_limit not in contract_source:
        raise SystemExit("Unsupported upstream engine version: script length marker not found.")
    contract.write_text(contract_source.replace(old_limit, new_limit, 1), encoding="utf-8")
    print("Raised accepted script length to 50,000 characters.")
else:
    print("Long-script limit already configured.")
