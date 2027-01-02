# Design: a chat assistant for millions

> **In one line:** The hard parts are GPUs that are never idle and never overloaded, conversations that fit in memory, and answers that are safe.

**The task:** "Design a service like ChatGPT."

It can go toward *infrastructure* (serving) or toward *ML* (making and improving the model). Ask which. This answer leads with serving, and ends with improvement.

## 1. Clarify

| Question | Assumed answer |
| --- | --- |
| Is the model given? | Yes, we have one that's good enough |
| Scale? | 10 million daily users, 8 messages each |
| Length? | 2,000 tokens in with the history, and 300 out |
| Speed? | First token in 1 second at P95, then 30 tokens per second |
| What else? | History on all devices, a free and a paid plan, safety |

## 2. Estimate

```text
messages:       10 million × 8 = 80 million a day ≈ 930 per second, 2,800 at peak
writing:        2,800 × 300 tokens    = 840,000 tokens per second
reading:        2,800 × 2,000 tokens  = 5.6 million per second
                with 70% from the cache: 1.7 million
in progress:    2,800 × 10 seconds    = 28,000 answers at once

one machine with 8 GPUs (assumed): writes 10,000, or reads 100,000 tokens per second
machines:       84 for writing + 17 for reading = 101, ÷ 0.7 for spare room ≈ 144
                = about 1,150 GPUs
cost:           1,150 × $2.50 × 24 ≈ $69,000 a day, or about 0.09 cents a message
```

*What it says:* GPUs are the whole cost. Writing needs five times more machines than reading, *as long as the cache works*. Without it, reading needs 56 machines instead of 17. So the routing must protect the cache.

## 3. The whole picture

```mermaid
graph TD
    U["App"] -->|"streaming connection"| A["API: login, plan, limits"]
    A --> C["Chat service: history, system prompt, tools"]
    C --> H["Database of conversations"]
    C --> S1["Safety check on the question"]
    S1 --> R["Router: priority, and which copy has the cache"]
    R --> Q["Queue for each plan"]
    Q --> G["Model servers: continuous batching, KV cache"]
    G --> S2["Safety check on the answer, in pieces"]
    S2 --> U
    G -.-> O["Traces, tokens, quality sample"]
    O -.-> F["Improvement: data, evaluation, training"]
```

## 4. Go deep: three places

### The path of one message

1. The app sends the message and opens a connection for streaming. Server-sent events are enough, because only the server talks for long.
2. The chat service loads the history and builds the prompt: system prompt, summary of old messages, recent messages. **Stable parts first**, so that the cache can be used.
3. Safety check and model start *at the same time*, and the answer is held until the check is done. That saves time.
4. Tokens flow out through a check that holds back a few words.
5. At the end, the whole answer is saved. If the connection breaks, the app can load it.

If the user presses "stop", tell the GPU. Otherwise it goes on writing for nobody.

### The router

Simple round-robin is bad for two reasons: requests differ in length by a hundred times, and it ignores the cache. Better:

- Send a conversation back to the copy that **holds its beginning**, unless that one is overloaded.
- Otherwise choose by *tokens waiting*, and not by number of requests.
- Move unused caches from GPU memory to normal memory, and then to a fast disk. Loading is often quicker than calculating again.

### When it's too much

At peak, GPUs can't be ordered in a minute. So decide who waits:

1. Shift batch jobs to the night.
2. Free plan: a smaller model, and shorter answers.
3. Free plan: queue with an honest time.
4. Paid plan: protected capacity.
5. Refuse with a clear message before the queue gets endless.

## 5. Improving the model

- **Signals:** thumbs, "try again", copied answers, a judge on a sample. All biased: people rate when they're angry.
- **Private data:** ask for permission, remove names, respect "don't train on my data".
- **Order:** fix the prompt first, then add search or tools, then [fine-tune](../05-generative-ai-and-llms/03-how-llms-are-trained.md) with good examples and preferences.
- **Trap:** if you train on thumbs up, you get a flatterer. Keep honest evaluations beside it.

## 6. Evaluate

- **Before release:** fixed test sets for knowledge, code, safety, refusals, languages, and a comparison by judges and people.
- **After:** 1% of users, then more. Return rate, "try again" rate, complaints, cost.
- **Guardrails:** P95 first token, share of refusals, harmful answers in the sample.

## 7. Failures

| What fails | What the user sees |
| --- | --- |
| One GPU machine | The request starts again elsewhere. Two seconds of waiting |
| A whole region | Others take over, with the smaller model for the free plan |
| The safety check | Nothing is answered (*fail closed*). Have several copies |
| The history database | Chat works, and old conversations are missing for a while |
| A bad new model version | Back to the old one. It's still running |

## 8. Questions that will follow

<details><summary>Long conversations don't fit. What do you do?</summary>

Keep the last messages in full, and summarize the older ones. Store facts about the user separately, if they agree. Or search in the old messages. Each loses something: a summary forgets details, and search misses things. Changing the beginning also breaks the cache, so summarize rarely and in large steps.
</details>

<details><summary>The first token takes 4 seconds at P99. How do you find out why?</summary>

Split it: network, chat service, safety check, queue, reading the prompt. Traces show which grows. If it's the queue: more copies, or better routing. If it's the reading: long prompts, or a cache that's rarely used. I'd compare the cache's hit rate with last week's. A harmless change at the beginning of the system prompt, such as adding the time, destroys it.
</details>

<details><summary>Would you separate prefill and decode?</summary>

At this size, yes, probably. Reading and writing use the GPU differently, and long prompts make others' answers stutter. The price is that the KV cache must travel over a fast network, and there are two groups to scale. Below some dozens of machines, I'd read prompts in chunks instead, and keep it simple.
</details>

<details><summary>How do you cut the cost by half?</summary>

First look at where tokens go. Then: shorter system prompts and a better cache hit rate. A small model for easy messages, with a check on quality. Quantization. Speculative decoding. Fuller GPUs, by filling the night with batch jobs. I'd measure quality after each step, and not at the end.
</details>

More on this: [Building agent memory](../08-agentic-ai/22-building-agent-memory.md), and [what long chats cost](../08-agentic-ai/23-long-chats-and-their-cost.md).

## Key points

- Estimate early. It shows that the cache and the router decide the cost.
- Two speeds: first token and the rest.
- Know who waits when there's too much, and what each failure looks like to the user.

---

**Next:** [Design: an assistant for company documents](06-design-a-company-assistant.md) · [Section overview](README.md) · [Home](../README.md)
