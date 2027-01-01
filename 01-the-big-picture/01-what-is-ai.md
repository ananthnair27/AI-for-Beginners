# What is AI?

> **In one line:** Artificial intelligence is the field of building machines that do things we would normally say need intelligence, such as understanding language, recognizing faces, or making decisions.

AI is the name of a goal, not of a technique. Anything that gets a machine to behave intelligently counts, from a list of hand-written rules to a model with billions of learned numbers.

## An analogy: "transport"

AI is a word like *transport*. It tells you the purpose, getting from one place to another, and not the method. Bicycles, trains and planes are all transport, and they work in completely different ways. In the same way, a chess engine, a spam filter and a chatbot are all AI.

So when someone says "we use AI", the useful next question is "which kind?"

**Where the analogy breaks:** everyone agrees on what counts as transport. What counts as AI keeps moving. Once a technique becomes ordinary, such as route planning or reading handwriting on checks, people tend to stop calling it AI. This is known as the *AI effect*.

## Two ways to build it

### 1. Write the rules yourself

A person who knows the subject writes down what to do:

```text
IF the message contains "free money" THEN mark it as spam
IF the sender is in my contacts      THEN keep it
```

This is called **symbolic AI**, or an *expert system*. It is predictable, cheap, and easy to explain. It works well when the rules are known and stable, such as tax calculations or the legal moves in chess.

It struggles when the rules are hard to put into words. Try writing exact rules for telling a cat from a dog in a photo. You can do it instantly, but you can't fully explain how.

### 2. Let the machine find the rules

Show the machine many examples and let it work out the pattern. This is **machine learning**, and it is the [next lesson](02-what-is-machine-learning.md). Nearly everything people call AI today is built this way.

Side by side, the two ways look like this:

```mermaid
graph LR
    A["A person writes the rules"] --> P1["Program"]
    X1["New email"] --> P1 --> Y1["Spam or not"]
    B["Thousands of examples with answers"] --> T["Training"]
    T --> P2["Model"]
    X2["New email"] --> P2 --> Y2["Spam or not"]
```

## Narrow and general

| | Meaning | Does it exist? |
| --- | --- | --- |
| **Narrow AI** | Good at one task or a limited range, such as translation or fraud detection | Yes, it is everywhere |
| **Artificial general intelligence (AGI)** | Roughly, able to learn and do most intellectual tasks a person can | Debated. There is no agreed definition or test |
| **Superintelligence** | Well beyond people at nearly everything | No, it is hypothetical |

Today's large language models blur the first two rows. One model can write code, translate and summarize, which is far broader than older systems. It can also fail at things a child finds easy. Be careful with confident claims in either direction.

## A very short history

| When | What happened |
| --- | --- |
| 1950 | Alan Turing asks whether machines can think and proposes the "imitation game", now called the Turing test |
| 1956 | The Dartmouth workshop gives the field the name *artificial intelligence* |
| 1970s to 1980s | Expert systems rise, then disappoint. Funding dries up in periods called *AI winters* |
| 1997 | IBM's Deep Blue beats world chess champion Garry Kasparov |
| 2012 | AlexNet wins the ImageNet image recognition contest by a wide margin, and deep learning takes off |
| 2017 | The paper *Attention Is All You Need* introduces the transformer |
| 2022 | ChatGPT brings generative AI to the public |
| 2023 onwards | Models learn to call tools, and AI agents become practical |

The pattern to notice is that the big jumps came when three things lined up: better methods, more data, and faster hardware.

## Common mix-ups

- **"AI understands like a person."** It produces behavior that looks like understanding. What happens inside is very different from a human mind, and how to describe it is an open debate.
- **"AI is always learning from me."** Most models are fixed once they are trained. Talking to one doesn't change it on the spot, though the provider may use conversations to train later versions, depending on your settings.
- **"AI means robots."** A robot is a body. AI is one possible way to control it. Most AI has no body, and many robots use no AI.

## Key points

- AI is the goal, and there are many methods.
- You can write the rules, or let the machine learn them from data.
- Everything in use today is narrow or somewhere in between. AGI has no agreed definition.

---

**Next:** [What is machine learning?](02-what-is-machine-learning.md) · [Section overview](README.md) · [Home](../README.md)
