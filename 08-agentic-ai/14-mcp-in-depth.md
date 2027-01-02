# MCP in depth

> **In one line:** MCP is a small set of messages over HTTP or a local pipe, and since July 2026 each message stands alone, which makes servers easy to run and to scale.

[Tools and MCP](02-tools-and-mcp.md) explained why MCP exists. This lesson opens the box.

## An analogy: a counter with forms

The old MCP was a phone call. You said hello, agreed on a language, and had to stay on the line with the *same* clerk. The new one is a counter with forms. Each form has your name, your language and your request on it, so *any* clerk can take it.

**Where the analogy breaks:** a clerk may remember your face. A stateless server doesn't, so whatever must be remembered has to be on the form.

## The parts

| Part | What it is | Example |
| --- | --- | --- |
| **Host** | The app the person uses | A chat app, a code editor |
| **Client** | The piece in the host that talks to *one* server | One for files, one for the calendar |
| **Server** | Offers tools, resources and prompts | Your company's order system |
| **Transport** | How messages travel | **stdio**: a program on the same computer. **Streamable HTTP**: over the network |

## What a server offers

| Offer | Who decides to use it | Example |
| --- | --- | --- |
| **Tool** | The model | `refund(order_id)` |
| **Resource** | The app | The file `policy.md` |
| **Prompt** | The person | A menu entry "Review this contract" |

A server can also **ask back**. This is called *elicitation*: "Refund $900? Please confirm." The app shows the question to the person, and not to the model.

## One message

This is a complete request. Nothing has to come before it:

```text
POST /mcp
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/call
Mcp-Name: find_order

{"jsonrpc": "2.0", "id": 1, "method": "tools/call",
 "params": {"name": "find_order", "arguments": {"order_id": "A17"},
            "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28",
                      "io.modelcontextprotocol/clientInfo": {"name": "by-hand", "version": "1"},
                      "io.modelcontextprotocol/clientCapabilities": {}}}}
```

The two headers `Mcp-Method` and `Mcp-Name` repeat what's in the body. That lets a gateway sort, limit and log requests without opening them.

## When the server needs an answer

Without a phone line, how does a server ask a question in the middle of a job? It answers "I need more", and the client sends the request *again*, with the reply attached:

```mermaid
sequenceDiagram
    participant C as Client
    participant A as Server copy 1
    participant B as Server copy 2
    participant P as Person
    C->>A: refund B20
    A->>C: input_required: "Refund $900?" and a sealed note
    C->>P: Shows the question
    P->>C: Yes
    C->>B: refund B20, the answer, and the note
    B->>C: complete: Refunded $900
```

Another copy of the server can finish the job, because everything it needs comes with the request. The "sealed note" (`requestState`) comes back through the client's hands, so the server must protect it against changes.

## What changed in version 2026-07-28

| Before | Now |
| --- | --- |
| Greeting first (`initialize`) | No greeting. Each request says its version |
| Session number, same server each time | No sessions. Any copy can answer |
| Server sends questions whenever it likes | The server answers `input_required` |
| No rule on how long a tool list stays valid | Lists say how long they may be kept (`ttlMs`) |
| Long jobs were an experiment in the core | **Tasks** is an official extension: get a ticket, ask later |
| | **MCP Apps** is an extension for [showing small screens](16-a2ui-and-ag-ui.md) |
| Roots, sampling and logging | Still work, and shouldn't be used in new servers |

Need memory between calls? The server hands out a number, such as `cart_id`, and the model passes it back as an ordinary input.

> **Changing quickly.** From the [official list of changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md). Older servers still speak older versions, and good clients handle both. *Checked January 2027.*

## Write one

[labs/agent-protocols/mcp_shop.py](../labs/agent-protocols/mcp_shop.py) has a server and a client that really talk over HTTP. The heart of the server:

```python
shop = MCPServer("shop")

@shop.tool(annotations=ToolAnnotations(read_only_hint=True))
def find_order(order_id: str) -> dict:
    """Look up one order by its number, for example A17. Changes nothing."""
    if order_id not in ORDERS:
        raise ToolError(f"no order {order_id}. Numbers look like A17")
    return ORDERS[order_id]
```

Part of what it prints:

```text
refund(A17)
  Refunded $40.
refund(B20)
  the server asks: Refund $900 for order B20?  the person says: no
  Not refunded. The person said no.
find_order(Z99)
  error: Error executing tool find_order: no order Z99. Numbers look like A17
```

Note `ToolError`. With an ordinary Python error, this SDK hides the text, so that no secrets leak, and then the model can't learn what it did wrong.

## Running servers safely

| Danger | What to do |
| --- | --- |
| **A bad server.** It sees what you send | Allow a list of approved servers, and pin their versions |
| **Poisoned descriptions.** Instructions hidden in a tool's text | Read them. Ask again when they change |
| **A stolen token** | Tokens made for *this* server only. Never [pass a user's token on](18-agent-identity-registries-and-payments.md) |
| **Too much power** | Read-only by default, and questions before anything that can't be undone |
| **A hint is only a hint.** "Read only" is the server's own claim | Enforce rights in the system behind it |
| **Too many tools** in the context | Connect only what the task needs |

## Tool, MCP server or skill?

| | Gives the agent | Use when |
| --- | --- | --- |
| **Plain tool** | An ability, in one app | Only this app needs it |
| **MCP server** | An ability, for many apps | Several apps share it, or others should use it |
| **[Skill](https://agentskills.io/home)** | Know-how, as a folder with a `SKILL.md` | The agent *can* do it, and doesn't know how *you* want it |

A skill loads in three steps, to keep the context small: first only its name and description, then the instructions if the task fits, and then extra files if needed. A skill can contain programs, so treat one from the internet like any other software.

## Key points

- Each request stands alone, so any copy of the server can answer it.
- A server asks back by answering "input required", and the client tries again with the reply.
- MCP gives the plug. Which servers you trust, and what they may do, stays your decision.

---

**Next:** [A2A in depth](15-a2a-in-depth.md) · [Section overview](README.md) · [Home](../README.md)
