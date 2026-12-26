# 1. You count words, but pay for something else

Here is one sentence in four languages. Which costs the most to send to a model?

| | Words | Tokens |
|---|---|---|
| The sound is late since the update. | 7 | 8 |
| El sonido llega tarde desde la actualización. | 7 | 8 |
| Der Ton kommt seit dem Update verzögert. | 7 | 10 |
| अपडेट पछि आवाज ढिलो आउँछ। | 5 | 10 |

The Nepali one has the fewest words, and it costs as much as the German one.

## Why

A model doesn't read words. It reads **tokens**, small pieces of text, and you pay for each one.

Common words stay whole. Others get cut up:

    update       update
    TalkBack     Talk | Back
    E-417        E | - | 417
    Pocketwave   Pocket | wave

Languages the model saw less of usually get cut into more pieces.

## How it works

The list of pieces is made once, before the model is trained. Start with single characters. Find the two neighbours that
appear together most often in a mountain of text, and glue them into one piece. Repeat, many thousands of times. Common
words end up as one piece, rare ones stay in parts. This recipe is called byte pair encoding, or BPE.

Each piece has a number. The model only ever gets those numbers. That's why spelling is oddly hard for it: ask for the
letters in "TalkBack" and it has to remember them, because it was handed two numbers, not eight letters.

## The fix

Count tokens before you guess a price. See it for yourself:

    python3 -m lessons.01_tokens

Our 200 reviews are 2,442 words but **4,154 tokens**. Send them all with 10,000 questions and you pay about $13.71, just
for the reviews. In lesson 5 we stop sending them all.

## Try this

Add a sentence in your own language to [the lesson](../lessons/01_tokens.py), and guess its tokens first. You'll need
`pip install -r requirements.txt` for new text.

## Good to know

- Each model family cuts text its own way. These counts are for gpt-oss.
- The price is Groq's for gpt-oss-120b in December 2026: $0.33 for a million tokens.

Next: [2. It makes up an answer and sounds sure](02-hallucination.md) | [All lessons](../README.md#pick-a-lesson)
