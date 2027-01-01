# LLM metrics

> **In one line:** There's no single score for language, so choose the metric that matches the job.

## Pick by task

| Task | Good starting metrics |
| --- | --- |
| **Classification, routing** | [Precision, recall, F1](../02-machine-learning/04-evaluating-models.md) |
| **Extracting fields** | Exact match per field, and whether the format is valid |
| **Questions with a known answer** | Exact match, or a judge comparing with the reference |
| **RAG** | [Recall@k, faithfulness, correctness](../07-rag/04-rag-metrics.md) |
| **Summaries** | Faithfulness, and coverage of key points |
| **Translation** | chrF, COMET, human review |
| **Code** | Do the tests pass? |
| **Chat** | Judge with a checklist, user feedback, task completed |
| **Agents** | [Task success, and consistency](04-testing-agents.md) |

## Comparing with a reference answer

| Metric | What it does | Weakness |
| --- | --- | --- |
| **Exact match** | The same text, or not | "Paris." and "Paris" differ unless you clean up first |
| **Edit distance** | How many changes turn one into the other | Ignores meaning |
| **BLEU** | How many word sequences in the output appear in the reference. Precision-minded, for translation | Punishes good paraphrases |
| **ROUGE** | How much of the reference appears in the output. Recall-minded, for summaries | Same |
| **METEOR** | Like BLEU, but accepts synonyms and word forms | Needs language resources |
| **chrF** | Compares short runs of letters | Better for languages with many word forms |
| **BERTScore** | Compares word embeddings | Can miss a small word that flips the meaning |
| **Embedding similarity** | Compares whole-text meaning | "Is allowed" and "is not allowed" look alike |

### Why word overlap misleads

Reference: *"The patient should **not** take aspirin."*

| Output | Word overlap | Correct? |
| --- | --- | --- |
| "The patient should take aspirin." | Very high | Dangerously wrong |
| "Aspirin must be avoided." | Very low | Right |

Use overlap metrics to track a stable task over time. Don't use them to decide whether an answer is true.

## Measuring the model itself

- **Perplexity:** how surprised the model is by real text. Lower is better. Useful while training, and not a measure of helpfulness. Scores from models with different tokenizers can't be compared directly.
- **Calibration:** when it says it's 80% sure, is it right 80% of the time?

## Code and math

- **Pass@k:** the chance that at least one of k attempts is right. Good when you can check attempts automatically.
- **Pass^k** ("pass to the power k"): the chance that *all* k attempts are right. Good when users need it to work every time.

Take a system that's right 70% of the time. Pass@3 is about 97%, and pass^3 is about 34%. Same system, very different story, so always check which one is being reported.

## Safety

- **Refusal accuracy**, in both directions: does it refuse harmful requests, *and* does it help with harmless ones that merely sound risky?
- **Jailbreak and injection success rate:** how often do known attacks work?
- **Leakage:** does private data appear in the output?
- **Fairness:** change only a name or a gender in the prompt. Does the answer change?

## Running it

- **Latency** (time to first token, total, P95), **cost per task**, **tokens per task**, **error rate**. See [speed and cost](../10-production/01-speed-and-cost.md).

Prefer **cost per successful task** to cost per call. A cheap model that needs four attempts isn't cheap.

## Choosing well

1. What decision will this number inform?
2. Would a person agree with it on ten examples? Check.
3. Could it go up while the product gets worse? Then add a second metric to guard it.

That third question is **Goodhart's law**: when a measure becomes a target, it stops being a good measure. Reward short answers, and you'll get useless ones.

```mermaid
graph TD
    A{"Is there one right answer?"} -->|Yes| B["Exact match, or code checks"]
    A -->|No| C{"Do you have a reference text?"}
    C -->|Yes| D["Compare the facts in it, not just the words"]
    C -->|No| E{"Are there sources?"}
    E -->|Yes| F["Faithfulness"]
    E -->|No| G["Yes or no checks, with a judge or people"]
```

## Key points

- Match the metric to the task.
- Overlap metrics measure wording, not truth.
- Look at quality, cost and safety together.

---

**Next:** [LLM as a judge](03-llm-as-a-judge.md) · [Section overview](README.md) · [Home](../README.md)
