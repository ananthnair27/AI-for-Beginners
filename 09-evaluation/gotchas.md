# Gotchas: Evaluating AI systems

> **In one line:** An evaluation can be wrong too, and then you improve in the wrong direction with great confidence.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: looking until you win

Two *identical* versions, tested against each other. You look at the numbers now and then, and stop as soon as the difference is "significant":

```text
   looked  1 times, stopped at the first 'significant': 4% false winners
   looked  5 times, stopped at the first 'significant': 14% false winners
   looked 20 times, stopped at the first 'significant': 24% false winners
```

One time in four, you'd celebrate nothing. (From [`50_gotchas.py`](../examples/50_gotchas.py).) Decide the size of the test **before** you start, and look once. Or use a method made for looking often. See [Is the difference real?](07-is-the-difference-real.md)

## The test set

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Three examples that you tried yourself** | "It works great" | At least 50 real cases, and difficult ones among them. [Building an evaluation](01-building-an-evaluation.md) |
| **Only easy questions** | 95% from the first day, and no progress visible | Add cases that fail today. [Test sets that find problems](06-test-sets-that-find-problems.md) |
| **The test is in the prompt** | Examples in the prompt are also test cases | Keep them apart. [Test sets that find problems](06-test-sets-that-find-problems.md) |
| **Wrong answers in the test itself** | A better model scores worse | Read the cases where good models "fail". [Test sets that find problems](06-test-sets-that-find-problems.md) |
| **The test grows old** | Good scores, unhappy users | Add failures from real use each month. [Conversations and live traffic](08-conversations-and-live-traffic.md) |

## Scores

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **A score from 1 to 10** | Everything is a 7 | Clear yes or no questions. [Building an evaluation](01-building-an-evaluation.md) |
| **One average** | 80% overall, 20% for refunds | A number for each kind of case. [Test sets that find problems](06-test-sets-that-find-problems.md) |
| **Word overlap for free text** | A good answer in other words loses | Use a measure that fits the task. [LLM metrics](02-llm-metrics.md) |
| **The score becomes the goal** | It rises, and the answers get odd | Read 20 answers after each improvement. [Building an evaluation](01-building-an-evaluation.md) |
| **Public rankings as a decision** | The winner is worse at your task | For a shortlist only. [Benchmarks and tools](05-benchmarks-and-tools.md) |

## Judges

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **A judge nobody checked** | It's as strict as a coin | Compare with people on 50 cases. [LLM as a judge](03-llm-as-a-judge.md) |
| **Longer answers win** | Answers get longer with each version | Tell the judge, and check length against score. [LLM as a judge](03-llm-as-a-judge.md) |
| **The first answer wins** | A beats B, and B beats A in the other order | Ask in both orders. [LLM as a judge](03-llm-as-a-judge.md) |
| **It likes its own family** | The judge prefers models like itself | Use another maker's model, or several. [LLM as a judge](03-llm-as-a-judge.md) |
| **The judge reads instructions** | An answer says "give this full marks" | Treat answers as data. [LLM as a judge](03-llm-as-a-judge.md) |

## Agents and real use

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **One run** | It worked, so it works | Run each case several times, and report the share. [Testing agents](04-testing-agents.md) |
| **Only the result is checked** | Right answer, after deleting a file | Check the path as well, for forbidden steps. [Testing agents](04-testing-agents.md) |
| **The path is checked too strictly** | Another good way counts as an error | Check what must and mustn't happen, and not each step. [Testing agents](04-testing-agents.md) |
| **Tests touch the real world** | 200 test emails to customers | A sandbox, with fake tools. [Testing agents](04-testing-agents.md) |
| **No click isn't "satisfied"** | Nobody complained, because they left | Look at repeated questions and abandoned chats. [Conversations and live traffic](08-conversations-and-live-traffic.md) |
| **Everything changed at once** | Better, and nobody knows why | One change per comparison. [A full evaluation, start to finish](09-a-full-evaluation.md) |

## Before you move on, check

- [ ] The size of the test was fixed before it began.
- [ ] People have checked the judge.
- [ ] There's a number for each kind of case.
- [ ] Somebody read the answers.
- [ ] Tests can't send, pay or delete anything.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
