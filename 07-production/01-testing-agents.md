# Testing agents

> **In one line:** Check the result, check the path, and run everything more than once.

## Why it's harder than normal testing

Ordinary software gives the same output for the same input. An agent may take a different route each time, and two different answers can both be right.

Think of a driving test. The examiner doesn't compare your route with a perfect one, metre by metre. They ask: did you arrive, did you drive safely, and were you reasonably efficient?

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

## Three levels

1. **Parts:** does each tool work? Does the search find the right page? This is ordinary testing, and it's cheap.
2. **Steps:** given this situation, does the model choose a sensible next action?
3. **Whole task:** from start to finish, in a sandbox that can't affect anything real.

When a whole task fails, the lower levels tell you where to look.

## Building a test set

- Start with 20 to 30 tasks taken from real use.
- Write a clear pass condition for each, one that two people would agree on.
- Include tasks the agent should **refuse** or ask about.
- Include broken tools and missing data.
- Each time something fails in real use, add it to the set.

## How to score

Use the [same methods as for models](../05-using-llms/04-choosing-a-model.md): code checks first, an LLM judge for what code can't see, and people to check the judge.

When using an LLM as a judge, give it a specific question ("Does the answer state the refund period given in the source?"), ask for a reason and not just a number, and compare a sample with human scores.

## Reading the numbers

Say an agent succeeds on a task 80% of the time. The chance that it succeeds three times in a row is 0.8 × 0.8 × 0.8, about 51%. A success rate that sounds fine can feel unreliable to someone who uses it every day.

Also, going from 16 to 17 correct out of 20 isn't proof of progress. It could be chance. Use more tasks or more runs before you celebrate.

## Put it in your pipeline

Run a small test set on every change to a prompt, tool or model, and the full one before a release. Prompts and model versions deserve the same care as code: keep them in version control, and review the changes.

## Key points

- Test the outcome in the real or sandboxed world, not the agent's claims.
- Measure success rates, not single runs.
- Turn every real failure into a test.

---

**Next:** [Speed and cost](02-speed-and-cost.md) · [Section overview](README.md) · [Home](../README.md)
