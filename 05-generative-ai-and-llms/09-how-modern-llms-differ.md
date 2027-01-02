# How modern LLMs differ

> **In one line:** Today's models still follow the 2017 design, with almost every part exchanged for one that is cheaper, steadier or better with long texts.

## An analogy: a city bus

A bus from 1950 and a bus from today have the same plan: wheels, seats, a driver, a route. But the engine, the brakes and the doors have all been replaced. If you know the old one, you can find your way around the new one.

**Where the analogy breaks:** bus makers must agree on roads and stops. Model makers agree on nothing, so two new models may have solved the same problem in different ways.

## Part by part

| Part | [2017 paper](06-attention-is-all-you-need.md) | Common now | Why |
| --- | --- | --- | --- |
| **Layout** | Encoder and decoder | Decoder only | One simple design for everything |
| **Positions** | Waves added at the start | **RoPE**: rotates queries and keys by position | Handles distance and long texts better |
| **Normalization** | LayerNorm, after each step | **RMSNorm**, mostly before each step | Cheaper, steadier training |
| **Activation** | ReLU | **SwiGLU**, a small gate | Slightly better for the same size |
| **Attention** | Every head has its own keys and values | Shared or compressed | A smaller [KV cache](08-the-numbers-behind-an-llm.md) |
| **Feedforward** | One | Often a **mixture of experts** | More knowledge, same cost per token |
| **Context** | Short passages | Up to around a million tokens | All of the above, plus special training |

## Making attention cheaper

Attention has two costs. The *comparisons* grow with the square of the length, and the *cache* grows with every token. There are several answers, and [this illustrated guide](https://magazine.sebastianraschka.com/p/visual-attention-variants) compares them in detail.

| Method | The idea, as a library | Used in, for example |
| --- | --- | --- |
| **Grouped-query attention (GQA)** | Four readers share one catalog | Llama 3, Qwen3, Gemma 3 |
| **Multi-head latent attention (MLA)** | The catalog is stored compressed | DeepSeek V3, Kimi K2, Mistral Large 3 |
| **Sliding window** | Most readers only look at nearby shelves, and a few can see the whole hall | Gemma 3, OLMo 3 |
| **Sparse attention** | An assistant picks the shelves worth visiting | DeepSeek V3.2, GLM-5 |
| **Hybrid** | Most readers keep running notes, and a few go back to the books | Qwen3.5, Kimi Linear, Nemotron 3 |

GQA is the usual choice. MLA has spread among very large models. Hybrids are the newest. They use much less memory on long texts, at some cost in how exactly they can look things up.

> **Changing quickly.** New designs appear every few months. The reasons, memory and long texts, stay the same. *Checked January 2027.*

### State space models

**Mamba** and its relatives go back to an old idea: read in order and keep a summary of fixed size. They're modern RNNs that can be trained in parallel. Memory stays flat, however long the text is. But a summary can lose details, so they usually appear in hybrids, with a few attention layers for exact recall.

## Mixture of experts, in more detail

```mermaid
graph LR
    T["Token"] --> R["Router"]
    R -->|chosen| E1["Expert 3"]
    R -->|chosen| E2["Expert 41"]
    R -.->|"not used"| E3["Other experts"]
    E1 --> S["Add up"]
    E2 --> S
```

A small **router** sends each token to a few experts.

- **The gain:** a model with 400 billion parameters may use 17 billion of them for each token.
- **The price:** all 400 billion must still be in memory.
- **A difficulty:** without extra rules, the router sends everything to a few favorites. Training has to balance the load.
- **A common mix-up:** experts don't have tidy subjects such as "law" or "medicine". What they specialize in is often hard to describe.

## Writing faster

- **Speculative decoding.** A small model drafts a few tokens, and the large one checks them all at once. Checking is quicker than writing, like an editor going over a draft. With the standard method, the output follows the same odds as the large model alone.
- **Multi-token prediction.** The model learns to guess several tokens ahead, and so drafts for itself.
- **Diffusion language models.** They fill in a whole passage and polish it over several rounds, like [image models](05-images-and-multimodal.md). They're promising and much less common.

## Long context: what the number hides

"One million tokens" says what *fits*. It doesn't say what gets *used well*. Three things to test:

| Test | Question |
| --- | --- |
| **Needle in a haystack** | Can it find one planted sentence? Most models pass |
| **Several needles** | Can it find and combine five facts? Harder |
| **Your real task** | Does a 200-page contract give better answers than the 10 right pages? Often not |

[RAG](../07-rag/03-advanced-patterns.md) and long contexts work well together: find the right 50 pages, and let the model read them all.

## Does any of this matter to you?

- **Using an API:** little. Look at quality, price and speed.
- **Running models yourself:** a lot. The attention type and the experts decide which hardware you need, and your serving software must support them.
- **Reading the news:** yes. "New architecture" usually means one row in the table above.

## Key points

- The plan from 2017 is intact, and nearly every part has been improved.
- Most changes attack one problem: the cost of long texts.
- A large context window is an upper limit, and not a promise of careful reading.

---

**Next:** [Reinforcement learning for LLMs](10-reinforcement-learning-for-llms.md) · [Section overview](README.md) · [Home](../README.md)
