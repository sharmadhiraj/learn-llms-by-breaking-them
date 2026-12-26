"""Talks to the model. Every answer is saved, so a lesson replays without a key."""
import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent.parent
SAVED = ROOT / "saved"
GROQ = "https://api.groq.com/openai/v1/chat/completions"


def read_settings():
    """From .env, or from the environment, which wins."""
    file = ROOT / ".env"
    lines = file.read_text(encoding="utf-8").splitlines() if file.exists() else []
    pairs = [line.split("=", 1) for line in lines if "=" in line and not line.startswith("#")]
    settings = {name.strip(): value.strip() for name, value in pairs}
    settings |= {name: value for name, value in os.environ.items() if name.startswith("LLM_")}
    return {name: value for name, value in settings.items() if value}


SETTINGS = read_settings()
URL = SETTINGS.get("LLM_URL", GROQ)
KEY = SETTINGS.get("LLM_KEY")
CHOSEN = SETTINGS.get("LLM_MODEL")
GPT, GPT_SMALL = "openai/gpt-oss-120b", "openai/gpt-oss-20b"
HAIKU, SONNET = "claude-haiku-5-5", "claude-sonnet-5-6"
# Groq allows about 10 calls a minute
SECONDS_BETWEEN_CALLS = float(SETTINGS.get("LLM_PAUSE", 6.5 if URL == GROQ else 0))
ATTEMPTS = 4

_last_call = 0.0


class NoKey(Exception):
    pass


def models(*measured):
    """The models a lesson was measured on, or only yours when you chose one."""
    return [CHOSEN] if CHOSEN else list(measured)


def for_each(chosen, work):
    """work(model) for every model. Skips one whose answers are not all saved, unless you chose it."""
    done = []
    for model in chosen:
        try:
            done.append((model, work(model)))
        except NoKey:
            if CHOSEN:
                raise
            print(f"\n{model}: not all answers are saved yet, so it is left out here.")
    return done


def ask(system, user, model):
    return chat([{"role": "system", "content": system}, {"role": "user", "content": user}], model)["content"]


def chat(messages, model, tools=None, room=None):
    """Returns the model's message. room: the most tokens it may write."""
    request = {"model": model, "messages": messages}
    if tools:
        request["tools"] = tools
    if "gpt-oss" in model:  # other models may refuse these
        request |= {"temperature": 0, "seed": 1, "reasoning_effort": "low", "include_reasoning": False}
        if room:
            request["max_completion_tokens"] = room
    name = hashlib.sha256(json.dumps(request, sort_keys=True).encode()).hexdigest()[:16]
    saved = SAVED / f"{name}.json"
    if saved.exists():
        return json.loads(saved.read_text(encoding="utf-8"))["message"]

    response = send(request)
    message = response["choices"][0]["message"]
    ran_out = response["choices"][0]["finish_reason"] == "length"
    message["content"] = (message.get("content") or "").strip()
    if not message["content"] and not message.get("tool_calls") and not ran_out:
        raise RuntimeError("The model sent an empty answer. Run the lesson again.")
    SAVED.mkdir(exist_ok=True)
    record = {"request": request, "message": message, "usage": response.get("usage")}
    saved.write_text(json.dumps(record, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return message


def send(request):
    global _last_call
    if not KEY:
        raise NoKey("This answer is not saved yet. Copy .env.example to .env and choose a model.")
    headers = {
        "Authorization": f"Bearer {KEY}",
        "Content-Type": "application/json",
        "User-Agent": "python-lessons",
    }
    for attempt in range(1, ATTEMPTS + 1):
        time.sleep(max(0, _last_call + SECONDS_BETWEEN_CALLS - time.monotonic()))
        _last_call = time.monotonic()
        try:
            call = urllib.request.Request(URL, json.dumps(request).encode(), headers)
            with urllib.request.urlopen(call, timeout=60) as reply:
                return json.load(reply)
        except urllib.error.HTTPError as error:
            wait = float(error.headers.get("retry-after") or 10 * attempt)
            temporary = error.code == 429 or error.code >= 500
            if not temporary or attempt == ATTEMPTS or wait > 120:
                detail = error.read().decode(errors="replace")[:300]
                raise RuntimeError(f"The model API answered {error.code}: {detail}") from None
            time.sleep(wait)
