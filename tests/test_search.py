import unittest

from common.assistant import REVIEWS
from common.search import by_both, by_meaning, by_words, embed, similarity
from common.tokens import split


class SearchTest(unittest.TestCase):
    def test_similarity(self):
        self.assertAlmostEqual(similarity([1, 2], [2, 4]), 1)
        self.assertAlmostEqual(similarity([1, 0], [0, 1]), 0)

    def test_close_meaning_without_shared_words(self):
        lag, late, price = embed(["audio lag", "Sound is late since the update.", "Premium is too expensive."])
        self.assertGreater(similarity(lag, late), similarity(lag, price) + 0.3)

    def test_every_search_ranks_every_review_once(self):
        for search in (by_words, by_meaning, by_both):
            found = search("audio lag", REVIEWS)
            self.assertEqual(sorted(r["id"] for r in found), [r["id"] for r in REVIEWS])

    def test_word_search_finds_the_exact_code(self):
        self.assertIn("E-417", by_words("error code E-417", REVIEWS)[0]["text"])

    def test_tokens_join_back_to_the_text(self):
        self.assertEqual("".join(split("Pocketwave")), "Pocketwave")


if __name__ == "__main__":
    unittest.main()
