# 10. Running AI for real

A demo has to work once. A product has to work on a bad day, for strangers, at a price you can afford. This section covers the difference.

**You need:** [section 8](../08-agentic-ai/README.md). [Section 9](../09-evaluation/README.md) helps too, because you can't improve what you don't measure.

## Lessons

1. [Speed and cost](01-speed-and-cost.md)
2. [Monitoring and tracing](02-monitoring-and-tracing.md)
3. [Security and guardrails](03-security-and-guardrails.md)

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
