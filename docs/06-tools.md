# 6. Ask how many people complained, get a wild guess

How many reviews complain about ads?

| | It said |
|---|---|
| Shown the 5 best reviews | 5 |
| The real number | **22** |

Showing it all 200 is better, but in lesson 3 Haiku still got 5 of 16 counts wrong that way.

Counting is something a program has done perfectly for 70 years. So let the program do it.

## The fix

Tell the model which **tools** it may ask for. We gave it two: `search_reviews` and `count_reviews`. Then:

    You:    How many reviews complain that the sound is late?
    Model:  please run count_reviews, topic = sound_delay
    Code:   26
    Model:  26 reviews complain that the sound is late.

The model never touches the reviews. It only writes down what it wants. Your code decides whether to do it, does it, and
hands back the result. This is **tool calling**.

Put it in a loop, so the model can look at a result and ask for something else, and you have an **agent**. Ours is
[about 20 lines](../common/assistant.py), including a limit of 5 steps so it can't go on forever.

## How it works

A model can only write text, so a tool request *is* text. We send the question along with a description of each tool: its
name, what it does, and which inputs it takes. The model has been trained to answer with a small, strict form when a tool
would help:

    {"name": "count_reviews", "arguments": {"topic": "ads", "version": "any", "stars": "any"}}

Then it stops and waits. It has no memory between calls, so to continue, we send everything again: the question, its
request, and the result. Now "22" is in the text, and the likeliest next words are the right ones.

So it's the same trick as lesson 2: put the truth in front of the model. This time the model says which truth it needs.

## Did it help?

| | Find a detail | Count | Say "I don't know" when it should | Tokens of reviews read |
|---|---|---|---|---|
| Haiku 5.5, paste everything | **12 of 12** | 11 of 16 | 12 of 12 | 4,154 |
| Haiku 5.5, find 5 first | 10 of 12 | 0 of 16 | 12 of 12 | 112 |
| Haiku 5.5, use tools | 11 of 12 | **16 of 16** | 12 of 12 | **64** |
| Sonnet 5.6, paste everything | **12 of 12** | 15 of 16 | 12 of 12 | 4,154 |
| Sonnet 5.6, use tools | 11 of 12 | **16 of 16** | 12 of 12 | **61** |

Every count is right, and it reads the least. With tools, the small Claude scores the same as the big one. A good tool can
be worth more than a bigger model.

It did not win everything: pasting still found one more detail.

## New power, new mistakes

Now the model also chooses *how* to look, and it can choose badly. Asked which earbuds a user named:

- gpt-oss-20b searched for "audio behind the picture earbuds" and found Galaxy Buds.
- Both Claude models added words like "sound delay". That pulled in other reviews, and the right one was gone. Sonnet
  slipped here just like Haiku.

And asked about the job of the user who wants the app on the dashboard screen, gpt-oss-20b said "I don't know" without
searching at all.

So when an agent is wrong, read its steps, not only its answer:

    python3 -m lessons.06_tools

## Try this

Open [`common/tools.py`](../common/tools.py) and read the two descriptions. They are all the model knows about your
tools. If `count_reviews` just said "Gets reviews", what would the model do with a "how many" question?

## Good to know

- `count_reviews` works because each review already has a topic. Ours were written that way. In a real app, a model
  labels each review once, and those labels can be wrong too.
- Each step is another call to the model, so tools take longer than one question and one answer.
- Claude picked its tools by filling in a small form, with a little extra setup text, instead of the usual tool request.

Next: [7. A review tells it what to say](07-prompt-injection.md) | [All lessons](../README.md#pick-a-lesson)
