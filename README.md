# DocuForge

**A documentary-first, self-hosted script-to-silent-video studio.**

DocuForge turns a documentary script into a visual MP4. The delivered MP4 has no audio track; you add your own narration afterward.

## Product rules

- Documentary / landscape (16:9) is the default.
- Accept scripts up to 50,000 characters.
- Use relevant free footage and visual assets where available.
- Export a real MP4 with no narration, music, subtitles, or sound-effects track.
- Never mark a render complete until a real MP4 exists and passes the silent-output check.
- No paid API is required by the baseline workflow; local compute, bandwidth, and storage are still required.

## Setup

Requirements: Git, Node.js 18+, Python 3.8+, and npm.

From the repository root:

```bash
bash scripts/bootstrap-engine.sh
bash scripts/install-engine.sh
bash scripts/doctor.sh
```

The bootstrap script downloads the upstream engine at pinned commit `68db464f03761ec7a2def2d722931dd636280ddb`. The installer installs Node dependencies and Python dependencies in an isolated virtual environment, then applies the DocuForge patch that removes audio from the final MP4 and raises the API script limit to 50,000 characters.

## Open the DocuForge studio

After installing dependencies:

```bash
bash scripts/start-docuforge.sh
```

Open `http://localhost:3001/docuforge.html`. The launcher starts the engine with `DOCUFORGE_SILENT_VIDEO=true`. The page checks engine health, submits the full script to `POST /api/jobs`, polls `GET /api/jobs/:jobId`, and displays the MP4 preview/download URLs. FFmpeg removes all audio streams from the completed MP4 before the engine reports success. The page must be served by the same engine origin; opening the HTML directly as a local file or deploying only static files cannot run the render API.

## Verify the MP4

After rendering, run:

```bash
python scripts/verify-mp4.py "path/to/output.mp4"
```

This checks that the file is a real MP4 with a valid video stream and no audio stream.

## Netlify publishing plan

Netlify will be used to publish the web interface after the product is ready. The current rendering engine is a Node/Express application that runs FFmpeg and long-running media tasks; a static Netlify deployment alone cannot run that render API. A public multi-user product will need a separately hosted rendering worker/API and media storage. We will not claim the Netlify site can render videos until that backend exists and is connected.

## Current status

The silent-video workflow is implemented in the repository but has not yet passed an end-to-end render test in the user's Codespace. The first run must confirm that the engine installs, the studio opens, the astronaut script produces an MP4, and the final MP4 has no audio stream. See [BUILD_STATUS.md](docs/BUILD_STATUS.md).

## Licensing

The upstream engine is MIT-licensed. Keep its original LICENSE and notices. Every third-party media asset retains its own source license and attribution obligations; free download does not automatically mean unrestricted commercial reuse.
