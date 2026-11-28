# DocuForge

**A documentary-first, self-hosted script-to-video studio.**

DocuForge reuses the MIT-licensed [Automated Video Generator](https://github.com/itsPremkumar/Automated-Video-Generator) as its production engine instead of rebuilding media acquisition, narration, captions, and rendering from scratch.

## Product rules

- Documentary / landscape (16:9) is the default output.
- Background music is disabled. Never add instrumental beds.
- Natural sound effects are allowed when explicitly enabled.
- Prefer real footage from free sources with recorded source URLs and license metadata.
- Generate narration and synchronized subtitles; Arabic subtitle output is a first-class target.
- Never mark a render complete until a real MP4 exists and passes ffprobe checks.
- No paid API is required by the baseline workflow; local compute, bandwidth, and storage are still required.

## Repository layout

- `engine/` — upstream production engine, pinned as a Git submodule.
- `config/docuforge.json` — DocuForge defaults and policy.
- `docs/INTEGRATION.md` — integration decisions and next implementation steps.

## First-time setup

```bash
git clone --recurse-submodules https://github.com/khalloukibrahim03-rgb/DocuForge.git
cd DocuForge
```

If you already cloned without submodules:

```bash
git submodule update --init --recursive
```

Then follow the engine's current installation instructions in `engine/README.md`. The upstream engine currently documents Node.js/npm, Python dependencies, FFmpeg, and a local web portal.

## Important status

This is the initial integration baseline, not a finished application. The upstream engine is pinned to a specific commit so the build is reproducible. DocuForge-specific enforcement (music-off policy, documentary defaults, Arabic subtitle presets, and final-output verification) is being added in subsequent commits.

## License

DocuForge integration files are MIT-licensed. The engine is a separate upstream project under MIT; retain its original LICENSE and notices. Third-party footage, voice models, fonts, and sound effects keep their own licenses and attribution requirements.
