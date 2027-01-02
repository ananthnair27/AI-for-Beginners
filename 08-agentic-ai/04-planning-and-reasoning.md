# Planning and reasoning

> **In one line:** Reasoning patterns are different ways for an agent to break down a problem, check its work, and change course.

## The patterns at a glance

| Pattern | Idea | Like... | Cost |
| --- | --- | --- | --- |
| **Chain of thought** | Work through the steps before answering | Showing your working | Low |
| **ReAct** | Alternate thinking with using tools | A detective following clues | Medium |
| **Plan and execute** | Make the whole plan, then carry it out | Planning a road trip before leaving | Medium |
| **Reflection** | Review the result and improve it | Editing a first draft | Medium |
| **Tree of thoughts** | Explore several paths and keep the best | Thinking ahead in chess | High |

You met chain of thought in [prompting](../06-using-llms/01-prompting.md), and ReAct in [the agent loop](01-the-agent-loop.md).

## Plan and execute

ReAct decides one step at a time, which is flexible but can wander. For longer tasks, planning first helps:

```mermaid
graph LR
    G["Goal"] --> P["Make a plan"]
    P --> E["Do the next step"]
    E --> C{"Still on track?"}
    C -->|Yes| E
    C -->|"No, something changed"| P
    C -->|"All done"| D["Finish"]
```

On a road trip you choose the route in advance, but when a road is closed you don't drive into the barrier. **Replanning** is what makes planning useful.

Benefits:

- A person can review the plan before anything happens.
- Steps that don't depend on each other can run at the same time.
- A strong model can plan while a cheaper one carries out the steps.

A simple version is a to-do list that the agent writes and ticks off. It keeps a long task on course surprisingly well.

Planner and executor can also be two separate agents. See [Agents by role](27-agents-by-role.md).

## Reflection

Have the agent check its work and try again:

1. Write a draft.
2. Criticize it against clear criteria.
3. Revise.
4. Stop when it passes, or after a set number of rounds.

Reflection works best with **outside evidence**: run the tests, compile the code, look up the fact. A model asked simply "are you sure?" may approve its own mistake, or abandon a right answer. Marking your own homework has limits.

## Tree of thoughts

Consider several next moves, judge each, continue with the most promising, and go back if it turns out to be a dead end. It suits puzzles and searches where an early wrong turn ruins everything. It needs many model calls, so save it for problems that deserve them.

A cheaper relative is **self-consistency**: solve the same problem several times and take the most common answer.

## What reasoning models change

[Reasoning models](../05-generative-ai-and-llms/03-how-llms-are-trained.md) already plan, check and backtrack internally. With them you need fewer elaborate prompts, and can concentrate on:

- a clear goal, and how to tell when it is met,
- good tools, so the model can check facts,
- limits on steps, time and cost.

More thinking isn't free. Use it for hard problems and turn it down for simple ones, if the model lets you.

## Choosing

- One question, no outside facts: **chain of thought**, or a reasoning model.
- Needs outside information: **ReAct**.
- Long task with many parts: **plan and execute**.
- Quality can be checked: add **reflection**.
- Many possible paths, high stakes: **tree of thoughts** or **self-consistency**.

## Key points

- Start simple, and add a pattern only to fix a failure you've actually seen.
- Plans must be able to change.
- Checking against the real world beats asking the model whether it's sure.

---

**Next:** [Workflows and multi-agent systems](05-workflows-and-multi-agent.md) · [Section overview](README.md) · [Home](../README.md)
