# Gotchas: SRE for AI

> **In one line:** An AI service can be up, fast and wrong, and the usual alarms only know the first two.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: a backup that was never restored

Every team has backups. Fewer have ever restored one. Then it turns out that the key was stored in the system that broke, that it takes nine hours, or that the vector index wasn't included, because "we can build it again". With which budget, in which time?

**Restore something every three months,** with a clock, by someone who didn't build it. What you haven't tried, you don't have. See [High availability and disaster recovery](08-high-availability-and-disaster-recovery.md).

## Promises

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Available means "answers"** | 100% up, and nonsense for two hours | A promise for quality, too. [SLOs and error budgets](02-slos-and-error-budgets.md) |
| **A target of 100%** | No room for any change | Choose what users notice, and use the rest for progress. [SLOs and error budgets](02-slos-and-error-budgets.md) |
| **Your promise is higher than your supplier's** | You depend on 99.9% and promise 99.99% | Calculate the chain, and plan the way around. [SLOs and error budgets](02-slos-and-error-budgets.md) |
| **Measured at the server** | The user's request never got there | Measure from outside as well. [What SRE means for AI](01-what-sre-means-for-ai.md) |

## Failures

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **The replacement was never used** | On the day, its prompt, limits and price don't fit | Send a small share through it all the time. [Surviving failures](03-surviving-failures.md) |
| **Both ways end at one vendor** | Two models, one outage | Ask what both depend on, including login and network. [Surviving failures](03-surviving-failures.md) |
| **No plan for "slower" or "less"** | All or nothing | A smaller model, a saved answer, or an honest message. [Surviving failures](03-surviving-failures.md) |
| **Everybody returns at once** | The service comes back, and falls over again | Let them in slowly, with random pauses. [Surviving failures](03-surviving-failures.md) |
| **A region without capacity** | The plan said "start GPUs there", like everyone else | Reserve, or test that you really get them. [High availability and disaster recovery](08-high-availability-and-disaster-recovery.md) |
| **Agents start again from zero** | 200 half-finished jobs, some actions done twice | Save state after each step, and give actions IDs. [Agents that survive failures](09-agents-that-survive-failures.md) |

## Changes

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **A prompt changed without a release** | Worse since Tuesday, and nobody did anything | Prompts in Git, with tests and a way back. [Changing things safely](04-changing-things-safely.md) |
| **The vendor changed something** | Worse since Tuesday, and this time nobody here touched anything | Fixed versions, and the same 50 questions each night. [Changing things safely](04-changing-things-safely.md) |
| **Back to the old version, and it doesn't help** | The index or the memory has changed, too | Know what belongs together, and switch it together. [Changing things safely](04-changing-things-safely.md) |
| **Tried with 1% of users** | 1% saw none of the rare cases | Go on by number of cases, and not by percent. [Changing things safely](04-changing-things-safely.md) |

## Capacity

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Requests per second as a plan** | The same number, ten times the work | Plan with tokens, and requests in progress. [Capacity and GPUs](05-capacity-and-gpus.md) |
| **GPUs take minutes to start** | Scaling arrives after the rush | Keep a reserve, and let the queue speak early. [Capacity and GPUs](05-capacity-and-gpus.md) |
| **One customer uses everything** | All others get errors | Limits for each customer. [Capacity and GPUs](05-capacity-and-gpus.md) |

## Incidents

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Searching for the cause first** | Harm goes on meanwhile | Stop the harm first: go back, switch off, limit. [Incidents](06-incidents.md) |
| **No switch to turn it off** | Three people look for the setting | One switch, known to everyone on call, and tested. [Incidents](06-incidents.md) |
| **Alarms all night** | The one that counts is overlooked | Only wake a person when a person must act. [Incidents](06-incidents.md) |
| **"Human error" as the result** | It happens again | Ask why the system made it easy. [Incidents](06-incidents.md) |

## Before you move on, check

- [ ] We restored a backup in the last three months.
- [ ] The second way gets some traffic every day.
- [ ] There's an alarm for quality.
- [ ] Prompts, models and indexes have versions, and a way back.
- [ ] Everybody on call knows the switch.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
