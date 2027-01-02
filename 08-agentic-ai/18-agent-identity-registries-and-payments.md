# Agent identity, registries and payments

> **In one line:** As soon as agents act for people, you need to know which agent it is, for whom it acts, where it came from, and what it may spend.

## An analogy: a messenger with a letter

You send a messenger to collect a parcel. A good post office asks three things: *who are you, who sent you, and what exactly may you collect?* A letter that says "give this person anything" would be foolish. So would lending the messenger your passport.

**Where the analogy breaks:** a messenger can be recognized, and carries one letter. Software can be copied a thousand times in a second, with the letter in its pocket.

## Identity

### Three ways, and two of them are bad

| Way | Problem |
| --- | --- |
| **The agent uses the user's password or token** | It can do everything the user can, and the log says the *user* did it |
| **All agents share one powerful account** | Nobody can tell who did what, or for whom. And any user can get at everything |
| **Each agent has its own identity, and a small, short permission from the user** | Right, and more work |

### How it works

```mermaid
sequenceDiagram
    participant U as Ana
    participant A as Travel agent
    participant I as Login service
    participant C as Calendar
    U->>I: I allow the travel agent to read my calendar
    A->>I: I'm the travel agent, acting for Ana. I need the calendar
    I->>A: A token: Ana, via travel agent, read only, 10 minutes, calendar only
    A->>C: The token
    C->>C: Both names, right place, still valid?
    C->>A: The events
```

The standard for this swap is **OAuth token exchange**. In the token, `sub` is the person and `act` is the agent acting for them:

```json
{"sub": "ana", "act": {"sub": "travel-agent"}, "aud": "calendar", "scope": "events.read", "exp": 1799449200}
```

Three rules:

1. **A token is for one place** (`aud`). A server must refuse tokens made for others, and never pass one on.
2. **Power only shrinks on the way.** A subagent gets less than its parent, and never more.
3. **Ask again for big steps.** A yes from this morning isn't a yes for a payment this evening.

An agent that works for nobody in particular, such as a nightly report, gets an identity of its own, like any other service.

This is from the Agentic AI Foundation's text on [agent identity and delegated access](https://aaif.io/blog/agent-identity-and-delegated-access-in-mcp-systems). Several further standards are still drafts. *Checked January 2027.*

## Registries: which agents exist?

Ask a large company how many agents it runs, and nobody knows. A **registry** is the list. For each agent or MCP server:

| Entry | Why |
| --- | --- |
| Name, version, **owner** | Somebody to call at night |
| What it can do and touch | To judge the risk |
| Who may use it | Access |
| Checked when, and by whom | Trust |
| End date | Forgotten agents are open doors |

There's a public [MCP Registry](https://modelcontextprotocol.io/registry/about.md), in preview when we looked. It checks that the publisher owns the name. It does *not* check the code, and it's not for private servers. So companies run their own list, and the tool gateway allows only what's on it.

Agents can describe themselves for a registry with an [agent card](28-agent-cards.md). Who owns an agent, and what it may do, has to come from you and not from its card.

## Payments

Paying online was built for a person who clicks. If an agent pays, new questions come up: did the person really want *this*? Did the agent buy the right thing? Who pays if not?

| Protocol | Idea | Status |
| --- | --- | --- |
| **AP2** (Agent Payments Protocol) | Signed **mandates**: proof of what the person allowed | Google [gave it to the FIDO Alliance](https://fidoalliance.org/building-the-trust-layer-for-agentic-payments-with-ap2-and-verifiable-intent/) in 2026 |
| **x402** | A website answers "402, payment required", the agent pays a small amount and asks again | Started by Coinbase, now a [foundation at the Linux Foundation](https://www.infoworld.com/article/4198170/new-linux-foundation-project-aims-to-make-payments-native-to-ai-workflows.html) |
| **ACP**, **UCP** | How an agent fills a cart and checks out at a shop | From OpenAI and Stripe, and from Google and partners |

**Mandates** are the idea worth remembering. "Running shoes, size 42, at most $120, this week" is signed by the person. It's an *open* mandate. When the agent has found a pair, a *closed* one names the exact cart and price. Later, everyone can prove what was allowed and what was bought.

> **Changing quickly.** Nobody knows yet which of these will win. Learn the questions they answer, and not their details. *Checked January 2027.*

### If your agent spends money

- A hard limit per purchase, per day and per shop, **outside** the model
- A virtual card with its own limit, never the real card number in a prompt
- A person approves above a small amount
- The same order can't be paid twice
- A receipt and a trace for each purchase

Who decides what an agent may do, and who answers for it: [Governing agents](../13-responsible-ai/06-governing-agents.md).

## Key points

- Each agent has its own identity, and a small, short permission from the person it acts for.
- If it isn't in the registry with an owner, it shouldn't be running.
- Spending limits belong in code, and proof of what the person wanted belongs in the record.

---

**Next:** [Agent workflows as graphs](19-agent-workflows-as-graphs.md) · [Section overview](README.md) · [Home](../README.md)
