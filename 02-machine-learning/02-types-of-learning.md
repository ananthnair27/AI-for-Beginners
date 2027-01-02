# Types of learning

> **In one line:** The types differ in where the right answer comes from: a person, nowhere, a reward, or the data itself.

## The four types

| Type | Where the signal comes from | Like... | Used for |
| --- | --- | --- | --- |
| **Supervised** | Labels, usually from people | Flashcards with answers on the back | Spam, prices, diagnosis |
| **Unsupervised** | No answers, only structure | Sorting a box of foreign coins by look | Customer groups, anomalies |
| **Reinforcement** | Rewards after acting | Training a dog with treats | Games, robots, tuning LLMs |
| **Self-supervised** | Answers hidden in the data | Covering a word in a sentence and guessing it | Training LLMs |

## Supervised learning

Each example has an input and the correct output. There are two main jobs:

- **Classification** picks a category: spam or not, or which of ten digits.
- **Regression** predicts a number: a price, a temperature, a delivery time.

Common methods, from simplest to strongest on tables:

- **Linear and logistic regression** draw a straight line or boundary. They're fast and easy to explain. Despite its name, logistic regression is used for classification.
- **Decision trees** ask a series of yes or no questions. They're very readable, but a single tree memorizes easily.
- **Random forests** train many varied trees and let them vote.
- **Gradient-boosted trees** build trees one after another, each fixing the errors of the last. XGBoost and LightGBM are popular libraries.

The weak point is labeling, which is slow and expensive, and carries the biases of whoever did it.

## Unsupervised learning

There are no labels. The machine looks for structure:

- **Clustering** groups similar items. *K-means* places a number of center points, assigns each item to the nearest, moves the centers, and repeats.
- **Dimensionality reduction** squeezes many columns into a few while keeping most of the information. *PCA* is the classic method.
- **Anomaly detection** finds what doesn't fit, such as a strange login.

The machine finds groups, but not their meaning. A person has to look at cluster 3 and decide that these are students.

## Reinforcement learning

An **agent** takes an **action** in an **environment** and receives a **reward**. Over many attempts it learns a **policy**, which is a strategy for choosing actions that earn the most reward over time.

```mermaid
graph LR
    A["Agent"] -->|action| E["Environment"]
    E -->|"new situation and reward"| A
```

Two ideas to remember:

- **Explore or exploit.** Go to your favorite restaurant again, or try a new one? Always repeating what works means never finding something better. Always experimenting means never benefiting.
- **Reward hacking.** The learner optimizes what you *measured*, not what you *meant*. Reward a cleaning robot for "no visible mess" and it may learn to cover its camera.

Reinforcement learning produced AlphaGo. It is also a key step in making LLMs helpful, as you'll see in [section 5](../05-generative-ai-and-llms/03-how-llms-are-trained.md).

> The word "agent" here comes from reinforcement learning. The LLM agents in section 8 borrow the idea of acting and observing, but they don't usually learn from rewards while they run.

[Reinforcement learning](13-reinforcement-learning.md) has its own lesson, with a robot that learns in front of you.

## Self-supervised learning

Take any sentence, hide part of it, and ask the model to fill the gap:

```text
Input:  The kettle is ___
Answer: boiling      (we know, because it was in the original text)
```

Nobody had to label anything, so the whole internet becomes training material. This one trick is what made large language models possible.

## Mixing them

Real systems combine types. An LLM is typically trained with self-supervised learning on huge amounts of text, then supervised learning on good example conversations, then reinforcement learning to prefer better answers.

## Key points

- Ask "where does the right answer come from?" to tell the types apart.
- Classification picks a category, and regression predicts a number.
- Self-supervised learning is supervised learning in which the data labels itself.

---

**Next:** [From data to a working model](03-from-data-to-model.md) · [Section overview](README.md) · [Home](../README.md)
