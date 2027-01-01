# 7. Running AI for real

A demo has to work once. A product has to work on a bad day, for strangers, at a price you can afford. This section covers the difference.

**You need:** [section 6](../06-agentic-ai/README.md). [Choosing and testing a model](../05-using-llms/04-choosing-a-model.md) helps too.

## Lessons

1. [Testing agents](01-testing-agents.md)
2. [Speed and cost](02-speed-and-cost.md)
3. [Monitoring and tracing](03-monitoring-and-tracing.md)
4. [Security and guardrails](04-security-and-guardrails.md)

## Check yourself

<details><summary>Why test an agent several times on the same task?</summary>

Its behavior varies from run to run. One success could be luck, so what you want is a success rate.
</details>

<details><summary>What is prompt injection?</summary>

Text that tricks a model into following an attacker's instructions instead of yours. It can come directly from a user, or hide in a web page, email or document that the agent reads.
</details>

<details><summary>Can a strong system prompt prevent prompt injection?</summary>

No. It helps a little. Reliable protection comes from limiting what the system can do even if the model is fooled.
</details>

<details><summary>Does batching requests together make each one faster?</summary>

Usually not. It raises the number of requests served per second, and can make a single request wait a little longer.
</details>
