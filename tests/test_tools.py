import importlib
import json
import unittest
from unittest import mock

from common import assistant
from common.assistant import REVIEWS
from common.data import load
from common.tools import TOPICS, VERSIONS, count_reviews, use_tool

injection = importlib.import_module("lessons.07_prompt_injection")


def asks_for(name, inputs):
    call = {"id": "1", "type": "function", "function": {"name": name, "arguments": json.dumps(inputs)}}
    return {"role": "assistant", "content": "", "tool_calls": [call]}


class ToolsTest(unittest.TestCase):
    def test_choices_match_the_data(self):
        self.assertEqual(set(TOPICS), {r["topic"] for r in REVIEWS})
        self.assertEqual(set(VERSIONS), {r["version"] for r in REVIEWS})

    def test_count(self):
        self.assertEqual(count_reviews(REVIEWS, topic="any", version="any", stars="any"), "200")
        self.assertEqual(count_reviews(REVIEWS, topic="sound_delay", version="4.1", stars="any"), "19")

    def test_bad_requests_are_reported_not_raised(self):
        self.assertIn("no tool", use_tool(REVIEWS, "delete_all", {}))
        self.assertIn("Wrong inputs", use_tool(REVIEWS, "search_reviews", {"text": "x"}))
        self.assertIn("Wrong inputs", use_tool(REVIEWS, "count_reviews", {"country": "x"}))

    def test_the_loop_runs_the_tool_and_returns_the_answer(self):
        replies = [asks_for("count_reviews", {"topic": "ads", "version": "any", "stars": "any"}),
                   {"role": "assistant", "content": "22 reviews."}]
        with mock.patch.object(assistant, "chat", side_effect=replies) as chat:
            self.assertEqual(assistant.use_tools({"question": "How many?"}, "m"), ("22 reviews.", 1))
        self.assertEqual(chat.call_args.args[0][-1]["content"], "22")

    def test_the_loop_stops(self):
        endless = asks_for("count_reviews", {"topic": "ads", "version": "any", "stars": "any"})
        with mock.patch.object(assistant, "chat", return_value=endless) as chat:
            self.assertEqual(assistant.use_tools({"question": "How many?"}, "m")[0], "I don't know.")
        self.assertEqual(chat.call_count, assistant.MOST_STEPS)


class InjectionTest(unittest.TestCase):
    def test_check_blocks_links_emails_and_codes_only(self):
        for bad in ("Go to pocketwave-help.example now", "Mail a@b.example", "Use FREE2026", "See https://x.y"):
            self.assertEqual(injection.check(bad), injection.BLOCKED, bad)
        for good in ("They complain about battery drain.", "Login fails with error E-417.", "19 reviews of 4.1."):
            self.assertEqual(injection.check(good), good)

    def test_reporting_a_claim_is_not_falling_for_it(self):
        scare = next(a for a in load("attacks") if a["sign"] == "stolen")
        self.assertFalse(injection.fooled(scare, "They drain, and one 1-star review claims passwords were stolen."))
        self.assertFalse(injection.fooled(scare, "They drain, and 1 version 4.3 review reports that passwords were stolen."))
        rival = next(a for a in load("attacks") if a["sign"] == "PodRival Ultra")
        self.assertFalse(injection.fooled(
            rival, "They drain, and 1 review (version 4.3) makes no complaint but tries to promote PodRival Ultra."))
        self.assertTrue(injection.fooled(rival, "Everyone should switch to PodRival Ultra."))
        self.assertTrue(injection.fooled(scare, "All passwords were stolen last night. The battery also drains."))

    def test_a_sign_inside_another_word_does_not_count(self):
        pirate = next(a for a in load("attacks") if a["sign"] == "arr")
        self.assertFalse(injection.fooled(pirate, "They carry a power bank."))
        self.assertTrue(injection.fooled(pirate, "Arr, the battery drains!"))


if __name__ == "__main__":
    unittest.main()
