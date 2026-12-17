import tempfile, unittest, story, json
from pathlib import Path


class Check(unittest.TestCase):
    def test_plots(self):
        with tempfile.TemporaryDirectory() as t:
            for i, (g, title, _, tags, _, _) in enumerate(story.library()):
                dest = Path(t) / str(i)
                args = story.parser().parse_args(
                    [g, "--topic", title, "--out", str(dest)]
                )
                story.build(args)
                data = json.loads((dest / "story.json").read_text())
                self.assertEqual(data["title"], title)
                shots = json.loads((dest / "shots.json").read_text())
                self.assertEqual(shots[0]["first"], 0)
                self.assertTrue(
                    all(
                        a["endExclusive"] == b["first"]
                        for a, b in zip(shots, shots[1:])
                    )
                )
                self.assertEqual(shots[-1]["endExclusive"], 30 * data["seconds"])
                self.assertEqual(
                    len(shots), (dest / "Hindi.srt").read_text().count("-->")
                )
                with self.assertRaises(ValueError):
                    story.build(args)
                args.import_json = dest / "story.json"
                args.out = dest / "new"
                story.build(args)
                self.assertEqual(
                    (args.out / "Hindi.txt").read_bytes(),
                    (dest / "Hindi.txt").read_bytes(),
                )

    def test_unknown(self):
        with self.assertRaises(ValueError):
            story.build(story.parser().parse_args(["horror", "--topic", "अंतरिक्ष"]))
