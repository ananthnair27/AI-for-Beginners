# What is machine learning?

> **In one line:** Machine learning (ML) is a way to build AI in which the computer finds the rules itself by studying examples.

## The big switch

Ordinary programming and machine learning turn the same problem around:

```mermaid
graph LR
    subgraph M["Machine learning"]
        D2["Data"] --> C2["Computer"]
        A2["Answers"] --> C2
        C2 --> R2["Rules, called a model"]
    end
    subgraph P["Ordinary programming"]
        R1["Rules"] --> C1["Computer"]
        D1["Data"] --> C1
        C1 --> A1["Answers"]
    end
```

In ordinary programming you supply the rules. In machine learning you supply examples with their answers, and the rules come out. The rules it finds are called a **model**.

## An analogy: learning to judge a ripe mango

Nobody hands you a formula for a ripe mango. You pick one, cut it open, and find out. After a few dozen, you've noticed that a slight softness and a sweet smell near the stem are good signs. Now you can judge a mango you've never seen.

| Mango | Machine learning term |
| --- | --- |
| Softness, smell, color | **Features**, the things you measure |
| "It was ripe" or "it wasn't" | **Label**, the right answer |
| All the mangoes you've opened | **Training data** |
| Your sense of what makes one ripe | **Model** |
| Getting better with each mango | **Training** |
| Judging a new one in the shop | **Inference** |

**Where the analogy breaks:** you would learn from a few dozen mangoes because you bring a lifetime of knowing about fruit. Most models start from nothing and need far more examples. And if every mango you opened came from one farm, you may be wrong about the rest. Models have exactly the same weakness.

## The inbox example

A rule such as "block anything with the word *free*" catches some spam, and also blocks "are you free for lunch?"

An ML filter looks at thousands of messages that people marked as spam or not. It learns how much each word shifts the odds. "Free" on its own counts a little. "Free" with "claim" and "urgent" counts a lot.

You can watch this happen in [`01_rules_vs_learning.py`](../examples/01_rules_vs_learning.py), which builds both filters in a few lines:

```text
message                       truth   rule    learned
are you free for lunch        ok      spam    ok
urgent claim your loans now   spam    ok      spam
```

The rule gets both wrong, and the learned filter gets both right. It has seen only eight training messages, so it is a demonstration, not a usable filter.

## Three ways to learn

- **Supervised learning:** examples come with answers. *This email is spam, this one isn't.*
- **Unsupervised learning:** no answers, so the machine looks for structure. *These customers seem to form four groups.*
- **Reinforcement learning:** the machine tries things and gets rewards or penalties. *That move won the game.*

[Section 2](../02-machine-learning/README.md) covers each of these properly, with a fourth kind, self-supervised learning, that powers language models.

## When not to use it

Machine learning is the wrong tool when:

- **The rules are known.** Use a formula to compute sales tax.
- **You have little relevant data.** There is nothing to learn from.
- **A mistake can't be tolerated.** Models are right *most* of the time, never by guarantee.
- **You must explain each decision exactly.** Some models can be explained, and many can't.

## Common mix-ups

- **Algorithm and model.** The *algorithm* is the learning procedure. The *model* is what you get after running it on data. Same algorithm, different data, different model.
- **Training and inference.** Training builds the model and happens occasionally. Inference uses the model and happens every time somebody asks it something.

## Key points

- ML learns rules from examples instead of being given them.
- A model is only as good as the examples it saw.
- If you can write the rule down easily, you probably don't need ML.

---

**Next:** [What is deep learning?](03-what-is-deep-learning.md) · [Section overview](README.md) · [Home](../README.md)
