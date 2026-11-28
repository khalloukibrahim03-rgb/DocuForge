# DocuForge

**A documentary-first, self-hosted script-to-video studio.**

DocuForge uses the MIT-licensed [Automated Video Generator](https://github.com/itsPremkumar/Automated-Video-Generator) as its production engine rather than rebuilding media acquisition, narration, captions, and rendering from scratch.

## Product rules

- Documentary / landscape (16:9) is the default.
- Background music and instrumental beds are disabled.
- Natural sound effects are enabled as scene accents.
- Prefer real footage from free sources with recorded source URLs and license metadata.
- English narration with Arabic subtitles is the initial FACT workflow.
- Never mark a render complete until a real MP4 exists and passes ffprobe checks.
- No paid API is required by the baseline workflow; local compute, bandwidth, and storage are still required.

## Setup

Requirements: Git, Node.js 18+, Python 3.8+, and npm.

From the repository root:

```bash
bash scripts/bootstrap-engine.sh
bash scripts/install-engine.sh
bash scripts/doctor.sh
```

The bootstrap script downloads the upstream engine at pinned commit `68db464f03761ec7a2def2d722931dd636280ddb`. The installer installs Node dependencies and Python voice dependencies in an isolated virtual environment. The engine environment is configured with background music disabled.

## Open the DocuForge studio

After installing dependencies, sync the branded interface into the engine public directory:

```bash
bash scripts/sync-studio.sh
bash scripts/start-docuforge.sh
```

Open `http://localhost:3001/docuforge.html`. The launcher starts the engine with `DOCUFORGE_SILENT_VIDEO=true`. The page checks engine health, submits the full script to `POST /api/jobs`, polls `GET /api/jobs/:jobId`, and displays the MP4 preview/download URLs. The installer patches the pinned engine so it strips every audio stream from the finished MP4 using FFmpeg; the final file is silent so you can add your own narration. Scripts up to 50,000 characters are accepted. The page must be served by the same engine origin; a static Netlify deployment alone cannot run the render API.

## Generate a documentary

From the repository root:

```bash
bash scripts/run-documentary.sh "The hidden world beneath the ocean"
```

The job uses `config/docuforge-job.json`. Edit that file to change narration voice, subtitles, scene style, or media preferences. The browser studio currently requests a silent video output: no narration, music, subtitles, or audio track. Add your own voice after downloading the MP4.

## Verify the MP4

After rendering, run:

```bash
python scripts/verify-mp4.py "path/to/output.mp4"
```

This checks that the file is a real MP4 with a video stream and a plausible duration. Silent DocuForge outputs are expected to contain no audio stream. It does not replace a full visual, subtitle, or licensing review.

## Netlify publishing plan

Netlify will be used to publish the **web interface** after the product is ready. The current rendering engine is a Node/Express application that runs FFmpeg and other long-running media tasks; a static Netlify deployment does not run that local engine. A public multi-user product will therefore need a separately hosted rendering worker/API and media storage. We will not claim the Netlify site can render videos until that backend exists and is connected.

The repository ignores `.netlify/`, local engine files, credentials, dependencies, and generated media so they are not accidentally committed.

## Repository layout

- `engine/` — downloaded upstream engine (created by bootstrap; not committed).
- `config/` — DocuForge documentary defaults.
- `scripts/` — bootstrap, install, diagnostics, run, and output validation.
- `docs/` — integration notes and build status.

## Current status

The repository includes a DocuForge-branded browser studio that submits jobs to the upstream engine REST API, polls real job status, and exposes the finished MP4 when the engine reports completion. Run `bash scripts/install-engine.sh` after bootstrap to copy the studio into the engine public directory. Then run `bash scripts/start-docuforge.sh` and open `http://localhost:3001/docuforge.html`. This integration has not yet passed an end-to-end render test; The first silent MP4 must still be tested end-to-end, including confirming that it has no audio stream. See [BUILD_STATUS.md](docs/BUILD_STATUS.md).

## Licensing

The upstream engine is MIT-licensed; its license and notices are downloaded with the engine. Third-party footage, voice models, fonts, and sound effects keep their own licenses and attribution requirements. Free download does not automatically mean unrestricted reuse.
