# Guardrails for agents

> **In one line:** For a chatbot, you check the words. For an agent, you check the actions, and you do it in code.

## An analogy: a company credit card

You give a new employee a company card. You don't just say "please spend wisely". The card has a limit, works only in certain shops, shows every purchase to accounting, and can be canceled in seconds. You trust the person *and* you limit the card.

**Where the analogy breaks:** an employee can't be taken over by a sentence in an email. An agent can, so the limits matter even more.

## The Rule of Two

The [first lesson](01-why-ai-needs-guardrails.md) showed the dangerous combination. Meta turned a similar idea into [a rule for designers](https://simonwillison.net/2025/Nov/2/new-prompt-injection-papers/). In one session, an agent should have **at most two** of these:

- **A.** It reads content that strangers can write.
- **B.** It can reach private data or sensitive systems.
- **C.** It can change things, or send information out.

| Agent | A | B | C | Verdict |
| --- | --- | --- | --- | --- |
| Summarizes public web pages for you | Yes | No | No | Fine |
| Answers staff questions from internal documents | No | Yes | No | Fine, if strangers can't write those documents |
| Reads incoming email *and* your files *and* sends replies | Yes | Yes | Yes | Needs a person to approve, or a split into separate agents |

Two out of three means lower risk, and not zero risk.

## Check every tool call

Between "the model wants to" and "it happens", put a gate. It's ordinary code:

```python
def gate(user, tool, args, run):
    if tool not in ALLOWED_TOOLS[run.task]:
        return "deny", "this task doesn't use that tool"
    if not user_may(user, tool, args):                 # the USER's rights
        return "deny", "the user has no access"
    if run.read_untrusted and tool in SENDS_DATA_OUT:
        return "ask", "has read outside content, so a person decides"
    if tool == "refund" and args["amount"] > 100:
        return "ask", "over the limit"
    if run.calls >= 25 or run.spent >= 2.00:
        return "deny", "budget used up"
    return "allow", ""
```

Each line answers one question:

| Question | Name for it |
| --- | --- |
| Is the tool needed for this task? | Least privilege |
| Could *this user* do it themselves? | No confused deputy |
| Has it read anything untrusted in this session? | **Taint tracking** |
| Is the amount or the target reasonable? | Policy |
| Is there budget left? | Limits |

Taint tracking is the clever one. Before the agent opens a stranger's email, it may send messages. Afterward, it has to ask.

The same gate as a picture:

```mermaid
graph TD
    A["The model asks for a tool"] --> B{"Allowed for this task?"}
    B -->|No| X["Deny, and tell the model why"]
    B -->|Yes| C{"May this user do it?"}
    C -->|No| X
    C -->|Yes| D{"Read strangers' content, and sends data out?"}
    D -->|Yes| H["Ask a person"]
    D -->|No| E{"Over a limit?"}
    E -->|Yes| H
    E -->|No| F["Run it, and record it"]
    H -->|approved| F
    H -->|refused| X
```

## Designing safer tools

| Instead of | Offer |
| --- | --- |
| `run_sql(query)` | `get_order(order_id)` |
| `send_email(to, body)` | `reply_to_customer(ticket_id, body)`, where the address comes from your system |
| `delete(path)` | `move_to_trash(path)`, undoable for 30 days |
| One login for everything | A short-lived token for this user and this task |
| `do_it()` | `preview()` and then `confirm(preview_id)` |

The best guardrail is a tool that can't do the bad thing.

## Designs that resist injection

Filters try to *spot* attacks. These designs make them matter less. Researchers from several organizations [described six](https://simonwillison.net/2025/Jun/13/prompt-injection-design-patterns/):

| Pattern | Idea | Example |
| --- | --- | --- |
| **Action selector** | The model only picks from a fixed menu, and never sees the results | A bot with five buttons |
| **Plan, then execute** | The plan is fixed before reading anything untrusted | "Read calendar, then email Sam": a calendar entry can't add a step |
| **Map-reduce** | Each document is read by a separate helper that may return only a simple value | "Is this an invoice? Yes or no" |
| **Dual LLM** | One model has tools and never sees untrusted text. Another reads it and has no tools | The first says "send `$summary` to Dana" without reading `$summary` |
| **Code, then execute** | The model writes a program, and the system tracks where each value came from | Data from an email can't become an address |
| **Context minimization** | Remove what's no longer needed | The user's wording is dropped before the final answer |

They all give up some flexibility for safety. Notice that in "plan, then execute", an attacker can't change *which* steps happen, but can still change the *content*, such as the text of the email to Sam.

## Running code

An agent that writes and runs code needs a **sandbox**:

- A fresh, separate space for each session, thrown away afterward
- No network, or a short list of allowed sites
- No secrets inside. Fetch what's needed from outside
- Limits on time, memory and disk
- For code you don't trust, stronger walls than an ordinary container, such as a micro virtual machine

## MCP servers and other people's tools

- **Keep a list of approved servers**, and a person who owns it.
- **Pin the version.** Compare the tool descriptions with the ones you approved, and ask again if they change. That defeats the rug pull.
- **Read the descriptions yourself**, including hidden text. The model will.
- **One narrow token per server**, and never your personal all-access key.
- **Don't mix** trusted internal servers and unknown ones in the same session.
- **Treat results as untrusted**, even from a server you trust, because it may pass on a stranger's text.

## Memory

- Record where each memory came from, and when.
- Don't save instructions found in outside content as if they were the user's wishes.
- Keep each user's memory apart.
- Let people see and delete what's stored.
- Let old memories expire.

## Several agents

- A message from another agent is *data*, and not an order.
- Each agent has its own identity and its own limits.
- The whole team shares one budget and one stop button.
- A helper must not have more rights than the one who asked it.

## When something goes wrong

Have these ready, and try them once a month:

1. **Stop** one session, one agent, or all of them.
2. **Take away** its keys.
3. **Undo** its recent actions, using the log.
4. **Replay** the trace to see what happened.
5. **Turn the case into a test.**

## Key points

- Check actions in code, with the user's rights and not the agent's.
- Strangers' content, private data, a way out: at most two without a person.
- Build tools that can't do the worst thing.

---

**Next:** [Red teaming](07-red-teaming.md) · [Section overview](README.md) · [Home](../README.md)
