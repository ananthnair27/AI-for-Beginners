# Production readiness checklist

> **In one line:** The questions to answer before real people depend on your AI system, with links to the lessons that explain them.

You won't need all of it for a small internal tool. For anything that handles money, health, personal data or the public, be able to answer every one. "We decided not to, because..." is a fine answer. "We didn't think of it" isn't.

## Purpose

- [ ] One sentence says what it does and for whom.
- [ ] We know what it must **not** do.
- [ ] We tried something [simpler](../01-the-big-picture/06-how-it-fits-together.md) first.
- [ ] A named person owns it.

## Data

- [ ] We know where each source comes from, and that [we may use it](../03-data-engineering/11-preparing-training-data.md).
- [ ] Changes and **deletions** [reach the index](../03-data-engineering/10-pipelines-for-rag-and-agents.md) in time.
- [ ] [Checks](../03-data-engineering/12-watching-data-for-ai.md) stop bad data before it's published.
- [ ] Personal data is kept to a minimum, and we can delete one person's.

## Quality

- [ ] There's a [test set](../09-evaluation/01-building-an-evaluation.md) of real cases, including some with no answer.
- [ ] We compared our [judge](../09-evaluation/03-llm-as-a-judge.md) with people.
- [ ] We looked at results [by group](../02-machine-learning/06-comparing-models-fairly.md), and not only on average.
- [ ] Agents are tested on [the result in the world](../09-evaluation/04-testing-agents.md), several times each.

## Safety and security

- [ ] We drew the [map from strangers to treasures](../11-guardrails-and-security/02-attack-vectors.md).
- [ ] Permissions use the user's rights, [in code](../11-guardrails-and-security/06-guardrails-for-agents.md).
- [ ] Irreversible actions [need a person](../08-agentic-ai/10-human-in-the-loop.md).
- [ ] It [stays on its topic](../11-guardrails-and-security/05-staying-on-topic.md), and says "I don't know".
- [ ] A [red team](../11-guardrails-and-security/07-red-teaming.md) tried to break it.
- [ ] People know they're talking to an AI, and can [appeal to a human](../13-responsible-ai/02-rules-and-oversight.md).

## Reliability

- [ ] There are [SLOs](02-slos-and-error-budgets.md) for availability, speed **and quality**.
- [ ] Every outside call has a [timeout, a limited retry and a plan B](03-surviving-failures.md).
- [ ] We blocked the model provider once, and saw what users see.
- [ ] We agreed on [RPO and RTO](08-high-availability-and-disaster-recovery.md), and restored a backup once.
- [ ] A crash between an action and its note [does nothing twice](09-agents-that-survive-failures.md).
- [ ] We know [how much traffic we can take](05-capacity-and-gpus.md).

## Cost

- [ ] We know the [cost per successful task](../10-production/02-cost-control-and-budgets.md).
- [ ] Each task, user and month has a limit in code.
- [ ] A sudden rise wakes somebody.

## Changes

- [ ] Prompt, model, settings, tools and index have [one release number](04-changing-things-safely.md).
- [ ] An evaluation gate decides what goes out.
- [ ] Changes start with a few users.
- [ ] We can roll back in minutes, and have practiced.

## Operations

- [ ] Every step is [traced](../10-production/03-monitoring-and-tracing.md), with private data masked.
- [ ] Alarms mean "act now", and go to a person with a [runbook](06-incidents.md).
- [ ] Whoever is on call may switch it off.
- [ ] Each incident becomes a test.
- [ ] We know when our models will be [switched off by the provider](03-surviving-failures.md).

## What to do first

If you're late and can do only six things:

1. Permissions and limits in code.
2. A test set of 50 real cases.
3. Traces.
4. A spending cap.
5. A way to roll back.
6. An off switch that someone has tried.

---

**Next:** [High availability and disaster recovery](08-high-availability-and-disaster-recovery.md) · [Section overview](README.md) · [Home](../README.md)
