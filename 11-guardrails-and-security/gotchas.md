# Gotchas: Guardrails and security

> **In one line:** Security fails at the place that nobody thought was an input, and guardrails fail by annoying everyone.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: 99% sounds like a lot

A filter is right 99% of the time, and 1 message in 1,000 is an attack:

```text
   1 attack in 1,000 messages: 9% of alarms are real attacks
   8 such checks in a row stop 8% of the harmless messages
```

So 9 of 10 alarms are false, and with eight "good" filters, about one harmless message in twelve is refused. (From [`50_gotchas.py`](../examples/50_gotchas.py), assuming that the filters err independently.) Count **both** kinds of error, on your own traffic. See [Tools and measuring](08-tools-and-measuring.md).

## The second: the prompt as a lock

"Never reveal the discount code" isn't protection. Whatever the model can see, someone can get out of it. Whatever it can do, someone can make it do. So don't give it the code, and check rights in the tool.

## Ways in

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Only the chat box is checked** | The attack was in a PDF, a web page or a calendar entry | Everything the model reads is input. [Attack vectors](02-attack-vectors.md) |
| **The answer of a tool is trusted** | A web page tells the agent what to do next | Treat results as data, and limit what may follow. [Guardrails for agents](06-guardrails-for-agents.md) |
| **Secrets in the system prompt** | They appear in a forum | Nothing in there that mustn't be read. [Why AI needs guardrails](01-why-ai-needs-guardrails.md) |
| **An answer shown as HTML** | A picture's address carries your data away | Escape it, and allow only known addresses. [Input and output checks](04-input-and-output-checks.md) |
| **The answer runs as code or SQL** | It deletes something | A sandbox, narrow rights, and parameters. [Guardrails for agents](06-guardrails-for-agents.md) |
| **Data plus web plus mail** | Each one is harmless, and together they leak | Never give one agent private data, foreign text *and* a way out. [Guardrails for agents](06-guardrails-for-agents.md) |

## Guardrails

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Tested only with attacks** | Safe, and useless | Test with normal, odd-sounding questions, too. [Tools and measuring](08-tools-and-measuring.md) |
| **Blocked words** | "Kill the process" is refused, "k1ll" gets through | Meaning and context, and words only for clear cases. [Input and output checks](04-input-and-output-checks.md) |
| **Only in English** | The attack comes in another language, or encoded | Test the languages that your model understands. [Attack vectors](02-attack-vectors.md) |
| **The check fails, and everything passes** | An outage of the filter was never noticed | Decide for each check: stop, or go on? And raise an alarm. [Layers of guardrails](03-layers-of-guardrails.md) |
| **The filter is a model** | It obeys the text that it should judge | Mark the text as data, and prefer simple code where it works. [Input and output checks](04-input-and-output-checks.md) |
| **Checked once at the start** | The topic drifts, step by step | Check each turn, and the whole conversation. [Staying on topic](05-staying-on-topic.md) |
| **Refusals without help** | People give up, or look for a way around | Say what is possible, and where to go. [Staying on topic](05-staying-on-topic.md) |
| **Checks cost more than the answer** | The bill doubles after the security project | Cheap checks first, models only when in doubt. [What guardrails cost](09-what-guardrails-cost.md) |

## Habits

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Red teaming once before launch** | The next model version behaves differently | Keep the attacks as tests, and run them on each release. [Red teaming](07-red-teaming.md) |
| **Nobody reads the alarms** | The logs knew for three weeks | An owner, and a number that is looked at weekly. [Tools and measuring](08-tools-and-measuring.md) |
| **Test accounts with full rights** | The attack began there | The same rules for test systems, or no real data. [Guardrails for agents](06-guardrails-for-agents.md) |

## Before you move on, check

- [ ] We've listed everything the model reads, and everything it can do.
- [ ] Nothing secret is in a prompt.
- [ ] Rights are checked in the tool, for the person.
- [ ] Both kinds of error are measured.
- [ ] Old attacks run as tests with each release.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
