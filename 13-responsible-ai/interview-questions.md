# Interview questions: Responsible AI

There's rarely one right answer. Show that you look for harm, and that you can name trade-offs.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>Where does bias in AI come from?</summary>

From data that reflects past unfairness or leaves people out, from labels that carry people's opinions, from the choice of what to optimize, and from how the system is used. So fixing the model alone isn't enough.

*Read more:* [Fairness, privacy and trust](01-fairness-privacy-and-trust.md)
</details>

<details><summary>If you remove gender and ethnicity from the data, is the model fair?</summary>

Not necessarily. Other features, such as a postal code or a school, can stand in for them. You need to measure results for each group, which may mean keeping that data, protected, for testing.

*Read more:* [Fairness, privacy and trust](01-fairness-privacy-and-trust.md)
</details>

<details><summary>How does the EU AI Act sort AI systems?</summary>

By risk: banned uses, high-risk uses with strict duties, uses that require telling people, and everything else. Hiring and credit are examples of high risk. Dates and details change, so say that you'd check the official source.

*Read more:* [Rules and oversight](02-rules-and-oversight.md)
</details>

<details><summary>What is AI governance?</summary>

The roles and routines that decide about AI systems and prove what was decided: a list of all uses, an owner and a risk level for each, checks that match the risk, and records. Principles say what's right, and governance makes sure it happens.

*Read more:* [AI governance, day to day](04-ai-governance.md)
</details>

## Going deeper

<details><summary>What is automation bias, and how do you reduce it?</summary>

Trusting a computer's suggestion too easily. Show the evidence and the uncertainty, ask people for their own view first on important cases, give them time, and now and then include a known mistake to see whether anyone notices.

*Read more:* [Fairness, privacy and trust](01-fairness-privacy-and-trust.md)
</details>

<details><summary>Can you trust an LLM's explanation of its own answer?</summary>

Not as proof. It's more text that sounds plausible, and may not describe what really happened inside the model. Use sources, tests and traces as evidence.

*Read more:* [Fairness, privacy and trust](01-fairness-privacy-and-trust.md)
</details>

<details><summary>Your system gives equal accuracy for two groups. Is it fair?</summary>

Not by itself. The *kinds* of mistake can differ: one group may get more wrong rejections. Several definitions of fairness exist and generally can't all be met at once, so choose one for the situation, explain why, and involve the people affected.

*Read more:* [Fairness, privacy and trust](01-fairness-privacy-and-trust.md)
</details>

<details><summary>How do you protect personal data in an LLM application?</summary>

Collect less. Remove or mask it before it reaches prompts, logs and training sets. Check where the provider stores data, for how long, and whether it's used for training. Limit who can read traces, and have a way to delete a person's data.

*Read more:* [Fairness, privacy and trust](01-fairness-privacy-and-trust.md)
</details>

<details><summary>Is federated learning private?</summary>

Not by itself. The raw data stays where it is, but the changes sent to the server can give away parts of it. Combine it with secure aggregation, so that the server sees only the sum, and with differential privacy.

*Read more:* [Privacy methods](03-privacy-methods.md)
</details>

<details><summary>What does epsilon mean in differential privacy?</summary>

How much a result may reveal about one person. Smaller is more private and less exact. Every question uses up part of a budget. Large groups hardly notice the noise, and small groups do.

*Read more:* [Privacy methods](03-privacy-methods.md)
</details>

<details><summary>How do NIST AI RMF, ISO 42001 and the EU AI Act differ?</summary>

NIST is a free way of thinking about risks: govern, map, measure, manage. ISO 42001 describes how an organization manages AI and can be certified, but doesn't prove that a system is safe. The EU AI Act is law, with duties by risk and role. One set of records can serve all three.

*Read more:* [Governance frameworks](05-governance-frameworks.md)
</details>

<details><summary>How does governing an agent differ from governing a model?</summary>

You approve what it may do, and not a list of outputs. Give it its own identity, an owner, few tools, limits and an end date, all enforced in code. Let it earn more freedom step by step, and move it back after a change or an incident.

*Read more:* [Governing agents](06-governing-agents.md)
</details>

## Scenarios

<details><summary>You're asked to build a tool that ranks job applicants. What do you raise?</summary>

It's high risk in the EU, and sensitive everywhere. Ask whether ranking is needed at all. Past hiring data carries past bias. Test results by group, keep a person who can really disagree, tell applicants, give them a way to appeal, and keep records. Be ready to say no to parts of it.

*Read more:* [Rules and oversight](02-rules-and-oversight.md)
</details>

<details><summary>Your AI system harmed a customer. What happens next?</summary>

Stop or limit it, and help the person affected. Keep the records, find the cause with the trace, and tell those who need to know, including regulators where the law requires it. Fix it, add a test, and review why it wasn't caught. A named owner should already exist.

*Read more:* [Rules and oversight](02-rules-and-oversight.md)
</details>

<details><summary>An auditor asks why the AI rejected an application six months ago. What must you have kept?</summary>

The input, the model, prompt and data versions, the result, any human decision, and who made it. Keep it protected, and only as long as the rules allow. You can't rebuild this later, so record it from the first day.

*Read more:* [Two viewpoints](two-viewpoints.md)
</details>

<details><summary>You're asked to set up AI governance for 300 people. What do you do in the first 90 days?</summary>

One page of rules and a person in charge. Then an inventory with owners, compared with bills and gateway logs, sorted by risk. Look closely at the three riskiest. Then a gate for new systems: quick for low risk, thorough for high. Measure the time for a decision and how often a review changes something.

*Read more:* [AI governance, day to day](04-ai-governance.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
