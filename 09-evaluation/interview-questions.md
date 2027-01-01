# Interview questions: Evaluating AI systems

Many candidates are weak here, so a good answer stands out.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>How do you evaluate an LLM application when there's no single right answer?</summary>

Write down what a good answer must contain and must avoid. Collect realistic inputs, turn the criteria into yes or no checks, and use code for what code can check, an LLM judge for the rest, and people to check the judge.

*Read more:* [Building an evaluation](01-building-an-evaluation.md)
</details>

<details><summary>What is the difference between offline and online evaluation?</summary>

Offline runs on a fixed test set before release. Online watches real use: feedback, A/B tests, scores on a sample of live traffic. Offline catches regressions early, and online shows what you didn't think of.

*Read more:* [Building an evaluation](01-building-an-evaluation.md)
</details>

<details><summary>Why not just use a public benchmark?</summary>

It measures general tasks and not yours. Questions may have leaked into training data, top models may all score alike, and results depend on the setup. Use benchmarks for a shortlist and your own test for the decision.

*Read more:* [Benchmarks and tools](05-benchmarks-and-tools.md)
</details>

## Going deeper

<details><summary>What is LLM as a judge, and what can go wrong?</summary>

Using a model to grade outputs. Known biases include favoring longer answers, favoring the first of two options, and favoring text like its own. Ask one clear question at a time, swap the order in comparisons, and measure agreement with people.

*Read more:* [LLM as a judge](03-llm-as-a-judge.md)
</details>

<details><summary>When are BLEU and ROUGE useful, and when do they mislead?</summary>

They count words shared with a reference. They're reasonable for comparing versions of a translation or summary system. They miss meaning: a good paraphrase scores low, and a fluent answer with one wrong fact can score high.

*Read more:* [LLM metrics](02-llm-metrics.md)
</details>

<details><summary>How is evaluating an agent different from evaluating a chatbot?</summary>

Check the final state of the world, and not what the agent says it did. Check the path too: tools, inputs, forbidden actions, recovery from errors. Run each task several times, and track cost and time per success.

*Read more:* [Testing agents](04-testing-agents.md)
</details>

<details><summary>An agent succeeds 90% of the time. How often does it succeed five times in a row?</summary>

About 59%, if the runs are independent (0.9 multiplied by itself five times). That's the idea behind pass^k, and why a success rate that sounds good can feel unreliable.

*Read more:* [Testing agents](04-testing-agents.md)
</details>

<details><summary>How big should a test set be?</summary>

Start with 20 to 50 real examples, because reading those teaches you the most. Grow it when you need to detect smaller differences. On 50 cases, a gap of two or three is probably chance.

*Read more:* [Building an evaluation](01-building-an-evaluation.md)
</details>

<details><summary>How do you put LLM evaluation into CI/CD?</summary>

Run a small set on each pull request, and the full one before release. Block on any safety failure, or on a drop bigger than the noise. Record the prompt, model and test set versions. Allow for random variation, or people will learn to ignore the gate.

*Read more:* [Two viewpoints](two-viewpoints.md)
</details>

## Scenarios

<details><summary>You inherit an LLM product with no tests. What do you do in the first week?</summary>

Read 50 to 100 real conversations and note what went wrong. Group the failures and count them. Turn the biggest groups into a small test set with clear checks, and record today's score. From then on, run it on every change.

*Read more:* [Building an evaluation](01-building-an-evaluation.md)
</details>

<details><summary>The judge says quality went up, and users complain more. What now?</summary>

Trust the users first. Compare the judge with human grades on the recent complaints. Perhaps it rewards long or polite answers, the test set no longer looks like real use, or the problem is something it never measures, such as speed. Then fix the evaluation before the product.

*Read more:* [LLM as a judge](03-llm-as-a-judge.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
