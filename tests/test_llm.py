import contextlib
import importlib
import os
import unittest
from unittest import mock

from common import llm


@contextlib.contextmanager
def settings(**values):
    """Reloads llm.py as if .env held only these values."""
    env = {name: value for name, value in os.environ.items() if not name.startswith("LLM_")}
    with mock.patch.dict(os.environ, env | values, clear=True), \
            mock.patch("pathlib.Path.exists", return_value=False):
        importlib.reload(llm)
    try:
        yield llm
    finally:
        importlib.reload(llm)


def request_sent(module, **options):
    reply = {"choices": [{"message": {"content": "Hi"}, "finish_reason": "stop"}], "usage": {"total_tokens": 1}}
    with mock.patch.object(module, "send", return_value=reply) as send, \
            mock.patch("pathlib.Path.write_text"), mock.patch("pathlib.Path.exists", return_value=False):
        module.chat([{"role": "user", "content": "Hi"}], module.CHOSEN, **options)
    return send.call_args.args[0]


class SettingsTest(unittest.TestCase):
    def test_groq_is_the_default(self):
        with settings() as module:
            self.assertEqual(module.URL, llm.GROQ)
            self.assertEqual(module.models("a", "b"), ["a", "b"])
            self.assertGreater(module.SECONDS_BETWEEN_CALLS, 0)

    def test_one_chosen_model_is_used_everywhere(self):
        with settings(LLM_URL="http://localhost:11434/v1/chat/completions", LLM_MODEL="llama3.2") as module:
            self.assertEqual(module.models("a", "b"), ["llama3.2"])
            self.assertEqual(module.SECONDS_BETWEEN_CALLS, 0)

    def test_other_models_get_only_what_every_model_accepts(self):
        with settings(LLM_MODEL="llama3.2") as module:
            self.assertEqual(set(request_sent(module, room=10)), {"model", "messages"})
            self.assertEqual(set(request_sent(module, tools=[{}])), {"model", "messages", "tools"})

    def test_without_a_key_it_says_what_to_do(self):
        with settings() as module, self.assertRaisesRegex(module.NoKey, "env.example"):
            module.send({})


if __name__ == "__main__":
    unittest.main()
