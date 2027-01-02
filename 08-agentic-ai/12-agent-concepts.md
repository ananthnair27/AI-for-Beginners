# Agent concepts in one place

> **In one line:** A reference for the words people use when they talk about agents, grouped by what they're about.

You don't need to read this from top to bottom. Come back when a term puzzles you. Where there's a fuller lesson, the name links to it.

## The parts

| Concept | Plain meaning |
| --- | --- |
| [**Agent loop**](01-the-agent-loop.md) | Think, act, observe, repeat |
| [**Harness**](06-the-harness.md) | The code around the model: loop, tools, limits, memory |
| [**Tool**](02-tools-and-mcp.md) | Something the model can ask your code to do |
| [**MCP**](02-tools-and-mcp.md) | The common plug between agents and tools |
| [**Skill**](24-skills.md) | A folder of instructions loaded when needed |
| [**Hook**](25-coding-agents.md) | Code that runs at a fixed moment, and may refuse a step |
| [**Project instructions**](25-coding-agents.md) | A text file such as AGENTS.md that is read at the start of each session |
| [**Plan mode**](25-coding-agents.md) | The agent may read and plan, but not change anything yet |
| [**Tool choice**](26-tool-calling-in-depth.md) | The setting that says whether the model may, must or must not call a tool |
| [**Memory**](03-memory-and-context.md) | Short-term is the conversation. Long-term is stored and looked up |
| [**Context engineering**](03-memory-and-context.md) | Choosing what the model sees at each step |
| **Compaction** | Replacing old history with a summary when the context fills up |

## How it thinks and works together

| Concept | Plain meaning |
| --- | --- |
| [**ReAct**](01-the-agent-loop.md) | Mixing reasoning with actions |
| [**Plan and execute**](04-planning-and-reasoning.md) | Plan first, then do |
| [**Reflection**](04-planning-and-reasoning.md) | Checking its own work |
| [**Workflow**](05-workflows-and-multi-agent.md) | Steps fixed by a developer |
| [**Router**](27-agents-by-role.md) | Sends each request to the right handler |
| [**Planner and executor**](27-agents-by-role.md) | One writes the steps, and the other carries them out |
| [**Critic**](27-agents-by-role.md) | Compares a result with criteria, and says what is missing |
| [**Supervisor and subagents**](05-workflows-and-multi-agent.md) | One agent divides the work among others |
| **Handoff** | One agent passes the whole conversation to another, like a receptionist transferring your call |
| [**A2A**](15-a2a-in-depth.md) | A common language between agents |
| [**A2UI**](16-a2ui-and-ag-ui.md) | A way for agents to describe a screen, built from parts your app has |
| [**AG-UI**](16-a2ui-and-ag-ui.md) | A live line between an agent and the app that shows it |
| [**Agent graph**](19-agent-workflows-as-graphs.md) | Steps and arrows that say what may come next |
| [**Ambient agent**](13-types-of-agent.md) | Works in the background and starts on an event, such as a new email, instead of a chat message |
| [**Computer use**](13-types-of-agent.md) | Operating a screen, mouse and keyboard, like a person |

## Keeping it running

| Concept | Plain meaning |
| --- | --- |
| **State** | Everything needed to continue: history, results, where it is |
| **Checkpoint** | A saved copy of the state, like a saved game |
| [**Durable execution**](17-load-balancing-and-scaling-agents.md) | Continuing after a crash without repeating finished steps |
| **Idempotent action** | One that is safe to repeat. Sending "set the price to $5" twice is fine. "Add $5" twice isn't |
| **Session** | One user's ongoing work, kept apart from everyone else's |
| **Retry with backoff** | Trying again after longer and longer waits |
| **Fallback** | Plan B: another model or tool, a simpler answer, or a person |

## Keeping it safe

| Concept | Plain meaning |
| --- | --- |
| [**Guardrail**](../11-guardrails-and-security/03-layers-of-guardrails.md) | A check on what goes in or out |
| [**Prompt injection**](../11-guardrails-and-security/01-why-ai-needs-guardrails.md) | Text that tries to hijack the agent |
| **Least privilege** | Only the access the job needs |
| **Sandbox** | A closed-off space where mistakes can't spread |
| [**Agent identity**](18-agent-identity-registries-and-payments.md) | The agent has its own login, so you can limit it, see what *it* did, and switch it off |
| **Policy** | Rules enforced in code outside the model, such as "no refunds over $100" |
| [**Human in, on, out of the loop**](10-human-in-the-loop.md) | Who approves, watches or checks |
| **Kill switch** | Stops it at once |
| **Gateway** | One door that all model or tool calls pass through, for limits, logs and keys |

## Knowing if it's good

| Concept | Plain meaning |
| --- | --- |
| [**Trajectory**](../09-evaluation/04-testing-agents.md) | The full path of steps it took |
| [**Trace and span**](../10-production/03-monitoring-and-tracing.md) | The recording of a task, and one step in it |
| [**Task success**](../09-evaluation/04-testing-agents.md) | The goal was really met |
| [**Pass^k**](../09-evaluation/04-testing-agents.md) | It succeeds every time in k attempts |
| [**Cost per successful task**](../10-production/02-cost-control-and-budgets.md) | Total cost divided by the tasks that worked |
| [**Budget**](../10-production/02-cost-control-and-budgets.md) | The most a task may spend, enforced in code |

## Words that mislead

- **"Autonomous"** has degrees. Ask what it can do without asking.
- **"Agentic"** is often used for software with one model call in it.
- **"Multi-agent"** isn't better by itself. It's often slower and more expensive.
- **"The agent decided"** hides the people who chose its tools and limits.

## Before you let an agent loose

1. Is the goal clear, and can success be checked?
2. Does it have the fewest tools and permissions that work?
3. Is there a limit on steps, time and money?
4. Which actions need approval?
5. What happens when a tool fails, or nobody answers?
6. Can you replay what it did?
7. Who can stop it, and have they tried?

## Key points

- Most agent terms describe ordinary engineering: limits, saved work, permissions, records.
- If you can answer the seven questions, you know more than the vocabulary.

---

**Next:** [Types of agent](13-types-of-agent.md) · [Section overview](README.md) · [Home](../README.md)
