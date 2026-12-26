"""Three ways to find reviews: by words, by meaning, and both together."""
import math
import re

from common.store import remember

EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
RANK_SOFTENER = 60  # the usual value for merging rankings


def embed(texts):
    return remember("vectors", texts, _compute)


def _compute(texts):
    from fastembed import TextEmbedding
    return [[round(float(n), 3) for n in vector] for vector in TextEmbedding(EMBEDDING_MODEL).embed(texts)]


def similarity(a, b):
    """1 is the same direction, so the same meaning. Around 0 is unrelated."""
    return sum(x * y for x, y in zip(a, b)) / (math.hypot(*a) * math.hypot(*b))


def words(text):
    return set(re.findall(r"\w+", text.lower()))


def by_words(query, reviews):
    """Reviews sharing the most words with the query, best first."""
    wanted = words(query)
    return sorted(reviews, key=lambda r: -len(wanted & words(r["text"])))


def by_meaning(query, reviews):
    """Reviews closest in meaning to the query, best first."""
    wanted, *vectors = embed([query] + [r["text"] for r in reviews])
    scores = {r["id"]: similarity(wanted, vector) for r, vector in zip(reviews, vectors)}
    return sorted(reviews, key=lambda r: -scores[r["id"]])


def by_both(query, reviews):
    """A review near the top of either list ends up near the top."""
    scores = dict.fromkeys((r["id"] for r in reviews), 0)
    sharing_a_word = [r for r in by_words(query, reviews) if words(query) & words(r["text"])]
    for ranking in (sharing_a_word, by_meaning(query, reviews)):
        for rank, review in enumerate(ranking, 1):
            scores[review["id"]] += 1 / (RANK_SOFTENER + rank)
    return sorted(reviews, key=lambda r: -scores[r["id"]])
