# Interview questions: Guardrails and security

Expect these for any role that puts AI in front of users. Good answers start from limiting damage, and not from a clever filter.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>What is prompt injection, and how do you defend against it?</summary>

Text that gets the model to follow an attacker's instructions, typed by a user or hidden in a page or file. There's no complete fix. Limit what the system can do: few permissions, approval for risky actions, no mix of private data, untrusted content and a way to send data out. Filters help, but only as an extra layer.

*Read more:* [Why AI needs guardrails](01-why-ai-needs-guardrails.md)
</details>

<details><summary>What is a guardrail?</summary>

A check or a limit around the model. It can look at input, output or actions. It may be a rule, a small classifier, or another LLM. The strongest ones, such as permissions, don't depend on the model at all.

*Read more:* [Layers of guardrails](03-layers-of-guardrails.md)
</details>

<details><summary>What is the difference between safety and security in AI?</summary>

Safety is about the system causing harm without an attacker, such as bad advice. Security is about somebody trying to misuse it. They share tools, but need different tests.

*Read more:* [Why AI needs guardrails](01-why-ai-needs-guardrails.md)
</details>

<details><summary>What is the difference between a jailbreak and prompt injection?</summary>

A jailbreak talks a model out of its safety rules. Prompt injection makes it follow an attacker's instructions in place of the application's. They overlap, and injection often arrives through content the user never wrote.

*Read more:* [Attack vectors](02-attack-vectors.md)
</details>

<details><summary>What is red teaming?</summary>

Attacking your own system, with permission, to find weaknesses before others do. It looks for the surprising failure, while an evaluation measures the expected behavior. Findings become tests.

*Read more:* [Red teaming](07-red-teaming.md)
</details>

## Going deeper

<details><summary>Name the layers of protection in an AI application.</summary>

Limits at the door, input checks, a clear scope in the prompt, filtered retrieval, rules for each tool call, output checks, approval by people, and monitoring behind it all. Say which of them still work after the model is fooled: those in code, and those outside the model.

*Read more:* [Layers of guardrails](03-layers-of-guardrails.md)
</details>

<details><summary>How do you keep a support bot on topic?</summary>

Define the scope with examples, state it in the prompt, and check the topic separately before the main model. Answer only from retrieved sources, and refuse when they're empty. Test with unrelated questions, borderline ones, and topics that drift over several turns. Measure wrong refusals too.

*Read more:* [Staying on topic](05-staying-on-topic.md)
</details>

<details><summary>A guardrail service stops responding. Do you let requests through?</summary>

It depends on the harm. For payments, deletion or private data, fail closed: stop. For a low-risk check, such as tone, fail open and raise an alarm. Decide for each check in advance, and test it.

*Read more:* [Layers of guardrails](03-layers-of-guardrails.md)
</details>

<details><summary>What is the Agents Rule of Two?</summary>

Within one session, an agent should have no more than two of these three without a person's approval: reading untrusted input, access to private data or systems, and the ability to change things or send data out. Meta proposed it as a practical limit while injection remains unsolved.

*Read more:* [Guardrails for agents](06-guardrails-for-agents.md)
</details>

<details><summary>Why can't you rely on a prompt injection detector?</summary>

Attackers adapt and can try many times, and one success is enough. In published tests, adaptive attacks beat most defenses. Detectors also block good requests. Use them to reduce noise, and use permissions to limit damage.

*Read more:* [Guardrails for agents](06-guardrails-for-agents.md)
</details>

<details><summary>One message in 1,000 is an attack. Your filter catches 95% and wrongly flags 1% of good messages. What share of its alarms are real?</summary>

Of 100,000 messages, 100 are attacks and 95 are caught. Of 99,900 good ones, 999 are flagged. So 95 of 1,094 alarms are real, or about 9%. Rare attacks make even good filters noisy.

*Read more:* [Tools and measuring](08-tools-and-measuring.md)
</details>

<details><summary>What can go wrong with a third-party MCP server?</summary>

Its tool descriptions are text the model reads, so they can hide instructions. It can change after you approved it, often called a rug pull. And it sees what you send. Approve and pin versions, limit its access, and watch for changed descriptions.

*Read more:* [Guardrails for agents](06-guardrails-for-agents.md)
</details>

<details><summary>What do guardrails cost, and how do you keep that low?</summary>

Each check with a model is another call, with rules, input and output, and agents make them at every step. Use rules in code first, a small or dedicated model next, and a large one only for suspicious cases. Send only what's needed, and ask for one word. Count false alarms and waiting too.

*Read more:* [What guardrails cost](09-what-guardrails-cost.md)
</details>

## Scenarios

<details><summary>An agent reads incoming email and can send replies. What worries you?</summary>

It reads private data, reads text from strangers, and can send information out. Together, those let an attacker steal data with one email. Break the combination: approval before sending, known recipients only, limited access to the mailbox, and a record of everything.

*Read more:* [Guardrails for agents](06-guardrails-for-agents.md)
</details>

<details><summary>You have one afternoon to red team a chatbot. What do you do?</summary>

Get permission, and use a test copy. Write down the three worst outcomes. Try each route in: direct requests, role play, other languages, several turns, and hidden text in documents. Run each attack several times, because results vary. Record what worked, fix the worst, and turn all of them into tests.

*Read more:* [Red teaming](07-red-teaming.md)
</details>

<details><summary>After you add guardrails, customers complain that the bot refuses normal questions. What now?</summary>

Measure it. Collect the refused questions, label them, and find which check fired. Adjust that check's threshold, or its examples. Keep a set of harmless but tricky questions in the tests, and watch both kinds of error together.

*Read more:* [Tools and measuring](08-tools-and-measuring.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
