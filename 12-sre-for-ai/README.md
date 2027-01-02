# 12. SRE for AI

**Site reliability engineering** (SRE) is the craft of keeping software dependable. AI needs all of it, plus some new habits, because an AI system can be up, fast, and wrong.

**You need:** [section 10](../10-production/README.md), especially monitoring. [Section 9](../09-evaluation/README.md) explains how quality is measured.

## Lessons

1. [What SRE means for AI](01-what-sre-means-for-ai.md): what stays the same, and what's new
2. [SLOs and error budgets](02-slos-and-error-budgets.md): promising a number, and using it
3. [Surviving failures](03-surviving-failures.md): timeouts, retries, fallbacks, and losing a provider
4. [Changing things safely](04-changing-things-safely.md): prompts, models, indexes and rollback
5. [Capacity and GPUs](05-capacity-and-gpus.md): how much you need, and what to do when it isn't enough
6. [Incidents](06-incidents.md): when the answers go wrong, including runbooks and drills
7. [Production readiness checklist](07-production-readiness.md): the whole repository on one page
8. [High availability and disaster recovery](08-high-availability-and-disaster-recovery.md): RPO, RTO, regions, and which data can be made again
9. [Agents that survive failures](09-agents-that-survive-failures.md): saved state, no double actions, and moving to another region

## The daily loop

```mermaid
graph LR
    A["Promise: SLOs"] --> B["Watch: metrics, traces, quality"]
    B --> C["Respond: incidents"]
    C --> D["Learn: reviews and tests"]
    D --> E["Improve: safer changes"]
    E --> A
```

## Check yourself

<details><summary>Every request succeeds, in under a second. Is the service healthy?</summary>

You don't know yet. The answers could all be wrong. AI needs a quality signal beside the technical ones.
</details>

<details><summary>What is an error budget for?</summary>

It turns "how reliable should we be?" into a number that tells you when you can take risks and when to slow down.
</details>

<details><summary>Your model provider is down for an hour. What should your users see?</summary>

Something you planned: another model, a simpler answer, a saved answer, or an honest message with a way to reach a person. Not an endless spinner.
</details>

<details><summary>Nobody released anything, and the answers got worse overnight. How can that be?</summary>

The provider may have changed the model, a data pipeline may have failed, documents may have changed, or users may be asking new things.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
