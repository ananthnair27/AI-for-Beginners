# Recommender systems

> **In one line:** A recommender guesses what this person would like next, by looking at what similar people did, and then has to choose ten things out of millions in a blink.

## An analogy: a good bookseller

A poor bookseller shows everybody the bestsellers. A good one remembers what you bought, knows other customers with your taste, and now and then hands you something you'd never have looked for. And then watches your face.

**Where the analogy breaks:** a bookseller knows *why* you liked a book. A recommender sees only that you clicked. People also click on things they regret.

## Two basic ideas

| Idea | Thinks | Good at | Fails when |
| --- | --- | --- | --- |
| **Content-based** | "You liked two crime novels. Here's a third" | New items, since it only needs a description | It never surprises you |
| **Collaborative filtering** | "People who liked what you liked also liked this" | Surprises. Needs no description at all | Somebody or something is new |

Most systems use both.

## Learning taste as numbers

Imagine a huge table, with a row for each person and a column for each film. Nearly all cells are empty. **Matrix factorization** gives every person and every film a short list of numbers, so that multiplying the two lists predicts the cell. Nobody names the numbers. One may turn out to mean "likes slow films".

These are [embeddings](../05-generative-ai-and-llms/01-tokens-and-embeddings.md) again. [examples/31_recommender.py](../examples/31_recommender.py) learns them in plain Python, and tests itself by hiding one film from each person:

```text
method         hidden film in top 10   films ever shown
random                            6%               100%
most popular                     16%                 9%
learned taste                    24%                98%
```

Look at both columns. "Most popular" is a strong baseline, and it buries 91% of the films forever.

## How large systems do it

You can't calculate a score for each of 100 million items while somebody waits. So it happens in stages, like hiring:

```mermaid
graph TD
    A["100 million items"] -->|"Retrieval: fast and rough"| B["1,000"]
    B -->|"Ranking: slow and exact"| C["100"]
    C -->|"Re-ranking: variety, rules, freshness"| D["10 on the screen"]
    D -->|"what people did"| E["Logs"]
    E -->|"training"| A
```

| Stage | Typical method | Goal |
| --- | --- | --- |
| **Retrieval** | A **two-tower model**: one network for people, one for items, and a search for close vectors | Miss nothing good |
| **Ranking** | [Boosted trees](07-trees-and-boosting.md) or a neural network, with many features | Predict several things: click, buy, hide |
| **Re-ranking** | Rules and light models | Not ten of the same kind |

[The ranked feed](../15-big-tech-interviews/04-design-a-ranked-feed.md) plays this through as an interview question.

## What makes it hard

| Problem | What happens | What helps |
| --- | --- | --- |
| **Cold start** | Nothing is known about a new person or item | Ask three questions. Use descriptions. Show what's popular *here* |
| **Feedback loop** | It shows what it believes in, people click what's shown, and its belief grows | Show something else to a small share, on purpose ([exploration](13-reinforcement-learning.md)) |
| **Position bias** | The top is clicked because it's the top | Tell the model the position in training |
| **Silence isn't a no** | Not clicked can mean "didn't see it" | Treat it as unknown, and sample carefully |
| **Popularity** | The rich get richer | Measure how many different items are ever shown |
| **The wrong goal** | Clicks go up, and people leave | Also measure returns, hides and surveys |

## How do you measure it?

**Before release,** on past data. Hide what people did *later*, and never random rows, or you'd be peeking into the future:

- **Recall at k:** was the right item among the first k?
- **NDCG:** the same, with more points for being near the top
- **Coverage:** how many different items are ever shown?

**After release,** with an [experiment](06-comparing-models-fairly.md). The past shows only reactions to what the *old* system chose. So good numbers on past data are a ticket to the experiment, and not a result.

## And LLMs?

- **As helpers, now:** describing items, which eases cold start, and explaining a choice in words.
- **Generative recommenders:** an item gets a code of a few tokens (a **semantic ID**), and a transformer writes the next item, as an LLM writes the next word. Meta and Kuaishou have reported such systems in use. They [change parts of the chain, and mostly don't replace it](https://wulc.me/en/GenerativeRecommendation/): rules, limits and vector search are still there. *Checked January 2027.*
- **An LLM that reads your whole history for each request** is usually too slow and too expensive at this scale.

## Where to start

1. Most popular, per country or category. Measure it.
2. "People who bought this also bought", by counting pairs.
3. Matrix factorization, or boosted trees on simple features.
4. Two stages, if there are more than some hundred thousand items.
5. Deep models, when step 4 stops improving.

Many shops are happy at step 2.

## Key points

- People and items become vectors, and closeness means "might like".
- Large systems go from rough and fast to exact and slow.
- The system shapes the data it learns from, so explore a little, and measure more than clicks.

---

**Next:** [Forecasting: time series](11-time-series-forecasting.md) · [Section overview](README.md) · [Home](../README.md)
