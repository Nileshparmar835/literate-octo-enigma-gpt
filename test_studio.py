import json
from pathlib import Path
import unittest
from voice.performance import plan
from voice.prepare import FILES, ROOT, digest


class Studio(unittest.TestCase):
    def test_bundled_models(self):
        self.assertEqual(len(FILES), 26)
        for name, expected in FILES.items():
            self.assertEqual(digest(ROOT / name, True), expected, name)

    def test_examples(self):
        paths = list(Path("examples").glob("*/story.json"))
        self.assertGreaterEqual(len(paths), 7)
        for p in paths:
            story = json.loads(p.read_text(encoding="utf8"))
            cues = plan(story)
            self.assertEqual(len(cues), 10)
            for i, (start, end, line, mood) in enumerate(cues):
                self.assertTrue(0 <= start < end and line and mood)
                if i:
                    self.assertGreaterEqual(start, cues[i - 1][1])
            if "horror" in story["genre"]:
                self.assertEqual(cues[0][-1], "dread")
                self.assertEqual(cues[-1][-1], "relief")
            story["beats"][0]["mood"] = "memory"
            self.assertEqual(plan(story)[0][-1], "memory")

    def test_directed_cues(self):
        cues = json.loads(Path("voice/dastak.json").read_text(encoding="utf8"))
        self.assertEqual(plan(cues), cues)
        self.assertEqual(len(cues), 20)
        self.assertLess(cues[-1][1], 61.5)
        for t in (6.04, 6.26, 7.05, 15.4, 15.61, 17.81, 29.68, 29.93, 30.74, 39.57):
            self.assertFalse(any(a <= t <= b for a, b, *_ in cues))
