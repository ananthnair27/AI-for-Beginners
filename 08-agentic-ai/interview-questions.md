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

<details><summary>Name some types of agent.</summary>

Classic: simple reflex, model-based, goal-based, utility-based and learning. Today people sort by what starts them (a person, an event, another agent) and what they touch (APIs, code, screens, voice). Add that the type decides the risks and the limits.

*Read more:* [Types of agent](13-types-of-agent.md)
</details>

<details><summary>MCP, A2A, A2UI, AG-UI: what does each connect?</summary>

MCP connects an agent to tools. A2A connects it to other agents. A2UI describes a screen that the agent wants to show. AG-UI carries live events between the agent and the app.

*Read more:* [A2UI and AG-UI](16-a2ui-and-ag-ui.md)
</details>

<details><summary>What is a skill, and how does it differ from a tool?</summary>

A skill is a folder with instructions for one kind of task, and sometimes scripts. The agent always sees only its name and description, and loads the rest when the task fits. A tool gives access to something. A skill explains how to do something well, often with the help of tools.

*Read more:* [Skills: know-how on demand](24-skills.md)
</details>

<details><summary>What do a router, a planner and an executor do?</summary>

A router sends a request to the right handler, by choosing from a fixed list. A planner writes the steps for a goal and who does them. An executor carries the steps out in the right order, in parallel where possible. The executor is often plain code, because it shouldn't have ideas of its own.

*Read more:* [Agents by role](27-agents-by-role.md)
</details>

<details><summary>What is an agent card?</summary>

A small JSON file that an A2A agent publishes at a fixed address. It says what the agent is called, which skills it has, where to reach it, which protocol version it speaks, and how to log in. Other agents use it to decide whether and how to send it work.

*Read more:* [Agent cards in depth](28-agent-cards.md)
</details>

<details><summary>Simple workflow, agent or agentic AI: when do you use which?</summary>

Ask who should decide the next step. If the steps can be drawn beforehand, use a workflow: cheap, predictable, easy to test. If the next step depends on what was just found, and mistakes can be noticed and undone, use an agent. If a whole process has to reach a goal, build an agentic system: workflows for the known parts, agents for the open ones, with checks and people around them.

*Read more:* [Workflow, agent or agentic AI?](29-workflow-agent-or-agentic-ai.md)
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

<details><summary>What changed when MCP became stateless, and why does it matter?</summary>

No greeting and no sessions since version 2026-07-28. Each request carries its version and everything needed, so any copy of a server can answer. Plain load balancing works, and restarts do no harm. If a server needs an answer from a person, it returns "input required", and the client sends the request again.

*Read more:* [MCP in depth](14-mcp-in-depth.md)
</details>

<details><summary>Why is round robin a poor choice for agents?</summary>

Each step sends a growing history. The server that handled the last step still has it in its cache, and the others must read it all again. Prefer that server, unless its line is much longer. Keep the agent's state outside, so that switching is always possible.

*Read more:* [Load balancing and scaling agents](17-load-balancing-and-scaling-agents.md)
</details>

<details><summary>How should an agent act on behalf of a user?</summary>

With its own identity, plus a short token that names both the user and the agent, for one service and few rights. Not with the user's own token, and not with one shared powerful account. Ask again before big steps.

*Read more:* [Agent identity](18-agent-identity-registries-and-payments.md)
</details>

<details><summary>When is an agent graph such as LangGraph overkill?</summary>

When the steps are a straight line, or a model simply calls tools until it's done. A function or a loop will do. A graph pays off with pauses for people, branches, loops back, parallel steps, or an audit of each possible path.

*Read more:* [Agent workflows as graphs](19-agent-workflows-as-graphs.md)
</details>

<details><summary>What is a deep agent, and how does it differ from a simple one?</summary>

It's the same loop, with a written plan, a file system for notes and large results, helpers with their own context, and detailed instructions. It's for tasks with many steps, such as research or moving code to a new version. It costs many times more, so the task must be worth it.

*Read more:* [Deep agents](20-deep-agents.md)
</details>

<details><summary>Why give a helper its own context?</summary>

So that the main agent stays clear. The helper may read a hundred thousand tokens and return a few sentences. The price is that it knows only what it was told, so its job must be described completely.

*Read more:* [Deep agents](20-deep-agents.md)
</details>

<details><summary>How would you build long-term memory for an assistant?</summary>

Start with a table of facts: user, key, value, date and source. A new value replaces the old one. Load the facts at the start of a chat. Add searchable events only if needed. Filter by user in code, accept facts only from trusted sources, and let people see and delete them.

*Read more:* [Building agent memory](22-building-agent-memory.md)
</details>

<details><summary>Why does a chat that is twice as long cost about four times as much?</summary>

Each call sends the whole history again. So the number of calls doubles, and so does the average size of each. Caching the repeated beginning makes this much cheaper, but the shape stays.

*Read more:* [Long chats and their cost](23-long-chats-and-their-cost.md)
</details>

<details><summary>You send only the last ten messages, and the bill goes up. Why?</summary>

The window moves at every turn, so the beginning of the request changes each time and the prompt cache no longer helps. Cut a large block once in a while instead, and leave the rest unchanged in between.

*Read more:* [Long chats and their cost](23-long-chats-and-their-cost.md)
</details>

<details><summary>Why can an agent have a hundred skills without filling its context?</summary>

Because of progressive disclosure. About a hundred tokens of name and description per skill are always there. The instructions are loaded only when a task fits, and extra files or scripts only in special cases. So the description decides whether a skill is ever used.

*Read more:* [Skills: know-how on demand](24-skills.md)
</details>

<details><summary>When do you use a hook instead of a line in the project instructions?</summary>

When it must happen every time. Instructions are a strong request that a model can forget. A hook is code that runs at a fixed moment and can refuse. It still isn't complete protection, so add a sandbox and few rights.

*Read more:* [Coding agents](25-coding-agents.md)
</details>

<details><summary>A model calls three tools at once and one fails. What do you send back?</summary>

A result for all three, matched by ID, in one message. The failed one says what kind of error it was, what to do, and whether to try again. Repeat temporary errors in the program. Run calls that change something one after the other, and mark the ones you skipped.

*Read more:* [Tool calling in depth](26-tool-calling-in-depth.md)
</details>

<details><summary>Planner and executor, or a supervisor: how do you choose?</summary>

If the steps can be foreseen, plan once and carry out. That's cheaper, can be checked beforehand, and lets steps run side by side. If each result changes what comes next, use a supervisor that decides again after every round. Limit its rounds and budget in code.

*Read more:* [Agents by role](27-agents-by-role.md)
</details>

<details><summary>How do you build a critic that really helps?</summary>

Give it fixed criteria and let it name what's missing, and not a grade. Check facts with code: tests, sources, sums. Use a fresh conversation for the rest. Limit the rounds, allow it to say "passed", and test it with mistakes that you put in on purpose.

*Read more:* [Agents by role](27-agents-by-role.md)
</details>

<details><summary>An agent card is signed, and the signature fits. What do you know now, and what not?</summary>

You know that the card hasn't changed since the owner of that key signed it, if the key comes from your own list of trusted keys. You don't know whether the card is true, whether the agent is good, or whether its text is trying to influence your model. Those need tests, approval, and treating the text as data.

*Read more:* [Agent cards in depth](28-agent-cards.md)
</details>

<details><summary>What is the extended agent card for?</summary>

It shows more skills or details to callers who have logged in. The public card says that it exists. It isn't access control: permissions still have to be checked on the server whenever a skill is used.

*Read more:* [Agent cards in depth](28-agent-cards.md)
</details>

<details><summary>How do you notice that an agent should have been a workflow?</summary>

Look at the traces. If most runs take the same path, the model is deciding something that's already decided, and each decision costs money and can go wrong. Turn that path into fixed steps, and keep the agent for the cases that leave it.

*Read more:* [Workflow, agent or agentic AI?](29-workflow-agent-or-agentic-ai.md)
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

<details><summary>Your agents work in testing and fall over with 1,000 users. Where do you look?</summary>

First find what's waiting: workers, the model, or a tool. Put tasks in a queue, save state after each step, and scale by the age of the oldest task. Limit calls for each tool and each customer. Check cache use for the model. Name the number you'd watch for each.

*Read more:* [Load balancing and scaling agents](17-load-balancing-and-scaling-agents.md)
</details>

<details><summary>Design a voice agent for a dentist's appointments.</summary>

Start with the time to the first sound, under about a second. Use speech to text, a small LLM with tools, and text to speech, all overlapping, in one region. Handle interruptions and pauses. Read names and dates back, confirm before booking, offer a person at any time, and say that it's an AI. Measure bookings that were right.

*Read more:* [Voice agents](21-voice-agents.md)
</details>

<details><summary>After a long chat, the assistant recommends nuts to someone with an allergy. What went wrong, and what do you change?</summary>

The allergy was lost when old messages were summarized, or the summarizer never saw it. Save such limits as facts outside the chat, ask for them by name in the summary prompt, check how much the summarizer reads, and add a test that states a limit first and asks about it much later.

*Read more:* [Building agent memory](22-building-agent-memory.md)
</details>

<details><summary>You want a coding agent to review every pull request of a public project. What could go wrong?</summary>

The pull request is text from strangers and can contain instructions, even in the agent's own instruction file. Take that file from the main branch, give read-only rights and no secrets, limit money and time, and let a person start it for strangers. The agent comments, and people merge.

*Read more:* [Coding agents](25-coding-agents.md)
</details>

<details><summary>Your support agent solves easy cases but keeps angry customers too long. How do you decide when it hands over?</summary>

With clear triggers in code: the customer asks, no rule fits, a limit is reached, no progress after a few tries, or high stakes. Don't use the model's own confidence. Pass on a short summary with what was done. Measure needless and missed handovers.

*Read more:* [Human in, on and out of the loop](10-human-in-the-loop.md)
</details>

<details><summary>A colleague proposes six agents for an internal help desk. What do you say?</summary>

Start with one agent and good tools, and test it on real questions. Add a role only for a failure you've seen: a router for very different requests, workers when the context fills up, a critic where mistakes can be checked. Then compare the team with the single agent on quality, cost and time.

*Read more:* [Agents by role](27-agents-by-role.md)
</details>

<details><summary>Design a router that chooses between 200 agents from different teams.</summary>

Keep approved cards in a registry. First, code removes cards that are incomplete, unsigned, point to another host, or aren't allowed for this user. Then search finds the five best skills for the task, and a model chooses one of them, or "none". If it's unclear, ask back. Measure right choices for each skill, and check a card again whenever it changes.

*Read more:* [Agent cards in depth](28-agent-cards.md)
</details>

<details><summary>10,000 customer requests a month, 10% of them tangled. Which design?</summary>

A mix. A router and a workflow take the known kinds, and an agent examines the tangled ones. Payments go through checks in code, and large ones to a person. I'd compare the total cost, with people's time and repairs, since tokens are often the small part. If each step of the agent is right only 95% of the time, ten steps work out in just 60% of cases, and people may be cheaper.

*Read more:* [Workflow, agent or agentic AI?](29-workflow-agent-or-agentic-ai.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
