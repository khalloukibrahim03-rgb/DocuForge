import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DocuForgePolicyTests(unittest.TestCase):
    def test_documentary_profile_is_landscape(self):
        cfg = json.loads((ROOT / "config/docuforge-job.json").read_text(encoding="utf-8"))
        self.assertEqual(cfg["orientation"], "landscape")
        self.assertEqual(cfg["aspect"], "16:9")
        self.assertEqual(cfg["format"], "landscape")

    def test_installer_uses_isolated_python_environment(self):
        installer = (ROOT / "scripts/install-engine.sh").read_text(encoding="utf-8")
        self.assertIn("-m venv .venv", installer)
        self.assertIn("npm ci", installer)
        self.assertIn("pip install -r requirements.txt", installer)
        self.assertIn("patch-engine-silent.py", installer)

    def test_web_studio_requests_silent_video(self):
        html = (ROOT / "web/index.html").read_text(encoding="utf-8")
        app = (ROOT / "web/app.js").read_text(encoding="utf-8")
        self.assertIn('<script src="/docuforge.js" defer></script>', html)
        self.assertIn("/api/health", app)
        self.assertIn("/api/jobs", app)
        self.assertIn("backgroundMusic: ''", app)
        self.assertIn("musicVolume: 0", app)
        self.assertIn("showText: false", app)
        self.assertIn("exportCaptions: false", app)
        self.assertNotIn("voice: 'en-US-GuyNeural'", app)
        self.assertIn("script.length > 50000", app)

    def test_engine_patch_strips_audio_and_accepts_long_scripts(self):
        patch = (ROOT / "scripts/patch-engine-silent.py").read_text(encoding="utf-8")
        starter = (ROOT / "scripts/start-docuforge.sh").read_text(encoding="utf-8")
        self.assertIn("DOCUFORGE_SILENT_VIDEO", patch)
        self.assertIn("'-an'", patch)
        self.assertIn("max(50000)", patch)
        self.assertIn("DOCUFORGE_SILENT_VIDEO=true", starter)

    def test_mp4_verifier_rejects_audio_streams(self):
        verifier = (ROOT / "scripts/verify-mp4.py").read_text(encoding="utf-8")
        self.assertIn("if audio:", verifier)
        self.assertIn("silent output must not contain an audio stream", verifier)

    def test_studio_sync_script_copies_both_assets(self):
        sync = (ROOT / "scripts/sync-studio.sh").read_text(encoding="utf-8")
        self.assertIn("web/index.html", sync)
        self.assertIn("web/app.js", sync)
        self.assertIn("docuforge.html", sync)
        self.assertIn("docuforge.js", sync)

    def test_generated_runtime_files_are_ignored(self):
        ignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
        for entry in ("/engine/", "/output/", ".env", ".netlify/", ".venv/"):
            self.assertIn(entry, ignore)


if __name__ == "__main__":
    unittest.main()
