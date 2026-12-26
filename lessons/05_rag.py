"""Lesson 5: how does it find the right reviews?   Run: python3 -m lessons.05_rag"""
import sys
from importlib import import_module

from common.assistant import FOUND, REVIEWS, paste_everything, search_first
from common.data import load
from common.llm import GPT_SMALL, HAIKU, SONNET, NoKey
from common.quiz import compare
from common.search import by_both, by_meaning, by_words

SEARCHES = import_module("lessons.04_embeddings").SEARCHES


def compare_searches():
    lookups = [q for q in load("questions") if q["kind"] == "lookup"]
    print(f"{f'in the {FOUND} reviews found':24}{'the exact answer':>18}{'on topic':>12}")
    for name, search in (("By words", by_words), ("By meaning", by_meaning), ("Both together", by_both)):
        exact = sum(q["evidence"][0] in [r["id"] for r in search(q["question"], REVIEWS)[:FOUND]] for q in lookups)
        topic = sum(r["topic"] == t for t, query in SEARCHES.items() for r in search(query, REVIEWS)[:FOUND])
        print(f"{name:24}{f'{exact} of {len(lookups)}':>18}{f'{topic} of {FOUND * len(SEARCHES)}':>12}")


def main():
    compare_searches()
    compare([(f"Find {FOUND}, then answer", search_first)], measured=(GPT_SMALL, HAIKU, SONNET))
    print("\nNext to lesson 3:")
    compare([("Paste everything", paste_everything), (f"Find {FOUND}, then answer", search_first)], quiet=True)


if __name__ == "__main__":
    try:
        main()
    except (NoKey, RuntimeError) as problem:
        sys.exit(str(problem))
