# 11. Guardrails and security

How AI systems are attacked, how to keep them on their task, and how to limit the damage when something gets through. This section goes deep, because it's where many AI projects are weakest.

**You need:** [section 8](../08-agentic-ai/README.md), especially tools. [Section 9](../09-evaluation/README.md) helps when you come to measuring.

## Lessons

1. [Why AI needs guardrails](01-why-ai-needs-guardrails.md): the root problem, and the two kinds of protection
2. [Attack vectors](02-attack-vectors.md): every way in, with real cases
3. [Layers of guardrails](03-layers-of-guardrails.md): what goes where, and what to do when a check fails
4. [Input and output checks](04-input-and-output-checks.md): personal data, harmful content, facts, formats
5. [Staying on topic](05-staying-on-topic.md): answering only what it should, from the sources it should
6. [Guardrails for agents](06-guardrails-for-agents.md): tools, permissions, memory and MCP
7. [Red teaming](07-red-teaming.md): attacking your own system
8. [Tools and measuring](08-tools-and-measuring.md): which software, and how to know it works
9. [What guardrails cost](09-what-guardrails-cost.md): every check is a model call, and how to pay less

## The section in one picture

```mermaid
graph TD
    U["User message"] --> I["Input checks"]
    D["Documents, web, tool results"] --> I
    I --> M["Model, with a clear scope"]
    M --> A["Action rules, in code"]
    A --> T["Tools, with few permissions"]
    M --> O["Output checks"]
    O --> R["Answer"]
    L["Logs, limits, red teaming"] -.-> I
    L -.-> A
    L -.-> O
```

## Check yourself

<details><summary>Can a strong system prompt prevent prompt injection?</summary>

No. It helps a little. Reliable protection comes from limiting what the system can do even if the model is fooled.
</details>

<details><summary>Which guardrails still work after the model has been fooled?</summary>

The ones outside the model: permissions, rules in code, approval by a person, sandboxes, and limits.
</details>

<details><summary>What is the difference between direct and indirect prompt injection?</summary>

Direct comes from the user. Indirect hides in something the system reads, such as a web page, an email or a tool's result, so an innocent user can trigger it.
</details>

<details><summary>A filter catches 95% of attacks. Is that good?</summary>

Not by itself. An attacker can try again until something lands in the other 5%. You also need to know how many good requests it blocks.
</details>

<details><summary>A support bot for a bank answers a question about cooking. What failed?</summary>

Its scope. It needs a description of its job, a check for unrelated questions, and a polite way to decline, all tested with off-topic examples.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
