# Capacity and GPUs

> **In one line:** Work out how many requests are in progress at once, and you know how much you need.

## An analogy: a supermarket

If 2 customers arrive each minute and each needs 5 minutes at the checkout, about 10 are being served at any moment. Two checkouts mean chaos. It's the same with models.

**Where the analogy breaks:** shoppers need roughly equal time. One AI request can take a hundred times as long as another.

## The one formula

It's called **Little's law**:

```text
requests in progress = arrivals per second × seconds each one takes
```

**Example.** 20 requests arrive each second, and each takes 6 seconds. That's 20 × 6 = **120 in progress**.

- If one model server handles 32 at a time, you need at least 120 ÷ 32 = 3.75, so 4.
- Don't plan for 100% full, because waiting times explode near the limit. At 70% load, each server carries about 22, and you need **6**.
- Add one for failures or updates: **7**.

Note the second factor. If answers become twice as long, you need twice as much, *with the same number of users*.

## If you use an API

You don't see GPUs. You see limits, usually **requests per minute (RPM)** and **tokens per minute (TPM)**.

With the same 20 requests a second, and 3,000 tokens in and 500 out:

```text
20 × 60 × (3,000 + 500) = 4,200,000 tokens per minute
```

Compare this with your limit *before* launch day, because raising it can take time.

| When you get near the limit | |
| --- | --- |
| Shorten prompts, use [prompt caching](../10-production/01-speed-and-cost.md) | Cheapest, and helps at once |
| Send easy work to a smaller model | It usually has its own limit |
| Put background work in a queue, or use a batch service | Live users go first |
| Spread over regions or providers | More to manage |
| Buy **reserved capacity** | Predictable, and you pay for it day and night |

Put live users and batch jobs on separate limits, or a nightly job will ruin somebody's morning. When reserving pays off: [LLM deployment models](../06-using-llms/16-llm-deployment-models.md).

## If you run your own models

### What fills a GPU

| Part | Grows with |
| --- | --- |
| **Weights** | [Model size × bytes per number](../04-deep-learning/04-why-gpus.md). Fixed |
| **KV cache** | Number of requests × their length. **This is what usually runs out** |
| **Working space** | A little |

So "how many users fit?" depends on how *long* their conversations are. Twice the context, about half the users.

### What to watch

| Measure | Says |
| --- | --- |
| **Queue length and waiting time** | The best sign that you need more |
| **KV cache used** | Near 100%, requests are paused or pushed out |
| **Time to first token** | Rises first when it's busy |
| **Tokens per second**, in total | What you get for your money |
| **GPU utilization** | Misleading alone. It can say 100% while doing little useful work |
| **GPU errors and temperature** | Hardware does fail |

### Growing and shrinking

Scale on **queue length** or KV cache, and not on CPU load, which stays low while the GPU is overloaded.

The difficulty is the **cold start**. A new server needs a machine, then a container image, then tens of gigabytes of weights. That can take many minutes, and your rush may be over by then.

- Keep a few spare copies warm.
- Store the weights nearby, on a fast disk.
- Scale ahead of time if the rush is predictable, such as Mondays at 9.
- Let a queue or an API absorb the peak while new servers start.

[Kubernetes](../10-production/04-containers-and-kubernetes.md) can automate this, with tools made for model serving.

### Getting more from each GPU

- **Batch** requests together, which serving engines do continuously.
- **Quantize**, and test the quality.
- **Share the beginning** of prompts, so its KV cache is reused.
- **Separate reading and writing.** Reading the prompt and writing the answer strain a GPU differently, so large systems run them on different machines.
- **Match the model to the job.** The best saving is a smaller model.

Spot machines, which are cheap and can be taken away at any moment, suit batch jobs and training with checkpoints. They don't suit live chat, unless you have spares.

[The architecture of inference](../14-mlops-and-the-ai-platform/03-inference-architecture.md) has more on each.

## Test before the day

A load test with a thousand identical short questions proves nothing. Use **real lengths**, with the long ones included, real arrival patterns with bursts, and whole agent tasks. Increase slowly until something breaks. Write down *what* broke first, and at which number. That's your real capacity.

Test against a copy or a stand-in where you can. A load test against a paid API is a very quick way to spend money.

## When it isn't enough

Decide in advance who waits:

1. Stop background jobs.
2. Shorten answers, and turn down the thinking effort.
3. Move easy requests to a small model.
4. Queue, and show an honest waiting time.
5. Turn away the least important traffic with a clear message.

Never let the queue grow without an end. After a minute people leave, and your GPUs are then busy answering nobody.

```mermaid
graph TD
    A["Too much traffic"] --> B["Stop background jobs"]
    B --> C["Shorter answers, less thinking"]
    C --> D["Small model for easy requests"]
    D --> E["Queue, with an honest waiting time"]
    E --> F["Turn away the least important"]
```

## Key points

- Arrivals × duration = requests in progress. Plan for about 70% full.
- For LLMs, memory for conversations usually runs out before computing power.
- Scale on the queue, keep spares warm, and know who waits first.

---

**Next:** [Incidents](06-incidents.md) · [Section overview](README.md) · [Home](../README.md)
