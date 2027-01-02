# AI governance, day to day

> **In one line:** Governance answers four questions about every AI system: what do we have, how risky is it, who said yes, and can we prove it?

## An analogy: a restaurant kitchen

The health inspector doesn't taste the soup. They ask: who's responsible for the fridge? What temperature was it last Tuesday? What happens if it breaks? A good kitchen has the list on the wall, filled in every day. A bad one fills in the whole month the night before.

**Where the analogy breaks:** a fridge stays a fridge. An AI system for meeting notes becomes, with one new feature, a system that judges employees.

## Governance, compliance, responsible AI: what's what?

| Word | Question |
| --- | --- |
| **Responsible AI** | What's right? *Principles* |
| **Governance** | Who decides, how, and how do we know it happened? *Roles and routines* |
| **Compliance** | Do we follow the law and our contracts? *Proof* |
| **Security, [guardrails](../11-guardrails-and-security/README.md), [red teaming](../11-guardrails-and-security/07-red-teaming.md)** | Does it withstand mistakes and attacks? *Tests and barriers* |

Governance doesn't replace any of the others. It makes sure they really happen, and that somebody reads the result.

## The life of a system

```mermaid
graph TD
    A["Idea: a short form"] --> B["Into the inventory"]
    B --> C{"Risk level?"}
    C -->|"low"| D["Owner confirms the rules"]
    C -->|"medium"| E["Tests and a short review"]
    C -->|"high"| F["Impact assessment, red team, committee"]
    D --> G["Live"]
    E --> G
    F -->|"yes, with conditions"| G
    F -->|"no"| X["Stopped, with the reason"]
    G --> H["Watch: numbers, complaints, incidents"]
    H -->|"on a date, or after a change"| C
    H --> I["Retire: switch off, delete, record"]
```

## 1. The inventory

**You can't govern what you don't know about.** An **AI inventory** is one list, with one line for each *use*, and not for each model. The same model may summarize meetings and rank applicants, and these are two very different lines.

| Field | Example |
| --- | --- |
| Name and purpose | Support bot, answers questions about orders |
| **Owner** | One person, and not a team |
| Who's affected | Customers |
| Model, vendor, version | Which, hosted where |
| Data | Order history, personal data: yes |
| What it can *do* | Reads orders, can't change them |
| Risk level, and why | Medium: talks to the public |
| Tests, approval, next review | Links and dates |
| Off switch | How, and who may use it |

Where do the lines come from? Ask the teams, and also look at bills, the [LLM gateway](../14-mlops-and-the-ai-platform/10-llm-gateway.md), purchase orders and browser extensions. What you find without an owner is called **shadow AI**. React with an offer and not a punishment: if there's an approved tool that works, people don't need the secret one.

## 2. The risk level

Use questions that anyone can answer in two minutes:

1. Does it decide, or help to decide, about a person: a job, money, health, education, rights?
2. Does it act on its own, and can that be undone?
3. Does it talk to the public?
4. Does it use personal or secret data?
5. How many people are affected if it's wrong?

**The worst answer wins.** Don't take the average: a harmless design doesn't make up for a decision about someone's loan.

| Level | Example | What's needed | Time for a decision |
| --- | --- | --- | --- |
| **Low** | Meeting notes, help with code | Owner, and the general rules | Same day |
| **Medium** | Support bot | Plus tests, an off switch, a review each year | About a week |
| **High** | Ranking applicants, paying money | Plus impact assessment, red team, a person who can say no, a committee | Several weeks |
| **Forbidden** | Whatever the law or your values rule out | Nothing helps | At once |

These are examples. Write down a time for each level and *keep* it. If the quick lane is slow, people drive around it.

## 3. The impact assessment

For high risk, a few pages before building, and not after:

- Who could be harmed, and how? Include people who never use the system.
- How likely, how bad, how many, and can it be undone?
- Who was asked? At least somebody from the group concerned.
- What do we do about it, and **what's left over** after that?
- Who accepts what's left, by name?
- What would make us stop?

## 4. Who does what

| Role | Decides or does |
| --- | --- |
| **Top management** | How much risk we accept. Accountable, even if it's delegated |
| **System owner** | Purpose, tests, daily operation. One name |
| **AI committee**: product, security, legal, privacy, and somebody who speaks for users | High-risk cases, and disputes |
| **Platform team** | Makes the safe way the easy way: gateway, logs, templates |
| **Reviewer who didn't build it** | Checks the evidence |
| **Internal audit** | Checks whether the process itself works |
| **Everyone** | Reports problems without fear |

The pattern behind this is called **three lines**: those who build, those who set rules and challenge, and those who audit both. In a company of ten it can be three people. The one rule that always holds: **nobody approves their own system.**

## 5. Rules that people read

One page is better than forty:

- What you may do without asking, with examples
- What you must never put into a tool, and which tools are approved
- When you have to fill in the form
- That people stay responsible for what they send out
- Whom to ask, and how to report a mistake

Add training that fits the job: a recruiter needs other examples than a developer.

## 6. Cards and records

| Document | About | Written by |
| --- | --- | --- |
| **Model card** | One model: training, limits, scores | Whoever made the model |
| **Data sheet** | One dataset: origin, rights, gaps | Whoever collected it |
| **System card** | The whole product: model, prompt, data, tools, guardrails, people | You |

With a bought model, you get the first and must write the third. There's [a template to copy](../templates/ai-system-record.md).

### The audit trail

Six months later, somebody asks: "Why was this application rejected?" You need:

- time, system, and the version of the model, prompt and rules
- the input and the sources, or a protected reference to them
- the result, and which checks fired
- who looked at it, and what they decided
- each change: what, who, who approved it

It should be impossible to change afterward, readable only by a few, and deleted on time. **Logs of AI systems are full of personal data,** so they need protection themselves.

## 7. What you buy

Most AI comes from others. You remain responsible for your *use*. Ask vendors [these questions](../06-using-llms/14-how-vendors-protect-your-data.md), and add:

- Who tells us before the model changes?
- May we test and attack it ourselves?
- Who pays if it goes wrong?
- What about the companies *behind* you?
- How do we get out, with our data?

And watch for AI that arrives by update: the old program that suddenly has an assistant.

## 8. Living with it

- **Review on a date, and after a change:** new model, new data, new users, new tool, new country.
- **Incidents:** have a [plan](../12-sre-for-ai/06-incidents.md), and include "the answer was harmful", and not only "the server was down". Know whom you must inform, and how fast.
- **Exceptions** are allowed, in writing, with an end date.
- **Retire** properly: keys, data, records.

### Is governance working?

| Measure | Good sign |
| --- | --- |
| Share of AI uses that are in the inventory | Rising. Compare with the bills |
| Time from form to answer, by level | Short for low risk |
| Overdue reviews | Few |
| Ideas changed or stopped by a review | **Not zero.** Zero means a rubber stamp |
| Reported problems | Not zero either. Zero means nobody dares |

## Put it into code

Paper is forgotten. [examples/38_governance_gate.py](../examples/38_governance_gate.py) checks the record before a release:

```text
Support bot        medium  STOP
                   - missing: off_switch
                   - review is 73 days late
CV ranking         high    STOP
                   - missing: impact_assessment
                   - missing: red_team_report
                   - missing: approved_by

Somebody fills the gaps of the refund agent, a little too quickly:
   ['the owner approved their own system']

A new feature: the meeting summaries now rate how well each person did.
   low -> high | open points: 7
```

The gateway can help as well: **no key without a line in the inventory.** Then the list keeps itself complete.

Code checks that a report *exists*. Whether it's any good, a person has to read.

## Start small

| When | Do |
| --- | --- |
| **Week 1** | One page of rules. Name somebody responsible |
| **Month 1** | The inventory, with owners. Sort by risk |
| **Month 2** | Look at the three riskiest. Impact assessment and red team |
| **Month 3** | The gate for new systems. A first report to management |
| **After that** | Automate, and train |

Ten people need a list and a monthly half hour. Don't copy a bank.

## Common mistakes

- **Principles without a routine.** "We value fairness" hangs on the wall, and nobody measures it.
- **The same process for everything.** Then all of it is slow, and the dangerous one gets no more attention than the harmless one.
- **Governance at the end.** The no comes when the money is spent.
- **Only models on the list.** The harm comes from the *use*.
- **"Legal takes care of it."** Legal can't see that the prompt changed yesterday.

## Key points

- List every use, give it an owner and a risk level, and match the effort to the risk.
- Nobody approves their own system, and a review must be able to say no.
- Collect proof from the first day, and let code check that it's there.

---

**Next:** [Governance frameworks: NIST, ISO and the law](05-governance-frameworks.md) · [Section overview](README.md) · [Home](../README.md)
