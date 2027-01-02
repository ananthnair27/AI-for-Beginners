# LangChain, LangGraph, LangSmith and Langfuse

> **In one line:** LangChain and LangGraph help you *build* an agent, while LangSmith and Langfuse help you *see and test* what it does.

The names sound alike, and that confuses almost everyone. Three come from the same company. **Langfuse doesn't.**

## An analogy: making a car

- **LangGraph** is the engine and gearbox: you control exactly how power moves.
- **LangChain** is a kit car: the common parts come ready to assemble.
- **Deep Agents** is a car ready to drive, which you can still adjust.
- **LangSmith** and **Langfuse** are two competing brands of dashboard and diagnostic computer. They work in other makes of car too.

**Where the analogy breaks:** you can't skip the engine in a car. You can build a good agent with none of these.

## Side by side

| Name | What it is | Made by | Open source? | Use it for |
| --- | --- | --- | --- | --- |
| [**LangChain**](https://github.com/langchain-ai/langchain) | Agent framework with ready-made parts and many connections | LangChain | Yes | A standard agent, quickly |
| [**LangGraph**](https://github.com/langchain-ai/langgraph) | Lower-level engine for steps, state and pauses | LangChain | Yes | Control, long-running work, approvals |
| [**Deep Agents**](https://github.com/langchain-ai/deepagents) | A complete harness: planning, files, subagents | LangChain | Yes | Long, open-ended tasks |
| **LangSmith** | Tracing, evaluation and deployment | LangChain | No, commercial with a free tier | Teams that want one vendor for it all |
| [**Langfuse**](https://github.com/langfuse/langfuse) | Tracing, evaluation, prompt management | Langfuse, part of ClickHouse since January 2026 | Mostly. You can host it yourself | Keeping traces on your own servers, or mixing frameworks |
| **Langflow** | Drag-and-drop builder | A separate project | Yes | Prototypes without much code |

The three building tools are layers: [LangChain 1.0 is built on LangGraph, and so is Deep Agents](https://docs.langchain.com/oss/python/concepts/products.md). So you can begin high up and move down when you need more control.

```mermaid
graph TD
    subgraph SEE["See and test it"]
        LS["LangSmith"]
        LF["Langfuse"]
    end
    subgraph BUILD["Build it"]
        DA["Deep Agents: ready to run"] --> LG["LangGraph: the engine"]
        LC["LangChain: ready-made parts"] --> LG
    end
    BUILD -->|sends traces| SEE
```

## LangGraph in more detail

LangGraph describes an agent as a graph with three ingredients:

| Ingredient | Meaning | In a refund agent |
| --- | --- | --- |
| **State** | The shared notebook that every step reads and writes | Order number, amount, decision |
| **Nodes** | Steps: a function, a model call or a tool | "Look up order", "Decide", "Pay" |
| **Edges** | What comes next, sometimes depending on the state | Over $100? Go to "Ask a person" |

After each step it can save the state, which is called a **checkpoint**. That one feature gives you a lot:

- **Resume** after a crash, from the last step.
- **Pause** for a person (an **interrupt**) and continue the next day.
- **Go back** to an earlier step and try another path.
- **Remember** a conversation between visits.

Here is the shape of the code. The functions are yours to write:

```python
graph = StateGraph(RefundState)
graph.add_node("look_up", look_up_order)
graph.add_node("decide", decide)
graph.add_node("ask_person", ask_person)       # pauses here with interrupt()
graph.add_node("pay", pay)

graph.add_edge(START, "look_up")
graph.add_edge("look_up", "decide")
graph.add_conditional_edges("decide", over_100, {True: "ask_person", False: "pay"})
graph.add_edge("ask_person", "pay")
graph.add_edge("pay", END)

app = graph.compile(checkpointer=saver)        # this is what makes it resumable
```

*A sketch to show the idea, simplified and not a full program. A real one would also handle the person saying no.*

One thing to watch: when a paused step resumes, it runs again **from its beginning**. Put anything that must happen only once, such as a payment, in its own step after the approval, and make it [safe to repeat](../03-data-engineering/03-etl-and-elt.md).

## Langfuse in more detail

It answers four everyday questions:

| Question | Feature |
| --- | --- |
| What did the agent do? | **Traces** of each model and tool call |
| What did it cost? | Tokens and cost by user, feature or model |
| Was it any good? | **Scores** from people, code or an [LLM judge](../09-evaluation/03-llm-as-a-judge.md), and test datasets |
| Which prompt was live on Tuesday? | **Prompt management** with versions |

It accepts [OpenTelemetry](../10-production/03-monitoring-and-tracing.md) data, so it isn't tied to LangChain. [Langfuse says](https://langfuse.com/blog/joining-clickhouse) it stays open source and self-hostable under ClickHouse. A few enterprise features need a license.

**LangSmith or Langfuse?** LangSmith is the smoothest fit with LangChain and LangGraph. Langfuse suits you if data must stay with you or you want open source. Both do the core job well, so try each on the same ten traces.

## Do I need any of this?

| Your situation | Suggestion |
| --- | --- |
| Learning | Write [the loop](01-the-agent-loop.md) by hand first |
| One prompt, or a short chain | The model maker's own library is enough |
| A standard agent with tools | LangChain, or any [other framework](07-agent-frameworks.md) |
| Branches, approvals, work that lasts days | LangGraph |
| Anything with real users | Tracing, with Langfuse, LangSmith or similar |

> **Changing quickly.** LangChain changed a lot at version 1.0, and many tutorials online use the old style with "chains". Check that a tutorial is for version 1 or later. *Checked January 2027.*

Do you need a graph at all? See [Agent workflows as graphs](19-agent-workflows-as-graphs.md).

To build something with Deep Agents, see [Deep agents](20-deep-agents.md).

## Key points

- LangChain and LangGraph build. LangSmith and Langfuse observe.
- LangGraph's superpower is saved state: pause, resume, go back.
- Langfuse is a separate project that works with any framework.

---

**Next:** [Server-side and client-side agents](09-server-side-and-client-side-agents.md) · [Section overview](README.md) · [Home](../README.md)
