"""Start here: build the smallest language model.   Run: python3 -m lessons.00_next_word"""
import math
import random
from collections import Counter, defaultdict

from common.data import load

START, END = "<start>", "<end>"


def train(texts):
    """Counts which word follows which. These counts are everything the model knows."""
    follows = defaultdict(Counter)
    for text in texts:
        words = [START, *text.split(), END]
        for word, following in zip(words, words[1:]):
            follows[word][following] += 1
    return follows


def chances(counts, temperature=1.0):
    """Turns counts into chances that add up to 1. Low temperature favours the likeliest word."""
    raised = {word: count ** (1 / temperature) for word, count in counts.items()}
    total = sum(raised.values())
    return {word: value / total for word, value in raised.items()}


def write(follows, dice):
    word, written = START, []
    while True:
        options = chances(follows[word])
        word = dice.choices(list(options), list(options.values()))[0]
        if word == END:
            return " ".join(written)
        written.append(word)


# What each word offers (key) and what "it" is looking for (query), as [a thing, an action, a describing word].
# A real model learns these numbers, and uses thousands of them. We chose them by hand.
KEYS = {"The": [0, 0, 0.5], "phone": [3, 0, 0], "died": [0, 3, 0], "because": [0, 0.5, 0], "it": [1, 0, 0]}
QUERY_OF_IT = [1.5, 0, 0]


def attention(query, keys):
    """How much one word looks at each other word: compare, then turn into shares that add up to 1."""
    scores = {word: sum(q * k for q, k in zip(query, key)) for word, key in keys.items()}
    total = sum(math.exp(score) for score in scores.values())
    return {word: math.exp(score) / total for word, score in scores.items()}


def bars(shares, most=5):
    for word, share in sorted(shares.items(), key=lambda item: -item[1])[:most]:
        print(f"  {word:12}{share:>5.0%}  {'#' * round(share * 40)}")


def main():
    texts = [review["text"] for review in load("reviews")]
    follows = train(texts)

    print('After "in", the next word is:')
    bars(chances(follows["in"]))
    for temperature in (0.3, 3):
        print(f"\nThe same at temperature {temperature}:")
        bars(chances(follows["in"], temperature))

    print("\nReviews it wrote, one word at a time:")
    dice, written = random.Random(4), []
    while len(written) < 5:
        text = write(follows, dice)
        if text not in texts and 5 <= len(text.split()) <= 14:
            written.append(text)
            print(f"  {text}")

    print('\nIn "The phone died because it...", "it" looks at:')
    bars(attention(QUERY_OF_IT, KEYS))


if __name__ == "__main__":
    main()
