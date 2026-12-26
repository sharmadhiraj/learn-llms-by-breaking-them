# Learn LLMs by Breaking Them: project guide

A teaching repo: a starting lesson (0) and 8 more, one feature (questions about app reviews), for developers new to AI. Clarity for the reader
beats features.

## Commands

- `python3 -m unittest`: all tests, no network
- `python3 -m data.make_data`: rewrite `reviews.json` and `questions.json` after editing the script, never edit them by hand
- `python3 -m lessons.02_hallucination`: run a lesson (`.venv/bin/python` when it needs new vectors), asks the model only for answers missing from `saved/`

## Rules

- Each lesson: one short file in `lessons/`, one page in `docs/`: open with the failure itself, then why, how it works
  (the real mechanism, not only the fix), the fix, did it help, try this, good to know, and links to the next lesson and the list.
- Writing: first person, plain words, short sentences, a real example before any term. Name a concept only after showing
  it. No jargon, no filler, no summary of what was just said. A page takes a few minutes to read.
- Replaying a lesson needs the standard library only. `tiktoken` and `fastembed` are imported only when a text is not in
  `saved/tokens.json` or `saved/vectors.json`. No AI framework.
- Numbers in the docs come from a real run whose answers are in `saved/`. If a failure does not happen, say so.
- One topic per review, so counts have one right answer. A lookup answer appears in exactly one review (tested).
- Any change to a prompt, the model or the settings makes new `saved/` files. Delete the old ones.
- All data is made up. Never add real reviews.
- Measured models: Claude Haiku 5.5 and Sonnet 5.6 (lessons 3, 5, 6, 7, 8), `openai/gpt-oss-120b` (2, 8 and the coupon
  attack in 7) with Haiku in 2 and 8, `openai/gpt-oss-20b` (search in 5, three examples in 6). Each lesson names its own.
  Settings: `docs/use-any-model.md`.
- Search `saved/` for private details before every commit.
- A stopped lesson continues where it was. `LLM_PAUSE` sets the seconds between calls.
- Any OpenAI-style model must keep working: send only `model`, `messages` and `tools` to models other than gpt-oss.
- The docs name the model behind a number, never the plan or account it ran on.

## Known limits

- `common/grade.py` uses word rules. Read the printed answers after a run and add any misread sentence to
  `tests/test_grade.py`.
