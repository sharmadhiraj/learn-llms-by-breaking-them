import unittest

from common.data import load
from data.make_data import make_questions, make_reviews


class DataTest(unittest.TestCase):
    def setUp(self):
        self.reviews = load("reviews")
        self.questions = load("questions")

    def test_files_match_the_script(self):
        self.assertEqual(self.reviews, make_reviews())
        self.assertEqual(self.questions, make_questions(self.reviews))

    def test_sizes(self):
        self.assertEqual(len(self.reviews), 200)
        self.assertEqual(len(self.questions), 40)
        self.assertEqual(len({r["text"] for r in self.reviews}), 200)

    def test_each_lookup_has_exactly_one_review(self):
        for question in self.questions:
            if question["kind"] == "lookup":
                self.assertEqual(len(question["evidence"]), 1, question["question"])

    def test_counts_match_their_evidence(self):
        for question in self.questions:
            if question["kind"] == "count":
                self.assertEqual(question["accepted"], [str(len(question["evidence"]))])
                self.assertGreater(len(question["evidence"]), 0)

    def test_reviews_never_hint_at_unanswerable_questions(self):
        text = " ".join(r["text"].lower() for r in self.reviews)
        for word in ("smartwatch", "television", "founder", "refund", "country", "4.4", "installs"):
            self.assertNotIn(word, text)


if __name__ == "__main__":
    unittest.main()
