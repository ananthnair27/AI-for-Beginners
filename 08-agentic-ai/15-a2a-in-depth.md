# A2A in depth

> **In one line:** A2A lets an agent find another agent, give it a task, and follow that task until it's done, without seeing how the other one works inside.

## An analogy: hiring a contractor

You find a business card, describe the job, and get a job number. Later the contractor calls with a question, and in the end you receive the result. You never see their workshop, and you don't tell them which hammer to use.

**Where the analogy breaks:** you can visit a contractor's office. With an agent, all you have is the card, and anyone can print a card.

## The four things to know

| Word | Meaning | In the analogy |
| --- | --- | --- |
| **Agent card** | A file that says who the agent is, what it can do and where to reach it | The business card |
| **Task** | One piece of work, with a number and a state | The job number |
| **Message** | One turn in the conversation about it | A phone call |
| **Artifact** | The result: text, a file or data | The finished shelf |

## The card

It's at a fixed address, `https://their-domain/.well-known/agent-card.json`:

```json
{
  "name": "Sea View Hotel",
  "description": "Finds and holds rooms at the Sea View Hotel.",
  "version": "1.0.0",
  "supportedInterfaces": [
    {"url": "https://hotel.example/rpc", "protocolBinding": "JSONRPC", "protocolVersion": "1.0"}
  ],
  "capabilities": {"streaming": true},
  "defaultInputModes": ["text/plain"],
  "defaultOutputModes": ["text/plain"],
  "skills": [
    {"id": "hold-room", "name": "Hold a room", "tags": ["hotel", "booking"],
     "description": "Holds a room for 24 hours. Needs the number of nights."}
  ]
}
```

Every field, logins, signatures, caching and publishing: [Agent cards in depth](28-agent-cards.md).

## The life of a task

```mermaid
graph TD
    S["Submitted"] --> W["Working"]
    S --> R["Rejected"]
    W -->|"needs an answer"| I["Input required"]
    W -->|"needs permission"| H["Auth required"]
    I -.-> W
    H -.-> W
    W --> C["Completed"]
    W --> F["Failed"]
    W --> X["Canceled"]
```

A dotted arrow means: as soon as the answer or the permission arrives, work goes on.

A finished task stays finished. If you want a change, you start a new one in the same conversation (`contextId`).

## Three ways to follow it

| Way | How | Good for |
| --- | --- | --- |
| **Ask again** (polling) | "How is task 7?" | Simple cases. Works everywhere |
| **Streaming** | Updates arrive over an open connection | Seconds to minutes, with somebody watching |
| **Push** | The agent calls *your* address when something happens | Hours and days |

A push can arrive twice, so handling it twice must do no harm.

## See it run

[labs/agent-protocols/a2a_travel.py](../labs/agent-protocols/a2a_travel.py) starts a hotel's agent and a traveler's agent, with the official SDK:

```text
found: Sea View Hotel, which can: ['Hold a room']

traveler: A room, please
  state: TASK_STATE_WORKING
  state: TASK_STATE_INPUT_REQUIRED
  hotel: For how many nights?

traveler: 3 nights
  state: TASK_STATE_WORKING
  result: Room 12, held for 3 nights.
  state: TASK_STATE_COMPLETED
```

## MCP or A2A?

| | MCP | A2A |
| --- | --- | --- |
| **You ask for** | One exact action | A goal |
| **The other side** | Does what it's told | Thinks, asks back, may refuse |
| **Takes** | Usually seconds | Seconds to days |
| **You know** | The exact inputs and outputs | What it's good at |

You *can* wrap an agent as an MCP tool, and for short jobs inside one company that's often the simplest way.

**When A2A is overkill:** if all agents are yours and run in one program, let them call each other as functions. A2A pays off between teams, companies or frameworks that can't share code.

## Trust

- **A card is a claim.** Cards can be **signed**, which proves that nobody changed them. Whether you trust the signer is still up to you.
- **A card's text goes to your model.** Treat it like any text from a stranger.
- **Everything that comes back is untrusted,** including artifacts.
- **A task number isn't a password.** Check on each request that this caller may see this task.
- **Don't say "that task belongs to somebody else".** Say "not found", or strangers can find out which numbers exist.

> **Changing quickly.** Version 1.0 renamed many things, so examples for 0.3 don't work without changes. This lesson follows the official [guide, part 1](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients) and [part 2](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-2-migration-security-and-production). *Checked January 2027.*

## Key points

- Card, task, message, artifact: these four words are most of A2A.
- A task can wait for an answer or a permission, and continue later.
- A signed card proves who signed it, and not that they're honest.

---

**Next:** [A2UI and AG-UI: agents that show screens](16-a2ui-and-ag-ui.md) · [Section overview](README.md) · [Home](../README.md)
