# Interview questions: Agentic AI

Interviewers look for judgment: when *not* to use an agent, and how you'd keep one safe.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>What is an agent, and how does it differ from a workflow?</summary>

An agent is a model in a loop that chooses its next step, uses tools, and looks at the results. In a workflow, a developer fixed the steps in advance. Use a workflow when you know the steps, because it's cheaper and easier to test.

*Read more:* [The agent loop](01-the-agent-loop.md)
</details>

<details><summary>What happens when a model calls a tool?</summary>

The model writes a structured request. Your code checks it, runs it and returns the result, which goes back into the context. The model itself runs nothing, and that gap is where validation and approval belong.

*Read more:* [Tools and MCP](02-tools-and-mcp.md)
</details>

<details><summary>What is MCP, and what problem does it solve?</summary>

An open standard for connecting AI apps to tools and data. Without it, every app needs its own connector for every tool. With it, a tool is wrapped once and works in many apps. A2A is different: it connects agents with other agents.

*Read more:* [Tools and MCP](02-tools-and-mcp.md)
</details>

<details><summary>Explain human in the loop, on the loop and out of the loop.</summary>

In: a person approves before the action. On: the system acts while a person watches and can stop it. Out: it acts alone, with limits and later checks. Choose for each action, by how bad a mistake would be and whether it can be undone.

*Read more:* [Human in, on and out of the loop](10-human-in-the-loop.md)
</details>

<details><summary>What do people mean by an agent harness?</summary>

Everything around the model that makes it an agent: the loop, context, tools, sandbox, permissions, state, checks, limits and traces. Agent = model + harness. An *evaluation* harness is something else: software that runs tests on a model.

*Read more:* [What people mean by "harness"](06-the-harness.md)
</details>

## Going deeper

<details><summary>LangChain, LangGraph, LangSmith, Langfuse: who does what?</summary>

LangChain offers ready-made parts for agents, built on LangGraph. LangGraph gives control over steps, saved state and pauses. LangSmith is the same company's commercial tracing and evaluation product. Langfuse is a separate, mostly open-source alternative that you can host yourself.

*Read more:* [LangChain, LangGraph, LangSmith and Langfuse](08-langchain-langgraph-langfuse.md)
</details>

<details><summary>What kinds of memory can an agent have?</summary>

Short-term is what's in the context window. Long-term is stored outside and looked up: facts, past events, and how to do things. The hard parts are deciding what to save, finding it again, and removing what's wrong or private.

*Read more:* [Memory and context](03-memory-and-context.md)
</details>

<details><summary>When is a multi-agent system worth it?</summary>

When parts are truly independent, need different tools or permissions, or would overflow one context. Otherwise it adds cost, delay and misunderstandings. Start with one agent, and split it when you can name the reason.

*Read more:* [Workflows and multi-agent systems](05-workflows-and-multi-agent.md)
</details>

<details><summary>What is the difference between a server-side and a client-side tool?</summary>

With a client-side tool, your code runs the function when the model asks, so you can check each call. With a server-side tool, the model provider runs it, such as built-in web search. That means less work and less control. People also use the words for where the whole agent runs, so ask which is meant.

*Read more:* [Server-side and client-side agents](09-server-side-and-client-side-agents.md)
</details>

<details><summary>What is a checkpoint, and why would an agent need one?</summary>

A saved copy of its state after a step. It allows resuming after a crash, waiting days for an approval, and going back. Steps with outside effects, such as payments, must still be safe to repeat.

*Read more:* [LangChain, LangGraph, LangSmith and Langfuse](08-langchain-langgraph-langfuse.md)
</details>

<details><summary>What is the difference between a framework, a harness and a runtime?</summary>

A framework gives you parts for building a harness. A harness is the working thing around the model. A runtime is where it runs, with scaling, identity and isolation. Products overlap, so ask which of the three jobs a product does for you.

*Read more:* [What people mean by "harness"](06-the-harness.md)
</details>

<details><summary>An agent says "done", but the work isn't finished. How do you fix that in the harness?</summary>

Don't take its word. Define "done" as something code can check, such as passing tests or a record in the database. Run the check, return the failure with a useful message, and limit the number of attempts.

*Read more:* [What people mean by "harness"](06-the-harness.md)
</details>

## Scenarios

<details><summary>Your agent keeps calling the same tool in a loop. What do you do?</summary>

Stop it first, with limits on steps, time and money. Then read the trace. Often the tool returns an unclear error or an empty result, and the model tries again. Improve the error message and the tool description, detect repeated identical calls, and give it a way to ask for help.

*Read more:* [The agent loop](01-the-agent-loop.md)
</details>

<details><summary>Design an agent that handles refund requests.</summary>

Steps: check identity, look up the order, check the policy, decide, pay, confirm. Much of that is fixed, so use a workflow with a model for understanding the message and weighing unclear cases. Put the limits in code: small refunds go through automatically, large ones need approval. Make the payment safe to repeat, record everything, and test with fraud attempts. **A strong answer** gives the model no way to exceed the limit.

*Read more:* [Human in, on and out of the loop](10-human-in-the-loop.md)
</details>

<details><summary>How would you choose an agent framework?</summary>

Ask whether you need one at all. Then consider language and cloud, how much control you need, saved state and approvals, tracing, and whether the project is active. Build the same small agent in two of them. Keep prompts, tools and tests outside the framework, so that you can change your mind.

*Read more:* [Agent frameworks](07-agent-frameworks.md)
</details>

<details><summary>You're the platform engineer, and five teams want to ship agents. What do you build first?</summary>

The parts that each would otherwise build badly: a model gateway with limits, an identity for each agent, a tool gateway with approved tools, tracing, and an evaluation gate. Wrap them in a template. Work with one team first, so that it fits a real need.

*Read more:* [The two viewpoints](../TWO-VIEWPOINTS.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
