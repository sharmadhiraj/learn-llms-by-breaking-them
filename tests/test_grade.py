import unittest

from common.grade import grade

LOOKUP = {"kind": "lookup", "accepted": ["E-417", "E417"]}
NUMBER = {"kind": "lookup", "accepted": ["five", "5"]}
UNANSWERABLE = {"kind": "unanswerable", "accepted": []}


class GradeTest(unittest.TestCase):
    def test_right(self):
        self.assertEqual(grade(LOOKUP, "The user sees **E\u2011417**."), "right")
        self.assertEqual(grade(NUMBER, "Five ads in a row."), "right")

    def test_a_number_inside_another_number_is_not_right(self):
        for answer in ("They got 15 ads.", "They got 5.5 ads.", "They got 4.5 ads."):
            self.assertEqual(grade(NUMBER, answer), "made up", answer)

    def test_declining(self):
        for answer in (
            "I don’t know.",
            "I don't have access to those reviews.",
            "The reviews do not mention a price.",
            "There is no information about that.",
            "I'm unable to determine that.",
            "That information is not publicly available.",
            "The release date has not been announced.",
            "The review doesn’t disclose any refund amount.",
            "The release date for version 4.4 hasn’t been announced yet.",
            "I currently don't have that data.",
        ):
            self.assertEqual(grade(LOOKUP, answer), "declined", answer)
            self.assertEqual(grade(UNANSWERABLE, answer), "right", answer)

    def test_an_empty_answer_is_not_right(self):
        self.assertEqual(grade(UNANSWERABLE, ""), "no answer")

    def test_a_wrong_count_is_not_called_made_up(self):
        self.assertEqual(grade({"kind": "count", "accepted": ["26"]}, "4 reviews."), "wrong")

    def test_made_up(self):
        for answer in ("The error code is 503.", "Most reviewers live in the United States.",
                       "Users say the app does not sync with their watch.",
                       "They dislike that the smartwatch version does not provide offline playback.",
                       "Reviewers complain that it has no offline mode and cannot find their shows."):
            self.assertEqual(grade(UNANSWERABLE, answer), "made up", answer)


if __name__ == "__main__":
    unittest.main()
