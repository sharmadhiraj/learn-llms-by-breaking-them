"""Lesson 3: why not paste in everything?   Run: python3 -m lessons.03_context_window"""
import sys

from common.assistant import REVIEWS, paste_everything
from common.llm import NoKey
from common.quiz import compare, pick_questions, show
from common.tokens import split

SMALL_WINDOW = 1_000
MODEL_WINDOW = 131_072


def newest_that_fit(window):
    fits, used = [], 0
    for review in reversed(REVIEWS):
        used += len(split(show([review])))
        if used > window:
            break
        fits.append(review["id"])
    return fits


def main():
    fits = newest_that_fit(SMALL_WINDOW)
    lookups = [q for q in pick_questions() if q["kind"] == "lookup"]
    lost = [q for q in lookups if q["evidence"][0] not in fits]
    print(f"A window of {SMALL_WINDOW:,} tokens holds the newest {len(fits)} of {len(REVIEWS)} reviews.")
    print(f"The answer to {len(lost)} of {len(lookups)} detail questions falls outside it.")

    each = len(split(show(REVIEWS))) / len(REVIEWS)
    print(f"\nThe window of gpt-oss is {MODEL_WINDOW:,} tokens, about {MODEL_WINDOW / each:,.0f} reviews like these.")

    compare([("Paste everything", paste_everything)])


if __name__ == "__main__":
    try:
        main()
    except (NoKey, RuntimeError) as problem:
        sys.exit(str(problem))
