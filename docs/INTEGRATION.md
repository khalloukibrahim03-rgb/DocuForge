# Integration plan

## Reused engine

The bootstrap script retrieves the upstream MIT project into the local `engine/` directory:

- Repository: https://github.com/itsPremkumar/Automated-Video-Generator
- Pinned commit: `68db464f03761ec7a2def2d722931dd636280ddb`
- Documented capabilities: script parsing, free-media acquisition, voiceover, captions, Remotion/FFmpeg rendering, CLI and local portal.

The engine is downloaded at setup time and is not copied into this repository. This keeps the DocuForge repo small while pinning a reproducible engine revision.

## DocuForge policy layer

`config/docuforge-job.json` and the runner define the initial documentary profile:

1. Landscape 16:9 output.
2. Background music disabled through environment overrides.
3. Natural SFX enabled as accents.
4. English narration voice preset and Arabic subtitle sidecar request.
5. Burned captions and FFmpeg rendering.
6. Final MP4 validation with ffprobe.

The engine is general-purpose and supports music-related features. DocuForge disables the background-music subsystem in its environment; this must be verified against rendered output during the first end-to-end test.

## Known gaps

- The current MP4 checker confirms container, audio/video streams, duration, and video codec. It does not yet verify that the audio stream contains narration only.
- Arabic subtitle generation/translation must be tested with a real script; the presence of a language option is not proof of translation quality.
- Every media asset must be audited for source URL, license, attribution, and permitted commercial reuse.
- Natural SFX must be checked separately from background music to ensure the no-music policy is respected.

## Next engineering steps

1. Install engine dependencies and run upstream typecheck/unit tests.
2. Run a short landscape documentary using only real media.
3. Inspect the render and asset manifest manually.
4. Add automated tests for no-music behavior, source/license completeness, and subtitle timing.
5. Add a dedicated DocuForge UI only after the pipeline behavior is reliable.

## Licensing

The upstream repository publishes an MIT license. Keep its original LICENSE and notices in the downloaded engine. Each media asset retains its own source license and attribution obligations. A free download does not automatically mean unrestricted reuse.
