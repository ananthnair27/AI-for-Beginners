# What is agentic AI?

> **In one line:** Agentic AI uses a model to pursue a goal by choosing actions, using tools, looking at the results, and deciding what to do next.

## From answering to doing

Ask a plain LLM to "find a time to meet Sam this week" and it can only offer advice, because it can't see your calendar. An agent can:

1. read your calendar,
2. see that Tuesday is full,
3. check Wednesday,
4. write to Sam with a suggestion,
5. report back.

Nobody scripted those steps. The model chose each one after seeing the result of the last.

```mermaid
graph LR
    G["Goal"] --> T["Think: what next?"]
    T --> A["Act: use a tool"]
    A --> O["Observe the result"]
    O --> T
    T --> D["Done: report back"]
```

This loop is the heart of every agent.

## An analogy: the adviser and the assistant

A generative model is like an adviser on the phone. The advice can be excellent, but you have to do everything yourself.

An agent is like an assistant at a desk, with a calendar, an email account and a company card. You say what you want, and they work out the steps.

The analogy also shows the risk. Wrong advice can be ignored. An assistant with your company card can make an expensive mistake. That is why agents need limits, logs, and approval for important actions.

**Where the analogy breaks:** a human assistant carries common sense and a memory of last week. An agent knows only what is in its context at that moment, and it may misread something a person would find obvious.

## Four parts of an agent

| Part | Job |
| --- | --- |
| **Model** | Decides what to do next |
| **Tools** | Let it act: search, read files, call an API, send a message |
| **Memory** | Keeps track of what has happened and what matters |
| **Loop and limits** | Runs the cycle, and stops it when it is finished or stuck |

## It's a scale, not a yes or no

| Level | Example | Who decides the steps? |
| --- | --- | --- |
| Single call | "Summarize this email" | You |
| Workflow | Summarize, then translate, then file, always in that order | The developer, in advance |
| Agent | "Deal with my unread mail" | The model, as it goes |
| Multi-agent system | A researcher, a writer and a reviewer working together | Several models |

More autonomy brings more flexibility, along with more cost, delay, and ways to go wrong. A good habit is to **use the simplest level that does the job**.

## Common mix-ups

- **"AI agent" and "agentic AI".** An *agent* is a single system that acts. *Agentic AI* usually means the broader approach, or systems made of several agents. People use the terms loosely. [Cook or restaurant?](09-from-software-to-agent-teams.md) has a picture.
- **"Anything with a chatbot is an agent."** If it can't choose and take actions, it isn't one.
- **"Agents train themselves as they work."** Usually the model stays fixed. What changes is the information in its context and memory.

How to choose between these levels: [Workflow, agent or agentic AI?](../08-agentic-ai/29-workflow-agent-or-agentic-ai.md)

## Key points

- An agent is a model, tools, memory, and a loop.
- It works by repeating *think, act, observe*.
- The power to act is also what makes it risky.

[Section 8](../08-agentic-ai/README.md) builds one from scratch.

---

**Next:** [How it all fits together](06-how-it-fits-together.md) · [Section overview](README.md) · [Home](../README.md)
