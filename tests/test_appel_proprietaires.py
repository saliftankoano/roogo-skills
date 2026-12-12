"""Caption-track logic for appel-proprietaires; no media or fonts needed."""

import importlib.util
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "ass_captions", ROOT / "skills/appel-proprietaires/scripts/ass_captions.py")
captions = importlib.util.module_from_spec(spec)
spec.loader.exec_module(captions)


def measure(text):
    """Stand-in for the real font: 20 pixels per character."""
    return 20 * len(text)


class SpellingTests(unittest.TestCase):
    def test_spoken_respellings_return_to_screen_spelling(self):
        fixes = captions.parse_fixes([])
        self.assertEqual(captions.fix_word("Rohgo.", fixes), "Roogo.")
        self.assertEqual(captions.fix_word("Rougo,", fixes), "Roogo,")
        self.assertEqual(captions.fix_word("Bourkina", fixes), "Burkina")
        self.assertEqual(captions.fix_word("maison", fixes), "maison")

    def test_custom_fix_keeps_punctuation(self):
        fixes = captions.parse_fixes(["Wayalguin=Wayalghin"])
        self.assertEqual(captions.fix_word("Wayalguin,", fixes), "Wayalghin,")

    def test_bad_fix_is_rejected(self):
        with self.assertRaises(ValueError):
            captions.parse_fixes(["no-equals-sign"])


class TimingTests(unittest.TestCase):
    def test_segment_anchoring_spreads_script_words_evenly(self):
        words = captions.anchor_on_segments([(0.0, 2.0), (3.0, 4.0)],
                                            ["un deux trois quatre", "cinq six"])
        self.assertEqual([w[2] for w in words],
                         ["un", "deux", "trois", "quatre", "cinq", "six"])
        self.assertAlmostEqual(words[1][0], 0.5)
        self.assertAlmostEqual(words[5][1], 4.0)

    def test_segment_count_mismatch_is_an_error(self):
        with self.assertRaises(ValueError):
            captions.anchor_on_segments([(0.0, 1.0)], ["a", "b"])

    def test_fragments_join_the_previous_word(self):
        merged = captions.merge_fragments([(0, 1, "Confiez"), (1, 1.2, "-la")])
        self.assertEqual(merged, [(0, 1.2, "Confiez-la")])

    def test_flat_transcript_shape_is_accepted(self):
        segments, words = captions.load_transcript(
            [{"word": " Bonjour", "start": 0.1, "end": 0.5}])
        self.assertEqual(segments, [])
        self.assertEqual(words, [(0.1, 0.5, "Bonjour")])


class ChunkTests(unittest.TestCase):
    def test_chunks_respect_width_not_word_count(self):
        words = [(i, i + 1, w) for i, w in enumerate(
            ["Kamboinsin", "Dassasgho", "Wayalghin", "et", "Sanyiri."])]
        chunks = captions.chunk(words, measure, max_width=240)
        for item in chunks:
            self.assertLessEqual(measure(" ".join(w[2] for w in item)), 240)

    def test_chunks_break_at_punctuation(self):
        words = [(0, 1, "Propriétaires,"), (1, 2, "écoutez"), (2, 3, "bien.")]
        chunks = captions.chunk(words, measure, max_width=2000)
        self.assertEqual([w[2] for w in chunks[0]], ["Propriétaires,"])

    def test_lines_do_not_linger_over_silence(self):
        chunks = [[(0.0, 1.0, "Bonjour.")], [(10.0, 11.0, "Suite.")]]
        lines = captions.timed_lines(chunks, tail=1.2)
        self.assertAlmostEqual(lines[0][1], 2.2)


class HideTests(unittest.TestCase):
    def test_caption_over_a_card_is_trimmed(self):
        lines = captions.apply_hide([(1.0, 3.0, "texte")], [(2.0, 5.0)])
        self.assertEqual(lines, [(1.0, 2.0, "texte")])

    def test_caption_inside_a_card_is_dropped(self):
        self.assertEqual(captions.apply_hide([(2.5, 3.0, "x")], [(2.0, 5.0)]), [])

    def test_captions_end_before_the_end_card(self):
        lines = captions.apply_hide([(30.0, 33.0, "fin")], [(31.0, 999.0)])
        self.assertTrue(all(end <= 31.0 for _, end, _ in lines))


class DocumentTests(unittest.TestCase):
    def test_events_header_has_all_ten_fields(self):
        document = captions.ass_document([(0.0, 1.0, "Bonjour")])
        self.assertIn("Format: Layer, Start, End, Style, Name, MarginL, MarginR, "
                      "MarginV, Effect, Text", document)
        self.assertIn("Dialogue: 0,0:00:00.00,0:00:01.00,Cap,,0,0,0,,Bonjour",
                      document)

    def test_default_position_is_toward_the_centre(self):
        document = captions.ass_document([])
        style = next(line for line in document.splitlines()
                     if line.startswith("Style: Cap"))
        self.assertTrue(style.endswith(",2,60,60,760,1"))


if __name__ == "__main__":
    unittest.main()
