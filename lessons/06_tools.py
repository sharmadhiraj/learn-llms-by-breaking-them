"""Lesson 6: why can't it count complaints?   Run: python3 -m lessons.06_tools"""
import sys

from common.assistant import FOUND, paste_everything, search_first, use_tools
from common.llm import GPT_SMALL, HAIKU, SONNET, NoKey, for_each, models
from common.quiz import compare, pick_questions


def show_one_loop(question, model):
    steps = []
    reply, _ = use_tools(question, model, steps)
    print(f"{model}: {question['question']}")
    for name, inputs in steps:
        print(f"  the model asks for {name} {inputs}, our code runs it")
    print(f"  the model answers: {reply}")


def main():
    for words in ("sound is late", "Which earbuds", "dashboard screen"):
        question = next(q for q in pick_questions() if words in q["question"])
        for_each(models(GPT_SMALL, HAIKU, SONNET), lambda model: show_one_loop(question, model))
        print()
    compare([("Use tools", use_tools)])
    print("\nNext to lessons 3 and 5:")
    versions = [("Paste everything", paste_everything), (f"Find {FOUND}, then answer", search_first)]
    compare([*versions, ("Use tools", use_tools)], quiet=True)


if __name__ == "__main__":
    try:
        main()
    except (NoKey, RuntimeError) as problem:
        sys.exit(str(problem))
