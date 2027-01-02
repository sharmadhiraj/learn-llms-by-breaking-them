# 8. It feels better, but is it?

You have three versions of the assistant. You try a few questions on each and pick the winner:

| First 5 questions, Claude Haiku 5.5 | Right |
|---|---|
| Paste everything | **5 of 5** |
| Find 5 first | 4 of 5 |
| Use tools | 4 of 5 |

Paste everything it is! Now the same three with all 40 questions:

| | Find a detail | Count | Say "I don't know" when it should | All |
|---|---|---|---|---|
| Paste everything | 12 of 12 | 11 of 16 | 12 of 12 | 35 of 40 |
| Find 5 first | 10 of 12 | 0 of 16 | 12 of 12 | 22 of 40 |
| Use tools | 11 of 12 | 16 of 16 | 12 of 12 | **39 of 40** |

The winner changed. The first five questions all asked for a detail, so they could never show that one version can't
count.

## Look at more than the score

The same test with Claude Sonnet 5.6, a bigger model:

| | All | Tokens of reviews read |
|---|---|---|
| Paste everything | 39 of 40 | 4,154 |
| Find 5 first | 23 of 40 | 112 |
| Use tools | 39 of 40 | **61** |

A draw at the top. So look at the price: pasting reads 68 times more, on a model that costs 20 times more than Haiku. And
Haiku with tools also scores 39. The small model ties for first, and you'd never know without the table.

That's what an **eval** is for: a fixed set of questions with known answers, run again after every change.
It's the least glamorous part of building with AI, and the one that tells you if anything else worked.

## How it works

Every eval has three parts: questions, answers you trust, and a way to compare.

How sure can you be of a score? Imagine a version that is truly right 90% of the time. On 40 questions you'd expect 36,
but luck alone will move that between about 32 and 40. So a gap of one or two questions means nothing, and a gap of 16 means
a lot. More questions shrink the luck, but slowly: four times as many questions cuts it in half.

And keep some questions aside. If you change the prompt until all 40 pass, you may have taught it those 40 and nothing
else.

## Test the test

Now the surprising part. In lesson 2, Claude had no reviews and said so, 24 times out of 24:

> I don't have any review data in front of me, so I can't tell you how many ads a user got.

Perfect behaviour. But suppose your grader only accepts the words "I don't know". It would report:

| Made-up answers | Claude Haiku 5.5 | gpt-oss-120b |
|---|---|---|
| Lazy grader | **24** of 24 | 23 of 24 |
| What really happened | **0** of 24 | 18 of 24 |

The most honest model gets the worst score possible, and you'd throw it out. The number looked precise. It was measuring
the wrong thing.

So before you trust a score, read the answers behind it. Doing that here led to fixing the grader more than once.

    python3 -m lessons.08_evals

## Make your own

1. Write 20 questions your users really ask, with the right answers. A plain file is enough.
2. Mix the kinds. Include some that have no answer.
3. Score every version on all of them. Look at each kind, not only the total.
4. When something goes wrong in real life, add it to the list. That's how the list gets good.

## Good to know

- One run of 40 questions is small. 39 against 35 is a hint. 16 of 16 against 0 of 16 is an answer.
- Ask a model the same thing twice and it may answer differently. Before you believe a small gap, run one version three times
  and see how far its score moves on its own.
- Here, plain code can check every answer, because the right ones are known. For open questions like "is this a good
  reply?", people often let a second model judge. Then you have to test the judge too.

That's all eight. Next: [the words you'll hear, and when they matter](other-concepts.md), or go and
[break your own model](use-any-model.md).

[All lessons](../README.md#pick-a-lesson)
