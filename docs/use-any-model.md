# Use any model

The lessons work with any model that offers an OpenAI-style chat address. Most do.

1. Copy `.env.example` to `.env`.
2. Fill in three lines: the address, your key and the model's name.
3. Run `pip install -r requirements.txt`, then any lesson.

| | `LLM_URL` |
|---|---|
| OpenAI | `https://api.openai.com/v1/chat/completions` |
| Gemini | `https://generativelanguage.googleapis.com/v1beta/openai/chat/completions` |
| Claude | `https://api.anthropic.com/v1/chat/completions` |
| Grok | `https://api.x.ai/v1/chat/completions` |
| Groq | `https://api.groq.com/openai/v1/chat/completions` |
| OpenRouter | `https://openrouter.ai/api/v1/chat/completions` |
| Ollama, on your computer | `http://localhost:11434/v1/chat/completions` |

Copy the model's name from the provider's own site. For Ollama, any text works as the key.

## Good to know

- Lesson 6 needs a model that can call tools.
- If you get "too many requests" errors, set `LLM_PAUSE=5` to wait 5 seconds between questions.
- Your numbers will differ from the ones in these pages. That's the fun part: see where your model breaks.
- To get the original answers back, remove `.env`. They stay in `saved/`.

[All lessons](../README.md#pick-a-lesson)
