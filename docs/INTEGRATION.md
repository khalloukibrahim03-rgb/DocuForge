# Integration plan

## Reused engine

The bootstrap script retrieves the upstream MIT project into the local `engine/` directory:

- Repository: https://github.com/itsPremkumar/Automated-Video-Generator
- Pinned commit: `68db464f03761ec7a2def2d722931dd636280ddb`
- Capabilities used: script parsing, free-media acquisition, Remotion/FFmpeg rendering, and local REST API.

## DocuForge silent-output layer

The browser workflow is deliberately silent:

1. Accept a full documentary script (up to 50,000 characters).
2. Let the engine parse it and acquire visual assets.
3. Render a real MP4 through the upstream FFmpeg/Remotion pipeline.
4. When `DOCUFORGE_SILENT_VIDEO=true`, run FFmpeg on the completed MP4 with `-map 0:v:0 -c:v copy -an`.
5. Replace the original deliverable with the silent file so existing watch/download endpoints serve the silent version.
6. Verify that the final file has a video stream and no audio stream.

The user adds their own narration after downloading the MP4. No voiceover, music, subtitles, or sound effects are included in the delivered file.

The patch is applied by `scripts/patch-engine-silent.py` after the pinned engine is installed. It is intentionally version-sensitive and fails clearly if the upstream source markers change.

## Known gaps

- The silent mode uses generated silence segments only to preserve scene timing during rendering; it skips TTS narration and automatic background-music generation. Any renderer-generated audio is removed from the final MP4.
- The end-to-end render has not yet been run in the user's Codespace; FFmpeg path resolution, asset acquisition, rendering, and final silence must be verified there.
- Footage source/license/attribution manifest completeness must be audited before public/commercial release.

## Licensing

The upstream repository publishes an MIT license. Keep its original LICENSE and notices in the downloaded engine. Each media asset retains its own source license and attribution obligations. A free download does not automatically mean unrestricted commercial reuse.
