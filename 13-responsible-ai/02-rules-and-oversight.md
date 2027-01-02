# Rules and oversight

> **In one line:** The more harm a system could do, the more checking, recording and human control it needs.

*This page explains general ideas. It isn't legal advice.*

## Think in levels of risk

You don't need a safety inspection to fly a paper plane, but you do for an airliner. AI rules increasingly follow the same logic.

### The EU AI Act

The EU's law, in force since August 2024, sorts AI by risk:

| Level | Examples | What applies |
| --- | --- | --- |
| **Unacceptable** | Social scoring, manipulation that causes harm | Banned |
| **High** | Hiring, credit, education, medical devices | Strict duties: risk management, good data, records, human oversight |
| **Transparency** | Chatbots, generated images and video | People must be told |
| **Minimal** | Spam filters, video games | No new duties |

Providers of large general-purpose models have their own set of obligations.

> **Changing quickly.** The dates have moved. An amendment [published in July 2026](https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under-the-ai-omnibus) postponed most high-risk duties to **2 December 2027**, and to **2 August 2028** for AI built into regulated products. Bans have applied since February 2025, and the rules for general-purpose models since August 2025. Older articles give earlier dates. *Checked January 2027.*

The law can apply to companies outside the EU whose systems are used there.

### Voluntary frameworks

- **[NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)** (US): four activities, named Govern, Map, Measure and Manage.
- **ISO/IEC 42001:** an international standard for how an organization manages AI, which can be certified.

Other laws still apply to AI, including those on privacy, discrimination, consumer protection and copyright.

How both are used in practice: [Governance frameworks](05-governance-frameworks.md).

## Keeping people in control

| Arrangement | Meaning | Suits |
| --- | --- | --- |
| **Human in the loop** | A person approves each action | Payments, medical decisions |
| **Human on the loop** | The system acts, a person watches and can step in | Content moderation, support |
| **Human out of the loop** | No routine review | Low-risk, reversible tasks, such as spam filtering |

Choose by asking two things: **how bad is a mistake, and can it be undone?**

```mermaid
graph TD
    A{"Can the action be undone?"} -->|No| B["A person approves it"]
    A -->|Yes| C{"Would a mistake hurt someone?"}
    C -->|Yes| D["A person watches, with alerts"]
    C -->|No| E["Automatic, with regular spot checks"]
```

[Human in, on and out of the loop](../08-agentic-ai/10-human-in-the-loop.md) shows how to build each one into an agent.

### Making oversight real

A reviewer who sees only "Approve?" will click yes. Good oversight needs:

- **Information:** what will happen, why, and what the model was unsure about.
- **Time:** enough to actually think.
- **Authority:** the power to say no without being punished for it.
- **A way out:** pause, undo, and hand over to a person.

People should also be able to **appeal** to a human when an automated decision affects them.

## Someone is responsible

"The AI did it" isn't an answer. For every system, somebody should be named who decides whether it runs, watches how it does, and is called when it fails.

A light record is enough for most projects:

- what it's for, and what it must not be used for
- which model, prompts and data it uses, with versions
- how it was tested, and the results
- known weaknesses
- who owns it, and how to switch it off

How a company does this every day, with [a template](../templates/ai-system-record.md): [AI governance, day to day](04-ai-governance.md).

## Key points

- Match the level of control to the level of risk.
- Oversight works only if the person can really say no.
- Laws change, so check the official source before relying on a date.

---

**Next:** [Privacy methods: learning without looking](03-privacy-methods.md) · [Section overview](README.md) · [Home](../README.md)
