# 3. You paste in everything, and it still can't count

If the model needs the reviews, why not give it all 200 every time?

It almost works. Claude Haiku 5.5 found every detail and never invented an answer. Then I asked it to count.

| I asked | It said | The real number |
|---|---|---|
| How many complain about late sound? | 25 | 26 |
| How many complain about downloads? | 17 | 20 |
| How many reviews are for version 4.2? | 37 | **53** |

It got 11 of 16 counts right. The other five sounded just as sure, and nothing told you which five.

## Why

A model doesn't count the way a program does. It reads the whole pile and writes the number that seems right, or goes
through the list in its head and loses its place, as you might with 200 paper slips.

gpt-oss-20b really tried. On one run it went through the reviews one by one, "no, no, no...", and used up its 2,048
tokens before it gave an answer.

## How it works

To write each token, the model looks back at the tokens before it and decides which ones matter. That's **attention**,
from [the first page](00-next-word.md).

It costs work. Compare every token with every earlier one, and twice the text means about four times the comparing. So
there is a limit, and long prompts are slow and expensive.

It's also a shared budget. Each token's attention adds up to 100%. Finding one Mazda in the pile is easy, because one
review matches and takes most of it. Counting is different: 53 reviews matter equally, and there is no counter anywhere,
only a sense of "a lot of these".

## Does a bigger model fix it?

Nearly. Claude Sonnet 5.6 got 15 of 16. It missed one, by one: 19 instead of 20.

But it costs 20 times more per token than Haiku (December 2026), and it still has to read the whole pile for every question. And you still
can't tell which answer is the wrong one.

## The pile also has a limit

Everything the model reads has to fit in its **context window**: your instructions, the reviews, the question and the
answer. What doesn't fit, it never sees.

- gpt-oss has room for 131,072 tokens. That's about 6,300 reviews like these. A popular app has far more.
- Say you only have room for 1,000 tokens and keep the newest reviews. 47 of 200 fit, and 11 of our 12 details are gone.

And you pay for the whole pile with every question: 4,154 tokens, even to ask about one car.

## The fix

Don't send everything. Send what the question needs. That's the next two lessons, and lesson 6 fixes the counting.

    python3 -m lessons.03_context_window

## Try this

Open [the lesson](../lessons/03_context_window.py) and change `SMALL_WINDOW` from 1,000 to 2,000. Guess first: how many of
the 12 answers come back into view?

## Good to know

- Pasting everything is fine when everything is small. Don't build a search for ten reviews.
- If you send the same long text again and again, put it first. Many providers charge less for a beginning they have just
  read. This is called prompt caching.
- Claude's questions went out with a little extra setup text around them, so your numbers may differ a bit.

Next: [4. Search for "audio lag" and miss "sound is late"](04-embeddings.md) | [All lessons](../README.md#pick-a-lesson)
