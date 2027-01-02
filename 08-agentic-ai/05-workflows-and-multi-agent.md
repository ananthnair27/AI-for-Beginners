# Workflows and multi-agent systems

> **In one line:** Fix the steps yourself when you can, let one agent decide when you can't, and use several agents only when one isn't enough.

## Workflows: you decide the steps

Many systems sold as "agents" are workflows, and that is often the better design. They're predictable, cheaper, and easier to test.

| Pattern | How it works | Example |
| --- | --- | --- |
| **Chain** | Each step feeds the next | Outline, then draft, then translate |
| **Routing** | Sort the request, then send it to the right handler | Billing question or technical question |
| **Parallel** | Run parts at the same time, then combine | Check a contract for five kinds of risk |
| **Orchestrator and workers** | One model splits up the job and hands out the parts | Changing many files in a codebase |
| **Evaluator and optimizer** | One writes, another criticizes, repeat | Polishing a translation |

These five names come from Anthropic's article [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), which is well worth reading.

## Multi-agent systems: a team

One agent doing everything ends up with a long list of tools and a cluttered context. Splitting the work gives each agent a narrow job and a clean desk.

### Ways to organize the team

```mermaid
graph TD
    subgraph B["Handoff"]
        H1["Reception"] --> H2["Billing"]
        H1 --> H3["Technical"]
    end
    subgraph A["Supervisor"]
        S["Manager"] --> W1["Researcher"]
        S --> W2["Writer"]
        S --> W3["Reviewer"]
    end
```

- **Supervisor:** a manager agent hands out tasks and combines the results. This is the most common design, and the easiest to follow.
- **Handoff:** one agent passes the whole conversation to a specialist, as a receptionist transfers a call.
- **Pipeline:** each agent finishes its part and passes it on, as on an assembly line.
- **Peer to peer:** agents talk to each other freely. It is flexible, and hard to control and debug.

How to build a router, planner, worker, critic and supervisor: [Agents by role](27-agents-by-role.md).

### What it costs

Everything that makes human teams difficult applies here too:

- **Cost:** every agent reads and writes its own tokens, so the total can be many times that of one agent.
- **Lost information:** each handoff is a chance to drop a detail, like the children's game of whispering a message around a circle.
- **Conflicts:** two agents editing the same file will undo each other's work.
- **Debugging:** you have to work out which agent went wrong.

### When it's worth it

- The parts really are independent, such as researching five companies at once.
- The job needs very different tools or permissions.
- You want a fresh pair of eyes, such as a reviewer who didn't write the code.

If the steps depend closely on each other, one agent usually does better.

## Talking to other people's agents: A2A

Inside one system, agents can simply call each other. Across companies they need a common language. **Agent2Agent (A2A)**, started by Google in 2025, provides one. An agent publishes an **agent card** that says what it can do, and others can find it and send it tasks.

| | MCP | A2A |
| --- | --- | --- |
| Connects | An agent to tools and data | An agent to another agent |
| Like... | Giving a worker a toolbox | Hiring another firm |

They work together: a travel agent could use A2A to ask an airline's agent for options, and that agent might use MCP to reach its own database.

> A2A reached [version 1.0 in 2026 and joined the Agentic AI Foundation](https://aaif.io/blog/a2a-joins-aaif) in August 2026, the same home as MCP. *Checked January 2027.*

[A2A in depth](15-a2a-in-depth.md) shows a card, a task, and two agents that really talk.

## Deciding

```mermaid
graph TD
    A{"Does one prompt do the job?"} -->|Yes| B["Use one prompt"]
    A -->|No| C{"Are the steps known in advance?"}
    C -->|Yes| D["Build a workflow"]
    C -->|No| E{"Can one agent handle it?"}
    E -->|Yes| F["Use one agent"]
    E -->|"No, or the parts are independent"| G["Use several agents"]
```

[One picture](../01-the-big-picture/09-from-software-to-agent-teams.md) shows the way from ordinary software to a team of agents.

The longer version, with costs: [Workflow, agent or agentic AI?](29-workflow-agent-or-agentic-ai.md)

## Key points

- Workflows are underrated.
- Add agents for independence or specialization, not for show.
- MCP connects agents to tools, and A2A connects agents to agents.

---

**Next:** [What people mean by "harness"](06-the-harness.md) · [Section overview](README.md) · [Home](../README.md)
