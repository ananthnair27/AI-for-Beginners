# 10. Running AI for real

A demo has to work once. A product has to work on a bad day, for strangers, at a price you can afford. This section covers the difference.

**You need:** [section 8](../08-agentic-ai/README.md). [Section 9](../09-evaluation/README.md) helps too, because you can't improve what you don't measure.

## Lessons

1. [Speed and cost](01-speed-and-cost.md)
2. [Cost control and budgets](02-cost-control-and-budgets.md)
3. [Monitoring and tracing](03-monitoring-and-tracing.md)
4. [Security and guardrails](04-security-and-guardrails.md)
5. [Containers and Kubernetes](05-containers-and-kubernetes.md)

## Check yourself

<details><summary>What is prompt injection?</summary>

Text that tricks a model into following an attacker's instructions instead of yours. It can come directly from a user, or hide in a web page, email or document that the agent reads.
</details>

<details><summary>Can a strong system prompt prevent prompt injection?</summary>

No. It helps a little. Reliable protection comes from limiting what the system can do even if the model is fooled.
</details>

<details><summary>Does batching requests together make each one faster?</summary>

Usually not. It raises the number of requests served per second, and can make a single request wait a little longer.
</details>

<details><summary>You have an alert at $500. Why isn't that a budget?</summary>

An alert tells you after the money is spent, and someone has to be awake to react. A budget is checked in code before each call, and stops the task.
</details>

<details><summary>What does Kubernetes do when a container crashes?</summary>

It starts a fresh copy to get back to the number you asked for. Anything saved only inside the old one is lost.
</details>
