# Human in, on and out of the loop

> **In one line:** Decide for each *action*, and not for the whole agent, whether a person approves it, watches it, or only checks afterwards.

## An analogy: teaching someone to drive

- **In the loop:** first lessons. The instructor has to agree before every maneuver.
- **On the loop:** later lessons. The learner drives, and the instructor watches with a foot over the spare brake.
- **Out of the loop:** license in hand. They drive alone, within speed limits, and cameras check now and then.

Nobody goes straight to the third stage. Trust is earned, and the rules of the road never go away.

**Where the analogy breaks:** a driver who passed the test usually stays competent. An agent can get worse overnight when a model, a prompt or a tool changes, so sometimes you must step back a stage.

## The three, side by side

| | In the loop | On the loop | Out of the loop |
| --- | --- | --- | --- |
| **Who acts** | The agent proposes, a person decides | The agent acts, a person can stop it | The agent acts |
| **The person sees it** | Before | During | Afterwards, in samples |
| **Speed** | As slow as the person | Fast | Fastest |
| **Mistakes reach the world** | Rarely | Briefly | Until somebody notices |
| **Good for** | Payments, deleting, contracts, medical choices | Support replies, deployments that can be rolled back | Spam filtering, tagging, drafts nobody sends |
| **Needs** | A clear approval screen | Live view, alerts, a stop button | Hard limits, logs, spot checks |

You may also hear **human in command**: people decide whether to use the system at all, for what, and when to switch it off. That one always applies.

## One agent, several levels

The level belongs to the action. An email assistant might have:

| Action | Level | Why |
| --- | --- | --- |
| Read and sort mail | Out | Easy to undo |
| Archive newsletters | On | Undoable, but annoying if wrong |
| Reply to a customer | In | Can't be unsent |
| Delete mail for good | Not available | Not needed, so don't offer it |

To set the level, ask: **How bad could it be? Can it be undone? Would we notice?**

```mermaid
graph TD
    A{"Can it be undone?"} -->|No| B["In the loop"]
    A -->|Yes| C{"Would a mistake hurt someone or cost a lot?"}
    C -->|Yes| B
    C -->|"A little"| D["On the loop"]
    C -->|No| E{"Would we notice a mistake?"}
    E -->|No| D
    E -->|Yes| F["Out of the loop, with spot checks"]
```

## Building each one

### In the loop

The agent must be able to **pause**, perhaps for days, and then continue. That needs saved state, which is why [LangGraph and similar tools](08-langchain-langgraph-langfuse.md) put so much effort into it.

A person can do more than click yes or no: **approve**, **edit** the action, **reject** with a reason the agent can use, or **answer** a question the agent asked.

Show what will happen, in plain words:

| Weak | Better |
| --- | --- |
| "Approve tool call `refund_v2`?" | "Refund **$240** to **Dana R.** for order 1182. Reason: arrived broken, photo attached. This can't be undone." |

Decide what happens if nobody answers. The safe default is that the action does *not* happen.

### On the loop

- A live view of what the agent is doing
- Alerts for the unusual: a high amount, many errors, a new kind of action
- A **stop button** that really stops it, tested in advance
- A way to **undo** what it did

### Out of the loop

- Hard limits in code: amounts, number of actions, [budget](../10-production/02-cost-control-and-budgets.md)
- A complete record
- Regular checks of a random sample, and not just of complaints
- An automatic return to "on" or "in" when error rates rise

## When should an agent hand over?

Approval is about one action. Sometimes the agent should pass on the *whole case*. Write down when, because "if you're not sure" doesn't work: models are often sure and wrong.

| Hand over if | How you notice |
| --- | --- |
| The person asks for a human | At once. Don't argue, and don't ask three more questions |
| The rules don't cover the case, or contradict each other | Nothing fitting was found |
| It isn't allowed to do what's needed | The tool says no |
| No progress | The same step twice, or three failed attempts |
| A lot is at stake | A limit in code: amounts, contracts, health, threats of legal action |
| Somebody is in distress | A check on the message, and a fixed answer |

**Anger alone isn't a reason,** if the problem is easy to solve. Solve it, and offer a person. And don't rely on the model's own "I'm 70% sure". Such numbers are rarely [calibrated](../02-machine-learning/05-metrics-in-depth.md).

**Hand over well,** so that nobody has to tell the story twice:

```text
Customer: Dana R., order 1182
Wants: refund of $640, arrived broken, photo attached
Done: order and photo checked. The refund is above my limit of $500
Suggestion: approve. The return window is open until Friday
```

Measure both mistakes: cases that came to a person for nothing, and cases that should have come and didn't. The second kind is rarer, and much more expensive.

## Three ways it goes wrong

- **Approval fatigue.** After fifty harmless requests, people click yes without reading. Ask less often, about things that matter. If 99% are approved, that action may belong on the loop.
- **Automation bias.** People [trust a confident machine](../13-responsible-ai/01-fairness-privacy-and-trust.md). Show the evidence and the uncertainty, and now and then slip in a known mistake to see if anyone catches it.
- **The impossible watcher.** Nobody can supervise a hundred agents acting every second. If one person can't follow it, it is out of the loop in practice, whatever the policy says.

## Earning more freedom

1. **Shadow:** the agent suggests, people do the work, and you compare.
2. **In the loop:** it acts after approval. Record how often people change or reject it.
3. **On the loop:** for the actions that people almost never change.
4. **Out of the loop:** for low-risk actions with months of good results.

Move one action at a time. Return to an earlier stage after any big change to the model, prompt or tools.

For some uses, such as hiring or credit, [the law requires human oversight](../13-responsible-ai/02-rules-and-oversight.md).

## Key points

- In: approve first. On: watch and stop. Out: check afterwards.
- Choose per action, by harm, undo and visibility.
- An approval nobody reads is no oversight.

---

**Next:** [Build your first agent](11-building-your-first-agent.md) · [Section overview](README.md) · [Home](../README.md)
