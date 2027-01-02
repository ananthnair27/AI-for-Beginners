# Thinking effort and batch jobs

> **In one line:** Two settings change the bill without changing the prompt: how long the model may think, and whether you can wait for the answer.

## An analogy: the lawyer and the letter

"May I park here?" You want an answer in the doorway, and not a study. "May I sign this contract?" Please take an hour. And for the 500 letters that only have to go out by tomorrow, you use the cheap night mail and not a courier.

**Where the analogy breaks:** a lawyer notices that a question is harder than it sounded. Models have begun to do that as well, but not reliably.

## Part 1: how hard should it think?

[Reasoning models](../05-generative-ai-and-llms/03-how-llms-are-trained.md) write notes to themselves before they answer. You control how much:

| | Setting | Levels |
| --- | --- | --- |
| **OpenAI** | `reasoning.effort` | From `none` to `max`, depending on the model |
| **Claude** | `output_config.effort`, with adaptive thinking | `low`, `medium`, `high`, `xhigh`, `max` |
| **Gemini** | `thinking_level` | From `minimal` to `xhigh`, depending on the model |
| **Open models** | Often a switch in the prompt template, or a limit on tokens | On, off, or a number |

*From [this comparison](https://sobalabs.ai/blog/reasoning-effort-openai-claude-gemini/). Checked January 2027. Older guides use fixed token budgets, and newer models decide more by themselves.*

**You pay for the thinking,** at the price of output, even if you never get to see it.

### An example

A question with 1,000 tokens, an answer of 300, and invented prices of $3 and $15 per million:

| Effort | Thinks | Cost | Compared |
| --- | --- | --- | --- |
| Off | 0 tokens | $0.0075 | 1 |
| Medium | 1,000 | $0.0225 | 3 times |
| High | 6,000 | $0.0975 | 13 times |

### Which level?

| Task | Start with |
| --- | --- |
| Sorting, extracting, translating, short answers | Low or off |
| Ordinary questions, writing, most tools | Medium |
| Code across several files, math, plans, contradictions | High |
| Hard problems where a mistake is expensive | The highest. Compare it with a *larger model* at medium |

**Don't guess, measure:** take 50 tasks of your own, run each level, and write down right answers, cost and time. Often the curve bends early, and the highest level adds nothing but waiting. Too much thinking can even talk a model out of a right answer.

### Good to know

- **Leave out "think step by step".** These models do it anyway. Say the goal and the limits.
- **Leave room.** Thinking often counts toward the output limit. If the limit is too small, you get an empty or cut-off answer.
- **In an agent,** the thinking between two tool calls usually has to be sent back unchanged. Libraries do that for you.
- **What you see isn't proof.** The notes are often a summary, and [may not show the real reason](../13-responsible-ai/01-fairness-privacy-and-trust.md).
- **Mix:** plan with high effort, and carry out with low.

## Part 2: can it wait?

With a **batch**, you hand in thousands of requests at once, and collect the answers later. The provider uses quiet hours, and you typically pay **half**:

| | OpenAI | Claude |
| --- | --- | --- |
| **Price** | 50% less | 50% less |
| **Ready** | Within 24 hours | Within 24 hours, often in one |
| **In one batch** | 50,000 requests, 200 MB | 100,000 requests, 256 MB |
| **Order of results** | Any | Any |

*From [OpenAI's](https://developers.openai.com/api/docs/guides/batch) and [Claude's](https://platform.claude.com/docs/en/build-with-claude/message-batches) documentation. Checked January 2027. Other providers and cloud platforms have something similar.*

| Good for | Not for |
| --- | --- |
| Testing 2,000 examples overnight | Anyone who's waiting |
| Tagging or summarizing an archive | Agents that need an answer before the next step |
| Training data, descriptions for 10,000 products | Anything with a deadline in two hours |
| A second check of yesterday's conversations | |

### How it works

```mermaid
graph TD
    A["Try 20 requests the normal way"] --> B["Write a file, each request with its own ID"]
    B --> C["Hand it in"]
    C --> D["Ask now and then, or be notified"]
    D --> E["Match the results by ID"]
    E --> F{"Did each one work?"}
    F -->|"yes"| G["Save, done"]
    F -->|"failed or expired"| H["New batch with only these"]
    H --> C
```

```json
{"custom_id": "product-1182", "body": {"model": "...", "input": "Describe this product: ..."}}
```

Five rules:

1. **An ID that means something,** because results come in any order.
2. **Test first.** A mistake in the prompt, 50,000 times, is still a mistake at half price.
3. **Look at each result.** The batch can be "done" while 300 requests failed.
4. **Repeat only what failed,** and make sure that saving twice does no harm.
5. **Calculate backward:** if the result must be there at 8 in the morning, and it may take 24 hours, hand it in the morning *before*. Or plan to send the rest the normal way.

Batch and [caching](../10-production/01-speed-and-cost.md) can often be combined. For a long text that's the same in every request, that's the cheapest way there is. And check [what's stored, and for how long](14-how-vendors-protect-your-data.md): batch files often stay for weeks.

## Together

50,000 reviews have to be sorted into five groups, with the prices above, 1,000 tokens in and 300 out:

| Way | Cost |
| --- | --- |
| High effort, at once | $4,875 |
| No thinking, at once | $375 |
| No thinking, as a batch | **$188** |

The same model and the same prompt, 26 times cheaper. Test beforehand whether the groups are still right.

## Key points

- Thinking is paid as output. Start low, measure, and go up only where it helps.
- If nobody is waiting, a batch costs about half.
- Give each request an ID, try a few first, and check every result.

---

**Next:** [LLM deployment models](16-llm-deployment-models.md) · [Section overview](README.md) · [Home](../README.md)
