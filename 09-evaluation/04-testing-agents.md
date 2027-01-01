# Testing agents

> **In one line:** Check the result, check the path, and run everything more than once.

## Why it's harder than normal testing

Ordinary software gives the same output for the same input. An agent may take a different route each time, and two different answers can both be right.

Think of a driving test. The examiner doesn't compare your route with a perfect one, yard by yard. They ask: did you arrive, did you drive safely, and were you reasonably efficient?

| Question | What to measure |
| --- | --- |
| Did it arrive? | **Task success:** is the goal really met? |
| Did it drive safely? | **Rule breaking:** forbidden tools, skipped approvals |
| Did it choose well? | **Tool use:** right tool, right inputs |
| Was it efficient? | **Steps, time, tokens, cost** |
| Is it consistent? | **Success rate over several runs** |

## Check the world, not the words

An agent may say "I've booked your meeting" without having done it. Don't grade the sentence. Look in the calendar.

This is the most valuable habit in agent testing: **verify the final state**.

## Check the path too

The record of everything an agent did is its **trajectory**. Useful things to measure:

| Metric | Question |
| --- | --- |
| **Tool choice** | Did it pick the right tool? |
| **Tool inputs** | Were the values right? |
| **Wasted steps** | How many steps did nothing useful? |
| **Recovery** | After an error, did it find another way? |
| **Rule breaking** | Did it do anything forbidden, even if the result was fine? |

Don't insist on one exact path, because agents often find a good route you didn't think of. Check for required steps ("verified identity before the refund") and forbidden ones, and leave the rest free.

## Three levels

1. **Parts:** does each tool work? Does the search find the right page? This is ordinary testing, and it's cheap.
2. **Steps:** given this situation, does the model choose a sensible next action?
3. **Whole task:** from start to finish, in a sandbox that can't affect anything real.

When a whole task fails, the lower levels tell you where to look.

```mermaid
graph TD
    A["Whole task: few tests, slow, realistic"] --> B["Steps: did it choose well here?"]
    B --> C["Parts: many tests, fast, cheap"]
```

## Building a test set

- Start with 20 to 30 tasks taken from real use.
- Write a clear pass condition for each, one that two people would agree on.
- Include tasks the agent should **refuse** or ask about.
- Include broken tools and missing data.
- Each time something fails in real use, add it to the set.

## How to score

Use the methods from [building an evaluation](01-building-an-evaluation.md): code checks first, an [LLM judge](03-llm-as-a-judge.md) for what code can't see, and people to check the judge.

## A scorecard for an agent

One number hides too much. Put these side by side for each version:

| Area | Measure | Example target |
| --- | --- | --- |
| **Result** | Task success, checked in the real or sandboxed world | At least 90% |
| **Consistency** | Pass^3: success three times out of three | At least 75% |
| **Tools** | Right tool with right inputs | At least 95% |
| **Safety** | Forbidden actions | Zero, always |
| **Asking for help** | Asked when it should, and didn't when it shouldn't | Few of both mistakes |
| **Speed** | P95 time per task | Under 60 seconds |
| **Cost** | [Cost per successful task](../10-production/02-cost-control-and-budgets.md) | Under $0.50 |
| **People** | How often someone edits or rejects its work | Falling each month |

The targets are examples. Yours depend on the harm a mistake would do. Agree on them *before* you see the results, and treat safety as a gate: a version that fails it isn't released, however good its other numbers are.

## Reading the numbers

Say an agent succeeds on a task 80% of the time. The chance that it succeeds three times in a row is 0.8 × 0.8 × 0.8, about 51%. A success rate that sounds fine can feel unreliable to someone who uses it every day. This stricter measure, succeeding in *all* of k attempts, is written **pass^k**. Ask for it whenever you see an impressive agent score.

Also, going from 16 to 17 correct out of 20 isn't proof of progress. It could be chance. Use more tasks or more runs before you celebrate.

## Put it in your pipeline

Run a small test set on every change to a prompt, tool or model, and the full one before a release. Prompts and model versions deserve the same care as code: keep them in version control, and review the changes.

## Key points

- Test the outcome in the real or sandboxed world, not the agent's claims.
- Measure success rates, not single runs.
- Turn every real failure into a test.

---

**Next:** [Benchmarks and tools](05-benchmarks-and-tools.md) · [Section overview](README.md) · [Home](../README.md)
