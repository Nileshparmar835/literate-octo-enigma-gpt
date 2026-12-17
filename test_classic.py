import unittest
from classic import timeline, load
import cv2


class ClassicTests(unittest.TestCase):
    def test_shots(self):
        for name, count in [("ghanti", 40), ("lantern", 4)]:
            _, _, rows, cuts, frame, takes = load(name)
            self.assertEqual(len(rows), count)
            for a, b in zip(cuts, cuts[1:]):
                first = frame(a, 90)
                middle = frame((a + b) // 2, 90)
                self.assertEqual(middle.shape, (160, 90, 3))
                self.assertGreater(middle.std(), 12)
                self.assertGreater(cv2.absdiff(first, middle).mean(), 0.5)

    def test_bad_edits(self):
        row = (0, 0, "lane", 225, 400, 1, 1.25, 10)
        cue = dict(start=0, end=1, line="आवाज़")
        for rows, takes in [
            ([row, row], [cue]),
            ([row], [cue, cue]),
            ([(0, 0.35, *row[2:])], [cue]),
            ([(0, 0, "room", 0, 0, -1, 1, 0)], [cue]),
        ]:
            with self.assertRaises(ValueError):
                timeline(rows, takes, 2)


class FreshBuildTests(unittest.TestCase):
    def test_tilt(self):
        self.assertEqual(
            timeline(
                [(0, 0, "crane", 225, 400, 1, 1.1, 5, 70)],
                [dict(start=0.1, end=1, line="आवाज़")],
                2,
            ),
            [0, 60],
        )

    def test_stale_board(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch
        from classic import produce, fingerprint

        with tempfile.TemporaryDirectory() as td:
            folder = Path(td) / "episode"
            folder.mkdir()
            out = Path(td) / "cache"
            out.mkdir()
            script = folder / "scene.py"
            script.write_text("a=1")
            (out / "board.sha256").write_text(fingerprint(folder))
            script.write_text("a=2")
            with patch("classic.load", return_value=(folder, out, [], [], None, [])):
                with self.assertRaisesRegex(ValueError, "changed sources"):
                    produce("demo", "proof")
