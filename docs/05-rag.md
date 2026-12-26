# 5. It answers from the wrong reviews

Lesson 2 worked because the right review was handed to the model. In a real app nobody does that. The app has to find it.

So: search first, then give the model only what you found. This is **RAG**, short for retrieval-augmented generation. A
big name for "look it up before you answer".

    question  ->  search 200 reviews  ->  best 5  ->  model  ->  answer

## How it works

1. **Once, before any question:** cut your texts into pieces, turn each into an embedding, and store them.
2. **For each question:** embed the question, find the closest pieces, and paste them into the prompt.
3. **The model** reads the question and those pieces, and answers from them.

The model itself never changes. New review today? Add it to the store, and the next answer can use it. That's the big
difference from fine-tuning, where new facts mean more training.

To mix two searches, we use their rankings, not their scores, because the scores mean different things. A review gets
points for being near the top of each list: 1 / (60 + its place). Add them up and sort. This is called reciprocal rank
fusion, and it's [ten lines](../common/search.py).

## The search decides everything

I asked which earbuds a user complained about. The answer, Galaxy Buds, is right there in a review. I tried three
models, and all three missed it.

They were not wrong. The search had put that review in 8th place, and we only pass on 5. **If the search misses it, the
model never had a chance.** When your RAG app gives a bad answer, look at what it found before you blame the model.

## Which search is best?

In lesson 4, searching by meaning won easily. Here it is again, on two kinds of question:

| In the 5 reviews found | An exact detail, like E-417 | A topic, in other words |
|---|---|---|
| Matching words | **12 of 12** | 18 of 45 |
| Matching meaning | 9 of 12 | **32 of 45** |
| Both together | 11 of 12 | 24 of 45 |

The simple word search beats the clever one at exact names and codes. Meaning wins when people use other words. Real
questions come in both kinds, so many apps combine the two. That's what our assistant does, and as you can see, it's a
compromise, not magic.

## Did it help?

| | Find a detail | Count | Say "I don't know" when it should | Tokens of reviews read |
|---|---|---|---|---|
| Claude Haiku 5.5, paste everything | 12 of 12 | 11 of 16 | 12 of 12 | 4,154 |
| Claude Haiku 5.5, find 5 first | 10 of 12 | **0 of 16** | 12 of 12 | **112** |
| Claude Sonnet 5.6, find 5 first | 11 of 12 | **0 of 16** | 12 of 12 | **112** |
| gpt-oss-20b, find 5 first | 11 of 12 | **0 of 16** | 12 of 12 | **112** |

It reads 37 times less and still finds almost every detail. That's what makes it work for 200,000 reviews, where pasting
everything can't.

But look at the counting. Ask how many people complain about ads, and all three say 5, because they were shown 5. The real
number is 22. Three models, 48 tries, not one right. Sonnet costs 20 times more than Haiku and does no better, because the
answer isn't in front of it. Lesson 6 fixes that.

    python3 -m lessons.05_rag

## Try this

In [`common/assistant.py`](../common/assistant.py), `FOUND = 5` is how many reviews we pass on. Set it to 8 and the
earbuds come into view. What does that cost, and what does it still not fix?

## Good to know

- My 12 detail questions share words with the reviews, which gives word search an easy win. Your users won't be so kind.
- Our reviews are one line each. Long documents must first be cut into pieces, and where you cut matters a lot.

Next: [6. Ask how many people complained, get a wild guess](06-tools.md) | [All lessons](../README.md#pick-a-lesson)
