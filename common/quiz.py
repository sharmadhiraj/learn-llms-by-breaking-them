"""Asks the test questions and counts how many come back right."""
from collections import Counter

from common.data import load
from common.grade import grade
from common.llm import HAIKU, SONNET, for_each, models

KINDS = {"lookup": "find a detail", "count": "count", "unanswerable": "no answer"}
RULES = (
    "You answer questions about user reviews of Pocketwave, a podcast app. Reply in one short sentence and write "
    "numbers as digits. Use only the reviews you are given. If they do not say, reply exactly: \"I don't know.\""
)


def pick_questions():
    questions = load("questions")
    return [q for kind in KINDS for q in questions if q["kind"] == kind]


def show(reviews):
    return "\n".join(f"- (version {r['version']}, {r['stars']} stars) {r['text']}" for r in reviews)


def run(name, answer, model, quiet=False):
    """answer(question, model) returns the reply and how many tokens of reviews it read."""
    right, asked, tokens = Counter(), Counter(), 0
    if not quiet:
        print(f"\n{name}, {model}")
    for question in pick_questions():
        reply, read = answer(question, model)
        outcome = grade(question, reply)
        right[question["kind"]] += outcome == "right"
        asked[question["kind"]] += 1
        tokens += read
        if not quiet:
            print(f"  [{outcome}] {question['question']}\n      {reply or '(ran out of room while thinking)'}")
    return name, right, asked, tokens // sum(asked.values())


def compare(versions, measured=(HAIKU, SONNET), quiet=False):
    """One table per model, one row per version of the assistant."""
    tables = for_each(models(*measured), lambda model: [run(name, answer, model, quiet) for name, answer in versions])
    for model, rows in tables:
        print(f"\n{model:26}" + "".join(f"{title:>15}" for title in KINDS.values()) + f"{'tokens read':>14}")
        for name, right, asked, tokens in rows:
            scores = "".join(f"{f'{right[kind]} of {asked[kind]}':>15}" for kind in KINDS)
            print(f"{name:26}{scores}{tokens:>14,}")
