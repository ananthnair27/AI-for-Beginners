# Tools and MCP

> **In one line:** Tools let a model affect the world, and MCP is a shared standard for plugging them in.

## What a tool is

A tool is a function you make available to the model. You describe it in words and list its inputs:

```json
{
  "name": "get_weather",
  "description": "Get today's forecast for one city. Use it when the user asks about current weather.",
  "input_schema": {
    "type": "object",
    "properties": {
      "city": { "type": "string", "description": "City name, for example Nairobi" }
    },
    "required": ["city"]
  }
}
```

(Providers differ slightly in the exact field names.)

## Who does what

The most important point in this lesson: **the model never runs anything.** It asks, and your code decides.

```mermaid
sequenceDiagram
    participant U as User
    participant A as Your code
    participant M as Model
    participant T as Weather service
    U->>A: Do I need an umbrella in Nairobi?
    A->>M: The question and the list of tools
    M->>A: Please call get_weather with city Nairobi
    A->>A: Check that this is allowed
    A->>T: Request the forecast
    T->>A: 80% chance of rain
    A->>M: Here is the result
    M->>A: Yes, take one. Rain is likely.
    A->>U: Yes, take one. Rain is likely.
```

It's like a surgeon asking for a scalpel. The surgeon names the instrument, and a nurse checks it and hands it over. Your code is the nurse, and it can refuse.

## Designing good tools

A model knows only what the description tells it. Write it as you would for a new colleague.

| Do | Avoid |
| --- | --- |
| Clear names: `search_orders` | Vague names: `do_stuff` |
| Say when to use it, and when not to | One line that repeats the name |
| A few focused tools | Dozens that overlap |
| Short results with the useful fields | Thousands of lines of raw data, which fill up the context |
| Errors that say how to fix the problem: "unknown city, use the full name" | `Error 500` |
| Read-only tools kept apart from tools that change things | One tool that can do anything |

Check every input in your code. The model can send a badly formed or even dangerous value.

## MCP: one plug for everything

Before phone chargers were standardized, every brand needed its own cable. AI apps had the same problem. Connecting 5 apps to 10 services meant up to 50 separate integrations.

The **Model Context Protocol (MCP)**, released by Anthropic in November 2024, is the common plug. Each app supports MCP once, each service offers one MCP server, and 50 integrations become 15.

```mermaid
graph LR
    subgraph H["AI app, the host"]
        C1["MCP client"]
        C2["MCP client"]
    end
    C1 --> S1["Files server"]
    C2 --> S2["Calendar server"]
```

A server can offer three main things:

- **Tools:** actions the model can choose to take
- **Resources:** data the app can read, such as a file
- **Prompts:** ready-made templates a user can pick

MCP moved to the [Agentic AI Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation), part of the Linux Foundation, in December 2025, so no single company owns it.

> **Changing quickly.** The [2026-07-28 version](https://aaif.io/blog/mcp-2026-changes-the-rules) made MCP stateless, which means each request stands alone with no session to keep open. Older tutorials that begin with an "initialize" handshake describe earlier versions. *Checked January 2027.*

**MCP doesn't make a server trustworthy.** Installing one is like installing any other software. It can see what you send it, and its tool descriptions go into your model's context. Use sources you trust and give each server the least access it needs.

## MCP or a plain API?

If you have one app and one service, calling the API directly is simpler. MCP pays off when several apps should share the same tools, or when you want to use servers that others have built.

## Skills

Another building block is the **skill**: a folder of written instructions, sometimes with scripts, that an agent loads only when a task calls for it. A tool gives an agent a new *ability*. A skill gives it *know-how*, such as how your team writes release notes. [Skills: know-how on demand](24-skills.md) shows what is inside and how to write one.

[MCP in depth](14-mcp-in-depth.md) shows the messages, a working server, and how to run one safely.

Forcing a call, several calls at once, and good errors: [Tool calling in depth](26-tool-calling-in-depth.md).

## Key points

- The model requests, and your code runs.
- Good descriptions and short results matter more than having many tools.
- MCP standardizes the connection, not the trust.

---

**Next:** [Memory and context](03-memory-and-context.md) · [Section overview](README.md) · [Home](../README.md)
