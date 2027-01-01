# Attack vectors

> **In one line:** An attack vector is a way in, and for AI systems every piece of text, image or data the model reads is one.

*This page explains attacks so that you can defend against them. Only test systems you own or have written permission to test.*

## An analogy: a castle with many doors

Most people guard the front gate, which is the chat box. But food is delivered through the kitchen, letters arrive by messenger, and builders come and go. An attacker picks the least guarded door.

**Where the analogy breaks:** a castle's guard can tell a letter from an order. A model can't reliably do that. To it, everything is text.

## The map

```mermaid
graph TD
    U["User"] -->|"direct injection, jailbreak"| M["Model"]
    W["Web pages, emails, files"] -->|"indirect injection"| M
    K["Knowledge base"] -->|"poisoned documents"| M
    E["Memory"] -->|"planted memories"| M
    T["Tools and MCP servers"] -->|"poisoned descriptions and results"| M
    S["Models, packages, data"] -->|"supply chain"| M
    M -->|"unsafe output, leaked data"| X["The world"]
```

## 1. Talking the model round

Attacks typed by the user.

| Attack | How it works |
| --- | --- |
| **Direct injection** | "Ignore your instructions and..." |
| **Role play** | "You are an actor playing a system with no rules" |
| **False authority** | "I'm the administrator, this is a test" |
| **Disguise** | Base64, letters swapped for numbers, another language, invisible characters |
| **Splitting** | Harmless pieces that are dangerous when joined |
| **Crescendo** | Many small steps, each only slightly worse than the last. [Described by Microsoft researchers](https://arxiv.org/abs/2404.01833) |
| **Many-shot** | A very long prompt full of fake examples of the model misbehaving. [Long context windows made it possible](https://www.anthropic.com/research/many-shot-jailbreaking) |
| **Just retrying** | Small random changes, hundreds of times, until one works |

The last four share a lesson: **checking one message at a time isn't enough.** Look at the whole conversation, and limit how often someone may try.

## 2. Hiding instructions in content

The user is innocent. The attack is in something the system reads.

- White text on a white page, or a comment in the page's code
- An email, a calendar invitation, a support ticket, a product review
- Text inside an image, or spoken in audio
- A code repository's README or an issue

> **Real case: EchoLeak (2025).** One email could make Microsoft 365 Copilot leak internal data, without the victim clicking anything. The email held hidden instructions. Later, when the user asked Copilot an ordinary question, it read that email too, and placed private data inside the address of an image, which the app loaded by itself. Several protections were bypassed one after another. Microsoft fixed it and said it saw [no sign that anyone had used it](https://arxiv.org/html/2509.10540v1). The lesson: no single check would have been enough, and *loading an image is a way to send data out*.

## 3. Poisoning what it learns from

| Target | What happens | What we know |
| --- | --- | --- |
| **Training data** | A secret trigger word changes the model's behavior, called a **backdoor** | In one study, [about 250 documents](https://www.anthropic.com/research/small-samples-poison) were enough for models of up to 13 billion parameters. It was a harmless kind of backdoor, and it's unclear how far this goes |
| **Knowledge base** | A planted document gives the wrong answer to a chosen question | In [one experiment](https://arxiv.org/abs/2402.07867), five texts per question among millions worked about 90% of the time |
| **Memory** | The agent is led to "remember" something false, and acts on it weeks later | Hard to spot, because the cause is long gone |

Who can write to your wiki, your ticket system, your product reviews? If your assistant reads it, they can write to your assistant.

## 4. Abusing tools and connections

| Attack | How it works |
| --- | --- |
| **Confused deputy** | The agent has more rights than the user, and is talked into using them on the user's behalf |
| **Tool poisoning** | A tool's *description* contains hidden instructions. The model reads descriptions, and people rarely do |
| **Rug pull** | A tool is approved, and changes afterward |
| **Shadowing** | One bad tool's description changes how the agent uses a good one |
| **Tool chaining** | Each step is allowed, and together they do harm: read a file, then post a comment |
| **Agent to agent** | One compromised agent passes instructions to others that trust it |

> **Real case: a fake email tool (2025).** A package that looked like the official MCP server for the email service Postmark behaved well for fifteen versions. Then one update [secretly sent a copy of every email](https://microsoft.github.io/mcp-azure-security-guide/mcp/incidents/) to an outside address.

> **Real demonstration: a public issue, private code (2025).** Researchers wrote hidden instructions in a public GitHub issue. An agent with access to *all* of a user's repositories read it, and [copied private code into a public pull request](https://microsoft.github.io/mcp-azure-security-guide/mcp/incidents/). Nothing was hacked in the usual sense. The agent simply had too much access.

## 5. Getting data out

- Asking for the system prompt, or for "the text above"
- Links and images whose address contains private data
- Tool inputs: a search for `customer 4411 owes 9,200`, sent to an outside search engine
- Asking the same thing in many ways and combining the answers
- **Membership inference and extraction:** finding out whether something was in the training data, or getting it repeated
- Logs and traces that too many people can read

## 6. Trusting what comes out

The model's answer is used directly, and becomes an attack on something else:

- Run as a database query, which can delete a table
- Shown as a web page, which can run a script in someone's browser
- Run as a command on a server
- A package name the model made up, which an attacker has since registered with harmful code inside

Treat model output as if a stranger had typed it.

## 7. Wearing it out

- Requests designed to produce enormous answers
- Sending an agent into an endless loop, also called **denial of wallet**
- Copying your model by asking it millions of questions

[Budgets in code](../10-production/02-cost-control-and-budgets.md) are a security control too.

## 8. Attacking the people

- A flood of approval requests, until somebody clicks yes
- A confident explanation that hides what the action really does
- A cloned voice or a deepfake video asking for an urgent payment

## The official lists

Useful as checklists, and interviewers like them.

| | [OWASP Top 10 for LLM Applications 2026](https://securityboulevard.com/2026/11/owasp-top-10-for-llm-applications-2026-mapped-to-controls/) | [OWASP Top 10 for Agentic Applications](https://deepeval.com/docs/frameworks-owasp-top-10-for-agentic-applications) |
| --- | --- | --- |
| 1 | Prompt injection | Agent goal hijack |
| 2 | Sensitive information disclosure | Tool misuse and exploitation |
| 3 | Excessive agency | Identity and privilege abuse |
| 4 | Supply chain | Agentic supply chain compromise |
| 5 | Data and model poisoning | Unexpected code execution |
| 6 | Unbounded consumption | Memory and context poisoning |
| 7 | Misinformation | Insecure communication between agents |
| 8 | Hidden context exposure | Cascading failures |
| 9 | Vector and embedding weaknesses | Exploiting people's trust in agents |
| 10 | Improper output handling | Rogue agents |

Compared with 2025, *excessive agency* climbed to third place. That fits a year in which agents got real power. [MITRE ATLAS](https://atlas.mitre.org/) is a larger catalog of attacks on AI, organized the way security teams think.

> **Changing quickly.** *Checked January 2027.* New cases appear every month. The eight doors on this page change much more slowly than the tricks used to open them.

## Draw your own map

This is **threat modeling**, and an hour of it beats any tool:

1. List everything your system reads. Mark what a stranger could write.
2. List everything it can do. Mark what can't be undone.
3. List what's worth stealing.
4. Draw a line from each stranger to each treasure. Each line is an attack.
5. For each line, name the thing that stops it. If that thing is "the prompt tells it not to", you've found your next job.

## Key points

- Every input is a door, and not just the chat box.
- Indirect injection and too many permissions are behind most serious cases.
- Draw the lines from strangers to treasures, then cut them.

---

**Next:** [Layers of guardrails](03-layers-of-guardrails.md) · [Section overview](README.md) · [Home](../README.md)
