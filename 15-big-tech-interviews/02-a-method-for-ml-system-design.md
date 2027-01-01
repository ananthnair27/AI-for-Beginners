# A method for ML system design

> **In one line:** Go from the business goal to an ML task, data, model, evaluation, serving and monitoring, and watch the clock.

## An analogy: an architect's first meeting

A family says "we'd like a house". A bad architect draws a roof. A good one asks: how many people, what budget, does anyone use a wheelchair? After ten minutes there's a rough plan of the whole house. Only then do they discuss the kitchen in detail.

**Where the analogy breaks:** the architect has months. You have 45 minutes, and the interviewer may ask about the kitchen after five.

## The clock

| Minutes | Step | At the end you have |
| --- | --- | --- |
| 0 to 6 | **1. Clarify** | Goal, users, scale, limits |
| 6 to 10 | **2. Turn it into an ML task** | Input, output, label, metric |
| 10 to 13 | **3. Draw the whole** | Boxes from data to user |
| 13 to 22 | **4. Data and features** | Where labels come from, and what's wrong with them |
| 22 to 31 | **5. Model** | A baseline, then something better, and why |
| 31 to 36 | **6. Evaluate** | Offline, then online |
| 36 to 43 | **7. Serve and watch** | Time limit, scale, drift, failure |
| 43 to 45 | **8. Close** | What you'd do next, and the biggest risk |

```mermaid
graph TD
    A["Clarify"] --> B["ML task"]
    B --> C["The whole picture"]
    C --> D["Data and features"]
    D --> E["Model"]
    E --> F["Evaluate"]
    F --> G["Serve and watch"]
    G -.->|"what we learn live"| D
```

## Step by step

### 1. Clarify

Ask four to six questions, and not twenty:

- What should get better for the user or the business?
- How many users, how many items, how many requests?
- How quickly must the answer come?
- What exists today?
- What must never happen?

Then **say your assumptions and write them down**: "I'll assume 100 million daily users, and 200 ms. Is that all right?"

### 2. Turn it into an ML task

The step that separates levels. For "show more interesting videos":

| Possible target | Trouble |
| --- | --- |
| Will they click? | Rewards misleading pictures |
| How long will they watch? | Favors long videos |
| Will they finish it? | Favors short ones |
| Will they say it was worth it? | Honest, and few people answer |

So: predict several, and combine them. Say *why*, and say what could go wrong if the number goes up while users get unhappier.

Ask too whether ML is needed at all. "I'd start with the most popular items by country. It's a baseline we have to beat."

### 3. Draw the whole

Two loops: the **online** path that answers users, and the **offline** path that makes models. Keep it to about eight boxes. Point at it for the rest of the interview.

### 4. Data and features

- **Where do labels come from?** People's behavior, experts, reports, another model?
- **What's wrong with them?** People can click only on what you showed them (*position* and *selection bias*). Fraud becomes known after 60 days (*delay*). Only 1 in 1,000 is positive (*imbalance*).
- **Features in groups:** user, item, context, and how the two fit together.
- **How do you split?** By time, nearly always. Say so. It's an easy point.
- **Same features in training and live?** [Skew](../14-mlops-and-the-ai-platform/01-what-is-mlops.md).

### 5. Model

Go in three steps: a **baseline**, a **solid** model, and **what you'd try next**. For each, say what it buys and what it costs.

| Problem | Baseline | Solid | Next |
| --- | --- | --- | --- |
| Tables | Logistic regression | Boosted trees | Deep network, if data is huge |
| Ranking | Popularity | Two towers, then a ranker for several goals | Sequence models |
| Text classes | Keywords | Small fine-tuned transformer | LLM for hard cases, or as a teacher |
| Questions on documents | Search | Hybrid search and an LLM | Agentic search |

Name the loss function. Name one way to avoid overfitting. Then *stop*, and ask: "Shall I go deeper here, or move on to evaluation?"

### 6. Evaluate

- **Offline:** a metric that fits the task ([which one?](../02-machine-learning/05-metrics-in-depth.md)), also for each important group.
- **Online:** an A/B test, with one main metric, and **guardrail metrics** that mustn't get worse, such as time, complaints or people leaving.
- **When they disagree:** offline went up, online didn't. Likely reasons: bias in the logs, skew, a slower page, or an offline metric that doesn't match what people want. Expect this question.

### 7. Serve and watch

Batch or online? Where does the time go? What's cached? What happens when the model is down? How would you notice drift? How do you go back? See [inference](../14-mlops-and-the-ai-platform/03-inference-architecture.md).

### 8. Close

"The biggest risk I see is the label. Next, I'd run a small survey to check that watch time really means satisfaction."

## What's different for LLM systems?

The steps stay, and the contents change:

| Step | Ask yourself |
| --- | --- |
| **Task** | Prompt, RAG, fine-tuning or an agent? Why not simpler? |
| **Data** | Which documents, who may see them, how fresh? |
| **Model** | Bought or own? Which size? One for all, or a small one first? |
| **Evaluate** | A test set, a judge that's been checked, people |
| **Serve** | Tokens, two speeds (first token and the rest), cache, cost for each request |
| **Safety** | Injection, private data, limits on actions |

## How it's graded

Nobody outside knows the exact forms. It's reasonable to assume something like this:

| | Weak | Strong |
| --- | --- | --- |
| **Problem** | Accepts the task as given | Connects it to a goal, and questions it |
| **Breadth** | Only the model | All parts, in balance |
| **Depth** | Names | Reasons, numbers, and what happened when they tried it |
| **Trade-offs** | "The best is..." | "It depends on X. Here, X is..., so..." |
| **Leading** | Waits for questions | Leads, and checks direction |

## Sentences that help

- "Before I design, may I check the goal?"
- "I see two options. A is..., B is... I'd take A, because..."
- "I don't know this exactly. I'd expect..., and I'd check it by..."
- "I'm spending long on this. Shall we move on?"

## Key points

- Goal, task, whole picture, then depth. In that order.
- Labels are where most systems fail, and where you can shine.
- Every choice comes with a "because".

---

**Next:** [Estimating out loud](03-estimating-out-loud.md) · [Section overview](README.md) · [Home](../README.md)
