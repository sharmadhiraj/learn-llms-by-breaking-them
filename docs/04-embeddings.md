# 4. Search for "audio lag" and miss "sound is late"

You search the reviews for "audio lag". The one you want says:

> Sound is late since the update.

Same problem, but not one word in common. A normal search walks right past it.

## The fix

Turn each text into a list of numbers, so that texts with a similar meaning get similar numbers. That list is called an
**embedding**. A small model makes them on your own computer.

Then compare the lists. Close to 1 means nearly the same meaning, close to 0 means unrelated:

| "audio lag" and... | |
|---|---|
| Sound is late since the update. | 0.65 |
| El sonido llega tarde desde la actualización. | 0.68 |
| Premium is too expensive. | 0.02 |

It found the Spanish review too, and nobody translated anything.

## How it works

The model that makes these numbers learned from millions of pairs of sentences. When two mean the same, training moves
their lists closer together. When they don't, it pushes them apart. After enough pairs, "audio lag" and "sound is late"
end up neighbours, though nobody ever told it they are alike.

Think of each list as an arrow. To compare two, ignore how long they are and look at the angle between them. Same
direction, 1. At right angles, 0. That's **cosine similarity**, and it's
[one line of code](../common/search.py): multiply the lists number by number, add it up, divide by the two lengths.

You can't read meaning from one number in the list. It's all of them together, 384 here, that place a text on the map.

## Did it help?

I tried nine searches, the way a user might type them, and checked the top 10 results of each.

| Results about the right problem | Matching words | Matching meaning |
|---|---|---|
| audio lag | 6 | **10** |
| locked out of my profile | 1 | **9** |
| offline listening is broken | 1 | 2 |
| All nine searches, out of 90 | 21 | **56** |

Much better, but look at the third row. "Offline listening is broken" mostly brings up sound problems, because those
are about listening too. Close is not always right.

    python3 -m lessons.04_embeddings

## Try this

Add your own search to [the lesson](../lessons/04_embeddings.py), in any language, without using the obvious word. You'll
need `pip install -r requirements.txt` for new text.

## Good to know

- You don't need a special database for this. For 200 reviews, plain Python is fast enough.
- I chose searches that avoid the obvious words, which makes word search look worse than usual. In lesson 5 it gets its
  revenge.

Next: [5. It answers from the wrong reviews](05-rag.md) | [All lessons](../README.md#pick-a-lesson)
