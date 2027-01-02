# Gotchas: Responsible AI

> **In one line:** Harm seldom comes from bad intentions. It comes from a question that nobody was asked to ask.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: "we removed the names"

We made up a town with 200,000 people in 20 postcodes, and removed all names. Left were postcode, date of birth and sex:

```text
   only one person has this postcode, date of birth and sex: 84% of people
```

Whoever knows these three things about a neighbor finds their row, and everything in it. (From [`50_gotchas.py`](../examples/50_gotchas.py). Our people are spread evenly, and real towns differ.) Without names isn't anonymous. Keep less, make it coarser, such as the year and not the day, and read [Privacy methods](03-privacy-methods.md).

## Fairness

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **"We don't use gender, so it's fair"** | Other columns give it away, such as first name or part-time work | Measure results for each group. [Fairness, privacy and trust](01-fairness-privacy-and-trust.md) |
| **You can't measure it, as you didn't collect it** | "We found no problem" | Plan a lawful, protected way to check. [Fairness, privacy and trust](01-fairness-privacy-and-trust.md) |
| **History as the truth** | The model repeats whom you hired before | Ask how the labels came about. [Fairness, privacy and trust](01-fairness-privacy-and-trust.md) |
| **Fair in every way at once** | Two measures contradict each other, and that's often unavoidable | Choose one on purpose, and write down why. [Fairness, privacy and trust](01-fairness-privacy-and-trust.md) |
| **Good on average** | Much worse for one dialect or skin tone | Test the groups that could be harmed. [Fairness, privacy and trust](01-fairness-privacy-and-trust.md) |

## People

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **A human in the loop, on paper** | 200 decisions an hour, all "approved" | Time, information and the right to say no. Count how often they do. [Rules and oversight](02-rules-and-oversight.md) |
| **No way to object** | People meet a wall | A way to a person, with a deadline. [Rules and oversight](02-rules-and-oversight.md) |
| **"It's only a recommendation"** | Everyone follows it | Treat it like a decision if it works like one. [Rules and oversight](02-rules-and-oversight.md) |
| **Nobody says that it's AI** | Trust is gone when it comes out | Say so, early and plainly. [Rules and oversight](02-rules-and-oversight.md) |

## Privacy

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Collected for one purpose, used for another** | "We have the data anyway" | Ask again whether you may. [Fairness, privacy and trust](01-fairness-privacy-and-trust.md) |
| **Deleted in the database only** | It lives on in logs, indexes, backups and training data | Draw the path of the data before you promise. [Privacy methods: learning without looking](03-privacy-methods.md) |
| **Synthetic data is safe by nature** | Rare people come out nearly unchanged | Measure how close it gets to real rows. [Privacy methods: learning without looking](03-privacy-methods.md) |
| **A prompt is also data** | Staff paste contracts into a free chatbot | Offer a good approved tool, with clear rules. [Fairness, privacy and trust](01-fairness-privacy-and-trust.md) |

## Governance

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **A list that nobody keeps** | The riskiest system isn't on it | Link it to something that hurts, such as budget or release. [AI governance, day to day](04-ai-governance.md) |
| **Risk judged once** | A chatbot was allowed to *act* since March | Judge again when the purpose, the data or the rights change. [AI governance, day to day](04-ai-governance.md) |
| **Only big projects are looked at** | A feature in bought software makes decisions | Ask vendors, and include what you buy. [AI governance, day to day](04-ai-governance.md) |
| **A certificate as proof of quality** | It proves a process, and not a good result | Keep measuring. [Governance frameworks: NIST, ISO and the law](05-governance-frameworks.md) |
| **"The law is for the maker"** | Users of a system have duties, too | Ask a lawyer, for your role and country. [Governance frameworks: NIST, ISO and the law](05-governance-frameworks.md) |
| **An agent without an owner** | It still runs, and its builder has left | A name, an end date, and a check each quarter. [Governing agents](06-governing-agents.md) |

## Before you move on, check

- [ ] Results are measured for each group that could be harmed.
- [ ] People can object, and somebody has time to listen.
- [ ] We know every place where the data lives.
- [ ] Each system and agent has an owner, and a date for the next look.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
