# Building an evaluation

> **In one line:** An evaluation, or eval, is a set of realistic inputs, a definition of "good", and a repeatable way to score.

## An analogy: a driving school

An instructor doesn't say "you seem like a good driver". They have a route with known difficulties, a checklist, and a pass mark. Every student gets the same test, so results can be compared, and a weak spot is easy to name.

## The three parts

```mermaid
graph LR
    A["Dataset<br/>realistic inputs"] --> B["Your system"]
    B --> C["Outputs"]
    C --> D["Graders<br/>code, LLM, people"]
    D --> E["Scores, and the failures to read"]
    E -->|"change one thing"| B
```

### 1. The dataset

- Start with **20 to 50 real cases**. Don't wait for a perfect set.
- Cover the ordinary, the difficult, and the strange: typos, other languages, hostile users, missing information.
- Include cases where the right response is to **refuse** or **ask**.
- Keep some cases aside and don't look at them while improving, like a [test set](../02-machine-learning/03-from-data-to-model.md).
- Every failure in real use becomes a new case.

### 2. The definition of good

Write it so that two people would agree. Compare:

| Vague | Clear |
| --- | --- |
| "The answer is helpful" | "States the refund period, and links to the form" |
| "Good tone" | "No blame, no slang, under 120 words" |

**Yes or no questions beat scores out of 10.** Nobody agrees on what separates a 6 from a 7. Split "quality" into several yes or no checks.

### 3. The graders

| Grader | Use for | Cost |
| --- | --- | --- |
| **Code** | Format, exact values, length, whether tests pass | Nearly free |
| **LLM judge** | Meaning, tone, faithfulness | Low |
| **People** | Setting the standard, hard cases, checking the judge | High |

Use the cheapest grader that can do the job.

## Start with error analysis

Before you choose metrics, look at failures:

1. Read 50 to 100 real outputs.
2. Write a short note on each problem.
3. Group the notes into types.
4. Count them.

You'll find that two or three types cause most of the trouble. Build evals for *those*. Teams that start with a generic "helpfulness score" often improve the number and not the product.

## Offline and online

- **Offline:** run the test set before release. Fast, safe, and limited to cases you thought of.
- **Online:** measure real use after release. Sample live answers for grading, and watch what users do: accept, edit, retry, give up. **A/B tests** compare versions on real outcomes.

You need both. Offline evals stop you from breaking things, and online ones tell you whether anyone benefits.

## How sure can you be?

Scores from small sets wobble. If 40 of 50 cases pass, that's 80%, but the true rate could plausibly be anywhere from about 67% to 89%. This range is a **confidence interval**.

| Passed | Score | Plausible range (95%) |
| --- | --- | --- |
| 16 of 20 | 80% | 58% to 92% |
| 40 of 50 | 80% | 67% to 89% |
| 160 of 200 | 80% | 74% to 85% |
| 800 of 1,000 | 80% | 77% to 82% |

What this means in practice:

- With 50 cases, don't celebrate a 3-point gain.
- Compare versions **on the same cases** and look at the ones that changed. That tells you much more than two averages.
- LLMs are random, so run each case several times.

## Capability and regression

Keep two sets:

- **Capability evals:** hard tasks that you often fail. They show progress.
- **Regression evals:** tasks that must always pass. They guard against going backward.

When a capability case passes reliably, move it to the regression set. Run regression tests automatically on every change to a prompt, model or tool.

## Common mistakes

- Judging by three examples you tried yourself.
- Changing the model, prompt and data all at once, so you can't tell what helped.
- Improving the score and never reading the outputs.
- Testing only friendly inputs.
- Never updating the test set.

## Key points

- Read real failures first, then decide what to measure.
- Clear yes or no checks beat vague scores.
- Small differences on small sets mean nothing.

---

**Next:** [LLM metrics](02-llm-metrics.md) · [Section overview](README.md) · [Home](../README.md)
