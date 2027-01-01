# SLOs and error budgets

> **In one line:** Promise a number that users care about, and let what's left over decide how bold you can be.

## An analogy: pocket money

You get $20 a month. If you still have $15 on the 25th, buy the comic. If you've spent $19 by the 3rd, stop, and work out where it went. An error budget is pocket money for failures.

**Where the analogy breaks:** saved money is good. An untouched error budget suggests you're being too careful, or that your promise is too weak.

## Three abbreviations

| | Means | Example |
| --- | --- | --- |
| **SLI** (indicator) | What you measure | Share of questions answered within 5 seconds |
| **SLO** (objective) | Your target for it | 99% over 30 days |
| **SLA** (agreement) | A contract, with consequences | Below 98%, customers get money back |

Set the SLO tighter than the SLA, so that you notice before your customers' lawyers do.

```mermaid
graph LR
    A["SLI: what we measure"] --> B["SLO: our target"]
    B --> C["Error budget: what is left over"]
    C -->|"plenty left"| D["Release, experiment"]
    C -->|"used up"| E["Stop, and repair"]
    B -.->|"a looser number, in a contract"| F["SLA"]
```

## The arithmetic

```text
error budget = 1 - SLO
```

With an SLO of 99% and one million requests a month, 10,000 may fail.

| Availability SLO | Downtime allowed in 30 days |
| --- | --- |
| 99% | 7 hours 12 minutes |
| 99.5% | 3 hours 36 minutes |
| 99.9% | 43 minutes |
| 99.99% | 4 minutes |

**You can't promise more than your parts deliver.** If a request needs a model provider, a vector database and your own app, and each works 99.9% of the time, together they manage 0.999 × 0.999 × 0.999, about **99.7%**. To promise more, you need [fallbacks](03-surviving-failures.md).

## SLOs for an AI assistant

| Area | SLI | Example SLO |
| --- | --- | --- |
| **Availability** | Requests that get an answer | 99.5% |
| **Speed** | First words within 2 seconds | 95% |
| **Quality** | Sampled answers that pass the check | 95% |
| **Groundedness** | Sampled answers with every claim supported | 97% |
| **Task success** (agents) | Goal really reached | 90% |
| **Freshness** | Changed documents searchable within 1 hour | 99% |
| **Cost** | Tasks under $0.50 | 98% |

Start with three: availability, speed and quality. Add more when something hurts.

### Safety isn't a budget

"We may leak another customer's data in 0.1% of cases" isn't a sentence anyone should write. Some things have a target of **zero**. They aren't spent from a budget. Each case is an incident.

### Making quality countable

Quality is a score, and an SLO needs *good* or *bad*. So draw a line:

1. Choose yes or no checks, such as "every claim has a source" and "answers the question".
2. Check a random sample each hour: in code, and with a [judge you've compared with people](../09-evaluation/03-llm-as-a-judge.md).
3. Count the share that passes.

**Mind the sample size.** With 200 answers and a true rate of 95%, you'll see anything between about 92% and 98% by luck. A single bad hour needs a second look before anyone panics.

Be honest as well: a judge that's wrong 5% of the time can't support a promise of 99%.

## Burn rate: how fast is it going?

Waiting until the month's budget is gone is too late. The **burn rate** says how fast you're spending:

```text
burn rate = share of bad requests ÷ error budget
```

At 1, the budget lasts exactly 30 days. At 10, it's gone in three.

[`16_error_budget.py`](../examples/16_error_budget.py) follows an assistant through five hours. In hour 3, somebody releases a new prompt:

```text
hour    availability   quality   action
1               0.4x      0.6x   fine
2               0.6x      0.8x   fine
3               0.5x     15.0x   WAKE SOMEONE: quality
4               0.4x     15.6x   WAKE SOMEONE: quality
5               0.6x      0.7x   fine

share of the 30-day budget used in 5 hours:
  availability  0.3%
  quality       4.5%
```

Look at the availability column. By every traditional measure, this was a perfect morning.

### Good alarms

Google's [SRE workbook](https://sre.google/workbook/alerting-on-slos/) suggests these starting points for a 30-day window:

| Burn rate | Over | Budget used | Do |
| --- | --- | --- | --- |
| 14.4 | 1 hour | 2% | Wake someone |
| 6 | 6 hours | 5% | Wake someone |
| 1 | 3 days | 10% | Make a ticket |

Check a short window as well, such as the last five minutes, so the alarm stops when the problem does. For quality measured on small samples, use longer windows, or sample more.

An alarm should mean that **a person must do something now**. Everything else is a ticket or a chart. People who are woken for nothing stop waking up.

## Using the budget

Write this down *before* you need it, and have both product and engineering sign it:

| Budget left | Then |
| --- | --- |
| Over 50% | Release freely, try the new model |
| 10 to 50% | Normal care |
| Under 10% | Only small, safe changes |
| None | Stop new features. Fix reliability until it recovers |

This ends the old quarrel between "go faster" and "be careful". The number decides.

## Common mistakes

- Twenty SLOs that nobody reads
- Choosing 99.9% because it sounds professional
- Measuring at the server, while users suffer from a slow app
- Averages. Use "95% of requests within 2 seconds" instead
- Leaving out quality, because it's hard to measure

## Key points

- An SLO is a promise. The error budget is what you may spend.
- Add a quality SLO, or a bad prompt will look like a perfect day.
- Alert on the burn rate, and decide beforehand what an empty budget means.

---

**Next:** [Surviving failures](03-surviving-failures.md) · [Section overview](README.md) · [Home](../README.md)
