"""Lesson 1: what does the model actually see?   Run: python3 -m lessons.01_tokens"""
from common.assistant import REVIEWS
from common.quiz import show
from common.tokens import split

SAME_SENTENCE = {
    "English": "The sound is late since the update.",
    "Spanish": "El sonido llega tarde desde la actualización.",
    "German": "Der Ton kommt seit dem Update verzögert.",
    "Nepali": "अपडेट पछि आवाज ढिलो आउँछ।",
}
WORDS = ["update", "TalkBack", "E-417", "Pocketwave"]
DOLLARS_PER_MILLION = 0.33  # gpt-oss-120b input on Groq, December 2026


def main():
    print("One word is not one token:")
    for word in WORDS:
        print(f"  {word:12} {' | '.join(split(word))}")

    print("\nThe same sentence, four languages:")
    print(f"  {'':10}{'words':>6}{'tokens':>8}")
    for language, sentence in SAME_SENTENCE.items():
        print(f"  {language:10}{len(sentence.split()):>6}{len(split(sentence)):>8}")

    text = show(REVIEWS)
    tokens = len(split(text))
    print(f"\nAll {len(REVIEWS)} reviews: {len(text.split()):,} words, {tokens:,} tokens")
    print(f"Sent with 10,000 questions: ${tokens * 10_000 / 1e6 * DOLLARS_PER_MILLION:.2f}")


if __name__ == "__main__":
    main()
