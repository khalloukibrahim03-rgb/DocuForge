# Integration plan

## Reused engine

The `engine/` submodule points to the upstream MIT project:

- Repository: https://github.com/itsPremkumar/Automated-Video-Generator
- Pinned commit: `68db464f03761ec7a2def2d722931dd636280ddb`
- Upstream capabilities documented in its README: script parsing, free-media acquisition, voiceover, captions, Remotion/FFmpeg rendering, CLI and local portal.

The upstream project is a general-purpose video generator. DocuForge must not blindly inherit every default: its examples include background music, which is prohibited by our product requirements.

## DocuForge policy layer

`config/docuforge.json` records product defaults. The integration adapter must translate these values into engine options and fail closed if a prohibited music option is enabled.

### Required adapter behavior

1. Set documentary landscape output (16:9).
2. Force background music off; do not call music download or mixing operations.
3. Permit natural SFX only, with an explicit allow-list and per-scene control.
4. Require source URL and license metadata for every acquired asset.
5. Reject missing/unknown licensing rather than silently accepting it.
6. Generate Arabic SRT subtitles and burn them into the final video when requested.
7. Verify the resulting MP4 with ffprobe and fail the job if required streams or duration are missing.

## Current milestone

Milestone 0: establish a reproducible engine dependency and record DocuForge's product policy. This is not yet a working end-to-end customized build. The next milestone is a small adapter plus automated tests proving that music cannot enter the render graph and that an export is not marked successful until the MP4 passes validation.

## Licensing

The upstream repository publishes an MIT license. Keep its original license and copyright notice inside the submodule. Each media asset retains its own source license and attribution obligations. A free download does not automatically mean unrestricted reuse.
