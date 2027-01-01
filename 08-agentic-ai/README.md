# 8. Agentic AI

Turning a model that answers into a system that gets things done. Each lesson adds one part, until you have the whole agent.

**You need:** [section 6](../06-using-llms/README.md), especially prompting and RAG.

## Lessons

1. [The agent loop](01-the-agent-loop.md): the engine
2. [Tools and MCP](02-tools-and-mcp.md): the hands
3. [Memory and context](03-memory-and-context.md): the notebook
4. [Planning and reasoning](04-planning-and-reasoning.md): the strategy
5. [Workflows and multi-agent systems](05-workflows-and-multi-agent.md): the team
6. [Agent frameworks](06-agent-frameworks.md): what they give you, and how to choose
7. [Build your first agent](07-building-your-first-agent.md): putting it together

## Check yourself

<details><summary>When a model "calls a tool", what actually happens?</summary>

The model writes a structured request naming the tool and its inputs. Your code decides whether to run it, runs it, and returns the result as text. The model never runs anything itself.
</details>

<details><summary>What is the difference between a workflow and an agent?</summary>

In a workflow, the developer fixes the steps in advance. In an agent, the model decides the next step as it goes.
</details>

<details><summary>MCP and A2A: which connects what?</summary>

MCP connects an agent to tools and data. A2A connects one agent to another.
</details>

<details><summary>Each step of an agent succeeds 95% of the time. How often does a 10-step task succeed?</summary>

About 60% of the time, if failures are independent and nothing recovers from them (0.95 multiplied by itself ten times). This is why short loops, checks and error recovery matter so much.
</details>
