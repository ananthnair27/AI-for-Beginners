# Interview questions: Running AI for real

These separate people who have built a demo from people who have looked after a product.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>What is the difference between latency and throughput?</summary>

Latency is how long one request takes. Throughput is how much work is done per second in total. Batching raises throughput and can make a single request wait longer. For chat, also watch the time to first token.

*Read more:* [Speed and cost](01-speed-and-cost.md)
</details>

<details><summary>What is the difference between metrics, logs and traces?</summary>

Metrics count things over time. Logs record single events. Traces show one task's whole journey, step by step. For agents, traces are the most useful.

*Read more:* [Monitoring and tracing](03-monitoring-and-tracing.md)
</details>

<details><summary>Why do teams use Kubernetes for AI?</summary>

It shares expensive GPUs between teams, adds and removes copies with demand, restarts what fails, and works the same on any cloud. An app that only calls a model through an API often doesn't need it.

*Read more:* [Containers and Kubernetes](04-containers-and-kubernetes.md)
</details>

## Going deeper

<details><summary>Estimate the monthly cost: 10,000 requests a day, 3,000 input and 500 output tokens each, at $1 per million input and $5 per million output tokens.</summary>

Input is 3,000 × $1 ÷ 1,000,000 = $0.003. Output is 500 × $5 ÷ 1,000,000 = $0.0025. That's $0.0055 per request, $55 a day, and about $1,650 for 30 days. Then mention retries, hidden thinking tokens, tools and growth.

*Read more:* [Cost control and budgets](02-cost-control-and-budgets.md)
</details>

<details><summary>Why do agent costs rise faster than the number of steps?</summary>

Each step usually sends the whole history again, so later steps cost more than earlier ones. Shorten the history, cache the fixed beginning of the prompt, trim tool results, and limit the steps.

*Read more:* [Speed and cost](01-speed-and-cost.md)
</details>

<details><summary>What is the difference between a budget alert and budget enforcement?</summary>

An alert reports spending that has already happened. Enforcement checks the remaining budget in code *before* each call, and stops or moves to a cheaper model. Helpers started by an agent must share its budget.

*Read more:* [Cost control and budgets](02-cost-control-and-budgets.md)
</details>

<details><summary>How does a serving engine such as vLLM make a model faster?</summary>

Continuous batching lets new requests join as others finish. Careful KV cache management fits more requests in memory and reuses shared beginnings. Quantization and speculative decoding can help further.

*Read more:* [Speed and cost](01-speed-and-cost.md)
</details>

<details><summary>What is a pod, a deployment and a service in Kubernetes?</summary>

A pod is the smallest unit: one container, or a few that belong together. A deployment keeps a chosen number of pods running and handles updates. A service gives them one steady address while the pods come and go.

*Read more:* [Containers and Kubernetes](04-containers-and-kubernetes.md)
</details>

## Scenarios

<details><summary>The AI bill tripled this week. What do you do?</summary>

Find out what changed, by feature, user, model and release. Look at the most expensive tasks, since one loop or one leaked key can explain it. Limit the damage now with a cap. Then fix the cause, and add a limit per task and an alert on the *rate* of spending.

*Read more:* [Cost control and budgets](02-cost-control-and-budgets.md)
</details>

<details><summary>How do you release a new prompt or model safely?</summary>

Treat it like code: version it, run the evaluation, try it on a small share of traffic, compare quality, cost and speed, and keep a quick way back. Pin the model version, so that it doesn't change under you.

*Read more:* [Comparing models fairly](../02-machine-learning/06-comparing-models-fairly.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
