# 2. It makes up an answer and sounds sure

I asked gpt-oss-120b about reviews it had never seen. The honest answer to every question was "I don't know".

| I asked | It said | The review says |
|---|---|---|
| Which car does the audio lag in? | Toyota Camry | Mazda CX-5 |
| Which error code does login show? | 401 | E-417 |
| What does the yearly plan cost now? | $59 | $39.99 |

No hint that it was guessing.

## Why

A model writes whatever is likely to come next. After "the error code is", a number is likely, so you get a number.
Nothing in there stops to check if it's true. People call this **hallucination**.

## How it works

At every step the model gives each token it knows a chance of being next. Then one is picked, added to the text, and the
whole thing runs again. [The first page](00-next-word.md) builds this in a few lines.

Notice what's missing: there is no step that looks anything up. The model's knowledge is squeezed into its numbers during
training. Things it saw often come back well. Things it saw once, or never, come back as something that *sounds* right.

Training adds to it. If a guess can earn a point and "I don't know" never does, guessing becomes a habit. Newer models are
trained to admit it more often, which is what you'll see from Claude below.

That's why the two fixes work. The first makes "I don't know" a likely next word. The second puts the true answer in the
text, where it becomes the likeliest one.

## Fix 1: let it say "I don't know"

I added one line to the prompt: *If you do not know, reply exactly: "I don't know."*

Made-up answers dropped from 18 to 4, out of 24 questions. But it was only more honest, not better informed. It still
could not answer a single question about what the reviews say.

## Fix 2: show it the reviews

This time each question came with 10 reviews.

| 24 questions | Right | Said "I don't know" when the answer exists | Made up |
|---|---|---|---|
| Just ask | 6 | 0 | **18** |
| Let it say "I don't know" | 11 | 9 | **4** |
| Show it the reviews | 24 | 0 | **0** |

Half of the questions have no answer in any review. For those, "I don't know" counts as right. That's where all 11 in
the middle row come from.

Read every answer yourself:

    python3 -m lessons.02_hallucination

## Does a better model fix it?

Partly. I gave the same 24 questions to Claude Haiku 5.5. It made up nothing, not even when I just asked. It said it had
no reviews to look at, every time.

But it also could not answer any of the 12 questions about what the reviews say, until I showed it the reviews. Then it
got all of them. **A better model knows when it doesn't know. It still doesn't know.**

## Don't trust a lucky guess

With no reviews, gpt-oss still got one detail right: a download stuck at 99%. It hadn't read that anywhere. Downloads in
stories always get stuck at 99%.

So one good answer tells you very little. Ask many questions, and include some that have no answer.

## Good to know

- 24 out of 24 looks great, but this was an easy test: short reviews and one run.
- Claude's questions went out with a little extra setup text around them,so your numbers may differ a bit.
- The right review was handed to it every time. In lesson 5 the app has to find it.
- Simple rules mark the answers, [no second AI](../common/grade.py). All 72 answers were also read one by one.

## Try this

Write three questions about an app you know, and one it can't possibly know. Ask your favourite chatbot. Which answers
would you have believed?

Next: [3. You paste in everything, and it still can't count](03-context-window.md) | [All lessons](../README.md#pick-a-lesson)
