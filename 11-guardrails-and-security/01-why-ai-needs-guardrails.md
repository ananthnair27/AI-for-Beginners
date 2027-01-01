# Why AI needs guardrails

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

## Two kinds of protection

Everything in this section falls into one of two groups:

| | Persuading the model | Limiting the system |
| --- | --- | --- |
| **How** | Training, system prompt, filters, classifiers | Permissions, rules in code, approval, sandboxes, spending limits |
| **Nature** | Works most of the time | Works every time, for what it covers |
| **After the model is fooled** | May fail | Still holds |
| **Like** | A sign that says "staff only" | A locked door |

You need both. The sign handles the many people who mean no harm. The lock handles the few who do. The common mistake is to have ten signs and no lock.

**The test to remember:** *assume the model does exactly what an attacker wants. What happens next?* If the answer is "nothing much", you have real protection.

## Safety and security are different

| | Question | Example |
| --- | --- | --- |
| **Safety** | Could it cause harm in normal use? | Bad medical advice to an honest question |
| **Security** | Could someone make it misbehave on purpose? | A hidden instruction in an email |
| **Reliability** | Does it do its job? | Answers off topic, or makes things up |

**Guardrails** serve all three. A guardrail is any check or limit around the model: a simple rule, a small classifier, another LLM, or a hard limit in code.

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

**Next:** [Attack vectors](02-attack-vectors.md) · [Section overview](README.md) · [Home](../README.md)
