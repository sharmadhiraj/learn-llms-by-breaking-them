# Start here: build the smallest language model

Someone left this review:

> The voice comes in a beat behind the splash screen ad instead.

Sounds like a real complaint. Nobody wrote it. A language model did, one you can build in about 20 lines.

## How it works

Read all 200 reviews and count one thing: which word comes after which. After "in", it saw "the" 6 times, "my" 3 times,
"a" twice, and so on. Turn the counts into chances:

    the    30%  ############
    my     15%  ######
    a      10%  ####

To write, start anywhere. Roll the dice using those chances, write that word down, then look up what follows *it*. Repeat.

That's a language model. It knows nothing about sound or phones. It knows what tends to come next.

    python3 -m lessons.00_next_word

## This is where the trouble starts

Look at that review again. Every pair of words in it is fine. The whole is nonsense, and nothing in the program can tell.

It was never asked to be right. It was asked to be likely. Keep that in mind and every lesson here makes sense.

## How the big ones are different

ChatGPT, Claude and Gemini also write one piece at a time, by chance of what comes next. Two things make them so much
better.

**They look further back.** Ours sees one word. Take "The phone died because it was old". What is "it"? To go on well, you
have to look back at "phone". That looking back is called **attention**:

- Every word makes a *query*: what am I looking for? "It" looks for a thing.
- Every word makes a *key*: what am I? "Phone" says: a thing.
- Compare the query with every key. The better the match, the more it looks there.

The lesson does this with a handful of numbers, and "it" puts 92% of its attention on "phone". Those numbers were picked
by hand to show the idea. A real model learns its own, and does this many times over, in layers.

**They learn instead of count.** You can't count every sentence in the world. So a big model guesses the next piece, checks
how wrong it was, and nudges its numbers to do a little better. Repeat over an enormous amount of text. To guess well, it
ends up picking up grammar, facts, and even some reasoning, because all of that helps.

That gives you a model that continues text. A second round of training, on good answers and on what people prefer, turns
it into one that helps you.

## Temperature

You can bend the chances before rolling the dice. That's the **temperature** setting.

- Low: the likeliest word wins nearly every time. Steady, a bit dull.
- High: unlikely words get a real chance. More surprising, more mistakes.

It changes how the model picks, not what it knows. A low temperature doesn't make a wrong answer right.

## Try this

Open [the lesson](../lessons/00_next_word.py) and change the 4 in `random.Random(4)`. You get five new reviews that nobody
wrote. How many would have fooled you?

## Good to know

- Counting pairs of words like this is an old idea called a bigram model.
- Want the next step up? [My tiny GPT](https://github.com/sharmadhiraj/tiny-football-gpt) uses real attention and real
  training, and learns to write football matches in 9 minutes on a laptop.

Next: [1. You count words, but pay for something else](01-tokens.md) | [All lessons](../README.md#pick-a-lesson)
