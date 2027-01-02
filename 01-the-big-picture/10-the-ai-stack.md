# The AI stack, layer by layer

> **In one line:** An AI product is built in layers, from electricity at the bottom to the person at the top, and each layer uses the one below without having to know how it works.

## The idea comes from networks: the OSI model

When you open a web page, seven layers work together. That's the **OSI model**, which every network engineer learns:

| | Layer | Its job |
| --- | --- | --- |
| 7 | Application | What the program says: HTTP, mail |
| 6 | Presentation | Format and encryption |
| 5 | Session | Keeping a conversation open |
| 4 | Transport | Everything arrives, in order: TCP |
| 3 | Network | Finding the way: IP |
| 2 | Data link | From one device to the next: Ethernet, Wi-Fi |
| 1 | Physical | Cables and radio waves |

Two things make it so useful. **You can exchange a layer** without touching the others: cable or Wi-Fi, the web page doesn't care. And **you can look for a fault layer by layer**: is the cable plugged in? Is there an address? Does the server answer?

We can look at AI in the same way.

## Nine layers of AI

**There's no official list.** OSI is an [international standard](https://www.iso.org/standard/20269.html). For AI, every company draws its own picture. This one is ours, made for learning:

```mermaid
graph TD
    L9["9. People and product"] --> L8["8. Agents and workflows"]
    L8 --> L7["7. Context: prompts, RAG, memory, tools"]
    L7 --> L6["6. Gateway: one door to all models"]
    L6 --> L5["5. Models"]
    L5 --> L4["4. Serving and training software"]
    L4 --> L3["3. Platform: containers, clusters, cloud"]
    L3 --> L2["2. Chips and fast connections"]
    L2 --> L1["1. Energy and data centers"]
```

| | Layer | The question it answers | Examples | Learn more |
| --- | --- | --- | --- | --- |
| **9** | **People and product** | What does it do for whom? | Chat, a button in an app, a voice | [Is AI the right tool?](07-is-ai-the-right-tool.md) |
| **8** | **Agents and workflows** | Which step comes next? | LangGraph, agent SDKs, A2A between agents | [Agentic AI](../08-agentic-ai/README.md) |
| **7** | **Context** | What does the model get to see and use? | Prompts, RAG, memory, tools through MCP | [Using LLMs](../06-using-llms/README.md), [RAG](../07-rag/README.md) |
| **6** | **Gateway** | Which model, who pays, and is it allowed? | LiteLLM, cloud gateways | [The LLM gateway](../14-mlops-and-the-ai-platform/10-llm-gateway.md) |
| **5** | **Models** | Who does the thinking? | GPT, Claude, Gemini, Llama, embedding models, rerankers | [LLMs](../05-generative-ai-and-llms/README.md), [Choosing a model](../06-using-llms/07-choosing-a-model.md) |
| **4** | **Serving and training software** | How does a model run quickly on a chip? | vLLM, PyTorch, CUDA | [Inference](../14-mlops-and-the-ai-platform/03-inference-architecture.md) |
| **3** | **Platform** | Where does it run, and who restarts it? | Kubernetes, cloud services, storage | [Containers and Kubernetes](../10-production/04-containers-and-kubernetes.md) |
| **2** | **Chips** | What does the arithmetic? | GPU, TPU, fast memory, NVLink, InfiniBand | [Why GPUs?](../04-deep-learning/04-why-gpus.md) |
| **1** | **Energy and data centers** | What powers and cools it? | Power, cooling, buildings | [Capacity](../12-sre-for-ai/05-capacity-and-gpus.md) |

And four things run through **all** layers, like the staircase in a house:

- **Data:** it trains the models (5), and fills the context (7). See [Data engineering](../03-data-engineering/README.md).
- **Security:** from the locked door of the data center to a harmful prompt. See [Guardrails](../11-guardrails-and-security/README.md).
- **Evaluation and observability:** is it running, and is it right? See [Evaluation](../09-evaluation/README.md).
- **Governance:** who decided this, and may we? See [Responsible AI](../13-responsible-ai/README.md).

## An analogy: a restaurant

| Layer | In the restaurant |
| --- | --- |
| 9. Product | The dining room and the menu |
| 8. Agents | The head waiter, who plans the evening |
| 7. Context | The order slip: table, wishes, allergies |
| 6. Gateway | The kitchen hatch, where every order passes |
| 5. Model | The cook |
| 4. Serving | How the kitchen works: several pans at once |
| 3. Platform | The kitchen itself, with its equipment |
| 2. Chips | The stoves |
| 1. Energy | Gas and electricity |

A guest sees layer 9, and judges all nine.

**Where the analogy breaks:** a cook remembers yesterday. A model doesn't, so layer 7 has to tell it everything again each time.

## One question travels through the stack

"Can I still return my headphones?"

```mermaid
sequenceDiagram
    participant U as 9. App
    participant A as 8. Agent
    participant C as 7. Context
    participant G as 6. Gateway
    participant M as 5 and 4. Model and server
    participant H as 3 to 1. Cluster, GPU, power
    U->>A: Can I still return my headphones?
    A->>C: Order date (tool), return rules (RAG)
    C->>A: Bought 12 days ago. 30 days to return
    A->>G: Prompt with both facts
    G->>G: Budget left? Private data masked?
    G->>M: To the chosen model
    M->>H: Billions of multiplications
    H->>M: Next word, again and again
    M->>G: Yes, for another 18 days
    G->>A: Answer, and its cost is recorded
    A->>U: Yes, for another 18 days. Print a label?
```

## Look for the fault layer by layer

That's the best use of the picture. Start where you see the problem, and go down, until a layer works as it should.

| You notice | First suspect | Check |
| --- | --- | --- |
| People don't use it | 9 | Does it solve something that hurts? |
| It does the wrong step, or never ends | 8 | The recorded steps |
| It's well written, and wrong | 7 | Was the right passage in the prompt? |
| "Too many requests", or a surprising bill | 6 | Limits, budgets, retries |
| It understands the task, but can't do it | 5 | The same prompt with a stronger model |
| Slow with many users, quick with one | 4 | Batches, the queue, memory for conversations |
| It disappears now and then | 3 | Restarts, releases, zones |
| Everything is slow, and GPUs are at their limit | 2 | How full the memory is |
| No GPUs to be had in this region | 1 | Another region, or reserve |

Most people suspect layer 5 first, and change the model. Far more often, it's layer 7.

## Which layers are yours?

You don't build all nine. You choose where to stop:

```mermaid
graph LR
    A["Buy a finished assistant<br/>you own: 9, partly"] --> B["Use a model through an API<br/>you own: 6 to 9"]
    B --> C["Run an open model in the cloud<br/>you own: 4 to 9"]
    C --> D["Your own data center<br/>you own: 1 to 9"]
```

To the right, you get more control, and more work. Most companies are well served with the second one. [Where should the model run?](../06-using-llms/13-where-should-the-model-run.md) helps with the decision.

| Your job | Mostly in |
| --- | --- |
| Product manager, designer | 9 |
| AI engineer, software developer | 6 to 8 |
| Data engineer | Data, and so 7 and 5 |
| ML engineer, researcher | 5 and 4 |
| Platform engineer, SRE | 3, 4 and 6 |
| Hardware, data center | 1 and 2 |

**In an interview,** this picture helps to sort your thoughts. "Let me go through the layers" is a good start for "design an assistant" and for "it's slow, what do you do?"

## Other pictures you'll meet

- **Five layers, by NVIDIA.** Its head, Jensen Huang, [describes AI as a cake](https://blogs.nvidia.com/blog/ai-5-layer-cake) of energy, chips, infrastructure, models and applications. It's the view of someone who sells the lower layers, so 6, 7 and 8 are all simply "applications".
- **Three layers:** infrastructure, models, applications. Common with investors.
- **New layers for agents,** in the spirit of OSI. Researchers at Cisco propose [two on top of today's networks](https://arxiv.org/html/2511.19699v2): one for the form of messages between agents, and one to agree on what they *mean*. Another proposal, [Agent-OSI](https://arxiv.org/html/2602.13795), has six, including identity and payment. Both are proposals, and not standards.

How do the protocols of today fit in? [MCP](../08-agentic-ai/14-mcp-in-depth.md) connects layer 8 with the tools of layer 7. [A2A](../08-agentic-ai/15-a2a-in-depth.md) connects one agent in layer 8 with another. AG-UI and A2UI connect 8 with 9. And in the OSI model, all of them sit at the very top, since they travel over HTTP.

> **Changing quickly.** Product names in each layer, and the proposals for agents. *Checked January 2027.*

## Where the picture is too simple

- **Real layers leak.** A longer prompt (7) fills the memory of a GPU (2). In OSI, that hardly happens.
- **One product often spans several.** A cloud platform sells you 3 to 7 in one box.
- **The borders are a matter of taste.** If somebody draws six layers or twelve, they aren't wrong. Ask what each one does.

## Key points

- Nine layers: energy, chips, platform, serving, models, gateway, context, agents, product. Data, security, evaluation and governance run through all of them.
- Look for faults layer by layer, and check the context before the model.
- Unlike OSI, this is a way to think, and not a standard.

---

**Next:** [How to identify an AI use case](11-how-to-find-an-ai-use-case.md) · [Section overview](README.md) · [Home](../README.md)
