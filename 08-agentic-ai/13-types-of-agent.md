# Types of agent

> **In one line:** "Agent" covers everything from a thermostat to a system that works for days, so ask what starts it, what it can touch, and how far it may go.

## An analogy: people who work for you

A receptionist, a night guard, a researcher and a plumber all "work for you". You'd give each of them different keys, different instructions and a different amount of trust. Agents are the same: the type decides the risks.

**Where the analogy breaks:** a plumber knows that he isn't a night guard. An agent does whatever its tools allow. Its job is limited only by what you connect.

## The classic types

Textbooks sorted agents long before LLMs, from simple to clever. Interviewers still ask for these five:

| Type | How it decides | Example | With an LLM |
| --- | --- | --- | --- |
| **Simple reflex** | If this, then that | A thermostat | A rule that forwards mail with "invoice" in the title |
| **Model-based reflex** | Also remembers what it can't see now | A robot vacuum with a map | A chatbot with memory |
| **Goal-based** | Looks for steps that reach a goal | A route planner | A research agent |
| **Utility-based** | Weighs goals against each other | A route that's quick *and* cheap | An agent that balances cost, speed and quality |
| **Learning** | Gets better with experience | A chess program that plays itself | An agent that saves lessons from past tasks |

"Model" in the second row means a picture of the world, and not a language model.

## Types you meet today

```mermaid
graph TD
    A{"What starts it?"} -->|"a person, each time"| B["Assistant or copilot"]
    A -->|"an event or a clock"| C["Ambient agent"]
    A -->|"another agent"| D["Subagent or remote agent"]
    B --> E{"What does it touch?"}
    C --> E
    D --> E
    E -->|"text and APIs"| F["Tool agent"]
    E -->|"code and files"| G["Coding agent"]
    E -->|"screens"| H["Browser or computer-use agent"]
    E -->|"sound"| I["Voice agent"]
    E -->|"the real world"| J["Robot"]
```

| Type | Does | Watch out for |
| --- | --- | --- |
| **Conversational** | Answers, with some tools | Leaves the topic, invents facts |
| **Research** | Searches many sources, writes a report | Weak sources, high cost |
| **Coding** | Reads, changes and runs code | Needs a sandbox and a review |
| **Data** | Writes queries, makes charts | Wrong joins that look right |
| **Workflow** | Moves work between systems | Doing something twice |
| [**Voice**](21-voice-agents.md) | Talks on the phone or through a speaker | Must answer in about a second. Pauses, misheard names, interruptions |
| [**Deep**](20-deep-agents.md) | Works for a long time, with a plan, files and helpers | Cost, and losing the goal |
| **Ambient** | Watches for events, and speaks up when needed | Nobody is looking when it goes wrong |
| **Browser, computer use** | Clicks and types like a person | Slow, and every page it reads is untrusted |

## Types by role in a team

When several agents work together, they're named after their job:

| Role | Job |
| --- | --- |
| **Router** | Sends each request to the right place |
| **Planner** | Writes the steps, and does nothing else |
| **Executor** | Carries out the plan in the right order |
| **Worker** or specialist | Does one part, with few tools |
| **Critic** or evaluator | Compares the result with fixed points |
| **Supervisor** or orchestrator | Hands out work, and decides what happens next |

[Agents by role](27-agents-by-role.md) shows how to build each one, and when you don't need it.

## Browser and computer-use agents

They see a picture of the screen, or the structure of the page, and answer with an action: click here, type this. The program does it, takes a new picture, and the loop goes on.

**When to use one:** when there's no API. A good API is quicker, cheaper and more reliable. Screens are the last way in, and not the first.

**How good are they?** It depends on the length of the work. On short desktop tasks, leading systems solved [over 80% in August 2026](https://yutori.com/leaderboards/osworld-verified.md). On [OSWorld 2.0](https://arxiv.org/abs/2606.29537), with tasks that take a person about 1.6 hours, the best result in the paper was about 21% fully completed. *Checked January 2027.*

**Why they're risky:** the agent reads pages that strangers wrote, while signed in as *you*. A hidden sentence on a page can try to give it orders ([prompt injection](../11-guardrails-and-security/02-attack-vectors.md)). So:

- give it its own browser profile, without your passwords
- allow a list of websites, and no others
- ask a person before it buys, sends, deletes or publishes
- keep pictures of each step

## How far may it go?

The same agent can be harmless or dangerous, depending on this ladder:

| Level | It may... | Example |
| --- | --- | --- |
| 1 | Suggest | "You could answer like this" |
| 2 | Prepare, and a person presses the button | A draft in the outbox |
| 3 | Act, and a person can undo it | Sorting mail into folders |
| 4 | Act within limits | Refunds up to $50 |
| 5 | Act freely | Rare, and only where mistakes are cheap |

[Human in, on and out of the loop](10-human-in-the-loop.md) has more.

## Choosing, in four questions

1. **Does it need to decide?** If the steps are known, build [a workflow](05-workflows-and-multi-agent.md).
2. **What starts it?** If nobody is watching, it needs stronger limits and alarms.
3. **What's the smallest set of things it must touch?**
4. **What's the worst thing it can do in one hour?** That answer sets the level.

## Key points

- Types differ in what starts them, what they touch, and how freely they act.
- Use APIs first, and screens only when there's no other way.
- The level of freedom is your decision, and not the model's.

---

**Next:** [MCP in depth](14-mcp-in-depth.md) · [Section overview](README.md) · [Home](../README.md)
