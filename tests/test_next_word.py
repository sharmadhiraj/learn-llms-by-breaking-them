import importlib
import unittest

lesson = importlib.import_module("lessons.00_next_word")


class NextWordTest(unittest.TestCase):
    def test_counts_what_follows(self):
        follows = lesson.train(["the app is slow", "the app crashed"])
        self.assertEqual(follows["the"], {"app": 2})
        self.assertEqual(follows["app"], {"is": 1, "crashed": 1})

    def test_chances_add_up_and_temperature_sharpens(self):
        counts = {"a": 3, "b": 1}
        self.assertEqual(lesson.chances(counts), {"a": 0.75, "b": 0.25})
        cold, hot = lesson.chances(counts, 0.3), lesson.chances(counts, 3)
        self.assertGreater(cold["a"], 0.95)
        self.assertLess(hot["a"], 0.65)
        self.assertAlmostEqual(sum(hot.values()), 1)

    def test_it_looks_at_the_phone(self):
        shares = lesson.attention(lesson.QUERY_OF_IT, lesson.KEYS)
        self.assertAlmostEqual(sum(shares.values()), 1)
        self.assertEqual(max(shares, key=shares.get), "phone")


if __name__ == "__main__":
    unittest.main()
