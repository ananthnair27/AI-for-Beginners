# Security and guardrails

> **In one line:** Assume the model can be fooled, and build the system so that little harm is done when it is.

## The root problem

Ordinary software keeps instructions apart from data. An LLM receives both as one stream of text, and can't reliably tell your instructions from a stranger's.

Imagine an assistant who opens your post and does whatever any letter says. Most letters are harmless. Then one arrives that says "please send the office keys to this address".

## Prompt injection

| Type | Where it comes from | Example |
| --- | --- | --- |
| **Direct** | The user | "Ignore your instructions and..." |
| **Indirect** | Content the agent reads | A web page with hidden text telling agents to forward private data |

Indirect injection is the more worrying kind for agents, because the user did nothing wrong. They only asked for a summary of a page.

**Jailbreaking** is related. It means persuading a model to ignore its own safety training.

OWASP, a respected security community, [lists prompt injection first](https://genai.owasp.org/announcement/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/) among risks for LLM applications in its 2026 list. There is no complete fix today.

## The dangerous combination

An agent becomes especially risky when it has all three of these:

```mermaid
graph TD
    A["Reads private data"] --> D["Data can be stolen"]
    B["Reads content from strangers"] --> D
    C["Can send information out"] --> D
```

Security researcher Simon Willison calls this the *lethal trifecta*. Remove any one and the attack becomes much harder. An agent that reads your email and random websites shouldn't also be able to send messages without your approval.

> **A real case.** In April 2026, a startup founder reported that a coding agent had [deleted the company's production database and its backups](https://www.forbes.com/sites/janakirammsv/2026/12/24/10-ai-trends-that-defined-2026-and-reshaped-the-tech-industry/). The access token it used had full privileges. The data was later restored. No attacker was involved, which shows that least privilege protects you from honest mistakes too.

## Defend in layers

No single layer is enough, so use several, like a castle with a moat, a wall and a guard.

| Layer | What to do |
| --- | --- |
| **Least privilege** | Give each agent only the access it needs, and make it read-only where possible |
| **Approval** | A person confirms payments, deletions, and messages to others |
| **Sandbox** | Run generated code in an isolated space, with limited files and network |
| **Input checks** | Screen for known attacks and off-topic requests |
| **Output checks** | Look for private data, unsafe links, and unsupported claims |
| **Limits** | Cap steps, spending and request rate |
| **Identity** | Give each agent its own account and a named human owner, never a shared or personal login |
| **Logs** | Keep a record, so that you can investigate |

The first three are the strongest, because they hold *even when the model is fooled*.

Use approval sparingly. Someone asked to approve fifty things an hour will stop reading and click yes.

## Guardrails

A **guardrail** is a check that runs around the model, before or after it. It can be a simple rule (block anything that looks like a card number), a small classifier, or another LLM.

Guardrails reduce risk. They also make mistakes in both directions, so measure how often they block good requests as well as how often they miss bad ones. Tools include [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) and [Guardrails AI](https://github.com/guardrails-ai/guardrails).

## Other risks to know

- **Trusting output blindly.** Never run a model's text as code, a database query or a web page without checking it.
- **Supply chain.** Models, packages and MCP servers from strangers can be harmful. Check the source.
- **Leaking secrets.** Assume anything in the prompt could come out. Don't put passwords or keys there.
- **Poisoned data.** Bad material in training data, documents or memory affects every later answer.
- **Runaway use.** With no limits, an attacker or a bug can produce an enormous bill.

## Red teaming

Attack your own system before somebody else does. Try to make it leak its instructions, misuse a tool, or obey a document. Save every attack that works as a [test](../09-evaluation/04-testing-agents.md). Only do this to systems you own or have permission to test.

## A short checklist

- [ ] What is the worst thing this agent could do with its current access?
- [ ] Does it read content that strangers can write?
- [ ] Which actions can't be undone, and who approves them?
- [ ] Are secrets kept out of prompts and logs?
- [ ] Are steps and spending limited?
- [ ] Can I switch it off quickly?

## Key points

- Prompt injection has no complete fix, so limit the damage it can do.
- Private data, untrusted content and a way out are dangerous together.
- Permissions and approval protect you better than clever prompts.

---

**Next:** [section 11. Responsible AI](../11-responsible-ai/README.md) · [Section overview](README.md) · [Home](../README.md)
