# 8. Agentic AI

Turning a model that answers into a system that gets things done. Each lesson adds one part, until you have the whole agent.

**You need:** [section 6](../06-using-llms/README.md), especially prompting and RAG.

## Lessons

1. [The agent loop](01-the-agent-loop.md): the engine
2. [Tools and MCP](02-tools-and-mcp.md): the hands
3. [Memory and context](03-memory-and-context.md): the notebook
4. [Planning and reasoning](04-planning-and-reasoning.md): the strategy
5. [Workflows and multi-agent systems](05-workflows-and-multi-agent.md): the team
6. [What people mean by "harness"](06-the-harness.md): everything around the model
7. [Agent frameworks](07-agent-frameworks.md): what they give you, and how to choose
8. [LangChain, LangGraph, LangSmith and Langfuse](08-langchain-langgraph-langfuse.md): who does what
9. [Server-side and client-side agents](09-server-side-and-client-side-agents.md): where the loop and the tools run
10. [Human in, on and out of the loop](10-human-in-the-loop.md): how much freedom to give
11. [Build your first agent](11-building-your-first-agent.md): putting it together
12. [Agent concepts in one place](12-agent-concepts.md): a reference
13. [Types of agent](13-types-of-agent.md): five classic types, and those you meet today
14. [MCP in depth](14-mcp-in-depth.md): one message, what changed, and safe servers
15. [A2A in depth](15-a2a-in-depth.md): cards, tasks, and trust between companies
16. [A2UI and AG-UI: agents that show screens](16-a2ui-and-ag-ui.md): forms and live updates instead of only chat
17. [Load balancing and scaling agents](17-load-balancing-and-scaling-agents.md): where each step should run, and surviving crashes
18. [Agent identity, registries and payments](18-agent-identity-registries-and-payments.md): who is acting, for whom, and what it may spend
19. [Agent workflows as graphs](19-agent-workflows-as-graphs.md): when a graph helps, and when it is overkill
20. [Deep agents](20-deep-agents.md): a plan, files and helpers for long tasks, and one to build
21. [Voice agents](21-voice-agents.md): fast answers, interruptions, and writing for the ear
22. [Building agent memory](22-building-agent-memory.md): four kinds, each with code, and summaries that keep what matters
23. [Long chats and their cost](23-long-chats-and-their-cost.md): why the bill explodes, seven ways out, and what those cost
24. [Skills: know-how on demand](24-skills.md): what they are, when to use one, and how to write it
25. [Coding agents: instructions, hooks and plans](25-coding-agents.md): project instructions, plan mode, hooks, large codebases, and CI/CD
26. [Tool calling in depth](26-tool-calling-in-depth.md): may, must or must not, several at once, and errors that help
27. [Agents by role: router, planner, executor and the rest](27-agents-by-role.md): six jobs in a team, how to build each, and which you need
28. [Agent cards in depth](28-agent-cards.md): every field, logins, signatures, and a router that chooses by card
29. [Workflow, agent or agentic AI?](29-workflow-agent-or-agentic-ai.md): five questions, ten cases, and what each design costs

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

<details><summary>What is the difference between LangGraph and Langfuse?</summary>

LangGraph helps you build an agent as steps with saved state. Langfuse records and scores what an agent does. They come from different companies and work well together.
</details>

<details><summary>Why should an API key never be inside a phone app?</summary>

Anyone can take the app apart and read it. Let the app call your server, and keep the key there.
</details>

<details><summary>An agent sends refunds of any size. In, on or out of the loop?</summary>

It depends on the amount. Large refunds need approval first (in). Small ones can go through while somebody watches (on), with a hard limit in code.
</details>

<details><summary>Each step of an agent succeeds 95% of the time. How often does a 10-step task succeed?</summary>

About 60% of the time, if failures are independent and nothing recovers from them (0.95 multiplied by itself ten times). This is why short loops, checks and error recovery matter so much.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
