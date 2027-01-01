# Incidents

> **In one line:** When it goes wrong, first stop the harm, then find the cause, then make sure it can't happen the same way again.

## An analogy: an emergency room

The doctor stops the bleeding before asking how you fell. One person leads, everybody knows their job, and it's all written down. Later, calmly, they discuss what could be done better.

**Where the analogy breaks:** a patient says "it hurts". An AI system says "here is your answer!"

## When is it an incident?

| Level | Example | Response |
| --- | --- | --- |
| **1. Critical** | Private data shown to others, harmful advice, agent doing damage | Wake people now. Switch off if in doubt |
| **2. Serious** | Service down, or quality far below its promise | Wake the person on call |
| **3. Moderate** | One feature is worse, slower or more expensive | Today, in working hours |
| **4. Small** | A strange answer, once | A ticket, and a new test |

For AI, *up but harmful* is worse than *down*. Give whoever is on call the clear right to **switch it off** without asking. Say so in writing.

## The first 15 minutes

1. **Say it:** "I'm leading this." One person leads, another writes the log.
2. **How big?** Who's affected, since when, is it still going on?
3. **Stop the harm.** Choose the smallest thing that works:

| Switch | Effect |
| --- | --- |
| Roll back to the last release | Usually the right first move |
| Turn off one tool | The agent can still talk |
| Read-only mode | It can look, and not change |
| Approval for everything | Slower, and safe |
| Fixed replies | No model involved |
| Off | The last resort, which must always work |

4. **Tell people** what you know, and when you'll write again.
5. **Keep the evidence:** traces, versions, the prompt. Do it before something deletes them.

Only then look for the cause.

```mermaid
graph LR
    A["Alarm"] --> B["Someone leads"]
    B --> C["How big is it?"]
    C --> D["Stop the harm"]
    D --> E["Tell people"]
    E --> F["Find the cause"]
    F --> G["Repair"]
    G --> H["Review, and add a test"]
```

## What usually went wrong

| You see | Look first at |
| --- | --- |
| Suddenly worse for everyone | The last release. Then the provider's status page |
| Slowly worse over weeks | Drift, old documents, changed questions |
| Worse for some people | A language, a region, a customer's data, one branch of a test |
| Wrong facts with confidence | The search: is the index empty, old, or returning nothing? |
| Cost jumps | Loops, retries, longer answers, a stolen key |
| Slow | Queue, longer prompts, a slow tool |
| More refusals | A new guardrail, or a new model version |
| Strange actions | A tool's description changed, [injection](../11-guardrails-and-security/02-attack-vectors.md), poisoned memory |

Always ask: **what changed?** Code, prompt, model, data, tools, traffic. With [release numbers in each trace](04-changing-things-safely.md), that takes a minute. Without them, a day.

You can't always reproduce it, because the model may answer differently next time. Work from the *recorded* trace, run the same input 20 times, and count.

## A runbook

A **runbook** is a recipe for a known problem, written for a tired person at 3 a.m.

```text
ALERT: quality burn rate above 14.4

What it means   Many sampled answers fail the check. Users get bad answers now.

1. Open the quality dashboard, and group by release, language and topic.
2. Read 5 failing answers. Are they really bad?
     No  -> the judge may be broken. Go to runbook "judge health".
3. Was there a release in the last 24 hours?
     Yes -> roll back:  ./release rollback support-bot      (takes 2 minutes)
4. Are the search results empty or old? See the "index freshness" panel.
     Yes -> go to runbook "index sync".
5. Is the provider reporting trouble?
     Yes -> switch to the second model:  ./flags set model=backup
6. Still bad after 20 minutes -> turn on fixed replies, and call the AI lead.

Done when       Burn rate is under 1 for 30 minutes.
Owner           Support AI team. Last tried: 2027-01-08
```

*The commands are invented, to show the style.* Good runbooks are short, give exact commands, and say when to stop trying. "Last tried" is the line that shows whether you can trust it.

## Afterward: the review

Within a week, write a **blameless review** (postmortem). People don't hide mistakes when nobody is punished for them.

```text
What happened, in two sentences
Who was affected, for how long, how badly
Timeline
Why it happened            (keep asking "and why was that possible?")
Why we didn't notice sooner
What went well, and where we were lucky
What we'll change          (each item with an owner and a date)
```

"The prompt was bad" is the beginning, and not the end. Why could a bad prompt reach everyone at once? Why did users tell us before our alarms did?

**For AI, add one step: each incident becomes a test.** Put the failing examples in the [evaluation set](../09-evaluation/01-building-an-evaluation.md), or the attack in the red team set. The gate then stops it for good.

For harm to people or leaked personal data, the law may require you to inform authorities within a short time. Know the rules and the contact *before* you need them.

## Practice

Once a quarter, play through one for an hour. Somebody invents it, the others respond:

- "A journalist posts a screenshot of your bot insulting a customer."
- "The bill for today is $18,000, and it's 11 a.m."
- "An agent emailed 300 customers the wrong invoice."
- "Your provider says your model ends next week."

You'll find the missing phone number, the switch that doesn't work, and the person who's the only one who knows.

## Looking after the people

- Share the on-call duty fairly, and give time off after bad nights.
- More than two alarms in a shift? Fix the alarms.
- Count **toil**, the repetitive manual work. Google's SREs aim to keep it under half of their time.

## Key points

- Stop the harm first. Rolling back beats understanding.
- "Up but harmful" is worse than "down", so let people switch it off.
- Every incident ends as a test.

---

**Next:** [Production readiness checklist](07-production-readiness.md) · [Section overview](README.md) · [Home](../README.md)
