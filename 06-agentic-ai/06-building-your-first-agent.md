# Frameworks and a first project

> **In one line:** Build a tiny agent by hand first, then pick a framework if it solves a problem you actually have.

## What a framework gives you

You've seen that [an agent loop](01-the-agent-loop.md) is a few dozen lines. A framework adds what you'd otherwise write yourself: saved state, retries, streaming, human approval, tracing, and connections to many models.

The price is another layer between you and the model. When something breaks, you need to understand both. That's why building one by hand first is worth the hour.

## Some well-known options

| Framework | Main idea | Consider it when |
| --- | --- | --- |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Your agent is a graph of steps with shared state | You want tight control, branches, checkpoints |
| [CrewAI](https://github.com/crewAIInc/crewAI) | A crew of agents with roles and tasks | You think in terms of a team |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | A small set of parts: agents, handoffs, guardrails | You want something light |
| [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) | The harness behind Claude Code, as a library | Your agent works with files and commands |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Brings together ideas from AutoGen and Semantic Kernel, for Python and .NET | You work in the Microsoft world |
| [LlamaIndex](https://github.com/run-llama/llama_index) | Strong on documents and retrieval | RAG is the heart of your project |

> **Changing quickly.** Many tutorials still teach AutoGen. Microsoft released [Agent Framework 1.0](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/) in April 2026 and recommends that AutoGen and Semantic Kernel users move to it. *Checked January 2027.*

The concepts carry over. If you know loops, tools, memory and approval, you can learn any of these in a day or two.

## Your first project: a study helper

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

Write 15 questions with the lesson each answer should come from. Score the agent, and run the test again after every change. The [next section](../07-production/README.md) explains how.

## Beginner mistakes to skip

- Starting with five agents when one prompt would do.
- Giving it twenty tools on the first day.
- Having no step limit, and finding out from the bill.
- Judging by one good demo instead of a set of tests.
- Giving it write access before you've watched it work read-only.

## Key points

- Build it once by hand, and frameworks will make sense.
- Choose a framework for a need, not for its popularity.
- Grow in stages, and test at each one.

---

**Next:** [section 7. Running AI for real](../07-production/README.md) · [Section overview](README.md) · [Home](../README.md)
