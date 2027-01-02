# The words you'll hear, and when they matter

The eight lessons cover what you decide when you build with a model. The words below are mostly decided by the people
who make the model. Know what they mean, and go deeper the day you need one.

## How a model is made

**Training.** Show a model a huge amount of text and ask it, again and again, to guess the next word. After each guess,
nudge its numbers so the next one is a little better. That's all it is, repeated an absurd number of times.
You can do it at home: [my tiny GPT](https://github.com/sharmadhiraj/tiny-football-gpt) learned to write football
matches in 9 minutes on a laptop.

**Attention.** In "the phone died because *it* was old", what is "it"? To guess the next word well, a model has to look
back and work out which earlier words matter. Attention is the part that does this looking back.

**Fine-tuning.** Take a finished model and train it a bit more on your own examples. It's good for teaching a style or a
format. It's a poor way to teach facts, because you'd have to do it again whenever a fact changes.
*Before you try it:* a better prompt (lesson 2) or search (lesson 5) usually gets you there sooner.

**Reinforcement learning.** Let the model try, score the result, and push it towards what scored well. This is a big part
of how a model that continues text becomes one that helps you.
*Watch out:* it learns to please the score. If the score is wrong, so is the lesson.

## How a model gets smaller and faster

**Quantization.** Store each of the model's numbers with less detail, like rounding 0.8274 to 0.8. It takes less memory,
and quality drops a little.
*You'll meet it when* you run a model on your own computer and see names ending in `Q4` or `Q8`. Fewer bits, smaller file.

**Distillation.** A big model teaches a small one by example. The small one is cheaper and keeps much of the skill.

**Mixture of experts.** The model is split into many parts, and each word only passes through a few of them. It can know a
lot without doing all the work every time. gpt-oss-20b, which we break in these lessons, has about 21 billion numbers
and uses about 3.6 billion of them for each token ([model card](https://arxiv.org/pdf/2508.10925)).

**KV cache.** While writing, a model keeps its notes on everything it has read so far, so it doesn't start over for each
new word.
*You'll meet it as* "prompt caching" on your bill: send the same beginning twice and the second time is cheaper. So put
the part that never changes first, and the user's question last.

## How a model connects to things

**MCP.** In lesson 6 we wrote two tools for one assistant. MCP is a shared plug: write the tool once, and any app that
speaks MCP can use it. Same idea as lesson 6, with a standard shape.
*Watch out:* a tool someone else wrote is also text from a stranger. See lesson 7.

## When a model works on its own

In lesson 6 the model picked a tool, read the result and picked again. That loop is an agent. Let it run for an hour instead
of a minute, and these words turn up.

**Structured output.** You want a star rating and a topic, not a paragraph about them. Give the model a form to fill in, and
code can read the answer.
*Watch out:* a filled form can still be wrong. "Rating: 5" is a number, not a fact.

**Context engineering.** Choosing what the model gets to see at each step: the rules, the right reviews, the last result, and
little else. Lesson 3 pasted everything and lesson 5 searched first. That choice is the whole idea.

**Compaction.** A long job fills the context window. So the old part is swapped for a short summary, and the work goes on.
*Watch out:* whatever the summary leaves out is gone.

**Memory.** A model forgets you when the chat ends. Memory is a note saved somewhere and pasted in next time. Nothing inside
the model changes.

**Skill.** A page of instructions for one job, which the agent opens only when that job comes up. So the other 30 jobs don't
fill its context.

**Sub-agent.** A second agent with an empty context. It reads 40 files and hands back five lines, and the first one never sees
the mess. It costs more tokens, so save it for jobs that stand alone.

## A setting you'll meet early

**Temperature.** How adventurous the next word may be. At 0, the model picks the likeliest word almost every time. Higher
means more variety, which suits a poem better than a price.
*Common mistake:* 0 doesn't mean true. gpt-oss ran at 0 in lesson 2 and still invented a car.

[All lessons](../README.md#pick-a-lesson)
