# Memory and context

> **In one line:** A model forgets everything between calls, so memory is whatever your system stores and chooses to put back in front of it.

## An analogy: a detective with no long-term memory

Imagine a brilliant detective who wakes up each morning remembering nothing. They solve cases anyway, by keeping a good notebook and reading the right pages each morning.

- The **model** is the detective.
- The **context window** is what they can read this morning.
- **Long-term memory** is the full shelf of notebooks.
- **Your code** decides which pages to hand over.

If you hand over the wrong pages, a brilliant detective still gets it wrong.

## Kinds of memory

| Kind | What it holds | Example | Often stored in |
| --- | --- | --- | --- |
| **Short-term** (working) | The current task | This conversation, recent tool results | The context window |
| **Episodic** | What happened before | "Last week's deployment failed on the database step" | A log or vector database |
| **Semantic** | Facts | "Ana prefers meetings after 10" | A file or database |
| **Procedural** | How to do things | "Run the tests before committing" | Instructions, skills |

The names come from psychology and are handy labels. You don't need a separate system for each.

## Context is a budget

Everything competes for the same space: instructions, tool descriptions, history, documents, results. Filling it has costs:

- you pay for every token on every step,
- responses get slower,
- the model can lose important details in the clutter.

**Context engineering** is the craft of giving the model the right information, and no more, at each step.

### Ways to manage it

| Technique | How it works |
| --- | --- |
| **Trim** | Drop old tool results that are no longer needed |
| **Summarize** (or *compact*) | Replace a long history with a short summary of decisions and open questions |
| **Write it down** | Save notes to a file and read them back when needed |
| **Load on demand** | Keep a list of file names in context, and open a file only when it matters |
| **Split the work** | Give a side task to another agent, which returns only its conclusion |

Summaries lose detail, so keep the originals somewhere the agent can find them.

## Saving and finding long-term memory

```mermaid
graph LR
    A["Something worth keeping"] --> B{"Useful later?"}
    B -->|No| C["Let it go"]
    B -->|Yes| D[("Memory store")]
    E["New task"] --> F["Search the store"]
    D --> F
    F --> G["Add only the relevant notes"]
    G --> H["Model"]
```

Often a plain text file is enough. Add a database or [semantic search](../06-using-llms/03-rag.md) once there is too much to read.

Good habits:

- **Be selective.** Saving everything makes the useful notes hard to find.
- **Date each note,** and update or delete what is out of date. Two conflicting notes are worse than none.
- **Respect privacy.** Let people see and delete what is stored about them, and keep one user's memory away from another's.
- **Guard what gets written.** If an attacker can plant a false "fact", it will affect every later session. This is *memory poisoning*.

To build each kind, see [Building agent memory](22-building-agent-memory.md). For the bill, see [Long chats and their cost](23-long-chats-and-their-cost.md).

## Saving progress

Memory also lets long jobs survive a crash. A **checkpoint** saves the agent's state after each step, as a video game does. If something fails at step 12, you resume at step 12. It also allows a pause while a person decides whether to approve something.

## Key points

- The model is stateless, and memory is your system's job.
- More context isn't better context.
- Save selectively, keep it current, and protect it.

---

**Next:** [Planning and reasoning](04-planning-and-reasoning.md) · [Section overview](README.md) · [Home](../README.md)
