"""Cover the video-avantage card and caption helpers; no ffmpeg or paid calls."""

import importlib.util
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/video-avantage/scripts"


def load(name):
    sys.path.insert(0, str(SCRIPTS))
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


card = load("mandate_card")
captions = load("build_captions")

SPEC = {
    "kicker": "TOUT EST ANNONCE AVANT SIGNATURE",
    "title": "Mandat Roogo",
    "title_color": "terracotta",
    "background": "terracotta",
    "rows": [["Prix du proprietaire", "30 000 000 F", "ink"],
             ["Vendu a", "33 000 000 F"],
             ["Surplus partage 50/50", "+1 500 000 F", "green"]],
    "total_label": "Vous recevez",
    "total_value": "28 500 000 F",
    "total_color": "green",
}


def word(text, start, end):
    return {"word": text, "start": start, "end": end}


class MandateCardTests(unittest.TestCase):
    def test_renders_full_canvas(self):
        image = card.render_card(SPEC, card.Fonts())
        self.assertEqual(image.size, (1080, 1920))
        self.assertEqual(image.getpixel((5, 5)), card.COLOURS["terracotta"])

    def test_colour_accepts_hex_and_names(self):
        self.assertEqual(card.colour("#C96A2E"), (201, 106, 46))
        self.assertEqual(card.colour("green"), card.COLOURS["green"])
        with self.assertRaises(ValueError):
            card.colour("purple")

    def test_refuses_em_dash_and_emoji(self):
        with self.assertRaises(ValueError):
            card.check_copy({**SPEC, "title": "Roogo \u2014 transparent"})
        with self.assertRaises(ValueError):
            card.check_copy({**SPEC, "footnote": "Bravo \U0001F389"})
        card.check_copy(SPEC)

    def test_refuses_rows_wider_than_the_card(self):
        wide = {**SPEC, "rows": [["A very long label " * 4, "30 000 000 F"]]}
        with self.assertRaises(ValueError):
            card.render_card(wide, card.Fonts())


class CaptionTests(unittest.TestCase):
    def test_respellings_return_to_screen_spelling(self):
        words = captions.apply_fixes(
            [word("Rohgo,", 0, 0.4), word("Bourkina", 0.4, 0.8), word("vend", 0.8, 1)],
            captions.DEFAULT_FIXES)
        self.assertEqual([w["word"] for w in words], ["Roogo,", "Burkina", "vend"])

    def test_chunks_close_at_punctuation_or_four_words(self):
        words = [word(t, i, i + 0.5) for i, t in
                 enumerate(["Un", "deux.", "trois", "quatre", "cinq", "six", "sept"])]
        sizes = [len(c) for c in captions.chunk_words(words)]
        self.assertEqual(sizes, [2, 4, 1])

    def test_segment_center_follows_the_timeline(self):
        segments = [{"start": 0, "center_y": 900}, {"start": 5, "center_y": 1400}]
        self.assertEqual(captions.segment_center(2, segments), 900)
        self.assertEqual(captions.segment_center(6, segments), 1400)

    def test_frame_plan_matches_video_length(self):
        words = [word(f"m{i}", 0.31 * i + 0.2, 0.31 * i + 0.45) for i in range(120)]
        intervals = captions.caption_intervals(words, [{"start": 0, "center_y": 960}], 46.0)
        plan = captions.frame_plan(intervals, 30)
        self.assertEqual(sum(frames for _, frames in plan), round(46.0 * 30))
        self.assertTrue(all(frames >= 1 for _, frames in plan))

    def test_captions_stop_before_the_end_card(self):
        words = [word("fin", 9.0, 9.4), word("carte", 11.0, 11.4)]
        intervals = captions.caption_intervals(words, [], 12.0, end_at=10.5)
        shown = [i for i in intervals if i[2] is not None]
        self.assertTrue(all(end <= 10.5 for _, end, _ in shown))
        self.assertEqual(intervals[-1][1], 12.0)

    def test_render_state_is_transparent_outside_the_line(self):
        font = captions.load_font(None)
        image = captions.render_state(font, [word("Roogo", 0, 1)], 0, 960)
        self.assertEqual(image.getpixel((5, 5))[3], 0)
        self.assertEqual(image.size, (1080, 1920))


if __name__ == "__main__":
    unittest.main()
