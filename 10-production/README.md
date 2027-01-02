# 10. Running AI for real

A demo has to work once. A product has to work on a bad day, for strangers, at a price you can afford. This section covers the difference.

**You need:** [section 8](../08-agentic-ai/README.md). [Section 9](../09-evaluation/README.md) helps too, because you can't improve what you don't measure.

## Lessons

1. [Speed and cost](01-speed-and-cost.md)
2. [Cost control and budgets](02-cost-control-and-budgets.md)
3. [Monitoring and tracing](03-monitoring-and-tracing.md)
4. [Containers and Kubernetes](04-containers-and-kubernetes.md)

Security has [a section of its own](../11-guardrails-and-security/README.md), and so does [reliability](../12-sre-for-ai/README.md).

## Check yourself

<details><summary>Does batching requests together make each one faster?</summary>

Usually not. It raises the number of requests served per second, and can make a single request wait a little longer.
</details>

<details><summary>You have an alert at $500. Why isn't that a budget?</summary>

An alert tells you after the money is spent, and someone has to be awake to react. A budget is checked in code before each call, and stops the task.
</details>

<details><summary>What does Kubernetes do when a container crashes?</summary>

It starts a fresh copy to get back to the number you asked for. Anything saved only inside the old one is lost.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
