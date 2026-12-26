import contextlib
import importlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from common import llm
from common.data import load

lesson = importlib.import_module("lessons.02_hallucination")


class LessonTest(unittest.TestCase):
    def test_the_right_review_is_always_shown(self):
        reviews = load("reviews")
        for question in load("questions"):
            if question["kind"] != "count":
                prompt = lesson.with_reviews(question, reviews)
                self.assertEqual(prompt.count("\n- "), lesson.REVIEWS_SHOWN)
                self.assertEqual(prompt, lesson.with_reviews(question, reviews))
                for review in reviews:
                    if review["id"] in question["evidence"]:
                        self.assertIn(review["text"], prompt)

    def test_runs_to_the_end_with_a_fake_model(self):
        printed = io.StringIO()
        with mock.patch.object(lesson, "models", return_value=["m"]), mock.patch.object(lesson, "ask", return_value="I don't know."), contextlib.redirect_stdout(printed):
            lesson.main()
        rows = [line.split()[-3:] for line in printed.getvalue().splitlines() if line.startswith("3. Give")]
        self.assertEqual(rows[1:], [["0", "12", "0"], ["12", "0", "0"]])


class SavedAnswersTest(unittest.TestCase):
    def test_an_answer_is_requested_once_then_replayed(self):
        reply = {"choices": [{"message": {"content": " Hello "}, "finish_reason": "stop"}], "usage": {"total_tokens": 3}}
        with tempfile.TemporaryDirectory() as folder, \
                mock.patch.object(llm, "SAVED", Path(folder)), \
                mock.patch.object(llm, "send", return_value=reply) as send:
            self.assertEqual(llm.ask("a", "b", "m"), "Hello")
            self.assertEqual(llm.ask("a", "b", "m"), "Hello")
            send.assert_called_once()
            self.assertNotIn("Bearer", next(Path(folder).iterdir()).read_text())


if __name__ == "__main__":
    unittest.main()
