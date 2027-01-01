# Server-side and client-side agents

> **In one line:** Ask two questions of any agent: where does the loop run, and where do the tools run? The answers decide what it can reach, who pays for it, and who is responsible.

## An analogy: a chef

- **Server-side** is a restaurant. The cooking happens in *their* kitchen. You order and receive a meal. They handle the equipment and the cleaning, but they can't use what's in your fridge.
- **Client-side** is a chef who comes to your home. They use *your* kitchen and ingredients. It's personal and private, but the smoke is in your house.

**Where the analogy breaks:** an agent can do both at once, with the thinking in one place and the hands in another. In fact most do.

## The words

**Client** means the side near the user: a laptop, a phone, a browser. **Server** means a computer somewhere else that serves many people. Confusingly, people use the pair in two different ways:

| Said about | "Server-side" means | "Client-side" means |
| --- | --- | --- |
| **The whole agent** | The loop runs on a server | The loop runs on the user's device |
| **One tool** | The *model provider* runs the tool for you | *Your code* runs the tool |

In the second sense, your own web server counts as the "client", because it's the client of the model provider. When someone uses these words, ask which one they mean.

## First sense: where the agent's loop runs

| | Client-side agent | Server-side agent |
| --- | --- | --- |
| **Examples** | A coding agent in your terminal, a browser assistant, an app on your phone | A support bot on a website, a nightly report agent |
| **Can reach** | Your files, your screen, programs you're signed in to | Company databases and APIs |
| **Runs while you sleep** | Only if the device is on | Yes |
| **Serves many people** | One each | Thousands |
| **Secrets** | Hard to protect: anyone can inspect an app on their own device | Kept on the server |
| **Updates** | Each user has to update | Once, for everybody |
| **Main danger** | A tricked agent can damage *your* computer | A tricked agent can leak *other users'* data |

> **Never ship an API key inside an app or a web page.** People will find it and use it. Let the app call your server, and let the server hold the key.

Where the *model* runs is yet another question. Most "client-side" agents still send your text to a model in the cloud. Only a model running on the device keeps everything local.

## Second sense: where a tool runs

```mermaid
sequenceDiagram
    participant C as Your code
    participant P as Model provider
    Note over C,P: Client-side tool
    C->>P: Question and tool list
    P->>C: Please run find_booking
    C->>C: Check, then run it
    C->>P: Result
    P->>C: Answer
    Note over C,P: Server-side tool
    C->>P: Question, web search allowed
    P->>P: Searches and reads the results
    P->>C: Answer with sources
```

| | Client-side tool | Server-side tool |
| --- | --- | --- |
| Typical | Your database, your booking system, files | Web search, running code in a sandbox |
| You write | The function and its checks | Almost nothing |
| You can block a call | Yes, each one | Mostly only by settings in advance |
| Data goes to | Your systems, and the result to the model | The provider |
| Speed | A round trip for every call | Fewer round trips |

Use server-side tools for generic abilities, and client-side tools for anything touching your own data or needing approval.

## Managed agents: renting the loop

Model makers and [clouds](../06-using-llms/08-cloud-ai-platforms.md) now offer to run the whole loop. You send a goal and receive events as it works. OpenAI, for example, [runs the loop itself and lets you choose](https://developers.openai.com/api/docs/guides/agents-api/architecture.md) where commands are carried out: nowhere, in its sandbox, or on your own machines.

This gives a ladder. Each step down is more control and more work:

| Setup | Loop runs | Tools run |
| --- | --- | --- |
| **Fully managed** | Provider | Provider |
| **Managed loop, your hands** | Provider | Your machines |
| **Your own server** | You | You, plus a few server-side tools |
| **On the device** | The user's device | The user's device |

> **Changing quickly.** Managed agents are new, and the options change often. Compare how each one handles saved sessions, limits, and leaving. *Checked January 2027.*

## How to choose

```mermaid
graph TD
    A{"Does it need the user's own files or screen?"} -->|Yes| B["Client-side, with permission for each risky action"]
    A -->|No| C{"Must data stay on your systems?"}
    C -->|Yes| D["Your own server, or a managed loop with your machines"]
    C -->|No| E{"Need fine control of each step?"}
    E -->|Yes| D
    E -->|No| F["Managed agent: fastest to start"]
```

Many products mix them. A phone app shows the chat and uses the camera (client), your server runs the loop and keeps the keys (server), and the provider does the web search (server-side tool).

## Safety in each place

- **On a device:** ask before changing files or running commands, limit it to one folder, and use a **sandbox**, a closed-off space where mistakes can't spread.
- **On a server:** keep each user's session apart, give the agent the *user's* permissions and not an administrator's, and set [budgets](../10-production/02-cost-control-and-budgets.md).
- **Anywhere:** expect [prompt injection](../11-guardrails-and-security/02-attack-vectors.md).

## Key points

- Ask where the loop runs and where each tool runs. They can differ.
- Client-side reaches the user's world. Server-side scales and keeps secrets.
- Keep API keys on the server, always.

---

**Next:** [Human in, on and out of the loop](10-human-in-the-loop.md) · [Section overview](README.md) · [Home](../README.md)
