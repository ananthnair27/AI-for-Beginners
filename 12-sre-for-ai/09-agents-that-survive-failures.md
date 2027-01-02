# Agents that survive failures

> **In one line:** An agent is available when its state lives outside it, any worker in any zone can continue its work, and no action happens twice because of that.

[High availability and disaster recovery](08-high-availability-and-disaster-recovery.md) explains the words, and how to protect data. Here we look at the agent itself.

## An analogy: a relay of nurses

At the change of shift, one nurse takes over from another. It works because there's a **chart at the bed**: what was given, when, and what comes next. The nurse who simply remembers everything is a danger. And before giving an injection, the new one looks: *has it already been given?*

**Where the analogy breaks:** nurses meet and talk. A crashed agent can't explain anything. Only what was written down exists.

## Why agents are harder than websites

| | A web request | An agent's task |
| --- | --- | --- |
| **Lasts** | Milliseconds | Minutes to days, so it *will* meet a restart |
| **If it breaks** | The user presses again | Half of it is done, and money is spent |
| **Trying again** | Usually harmless | May pay twice |
| **Same result?** | Yes | The model may decide differently the second time |
| **Depends on** | A database | Model, tools, search, memory, other agents, people |

## The design

```mermaid
graph TD
    U["User or event"] --> Q["Queue, in three zones"]
    Q --> W1["Worker, zone 1"]
    Q --> W2["Worker, zone 2"]
    Q --> W3["Worker, zone 3"]
    W1 --> S[("State: one note after each step")]
    W2 --> S
    W3 --> S
    W1 --> G["Model gateway"]
    G --> M1["Model, region A"]
    G -.-> M2["Same model, region B"]
    G -.-> M3["Other model, tested"]
    W1 --> T["Tools, each call with its own number"]
    S -->|"a little later"| S2[("Copy in region B")]
```

Five rules are behind it:

1. **Workers remember nothing.** Each can be switched off at any time.
2. **A note after each step:** what was done, with which result, and what comes next.
3. **A task is on loan.** A worker gets it for, say, two minutes, and extends that as long as it lives. If it dies, the loan runs out, and another one takes over.
4. **Each action has its own number,** and the other side does it only once.
5. **Replace the model in steps:** same model elsewhere, then another one, then a person.

## Paid once, twice, or never?

[examples/46_agent_failover.py](../examples/46_agent_failover.py) lets an agent crash at each possible moment of a refund, and another region takes over:

```text
the notes arrive at once, 6 moments to fail
  nobody takes over  finished: 0, paid twice: 0, never paid: 3
  notes only         finished: 6, paid twice: 1, never paid: 0
  notes and key      finished: 6, paid twice: 0, never paid: 0
the last note is lost, 6 moments to fail
  nobody takes over  finished: 0, paid twice: 0, never paid: 3
  notes only         finished: 6, paid twice: 3, never paid: 0
  notes and key      finished: 6, paid twice: 0, never paid: 0
```

**Saving the state isn't enough.** If the crash comes between the payment and the note, the next worker pays again. In a second region, whose copy lags behind, it's worse: in half of all cases, the customer is paid twice. With a number (*idempotency key*) that the bank checks, it never happens.

The number must come from the *task and step*, and not from a random generator or the model. Otherwise, the second try gets a new one.

### And if the other side knows no numbers?

| Kind of action | After a crash |
| --- | --- |
| **Reading** | Simply again |
| **Setting a value** ("status = closed") | Simply again |
| **Adding** (pay, order, send) with a number | Again, with the same number |
| **Adding, without a number** | *Look first:* is there already such an order? If it's unclear, ask a person |
| **Can't be undone** | Note "I'm about to" *before*, and "done" after. If only the first is there, a person looks |

## When the model fails

| Step | Who answers | Watch out |
| --- | --- | --- |
| 1 | The same model, tried again once or twice | Pause, with a random part |
| 2 | The same model **in another region** | May the data go there? Is the quota enough? |
| 3 | **Another model** | Its own prompt, tested beforehand. Tools are called differently |
| 4 | A smaller task: read only, no actions | Say so openly |
| 5 | The task **waits** in the queue, or a person takes it | An agent may wait. That's its advantage over a chat |

**Don't change the model in the middle of a task** if you can wait a few minutes. The new one has to read the whole history without a cache, and understands notes of the old one differently. If you must, do it between two steps.

Clouds can do step 2 for you. Amazon Bedrock's [cross-region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html) sends calls to other regions, either within an area such as the EU, or worldwide. It's made for more throughput, and Amazon still advises having your own fallback. And "worldwide" has to fit your rules for data.

## When something else fails

| What fails | Agent does |
| --- | --- |
| **A tool** | Stops asking for a while (*circuit breaker*), does the rest, says what's missing |
| **Search** | Says so. It **doesn't** answer from memory |
| **Long-term memory** | Goes on without it, and asks the user instead |
| **The state database** | **Stops.** Without notes, it may take no action |
| **The safety check** | Stops (*fail closed*) |
| **Another agent** | Deadline, then plan B. Look up the [task's state](../08-agentic-ai/15-a2a-in-depth.md) before giving the order again |
| **The person who approves** | Waits, reminds, asks a deputy. Never "yes" because time ran out |

## Zones and regions

- **Three zones, always on.** Queue, workers and database are spread out. If one zone goes, two have to carry the load. So plan with at most two thirds of their capacity.
- **Second region, switched on by a person.** Agents that act shouldn't run in both regions for the *same* task.
- **If both regions are active,** each task and each user has a **home region**. Only that one writes.
- **Live conversations** may be lost. Long tasks may not.

```mermaid
graph TD
    A["Region A fails"] --> B["Stop: no agent in A may act any more"]
    B --> C["Open the state copy in B. How old is it?"]
    C --> D{"Last note of each task"}
    D -->|"waiting, or only reading"| E["Continue"]
    D -->|"an action with a number"| F["Repeat with the same number"]
    D -->|"about to act, no number"| G["Look on the other side, or ask a person"]
```

The first step is easy to forget. If region A was only *unreachable* and comes back, its agents carry on, and two agents work on the same task. So permissions for acting must run out by themselves, after a few minutes.

## Backups for agents

| What | How |
| --- | --- |
| Prompts, tools, agent definitions, skills | In Git, and set up by a program. The exact version is part of each task |
| States and conversations | Database with restore to a point in time |
| Memory | The same. After a restore, [deletions](../08-agentic-ai/22-building-agent-memory.md) are applied again |
| Files the agent made | Storage with versions. Not in the container |
| Secrets and identities | Set up in region B *before* you need them |
| Agent cards, registry | Point to the new address, with a [short time in caches](../08-agentic-ai/28-agent-cards.md) |

A cloud's agent service doesn't take this off your hands. For Microsoft Foundry, for example, [the documentation](https://learn.microsoft.com/azure/foundry/how-to/high-availability-resiliency) says that there's no automatic failover. In the standard setup, conversations are in *your* database, and you turn on backup and copies for it. It recommends a second project in another region, agent definitions in Git, and a drill about every three months.

## Undo: when the agent itself was the disaster

Sometimes nothing broke, and the agent did the wrong thing 400 times.

- **Off switch** for actions, separately for each tool. Reading may go on.
- **A log of actions** with task, release and the old value, so that you can find and reverse them.
- **Counter-actions** prepared in advance: refund, cancel, restore. This is called a **saga**: for every step there's one that undoes it.
- **Limits:** no more than 20 refunds an hour. Then the disaster is small.

## What to promise

| | Chat assistant | Agent with long tasks |
| --- | --- | --- |
| **Available** | 99.5% of questions get an answer | 99.9% of tasks are *accepted* |
| **Finished** | | 99% within an hour, or with a person |
| **RPO** | The last message | **Zero** for actions, one step for thinking |
| **RTO for a region** | 15 minutes | One hour. Tasks wait in the queue |
| **Done twice** | | **0** |

These are examples. "Accepted, and it will be finished" is a promise that an agent can keep much more easily than "always answers at once".

## Test it

1. Kill the worker **between an action and its note**. That's the test that finds the most.
2. Kill it during a model call that takes a minute.
3. Give the same task to two workers.
4. Block the model provider for ten minutes.
5. Freeze a worker for five minutes, and let it wake up after another has taken over.
6. Move to region B with 100 unfinished tasks, and count what happened twice, and what's missing.

## Key points

- State outside, tasks on loan, and any worker can continue.
- Saved state alone still pays twice. Numbers for actions prevent that.
- Before region B begins, region A must be unable to act.

---

**Next:** [section 13. Responsible AI](../13-responsible-ai/README.md) · [Section overview](README.md) · [Home](../README.md)
