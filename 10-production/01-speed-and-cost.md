# Speed and cost

> **In one line:** You pay in tokens and in waiting, and most savings come from sending less, choosing smaller models, and reusing work.

## Two kinds of fast

Think of a coffee shop.

- **Latency** is how long *you* wait for your coffee.
- **Throughput** is how many coffees the shop makes per hour.

Making twenty at once raises throughput, but the first customer may wait longer. The same trade-off applies to AI.

| Measure | Meaning | Matters for |
| --- | --- | --- |
| **Time to first token (TTFT)** | Wait before anything appears | Chat |
| **Time per output token** | How fast the text flows | Reading along |
| **Total time** | Until it's finished | Agents and automation |
| **Requests or tokens per second** | Total work done | Serving many people |

Watch the slowest requests, not only the average. **P95 latency** is the time within which 95% of requests finish. An average of 2 seconds can hide the one person in twenty who waits 15.

## What it costs

```text
cost of a call = input tokens × input price + output tokens × output price
```

Agents surprise people here. Every step usually sends the *whole history again*. With 2,000 tokens of instructions and 1,000 new tokens per step, a 10-step task reads:

```text
2,000 + 3,000 + 4,000 + ... + 11,000 = 65,000 input tokens
```

That isn't 10 times the first call. It's more than 30 times.

Each step carries all the earlier ones:

```mermaid
graph LR
    A["Step 1<br/>2,000 tokens"] --> B["Step 2<br/>3,000 tokens"]
    B --> C["Step 3<br/>4,000 tokens"]
    C --> D["..."]
    D --> E["Step 10<br/>11,000 tokens"]
```

## Ways to save

Roughly in the order to try them:

| Approach | How it helps |
| --- | --- |
| **Send less** | Trim history, shorten tool results, retrieve fewer chunks |
| **Use a smaller model** | Often several times cheaper. Test that it still passes |
| **Route** | Easy requests to a small model, hard ones to a large one |
| **Prompt caching** | The provider reuses its work on a repeated beginning. Keep fixed text first and changing text last |
| **Cache answers** | The same question again? Return the saved answer, if it's still valid |
| **Run steps in parallel** | Cuts waiting, not cost |
| **Stream** | Shows text as it's written. Nothing is faster, but it feels faster |
| **Batch jobs** | Many providers give a discount if you can wait |
| **Set limits** | Maximum steps, tokens and money per task. See [the next lesson](02-cost-control-and-budgets.md) |

**Count the calls you don't see.** Guardrails, judges and retries are model calls too. [What guardrails cost](../11-guardrails-and-security/09-what-guardrails-cost.md) does the math.

**Trim rarely, and a lot at once.** Dropping a little at every turn breaks the cache, and can cost more than sending everything. [Long chats and their cost](../08-agentic-ai/23-long-chats-and-their-cost.md) has the numbers.

**Thinking and waiting.** Lower thinking effort and batch jobs can make the same prompt many times cheaper. See [Thinking effort and batch jobs](../06-using-llms/15-thinking-effort-and-batch-jobs.md).

## If you run your own model

An API is the simplest start. Running your own makes sense for privacy, control, or steady high volume. Then you need a **serving engine**, which does a lot of clever work for you:

- **Continuous batching:** new requests join the running batch as others finish, like a shuttle bus that lets people on at every stop.
- **Quantization:** [fewer bits per number](../04-deep-learning/04-why-gpus.md), so the model is smaller and faster.
- **KV cache management:** keeps [the notes from reading your prompt](../05-generative-ai-and-llms/04-how-llms-write-answers.md) and shares them when prompts begin the same way.
- **Speculative decoding:** a small model guesses several tokens ahead, and the large one checks them in one go.

[vLLM](https://github.com/vllm-project/vllm), [SGLang](https://github.com/sgl-project/sglang) and NVIDIA's [TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM) are popular for servers. [Ollama](https://github.com/ollama/ollama) and [llama.cpp](https://github.com/ggml-org/llama.cpp) are easy ways to run a model on your own computer.

## Key points

- Latency is one person's wait. Throughput is everyone's work.
- Agent costs grow faster than the number of steps.
- Sending less is the first and best saving.

---

**Next:** [Cost control and budgets](02-cost-control-and-budgets.md) · [Section overview](README.md) · [Home](../README.md)
