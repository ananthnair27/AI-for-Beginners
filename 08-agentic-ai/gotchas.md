# Gotchas: Agentic AI

> **In one line:** An agent repeats, and it acts. So small mistakes add up, and some of them can't be undone.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: small errors multiply

Each step works 95% of the time. That sounds good:

```text
   1 steps: 95%, 5 steps: 77%, 10 steps: 60%, 20 steps: 36%
```

(From [`50_gotchas.py`](../examples/50_gotchas.py). It assumes that nothing notices or repairs an error.) So the way to a better agent is often **fewer steps**, and a check after each important one, and not a longer prompt.

## The second: doing it twice

The payment tool times out. Did it work? The agent doesn't know, and tries again. Now the customer has paid twice. Give each action an ID that stays the same when it's repeated, so that the other side can say "already done". See [Agents that survive failures](../12-sre-for-ai/09-agents-that-survive-failures.md).

## The loop

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **No limit** | The bill shows it on Monday | Limits for steps, time and money, in code. [The agent loop](01-the-agent-loop.md) |
| **The same call again and again** | 20 searches for the same words | Notice repeats, and stop or change course. [The agent loop](01-the-agent-loop.md) |
| **"Done", and it isn't** | A nice report about work that never happened | Check the result itself: does the file exist? [Planning and reasoning](04-planning-and-reasoning.md) |
| **An old plan** | It goes on, though step 2 failed | Look at the plan again after surprises. [Planning and reasoning](04-planning-and-reasoning.md) |

## Tools

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Forty tools** | It picks the wrong one, and each call is expensive | Few tools per job, and load the rest when needed. [Tools and MCP](02-tools-and-mcp.md) |
| **"Error 400" as an answer** | It tries the same thing once more | Errors that say what to change. [Tool calling in depth](26-tool-calling-in-depth.md) |
| **A tool returns 50,000 rows** | The memory is full, and it forgets the task | Limit, summarize, and offer pages. [Tool calling in depth](26-tool-calling-in-depth.md) |
| **Two tools with nearly the same text** | A coin flip each time | Say in each description when *not* to use it. [Tool calling in depth](26-tool-calling-in-depth.md) |
| **A tool that can do anything** | "run_sql" deletes a table | Narrow tools, with rights of their own. [Tools and MCP](02-tools-and-mcp.md) |
| **Foreign MCP servers** | A description changes overnight, and with it the behavior | An approved list, with fixed versions. [MCP in depth](14-mcp-in-depth.md) |

## Memory and context

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Everything saved** | Old, wrong and trivial facts win the search | Save on purpose, with date and source. [Building agent memory](22-building-agent-memory.md) |
| **The summary loses a detail** | The allergy is gone after message 40 | Keep important facts as fields, outside the summary. [Building agent memory](22-building-agent-memory.md) |
| **Long chats get expensive** | Each message costs more than the one before | Shorten, cache, and start fresh. [Long chats and their cost](23-long-chats-and-their-cost.md) |
| **Another user's memory** | A stranger's address appears | The user's ID comes from the login, and never from the model. [Building agent memory](22-building-agent-memory.md) |

## Several agents

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Six agents for two steps** | Slow, expensive, and nobody knows who was wrong | One agent first. Split only for a reason. [Workflows and multi-agent systems](05-workflows-and-multi-agent.md) |
| **The context gets lost in the handover** | The second agent asks everything again | Hand over goal, facts, limits and what was tried. [Agents by role: router, planner, executor and the rest](27-agents-by-role.md) |
| **Two agents write the same file** | The last one wins | One writer, or separate places. [Workflows and multi-agent systems](05-workflows-and-multi-agent.md) |
| **A critic that never stops** | Round 9 of improvements | Two rounds, and "good enough" is an answer. [Agents by role: router, planner, executor and the rest](27-agents-by-role.md) |

## People and rights

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Approve, approve, approve** | People click without reading | Ask only for what matters, and show exactly what will happen. [Human in, on and out of the loop](10-human-in-the-loop.md) |
| **Approved one thing, did another** | The amount changed after the click | Tie the approval to the exact action. [Human in, on and out of the loop](10-human-in-the-loop.md) |
| **It uses the developer's rights** | It can read everything | Its own identity, with the rights of the person it works for. [Agent identity, registries and payments](18-agent-identity-registries-and-payments.md) |
| **Running work, new release** | Paused tasks wake up in a changed program | Keep versions until old tasks are finished. [Agent workflows as graphs](19-agent-workflows-as-graphs.md) |

## Choosing the design

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **An agent on rails** | Its traces show the same four steps in nearly every run | Write these steps as a workflow, and keep the agent for the rest. [Workflow, agent or agentic AI?](29-workflow-agent-or-agentic-ai.md) |
| **A workflow with 60 branches** | Each new exception breaks an old one | Let an agent take the exceptions, and keep the main path. [Workflow, agent or agentic AI?](29-workflow-agent-or-agentic-ai.md) |

## Before you move on, check

- [ ] Limits for steps, time and money are in code.
- [ ] Every action that writes can be repeated safely.
- [ ] We check results, and not the agent's report.
- [ ] Each tool says when not to use it, and what to do after an error.
- [ ] The user comes from the login.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
