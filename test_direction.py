import unittest
import numpy as np
from blocking import move, travel
from shot_review import inspect, problems
from classic import load


class DirectionTests(unittest.TestCase):
    def test_moves(self):
        self.assertEqual(
            move(1, 0, "go", (150, 310, 1), (230, 240, 1.5)),
            (1, 0, "go", 190, 275, 1, 1.5, 80, -70),
        )
        for m in ["glide", "catch", "settle", "follow"]:
            self.assertEqual(travel(0, m), 0)
            self.assertEqual(travel(1, m), 1)
            self.assertTrue(
                np.all(np.diff([travel(x, m) for x in np.linspace(0, 1, 31)]) >= 0)
            )
        with self.assertRaises(ValueError):
            travel(0.3, "bad")

    def test_zoom_only(self):
        rows = [move(i, 0, "room", (225, 400, 1), (225, 400, 1.45)) for i in range(5)]

        def fake(n, w, locked):
            return np.full((224, w, 3), 30 if locked else n % 255, np.uint8)

        result = inspect(rows, [0, 54, 108, 162, 216, 270], fake)
        self.assertEqual(
            {p["check"] for p in problems(result)}, {"action", "framing", "detail"}
        )

    def test_working_examples(self):
        for slug in ["ghanti", "lantern"]:
            _, _, rows, cuts, frame, _ = load(slug)
            self.assertEqual(problems(inspect(rows, cuts, frame)), [])
