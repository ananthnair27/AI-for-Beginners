# Agent frameworks

> **In one line:** A framework gives you the parts around the model ready-made, and the best one is the one that fits your language, your cloud and your problem.

## Do you need one?

You've seen that [an agent loop](01-the-agent-loop.md) is a few dozen lines. What takes real work is everything else:

| You'd otherwise build | Why it matters |
| --- | --- |
| **Saved state** | Resume after a crash, or after waiting two days for approval |
| **Human approval** | Pause, ask, continue |
| **Retries and timeouts** | Tools fail |
| **Streaming** | Show progress |
| **Tracing** | Find out what happened |
| **Connections** | Many models, MCP, A2A |

The price is another layer between you and the model. When something breaks, you need to understand both. So build one by hand first, in [build your first agent](11-building-your-first-agent.md). It's worth the hour.

## Three levels of tool

It helps to see that "framework" covers different things:

- **Libraries and SDKs:** parts you assemble in code.
- **[Harnesses](06-the-harness.md):** a complete, working agent that you configure. It already has file access, planning and context management.
- **Platforms:** somebody else runs it for you, with a console, security and scaling. The large clouds, model providers and [data platforms](../03-data-engineering/08-snowflake-and-databricks.md) offer these.

Higher levels are faster to start and harder to change.

## The main options

| Framework | Languages | Main idea | Consider it when |
| --- | --- | --- | --- |
| [LangGraph](https://github.com/langchain-ai/langgraph) | Python, TypeScript | The agent is a graph of steps with shared, saved state | You need control: branches, long-running work, approvals. [More here](08-langchain-langgraph-langfuse.md) |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | Python, TypeScript | A few small parts: agents, handoffs, guardrails | You want something light |
| [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) | Python, TypeScript | The harness behind Claude Code | Your agent works with files, code and commands |
| [Google ADK](https://github.com/google/adk-python) | Python, TypeScript, Go, Java, Kotlin | Agents and workflows, with good testing tools | You're on Google Cloud, or need one of those languages |
| [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) | Python, .NET | Successor to AutoGen and Semantic Kernel | You're on Azure or .NET |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | Python | Typed, validated inputs and outputs | You like strict, testable Python |
| [CrewAI](https://github.com/crewAIInc/crewAI) | Python | A crew of agents with roles and tasks | You think in terms of a team, and want a quick start |
| [Strands Agents](https://github.com/strands-agents/sdk-python) | Python, TypeScript | Let the model do the planning, with little code | You're on AWS |
| [Mastra](https://github.com/mastra-ai/mastra) | TypeScript | Agents, workflows and memory for web apps | You build in TypeScript |
| [LlamaIndex](https://github.com/run-llama/llama_index) | Python | Strong on documents and retrieval | RAG is the heart of it |
| [smolagents](https://github.com/huggingface/smolagents) | Python | Tiny. The agent writes code to act | You want to read all the source and learn |

All of these work with MCP in some form. Most aren't tied to one company's models, though each is most comfortable with its maker's.

> **Changing quickly.** *Checked January 2027, using [this comparison](https://www.marktechpost.com/2026/12/20/best-ai-agent-frameworks/) and [this one](https://aiengineeringreview.com/articles/ai-agent-frameworks).*
>
> - **AutoGen and Semantic Kernel are in maintenance mode.** Many tutorials still teach them. Microsoft released [Agent Framework 1.0](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/) in April 2026 and recommends moving to it.
> - **Google ADK 2.0 and Pydantic AI 2.0** arrived in 2026, so older examples may not run.
> - **LlamaIndex's TypeScript version** is deprecated.

## The same idea in two styles

**Graph style** (LangGraph and others): you draw the steps, and the model decides inside them.

```mermaid
graph LR
    A["Classify request"] -->|billing| B["Look up invoice"]
    A -->|technical| C["Search the docs"]
    B --> D{"Refund over $100?"}
    D -->|Yes| E["Ask a person"]
    D -->|No| F["Reply"]
    C --> F
    E --> F
```

**Model-driven style** (Claude Agent SDK, Strands, smolagents): you give the model a goal, tools and limits, and it finds the path.

Graphs are easier to predict, test and explain to an auditor. Model-driven agents cope better with surprises. As models get stronger, more people lean toward the second, and keep graphs for the parts that must go a certain way. Many real systems use both.

## How to choose

1. **Your language and cloud** rule out half the list.
2. **Control or freedom?** Graph style, or model-driven.
3. **Does it need to survive restarts** and wait for people? Check how state is saved.
4. **Can you see every prompt** it sends? If not, debugging will hurt.
5. **Is it alive?** Look at recent releases and how issues are answered.
6. **Build the same small agent in two of them.** An afternoon tells you more than any table, including this one.

Keep your prompts, tools and [evals](../09-evaluation/README.md) in your own plain files, separate from framework code. Then changing frameworks is a chore, not a disaster.

For agents that work on code, see [Coding agents](25-coding-agents.md).

## Key points

- A framework saves work on state, approval, retries and tracing.
- Choose by language, cloud, and how much control you need.
- Concepts last longer than frameworks.

---

**Next:** [LangChain, LangGraph, LangSmith and Langfuse](08-langchain-langgraph-langfuse.md) · [Section overview](README.md) · [Home](../README.md)
