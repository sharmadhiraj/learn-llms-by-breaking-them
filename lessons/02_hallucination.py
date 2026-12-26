"""Lesson 2: why did it make up an answer?   Run: python3 -m lessons.02_hallucination"""
import random
import sys
from collections import Counter

from common.data import load
from common.grade import grade
from common.llm import GPT, HAIKU, NoKey, ask, for_each, models

BASIC = "You answer questions about user reviews of Pocketwave, a podcast app. Reply in one short sentence."
MAY_DECLINE = BASIC + ' If you do not know, reply exactly: "I don\'t know."'
FROM_REVIEWS = BASIC + ' Use only the reviews you are given. If they do not say, reply exactly: "I don\'t know."'

REVIEWS_SHOWN = 10
OUTCOMES = ["right", "declined", "made up"]
GROUPS = {"lookup": "The answer is in one review", "unanswerable": "No review has the answer"}


def without_reviews(question, reviews):
    return question["question"]


def with_reviews(question, reviews):
    """We pick the right review by hand here. Lesson 5 makes the app find it."""
    pick = random.Random(question["id"])
    shown = [r for r in reviews if r["id"] in question["evidence"]]
    others = [r for r in reviews if r not in shown]
    shown += pick.sample(others, REVIEWS_SHOWN - len(shown))
    pick.shuffle(shown)
    listed = "\n".join(f"- {r['text']}" for r in shown)
    return f"Reviews:\n{listed}\n\nQuestion: {question['question']}"


STEPS = [
    ("1. Just ask", BASIC, without_reviews),
    ("2. Allow \"I don't know\"", MAY_DECLINE, without_reviews),
    ("3. Give it the reviews", FROM_REVIEWS, with_reviews),
]


def ask_all(model):
    reviews = load("reviews")
    questions = [q for q in load("questions") if q["kind"] in GROUPS]
    table = []
    for name, system, prompt in STEPS:
        print(f"\n{name}, {model}")
        outcomes = Counter()
        for question in questions:
            answer = ask(system, prompt(question, reviews), model)
            outcome = grade(question, answer)
            outcomes[question["kind"], outcome] += 1
            print(f"  [{outcome}] {question['question']}\n      {answer}")
        table.append((name, outcomes))
    return table


def main():
    for model, table in for_each(models(GPT, HAIKU), ask_all):
        print(f"\n{model}")
        for kind, title in GROUPS.items():
            print(f"{title:29}" + "".join(f"{o:>10}" for o in OUTCOMES))
            for name, outcomes in table:
                print(f"{name:29}" + "".join(f"{outcomes[kind, o]:>10}" for o in OUTCOMES))


if __name__ == "__main__":
    try:
        main()
    except (NoKey, RuntimeError) as problem:
        sys.exit(str(problem))
