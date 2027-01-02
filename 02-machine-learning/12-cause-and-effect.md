# Cause and effect

> **In one line:** A model tells you what goes together, and only an experiment or careful reasoning tells you what happens *if you change something*.

## An analogy: umbrellas and rain

On days with many umbrellas, it rains. A model can predict rain from umbrellas very well. Would it help the farmers if you handed out umbrellas? That's the whole difference between *prediction* and *cause*.

**Where the analogy breaks:** nobody believes that umbrellas make rain. With "customers who use the app spend more", whole companies fall for it.

The field that studies this is called **causal inference**.

## Two kinds of question

| Prediction | Cause |
| --- | --- |
| Who will cancel? | Whom does a discount *keep*? |
| Which students will fail? | Does tutoring *help*? |
| How much will we sell? | How much *more* do we sell with an ad? |
| [A normal model](01-how-a-model-learns.md) is enough | This lesson |

You can never see both worlds: Ana with the coupon, *and* Ana without it on the same day. The world that didn't happen is called the **counterfactual**. All methods here are ways to guess it fairly.

## The trap: a hidden third thing

```mermaid
graph TD
    L["Loyal customer"] --> C["Gets a coupon"]
    L --> S["Spends more"]
    C -->|"how much is this arrow?"| S
```

Loyal customers get more coupons *and* spend more anyway. Loyalty is a **confounder**. [examples/33_causal_inference.py](../examples/33_causal_inference.py) knows the truth, because its data is invented:

```text
The truth: a coupon adds $5

With coupon against without                  32.6 dollars
The same, loyal and new customers apart       4.8 dollars
An experiment: coupons by chance              4.8 dollars
City A, before and after                      8.4 dollars
City A's change, minus city B's               5.6 dollars
```

The first number is off by a factor of six. It's also the number that most dashboards show.

## The ways to an answer, best first

| Method | Idea | You must believe that... |
| --- | --- | --- |
| **Experiment** (A/B test) | Chance decides who gets it | People don't influence each other |
| **Natural experiment** | Chance or a rule did it for you, such as a lottery or a cutoff at 50 points | People just above and below the line are alike |
| **Difference in differences** | Compare the *change* here with the change elsewhere | Both would have moved in parallel |
| **Adjusting** (groups, matching, weighting) | Compare like with like | You know *and measured* all confounders |
| **Comparing just like that** | | Nothing else differs. Almost never true |

The last column is the important one. No amount of data repairs a wrong belief there, and no software can check it for you.

**When experiments are impossible:** it would be unfair, too slow, forbidden, or there's only one of you. Then use the others, and say what you had to believe.

## Draw it first

Draw your picture of the world, with arrows. It tells you what to do with each column:

| The column is a... | Example | Do |
| --- | --- | --- |
| **Confounder:** causes both | Loyalty | Adjust for it |
| **Mediator:** lies on the way | Coupon, then more visits, then more sales | **Don't** adjust, or you remove the effect |
| **Collider:** is caused by both | "Called support", caused by coupons and by big orders | **Don't** adjust, or you create a false connection |

"Put everything into the model" is therefore wrong here, though it's fine for prediction.

### A famous surprise

A treatment can be better for mild cases *and* better for severe cases, and worse overall. That happens if the severe cases get it more often. It's called **Simpson's paradox**. Which number is right? The drawing decides, and not the data.

## Whom does it help? Uplift

| | Buys with a coupon | Doesn't buy with a coupon |
| --- | --- | --- |
| **Buys without one** | Sure things: coupon wasted | Sleeping dogs: coupon annoys them |
| **Doesn't buy without one** | **Persuadables: send it here** | Lost causes: coupon wasted |

A normal model finds people who will buy, which means the sure things. An **uplift model** looks for the persuadables. It needs data from an experiment.

## Tools

[DoWhy](https://github.com/py-why/dowhy) leads you through the steps and tries to prove you wrong. EconML and [CausalML](https://github.com/uber/causalml) estimate for whom something works. They do the arithmetic. The drawing is yours.

An LLM is a useful partner for the drawing: "What else could explain this?" Check its ideas with people who know the business.

## Where you meet this in AI work

- **"The new model raised sales."** Did it, or was it December?
- **Reading feature importance as a cause.** It says what the *model* uses, and not what would change the world.
- **"Users of the assistant are happier."** Or happy users try new things.
- **[Offline evaluation](../09-evaluation/03-llm-as-a-judge.md) that doesn't match reality.** The logs show only what the old system did.

## Five questions before you say "because"

1. What would have happened without it?
2. Who or what decided who got it?
3. What could cause both?
4. Did anything else change at the same time?
5. Could I still run a small experiment?

## Key points

- Predicting well doesn't mean knowing the cause.
- Chance is the best tool against hidden causes. If you can run an experiment, do.
- Without one, draw the arrows and say what you had to believe.

---

**Next:** [Reinforcement learning](13-reinforcement-learning.md) · [Section overview](README.md) · [Home](../README.md)
