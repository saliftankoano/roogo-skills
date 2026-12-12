"""Exercise the milestone helpers with synthetic media; no credentials, no paid calls."""

import importlib.util
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/milestone/scripts"


def load(name):
    # Unique module names so sibling packages' helpers of the same name never collide.
    spec = importlib.util.spec_from_file_location(f"milestone_{name}", SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


watermark = load("watermark_badge")
composite = load("composite_9x16")
HAVE_FFMPEG = shutil.which("ffmpeg") and shutil.which("ffprobe")


class WatermarkTests(unittest.TestCase):
    def test_badge_sits_top_right_inside_the_frame(self):
        x, y, r = watermark.badge_geometry()
        self.assertGreater(x, 1080 / 2)
        self.assertLess(y, 1920 / 4)
        self.assertLessEqual(x + r, 1080)
        self.assertGreaterEqual(y - r, 0)

    def test_badge_stays_above_a_centred_4x5_graphic(self):
        _, y, r = watermark.badge_geometry()
        graphic_top = (1920 - 1350) / 2
        self.assertLess(y + r, graphic_top)

    def test_build_badge_draws_white_circle_and_leaves_rest_clear(self):
        with tempfile.TemporaryDirectory() as tmp:
            logo = Path(tmp) / "logo.png"
            Image.new("RGBA", (200, 100), (200, 80, 40, 255)).save(logo)
            out = Path(tmp) / "wm.png"
            cx, cy = watermark.build_badge(logo, out)
            _, _, r = watermark.badge_geometry()
            with Image.open(out) as img:
                self.assertEqual(img.size, (1080, 1920))
                self.assertEqual(img.getpixel((cx, cy - r + 3))[:3], (255, 255, 255))
                self.assertEqual(img.getpixel((40, 1800))[3], 0)


class ScriptTests(unittest.TestCase):
    def test_zoom_script_is_valid_bash_without_absolute_paths(self):
        script = SCRIPTS / "zoom_cheap.sh"
        subprocess.run(["bash", "-n", str(script)], check=True)
        self.assertNotIn("/Users/", script.read_text())

    def test_zoom_script_requires_an_input(self):
        result = subprocess.run(["bash", str(SCRIPTS / "zoom_cheap.sh")],
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)

    @unittest.skipUnless(HAVE_FFMPEG, "ffmpeg not installed")
    def test_composite_then_zoom_gives_1080x1920_of_the_right_length(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "graphic.png"
            Image.new("RGB", (400, 500), (201, 106, 46)).save(src)
            still = Path(tmp) / "still.png"
            composite.composite_9x16(str(src), str(still))
            with Image.open(still) as img:
                self.assertEqual(img.size, (1080, 1920))
            out = Path(tmp) / "zoom.mp4"
            subprocess.run(["bash", str(SCRIPTS / "zoom_cheap.sh"), str(still), "1", str(out)],
                           check=True, capture_output=True)
            probe = subprocess.check_output([
                "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                "stream=width,height,duration", "-of", "csv=p=0", str(out)], text=True)
            width, height, duration = probe.strip().split(",")
            self.assertEqual((int(width), int(height)), (1080, 1920))
            self.assertAlmostEqual(float(duration), 1.0, delta=0.05)


if __name__ == "__main__":
    unittest.main()
