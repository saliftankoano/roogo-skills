import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/hyperreal-ads/scripts/review.py"


class ReviewTest(unittest.TestCase):
    def test_review_and_invalid_edits(self):
        with tempfile.TemporaryDirectory() as folder:
            cwd = Path(folder)
            subprocess.run([
                "ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                "testsrc2=size=90x160:rate=24:duration=2",
                "-f", "lavfi", "-i", "anullsrc=r=48000:d=2",
                "-c:v", "mpeg4", "-c:a", "aac", "test.mp4"
            ], cwd=cwd, check=True)

            def review(*args):
                return subprocess.run(
                    [sys.executable, str(SCRIPT), *args],
                    cwd=cwd, capture_output=True, text=True
                )

            result = review("test.mp4", "cut.jpg", "--cut", "36", "--event", "5")
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads(result.stdout)
            self.assertEqual(data["frames"], 48)
            self.assertEqual(data["sheet_frames"], [0, 3, 4, 5, 6, 7, 24, 35, 36, 41, 47])
            self.assertTrue((cwd / "cut.jpg").read_bytes().startswith(b"\xff\xd8"))
            self.assertNotEqual(review("test.mp4", "cut.jpg").returncode, 0)
            for option in ("--cut", "--event"):
                self.assertNotEqual(review("test.mp4", "bad.jpg", option, "48").returncode, 0)
            subprocess.run(["ffmpeg", "-v", "error", "-i", "test.mp4",
                            "-an", "-c:v", "copy", "mute.mp4"], cwd=cwd, check=True)
            self.assertIn("picture and sound", review("mute.mp4", "bad.jpg").stderr)
            self.assertFalse((cwd / "bad.jpg").exists())
