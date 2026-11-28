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

Run from the repository root:

```bash
bash scripts/bootstrap-engine.sh
cd engine
npm install
pip install -r requirements.txt
cd ..
```

The bootstrap script downloads the upstream engine at pinned commit `68db464f03761ec7a2def2d722931dd636280ddb` and creates its local environment file with background music disabled.

To open the engine's local web portal after installation:

```bash
cd engine
npm run dev
```

Open `http://localhost:3001` in your browser. The portal comes from the upstream engine; DocuForge-specific UI work remains a later milestone.

## Generate a documentary

```bash
bash scripts/run-documentary.sh "The hidden world beneath the ocean"
```

The job uses the settings in `config/docuforge-job.json`. Edit that file to change narration voice, subtitles, scene style, or media preferences. The default profile is 16:9 landscape, English narration, Arabic subtitle sidecar, burned captions, natural SFX, and no background music.

## Verify the MP4

After rendering, run:

```bash
python scripts/verify-mp4.py "path/to/output.mp4"
```

This checks that the file is a real MP4 with video and audio streams and a plausible duration. It does not replace a full visual, subtitle, or licensing review.

## Repository layout

- `engine/` — downloaded upstream engine (created by the bootstrap script; not committed here).
- `config/` — DocuForge documentary defaults.
- `scripts/` — bootstrap, run, and output validation helpers.
- `docs/` — integration notes and build status.

## Current status

The integration scaffold and first runner are committed. A full runtime install, automated tests, and an end-to-end render with real footage have **not yet been executed**. See [BUILD_STATUS.md](docs/BUILD_STATUS.md).

## Licensing

The upstream engine is MIT-licensed; its license and notices are downloaded with the engine. Third-party footage, voice models, fonts, and sound effects keep their own licenses and attribution requirements. Free download does not automatically mean unrestricted reuse.
