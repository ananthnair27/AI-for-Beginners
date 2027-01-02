# Governing agents

> **In one line:** With a chatbot you govern what it says, and with an agent what it *may do*, for whom, and who answers for it.

## An analogy: a company credit card

You don't hand a new employee an unlimited card and a talk about values. They get their own card with their name, a limit, certain shops, and a monthly statement that somebody reads. Lost? One call, and it's blocked.

**Where the analogy breaks:** an employee buys twice a week, and can be embarrassed. An agent acts a thousand times an hour, and can't.

## What's different

| With a model | With an agent |
| --- | --- |
| You approve a *result* | You approve a *space of actions* that nobody can list completely |
| The same system for months | New tools and skills every week |
| One vendor | Agents that call agents of others |
| A wrong text | A wrong payment |
| Dozens of systems | Anybody can build one in an afternoon |

So approval once a year isn't enough. Some of the control has to be **in the system and at the moment of action**.

## Four questions

Singapore published the first [government framework for agents](https://www.imda.gov.sg/-/media/imda/files/about/emerging-tech-and-research/artificial-intelligence/mgf-for-agentic-ai.pdf) in January 2026, and [updated it in May](https://www.bakermckenzie.com/en/insight/publications/2026/06/singapore-imda-updates-model-ai-governance-framework-for-agentic-ai). It's guidance, and a good structure for everyone:

1. **Limit the risk beforehand.** Where may it work at all? With which tools?
2. **Keep people truly accountable.** Who, by name?
3. **Build the controls in.** Tests, barriers, monitoring
4. **Enable the users.** Do they know what it can do, and what they must check?

## Levels of freedom

Give each agent a level, and let it *earn* the next:

```mermaid
graph TD
    A["1. Suggests. A person does it"] -->|"measured for weeks"| B["2. Does it after approval"]
    B -->|"approvals nearly always right"| C["3. Does small things alone, asks for big ones"]
    C -->|"record is good, harm is small"| D["4. Does it alone. People check samples"]
    D -->|"incident, new model, new tool"| B
```

The way *back* matters most. A new model is a new employee, even if the name is the same.

What decides isn't how clever the agent is, but: how bad is a mistake, can it be undone, and do we notice?

## The agent's record

In addition to [the usual line in the inventory](04-ai-governance.md):

| Field | Example |
| --- | --- |
| **Identity** | Its own account, [never a person's](../08-agentic-ai/18-agent-identity-registries-and-payments.md) |
| **Acts for** | The user who asked, with at most *their* rights |
| **Tools** | Reads orders. Pays refunds up to $50 |
| **Must never** | Change prices, write to suppliers |
| **Level of freedom** | 3 |
| **Limits** | 20 steps, $1 per task, 200 refunds a day |
| **Asks a person when** | Above $50, or a third refund for the same customer |
| **May call** | The shipping company's agent, and no other |
| **Ends on** | June 30. Somebody must renew it |

An **end date** is the best cure against forgotten agents. They otherwise keep their keys for years, and nobody knows what they're for. That's known as **agent sprawl**.

## Where each rule is enforced

| Rule | Where |
| --- | --- |
| Which tools, which rights | Identity and the tool itself, [in code](../11-guardrails-and-security/06-guardrails-for-agents.md) |
| Limits on steps and money | [The harness and the gateway](../10-production/02-cost-control-and-budgets.md) |
| Ask a person | A [pause in the program](../08-agentic-ai/10-human-in-the-loop.md), and not a sentence in the prompt |
| New tools and MCP servers | A list of approved ones, with fixed versions |
| Who did what for whom | A log that the agent can't change |
| Stop | One switch for one agent, and one for all. **Tested** |

**A rule that stands only in the prompt is a wish.**

If the approval service fails, the answer is *no*, and not "go ahead".

## Approvals that mean something

If a person clicks "yes" 300 times a day, there's no control anymore. Watch it:

| Number | A warning sign |
| --- | --- |
| Share of refusals | Nearly 0% over a long time |
| Time per decision | Two seconds for a contract |
| Mistakes put in on purpose | Nobody finds them |

Then ask *less often*, and about more important things. Show what will happen, why, and how risky it is.

## Several agents, several companies

- **Each step has an owner.** The one who *delegates* stays responsible for the result.
- **Rights shrink** along the chain, and never grow.
- **One trace** through all agents, or you'll never find the cause.
- **Agents of others** are vendors: contract, limits, a way to report, and the right to stop.
- **Test them together.** Two agents that are harmless alone can send each other in circles.

## When something happens

1. **Stop** the agent, or move it back a level.
2. **Take away its keys.** Stopping the program isn't enough if a key still works elsewhere.
3. **List what it did,** and not only what it said. What can be undone?
4. Tell those affected.
5. Look for the cause: model, prompt, tool, a [planted instruction](../11-guardrails-and-security/02-attack-vectors.md)?
6. Turn it into a test, and change the rule.

Practice it once, with a harmless agent.

## Agents that employees build

Forbidding it doesn't work. Offer a fenced garden instead: a platform with approved tools, read-only at first, a form with five questions, and automatic limits. Whoever wants to *write*, pay or send something to the outside goes through the gate.

## A checklist

- [ ] It has one owner and its own identity.
- [ ] It's in the inventory, with tools, limits and an end date.
- [ ] What it must never do is blocked in code.
- [ ] A red team tried to misuse its tools.
- [ ] Actions that can't be undone wait for a person.
- [ ] Each action is logged, with agent, user, tool and result.
- [ ] Somebody pressed the off switch, and it worked.
- [ ] Users know that it's an agent, and how to complain.

## Key points

- Govern actions: tools, rights, limits, and an owner.
- Freedom is earned step by step, and a change moves it back.
- Enforce in code, log what was done, and practice stopping it.

---

**Next:** [section 14. MLOps and the AI platform](../14-mlops-and-the-ai-platform/README.md) · [Section overview](README.md) · [Home](../README.md)
