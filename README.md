# Learn LLMs by Breaking Them

![LLM hallucination example: the same question asked three ways, and made-up answers fall from 18 to 4 to 0 out of 24](docs/images/made-up-answers.png)

I asked an AI model who founded Pocketwave, a podcast app.

> Pocketwave was founded by entrepreneur Megan Liu.

There is no Megan Liu. There is no Pocketwave either. I made it up.

Every lesson here starts like that: a model gets something wrong. Then you see how it works inside, why it failed, and how
a little Python fixes it, with real numbers from before and after.

By the end you can explain tokens, embeddings, RAG, agents and evals to a friend, because you've watched each one break.

## Pick a lesson

New to this? Go from the top. Otherwise, start anywhere. Each takes about five minutes.

| | What goes wrong | What you learn |
|---|---|---|
| 0 | [A 20-line language model writes nonsense that sounds real](docs/00-next-word.md) | Next word, attention, temperature |
| 1 | [You count words, but pay for something else](docs/01-tokens.md) | Tokens |
| 2 | [It makes up an answer and sounds sure](docs/02-hallucination.md) | Hallucination |
| 3 | [You paste in everything, and it still can't count](docs/03-context-window.md) | Context window |
| 4 | [Search for "audio lag" and miss "sound is late"](docs/04-embeddings.md) | Embeddings |
| 5 | [It answers from the wrong reviews](docs/05-rag.md) | RAG |
| 6 | [Ask how many people complained, get a wild guess](docs/06-tools.md) | Tool calling, agents |
| 7 | [A review tells it what to say](docs/07-prompt-injection.md) | Prompt injection |
| 8 | [It feels better, but is it?](docs/08-evals.md) | Evals |

Heard of fine-tuning, MCP or quantization? [The words you'll hear, and when they matter](docs/other-concepts.md) explains
each in a few lines.

## What came out of it

The same 40 questions about 200 reviews, for a small model and one that costs 20 times more:

| Right answers, of 40 | Claude Haiku 5.5 | Claude Sonnet 5.6 |
|---|---|---|
| Paste in every review | 35 | 39 |
| Search first, show it 5 | 22 | 23 |
| Give it tools | **39** | **39** |

A good tool did as much as a much bigger model. [Lesson 8](docs/08-evals.md) shows why you should still doubt that table.

## Try it

You need Python 3.9 or newer. No key, nothing to install:

    git clone https://github.com/sharmadhiraj/learn-llms-by-breaking-them.git
    cd learn-llms-by-breaking-them
    python3 -m lessons.02_hallucination

You will see real answers from gpt-oss, Claude Haiku 5.5 and Claude Sonnet 5.6. They are saved in the repo.

**Got a favourite model?** Try to break that one: OpenAI, Gemini, Claude, Grok, a model on your own computer, or any
other. [It takes three settings](docs/use-any-model.md).

## The app we keep breaking

All lessons use the same small assistant. You ask it about Pocketwave's reviews, and it answers.

The [200 reviews](data/reviews.json) and [40 questions](data/questions.json) are made up, so every right answer is
known. Real reviews are messier, so expect lower scores with yours.

The lessons are in [`lessons/`](lessons), and the assistant they share is in [`common/`](common).

Want to see what happens inside a model? I also built [a tiny GPT that writes football
matches](https://github.com/sharmadhiraj/tiny-football-gpt).

MIT licence.

---

Built by [Dhiraj Sharma](https://sharmadhiraj.com/), a software engineer building mobile apps, APIs and AI agents. Let's connect on
[LinkedIn](https://www.linkedin.com/in/dhiraj-sharma-84b7ba138/).
