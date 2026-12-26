"""Lesson 8: it feels better, but is it?   Run: python3 -m lessons.08_evals"""
import sys
from importlib import import_module

from common.assistant import FOUND, paste_everything, search_first, use_tools
from common.data import load
from common.grade import grade
from common.llm import GPT, HAIKU, SONNET, NoKey, ask, for_each, models
from common.quiz import compare, pick_questions

VERSIONS = [
    ("Paste everything", paste_everything),
    (f"Find {FOUND}, then answer", search_first),
    ("Use tools", use_tools),
]
LAZY_TEST = 5


def lazy_test(model):
    """What you see if you try a few questions and stop."""
    questions = pick_questions()[:LAZY_TEST]
    scores = {name: sum(grade(q, answer(q, model)[0]) == "right" for q in questions) for name, answer in VERSIONS}
    print(f"\nThe first {LAZY_TEST} questions, {model}")
    for name, right in scores.items():
        print(f"  {name:26}{right} of {LAZY_TEST}")


def lazy_grade(question, answer):
    """The obvious first grader: only the exact words count as declining."""
    if any(accepted.lower() in answer.lower() for accepted in question["accepted"]):
        return "right"
    if "i don't know" in answer.lower():
        return "right" if question["kind"] == "unanswerable" else "declined"
    return "made up"


def grader_mistakes(model):
    lesson = import_module("lessons.02_hallucination")
    _, system, prompt = lesson.STEPS[0]
    reviews = load("reviews")
    for question in load("questions"):
        if question["kind"] in lesson.GROUPS:
            answer = ask(system, prompt(question, reviews), model)
            if lazy_grade(question, answer) != grade(question, answer):
                yield answer


def main():
    for_each(models(HAIKU, SONNET), lazy_test)
    print("\nAll 40 questions")
    compare(VERSIONS, quiet=True)
    for model, wrong in for_each(models(GPT, HAIKU), lambda model: list(grader_mistakes(model))):
        print(f"\nHonest answers of {model} in lesson 2 that a lazy grader marks as made up: {len(wrong)}")
        for answer in wrong:
            print(f"  {answer}")


if __name__ == "__main__":
    try:
        main()
    except (NoKey, RuntimeError) as problem:
        sys.exit(str(problem))
