"""Lesson 4: how does "audio lag" match "sound is late"?   Run: python3 -m lessons.04_embeddings"""
from common.assistant import REVIEWS
from common.search import by_meaning, by_words, embed, similarity, words

PAIRS = [
    ("audio lag", "Sound is late since the update."),
    ("audio lag", "El sonido llega tarde desde la actualización."),
    ("audio lag", "Premium is too expensive."),
]
# The words a user might type for each topic
SEARCHES = {
    "sound_delay": "audio lag",
    "battery": "drains my phone",
    "downloads": "offline listening is broken",
    "ads": "too much advertising",
    "login": "locked out of my profile",
    "crash": "app shuts down unexpectedly",
    "sleep_timer": "stop playing when I fall asleep",
    "android_auto": "use it in my vehicle",
    "price": "costs too much",
}
TOP = 10


def on_topic(topic, found):
    return sum(review["topic"] == topic for review in found)


def main():
    a, b = PAIRS[0]
    print(f'"{a}" becomes {len(embed([a])[0])} numbers: {embed([a])[0][:4]} ...\n')
    print(f"{'closeness':>9}  {'shared words':>12}")
    for a, b in PAIRS:
        closeness = similarity(*embed([a, b]))
        print(f"{closeness:>9.2f}  {len(words(a) & words(b)):>12}  {a} / {b}")

    print(f"\n{f'on topic in the top {TOP}':36}{'by words':>10}{'by meaning':>12}")
    totals = [0, 0]
    for topic, search in SEARCHES.items():
        matched = [r for r in by_words(search, REVIEWS) if words(search) & words(r["text"])]
        scores = [on_topic(topic, matched[:TOP]), on_topic(topic, by_meaning(search, REVIEWS)[:TOP])]
        totals = [total + score for total, score in zip(totals, scores)]
        print(f"{search:36}{scores[0]:>10}{scores[1]:>12}")
    print(f"{f'Total of {TOP * len(SEARCHES)}':36}{totals[0]:>10}{totals[1]:>12}")


if __name__ == "__main__":
    main()
