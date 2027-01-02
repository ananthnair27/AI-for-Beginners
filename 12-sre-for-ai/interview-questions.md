# Interview questions: SRE for AI

For platform, SRE and senior engineering roles. The key idea to get across: an AI service can be up, fast and wrong.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>What is SRE, and what does AI change?</summary>

Site reliability engineering treats operations as an engineering problem: set targets, measure, automate, learn. AI adds quality, cost, safety and freshness to the usual signals, and a supplier who can change the model under you.

*Read more:* [What SRE means for AI](01-what-sre-means-for-ai.md)
</details>

<details><summary>What is the difference between an SLI, an SLO and an SLA?</summary>

An SLI is what you measure. An SLO is your own target for it. An SLA is a promise in a contract, with a penalty. Keep the SLO stricter than the SLA.

*Read more:* [SLOs and error budgets](02-slos-and-error-budgets.md)
</details>

<details><summary>What is an error budget?</summary>

The failures your target allows. At 99.5% over 100,000 requests, that's 500. While some is left, release and experiment. When it's gone, work on reliability.

*Read more:* [SLOs and error budgets](02-slos-and-error-budgets.md)
</details>

<details><summary>What is a circuit breaker?</summary>

A switch in code that stops calling a service after repeated failures, and tries it again a little later. It saves users from long waits, and gives the failing service room to recover.

*Read more:* [Surviving failures](03-surviving-failures.md)
</details>

<details><summary>What are RPO and RTO?</summary>

RPO says how much data may be lost, measured in time, such as the last five minutes. RTO says how long it may take until the service works again. The business decides both, separately for each kind of data, because smaller numbers cost more.

*Read more:* [High availability and disaster recovery](08-high-availability-and-disaster-recovery.md)
</details>

<details><summary>Why isn't a replica a backup?</summary>

A replica copies everything at once, including a wrong deletion or an attack. A backup lets you go back to a moment before. You need replicas for broken machines, and backups, in another account, for mistakes.

*Read more:* [High availability and disaster recovery](08-high-availability-and-disaster-recovery.md)
</details>

## Going deeper

<details><summary>How would you define an SLO for answer quality?</summary>

Score a random sample of live answers with a judge that has been checked against people, and aim for, say, 95% passing over 28 days. Say how uncertain the sample is. Keep "no serious safety failure" as a separate rule, because an average would hide it.

*Read more:* [SLOs and error budgets](02-slos-and-error-budgets.md)
</details>

<details><summary>What is a burn rate?</summary>

How fast you're using the error budget. At 1, it lasts exactly the whole period. At 14.4, one hour uses 2% of a 30-day budget, which is a common reason to wake somebody. Check a short window as well, so that the alarm stops soon after the problem does.

*Read more:* [SLOs and error budgets](02-slos-and-error-budgets.md)
</details>

<details><summary>Why can retries make an outage worse?</summary>

Everybody retries at once and multiplies the load on a service that's already struggling. Use few retries, growing waits with some randomness, an overall time limit, and retries in one layer only. Retry actions only if they're safe to repeat.

*Read more:* [Surviving failures](03-surviving-failures.md)
</details>

<details><summary>How do you move to a second model provider during an outage?</summary>

Prepare it beforehand. Prompts behave differently on another model, so run your evaluation on the backup, check quotas and data rules, and send it a little real traffic. Then the gateway can switch after repeated failures.

*Read more:* [Surviving failures](03-surviving-failures.md)
</details>

<details><summary>How many GPU servers do you need?</summary>

Start with Little's law: requests in progress = arrivals per second × seconds per request. Divide by what one server handles at your speed target, *measured* with your own prompts. Then add room for peaks, slow starts and a failed machine.

*Read more:* [Capacity and GPUs](05-capacity-and-gpus.md)
</details>

<details><summary>Why doesn't CPU usage work well for scaling LLM servers?</summary>

The GPU does the work, and it can look busy at any load. Scale on waiting requests, tokens in progress or KV cache use. Loading a large model takes minutes, so start early and keep a few spare.

*Read more:* [Capacity and GPUs](05-capacity-and-gpus.md)
</details>

<details><summary>An agent crashes after a payment and before saving its state. How do you avoid paying twice?</summary>

Each action gets a number made from the task and the step, and the payment service accepts each number only once. So the next worker can simply repeat the call. If the other side doesn't know such numbers, look there first whether the payment exists, and ask a person if it's unclear.

*Read more:* [Agents that survive failures](09-agents-that-survive-failures.md)
</details>

## Scenarios

<details><summary>Nothing was released, all technical signals are green, and users say the answers got worse. What do you do?</summary>

Believe them. Confirm with the quality sample and failing traces. Then check what can change without a release: the provider's model, the index and its data, a tool, or the questions themselves. Go back to a pinned model or an older index if that helps, and tell people.

*Read more:* [Incidents](06-incidents.md)
</details>

<details><summary>Describe a safe release of a new prompt.</summary>

Give it a version, run the offline evaluation, try it silently beside the old one, send it 1 to 5% of traffic, compare quality, cost and speed, then widen. Keep the old one a single click away. Prompts deserve the same care as code.

*Read more:* [Changing things safely](04-changing-things-safely.md)
</details>

<details><summary>It's 3 a.m., and an agent is sending wrong emails. What comes first?</summary>

Stop the harm: switch off the email tool, or the agent. Then work out how many went out, tell the people affected, save the evidence, and look for the cause in the morning if it can wait. Afterward, hold a review without blame, and add a test and a limit.

*Read more:* [Incidents](06-incidents.md)
</details>

<details><summary>Your region is down. How do you move a RAG assistant and its agents?</summary>

First make sure that the old side can't act any more. Promote the database copy and note what's missing. Check that model, quota, secrets and search index are ready in the second region. If the index is missing, build it from stored vectors and not from documents. Let agents continue from their last note, with the same action numbers, and bring traffic back slowly.

*Read more:* [High availability and disaster recovery](08-high-availability-and-disaster-recovery.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
