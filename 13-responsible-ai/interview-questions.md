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

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
