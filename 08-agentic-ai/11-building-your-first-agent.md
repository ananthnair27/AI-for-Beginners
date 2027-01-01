# Build your first agent

> **In one line:** Build something small, safe and useful, and grow it one stage at a time.

You'll need Python and an API key from any model provider. If you'd like to understand every part, don't use a framework yet.

## The project: a study helper

An agent that answers questions using *these very notes*. It's small, safe and useful, and uses everything from this section.

### Stage 1: one tool

Start from [`07_agent_loop.py`](../examples/07_agent_loop.py). Replace its tools with one:

- `search_notes(query)`: return the lessons whose text contains the words

Replace `scripted_model` with a call to an LLM that supports tool calling. Every provider has a quick-start guide. Keep your API key in an environment variable, and never commit it to Git.

**Done when:** it answers "What is overfitting?" and names the lesson it used.

### Stage 2: read, then answer

Add `read_lesson(path)`, so the agent searches first and opens only what looks relevant. Make sure the path can't reach files outside the repository.

**Done when:** "How is RAG different from fine-tuning?" makes it read both lessons.

### Stage 3: remember

Add `save_progress(topic, score)`, which writes to a file, and have the agent quiz you on your weak topics. Ask for approval before it overwrites anything.

**Done when:** you close it, start it again, and it remembers what you found hard.

### Stage 4: test it

Write 15 questions with the lesson each answer should come from. Score the agent, and run the test again after every change. The [next section](../09-evaluation/README.md) explains how.

### Stage 5: rebuild it

Now build the same thing with one of the [frameworks](07-agent-frameworks.md). You'll see what it does for you, and what it hides.

**Done when:** you can say, in one sentence, whether the framework was worth it here.

The finished project:

```mermaid
graph LR
    U["You"] --> L["Agent loop"]
    L --> S["search_notes"]
    L --> R["read_lesson"]
    L --> P["save_progress"]
    P --> F[("progress file")]
    L --> A["Answer, with the lesson it used"]
    T["15 test questions"] -.-> L
```

## Beginner mistakes to skip

- Starting with five agents when one prompt would do.
- Giving it twenty tools on the first day.
- Having no step limit, and finding out from the bill.
- Judging by one good demo instead of a set of tests.
- Giving it write access before you've watched it work read-only.

## Key points

- Build it once by hand, and frameworks will make sense.
- Grow in stages, and test at each one.

---

**Next:** [Agent concepts in one place](12-agent-concepts.md) · [Section overview](README.md) · [Home](../README.md)
