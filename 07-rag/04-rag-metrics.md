# RAG metrics

> **In one line:** Measure finding and answering separately, because they break separately and are fixed differently.

## An analogy: a student with a library card

A student hands in a bad essay. Did they borrow the wrong books, or misread the right ones? The grade alone doesn't tell you, and the advice is completely different.

```mermaid
graph LR
    Q["Question"] -->|"context relevance:<br/>did we find useful passages?"| C["Passages"]
    C -->|"faithfulness:<br/>does the answer stick to them?"| A["Answer"]
    A -->|"answer relevance:<br/>does it address the question?"| Q
```

These three checks are often called the **RAG triad**. They need no reference answer, so you can run them on live traffic.

## Part 1: did we find the right passages?

For these, you need a list of questions and the passages that truly answer each.

| Metric | Question | Notes |
| --- | --- | --- |
| **Recall@k** | Of all the good passages, how many are in the top k? | Usually the most important. What isn't retrieved can't be used |
| **Precision@k** | Of the top k, how many are good? | Low means clutter and cost |
| **Hit rate@k** | Was there at least one good passage? | Simple, and enough when one is all you need |
| **MRR** (mean reciprocal rank) | How high was the *first* good one? | 1st place scores 1, 2nd scores 1/2, 3rd scores 1/3 |
| **nDCG@k** | Are the good ones near the top? | Rewards order, and can handle "very" and "slightly" relevant |
| **MAP** (mean average precision) | How good is the order across *all* good passages? | Common in search research |

### Worked example

Passages C and F answer the question. The search returns:

```text
position:  1   2   3   4   5
passage:   A   C   D   F   B
               ✓       ✓
```

- **Recall@3** = 1 of 2 good ones found = **0.50**
- **Precision@3** = 1 of 3 shown is good = **0.33**
- **Recall@5** = 2 of 2 = **1.00**
- **Reciprocal rank** = first good one is 2nd = 1/2 = **0.50**

Compute them yourself with [`11_rag_metrics.py`](../examples/11_rag_metrics.py).

## Part 2: is the answer good?

| Metric | Question | How it's measured |
| --- | --- | --- |
| **Faithfulness** (groundedness) | Is every claim supported by the passages? | An LLM splits the answer into claims and checks each: supported claims ÷ all claims |
| **Answer relevance** | Does it address what was asked? | An LLM judge, or similarity to the question |
| **Answer correctness** | Is it right? | Compared with a reference answer |
| **Completeness** | Is anything important missing? | Compared with key facts you listed |
| **Citation accuracy** | Do the cited passages really say that? | Check each citation |
| **Correct refusal** | Does it say "I don't know" when it should? | Ask questions your documents can't answer |

### Faithfulness by hand

Passage: *"Refunds are possible within 30 days of purchase."*

Answer: *"You can get a refund within 30 days. It arrives in 5 business days."*

Two claims, one supported. Faithfulness = 1 ÷ 2 = **0.50**. The second claim may even be true, but the source doesn't say so, and that's exactly what you want to catch.

**Faithful isn't the same as correct.** If the passage is out of date, a faithful answer is wrong. You need both measures.

## Judging context with an LLM

Labeling passages by hand is slow. Tools such as [Ragas](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/) estimate these with an LLM:

- **Context precision:** are the useful passages ranked above the useless ones?
- **Context recall:** can each claim in the *reference answer* be found in the retrieved passages?
- **Noise sensitivity:** how often do irrelevant passages lead to wrong claims?
- **Context entities recall:** were the important names and things retrieved?

The [next lesson](05-ragas-hands-on.md) uses it on real examples.

Different tools use the same name for slightly different formulas, so don't compare scores between tools. Check the [judge against people](../09-evaluation/03-llm-as-a-judge.md) before you rely on it.

## Reading the pattern

| Retrieval | Faithfulness | Correctness | Likely problem |
| --- | --- | --- | --- |
| Low | High | Low | Search. Fix chunks, hybrid search, reranking |
| High | Low | Low | Generation. Fix the prompt, reduce clutter, try another model |
| High | High | Low | The documents are wrong or outdated |
| Low | Low | High | The model is answering from memory. Lucky today |

That last row is a trap. It looks fine until someone asks about something the model never learned.

## What people actually feel

- **Time** to first word, and to the full answer
- **Cost** per question
- **Index freshness:** the time between a document changing and the answer changing
- **Thumbs up or down, rephrased questions, handovers to a person**

## Building the test set

1. Collect 50 to 100 real questions. Support tickets and search logs are gold.
2. For each, note the right passages and the key facts of a good answer.
3. Add hard ones: several steps, vague wording, exact codes, and **questions with no answer in your documents**.
4. An LLM can draft more questions from your documents. Review them, because they tend to be too easy and to reuse the document's words.
5. Run the set on every change.

What's a good score? There's no universal number. Start with today's score, decide what a mistake costs you, and improve from there.

## Key points

- Recall@k first, then faithfulness, then correctness.
- The combination of scores tells you which part to repair.
- Always include questions that have no answer.

---

**Next:** [Ragas, hands on](05-ragas-hands-on.md) · [Section overview](README.md) · [Home](../README.md)
