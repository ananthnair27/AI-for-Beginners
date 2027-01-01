# Ragas, hands on

> **In one line:** Ragas is a free Python library that scores RAG systems and agents, mostly by asking an LLM small, precise questions about each answer.

The [last lesson](04-rag-metrics.md) explained the metrics. This one shows how to use them, and how to avoid being fooled by them.

## An analogy: a careful editor

A magazine editor doesn't say "this article is 7 out of 10". They underline each claim and ask: where does this come from? Ragas works in the same way. It breaks an answer into single claims and checks them one at a time.

**Where the analogy breaks:** an editor knows things. The judge model only compares texts, and it makes mistakes, so somebody has to check the editor.

## What you give it

Every test case is a row with up to four parts:

| Field | Meaning | Where it comes from |
| --- | --- | --- |
| `user_input` | The question | Real users, if possible |
| `retrieved_contexts` | The passages your search found | Your system, recorded as it runs |
| `response` | The answer it gave | Your system |
| `reference` | The right answer | A person |

The first three are free, because your system makes them. The last one costs human time, and some metrics need it.

## Which metric needs what

| Metric | Asks | Needs a reference? | Repairs |
| --- | --- | --- | --- |
| **Faithfulness** | Is every claim in the answer supported by the passages? | No | The prompt, the model |
| **Answer relevancy** | Does the answer address the question? | No, but it needs an embedding model | The prompt |
| **Context precision** | Are useful passages ranked first? | Yes, with a version that doesn't | Ranking |
| **Context recall** | Did we find everything the right answer needs? | Yes | Search, chunking |
| **Factual correctness** | Does the answer match the right one? | Yes | The whole system |
| **Noise sensitivity** | How often is it led into wrong claims? Lower is better | Yes | Clutter, the model |

**If you only use two:** context recall for the search, and faithfulness for the answer. Together they tell you which half is broken.

**On live traffic** there's no reference, so use faithfulness and answer relevancy on a sample.

## How the scores are made

Take this row:

- **Question:** How long do I have to return a laptop?
- **Passage found:** Laptops can be returned within 14 days of delivery.
- **Answer:** You have 14 days from delivery. Returns are free.
- **Reference:** Laptops can be returned within 14 days of delivery.

**Faithfulness.** The judge splits the answer into two claims. "14 days from delivery" is in the passage. "Returns are free" isn't. Score: 1 ÷ 2 = **0.50**.

**Context recall.** The reference has one claim, and the passage supports it. Score: 1 ÷ 1 = **1.00**.

**Factual correctness.** Half of the answer's claims are right (precision 0.5), and everything in the reference is covered (recall 1.0). Combined as an [F1 score](../02-machine-learning/04-evaluating-models.md), that's **0.67**.

Read together: the search worked, and the model added something. So fix the prompt, and leave the search alone.

**Answer relevancy** works differently. The judge reads the *answer* and invents questions it would suit. If those are close in meaning to the real question, the score is high. It says nothing about truth: a confident wrong answer can score well.

## The code

```bash
pip install ragas openai
```

```python
import asyncio
from openai import AsyncOpenAI
from ragas.llms import llm_factory
from ragas.metrics.collections import ContextRecall, Faithfulness

judge = llm_factory("your-model-name", client=AsyncOpenAI())   # reads OPENAI_API_KEY

row = {
    "user_input": "How long do I have to return a laptop?",
    "retrieved_contexts": ["Laptops can be returned within 14 days of delivery."],
    "response": "You have 14 days from delivery. Returns are free.",
    "reference": "Laptops can be returned within 14 days of delivery.",
}

async def main():
    faithful = await Faithfulness(llm=judge).ascore(
        user_input=row["user_input"], response=row["response"],
        retrieved_contexts=row["retrieved_contexts"])
    recall = await ContextRecall(llm=judge).ascore(
        user_input=row["user_input"], retrieved_contexts=row["retrieved_contexts"],
        reference=row["reference"])
    print(faithful.value, recall.value)

asyncio.run(main())
```

*Checked against Ragas 0.4.4 with a stand-in judge that returns fixed verdicts, so the calls and the arithmetic are right. With a real model you need an API key, and scores can differ a little from run to run.*

### From one row to an experiment

One score means nothing by itself. You want to compare two versions of your system on the same questions:

```python
from ragas import Dataset, experiment

questions = Dataset(name="returns", backend="local/csv", root_dir="evals")
questions.append({"question": "How long do I have to return a laptop?",
                  "reference": "Within 14 days of delivery."})
questions.save()

@experiment()
async def try_it(row, top_k):
    answer, passages = my_rag(row["question"], top_k=top_k)      # your system
    score = await Faithfulness(llm=judge).ascore(
        user_input=row["question"], response=answer, retrieved_contexts=passages)
    return {**row, "answer": answer, "faithfulness": score.value}

# inside an async function:
#   await try_it.arun(questions, top_k=3, name="top-3")
#   await try_it.arun(questions, top_k=8, name="top-8")
```

Each run is saved as a CSV file, one line per question. Open both and read the rows where the scores differ. That teaches you more than the averages do.

## Agents, too

| Metric | Asks | Example |
| --- | --- | --- |
| **Tool call F1** | Did it call the right tools? | It should have called three and called two of them: recall 2/3, precision 1, F1 **0.80** |
| **Tool call accuracy** | Right tools, right inputs, right order? | The same case scores **0**, because this metric is strict by default |
| **Agent goal accuracy** | Was the goal reached? | Yes or no |
| **Topic adherence** | Did it stay on the allowed topics? | See [staying on topic](../11-guardrails-and-security/05-staying-on-topic.md) |

The first two need no LLM, so they're fast, free and steady. The same conversation scored 0.80 and 0 above, which shows why you must know what a metric does before you quote it.

## No test questions yet?

Ragas can [write some from your documents](https://docs.ragas.io/en/stable/getstarted/rag_testset_generation/), including questions that need two documents. Use them to get started. Then read every one, throw out the silly ones, and add real questions as soon as you have them. Generated questions tend to be too easy and to reuse the document's own words.

## Don't be fooled

- **Check the judge first.** Grade 30 to 50 rows yourself and compare. If you and the judge disagree often, the scores aren't worth much. [How to do it](../09-evaluation/03-llm-as-a-judge.md).
- **Pin everything.** A new judge model or a new Ragas version can change scores when your system didn't. Write both down with the results.
- **Scores from different tools don't compare.** The same name can hide a different formula.
- **Averages hide disasters.** 0.92 on average could be nine perfect answers and one dangerous invention. Look at the lowest scores.
- **Watch the bill.** Faithfulness needs at least two judge calls per answer. A thousand questions and five metrics means many thousands of calls.
- **High faithfulness can mean a useless bot.** "I don't know" is perfectly faithful. Track how often it declines as well.

## Use it in three places

```mermaid
graph LR
    A["While building: compare versions"] --> B["Before release: block if scores drop"]
    B --> C["In use: score a sample every day"]
    C -->|"low scores become test cases"| A
```

For the release check, set the limit from your own history, such as "recall may not fall by more than 0.03", and not from a number you read online.

## Ragas or something else?

| You want | Consider |
| --- | --- |
| RAG metrics with good definitions | Ragas |
| Tests that look like normal Python unit tests | [DeepEval](https://github.com/confident-ai/deepeval) |
| Scores next to live traces | [Langfuse](https://github.com/langfuse/langfuse) or Phoenix. Both can use Ragas scores |
| One unusual check of your own | A [judge prompt](../09-evaluation/03-llm-as-a-judge.md) you write yourself |

> **Changing quickly.** Version 0.4 moved the metrics to `ragas.metrics.collections` with the `ascore` call shown here. Many tutorials still show the older `evaluate(dataset, metrics=[...])` style. *Checked January 2027 with version 0.4.4.*

## Key points

- Context recall checks the search. Faithfulness checks the answer.
- Ragas counts claims, so you can always look up *which* claim failed.
- Compare the judge with people before you believe it.

---

**Next:** [Running and fixing RAG](06-running-and-fixing-rag.md) · [Section overview](README.md) · [Home](../README.md)
