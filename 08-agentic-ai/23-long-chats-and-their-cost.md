# Long chats and their cost

> **In one line:** Every message sends the whole conversation again, so a chat twice as long costs nearly four times as much, and each way out has a price of its own.

## An analogy: a meeting that starts over

Imagine a meeting in which, before every sentence, somebody reads the complete minutes aloud. After an hour, nobody does anything but read. And you pay the reader by the word.

**Where the analogy breaks:** people would stop after ten minutes. Software does it a thousand times, and sends the bill at the end of the month.

## Where the money goes

The model forgets everything between calls. So call number 200 contains messages 1 to 199. From [examples/40_long_chat_cost.py](../examples/40_long_chat_cost.py), with invented prices, 500 tokens per turn, and no cache:

| Turns | The whole chat costs | The last call reads |
| --- | --- | --- |
| 10 | $0.18 | 6,650 tokens |
| 50 | $2.42 | 26,650 |
| 100 | $8.60 | 51,650 |
| 200 | **$32.19** | 101,650 |

Twenty times as many turns, and **175 times** the cost. The short rule: *double the length, four times the cost*.

Money isn't all:

- **Slower,** because more has to be read before the first word.
- **Worse.** In a very long context, models miss things, above all in the middle. That's known as **context rot**.
- **At some point, full.** Then the call fails.

With agents it's quicker still, because a tool result may have 5,000 tokens instead of 150.

## First: the cache

[Prompt caching](../10-production/01-speed-and-cost.md) keeps the work on a *repeated beginning*. Reading it again costs about a tenth or less. Writing it costs a little extra:

| | Writing | Reading again | Lasts |
| --- | --- | --- | --- |
| **Claude** | 1.25 times the normal price, or 2 times for an hour | 0.1 times or less, depending on the model | 5 minutes, or an hour |
| **GPT-5.6 and later** | 1.25 times, or 2.5 times for 12 hours | 0.1 times or less | 30 minutes, or 12 hours |
| **Gemini 4** | Free, and 1.25 times from January 12, 2027 | 0.05 times | At least 5 minutes |

*From [this comparison](https://dev.to/blake_fleming/prompt-caching-across-anthropic-openai-gemini-and-deepseek-breakpoints-ttls-and-multipliers-24kj). Checked January 2027. Prices change, so look at your provider's page.*

Two conditions: the beginning must be **exactly** the same, and the next message must come in time. A clock in the first line of your instructions ("It's 10:42:07") makes it useless.

## The ways out, and what they cost

The same chat of 200 turns. *Extra* means the additional model calls that the method needs, with a small model:

| Method | Answers | Extra calls | Total | Last call reads |
| --- | --- | --- | --- | --- |
| Everything, no cache | $32.19 | | **$32.19** | 101,650 |
| Everything, with cache | $4.51 | | **$4.51** | 101,650 |
| Last 10 turns, moving each time | $4.85 | | **$4.85** | 7,150 |
| Cut 10 turns whenever there are 20 | $2.30 | | **$2.30** | 11,650 |
| The same, plus a summary of what was cut | $2.33 | $0.04 | **$2.37** | 11,250 |
| Summary at *every* turn | $5.28 | $0.21 | **$5.49** | 7,750 |
| Cut, plus picking out facts after each turn | $2.45 | $0.06 | **$2.51** | 11,850 |

Three surprises:

1. **The moving window is *more* expensive than sending everything.** It reads 14 times less, and costs more. Each turn, the first message drops out, so the beginning is different, and the cache is useless.
2. **The summary itself is nearly free:** 4 cents. What costs money is *doing it at every turn*, because that breaks the cache every time.
3. **The best methods change the history rarely, and a lot at once.**

```mermaid
graph LR
    A["History grows, cached"] --> B{"Over the limit?"}
    B -->|"no"| A
    B -->|"yes"| C["Summarize the older half, once"]
    C --> D["Write the new beginning to the cache, once"]
    D --> A
```

## What a workaround really costs

People count only the first line:

| Cost | Example |
| --- | --- |
| **The extra call** | Reads what's being summarized, and writes 600 tokens |
| **The new beginning** | Everything after the change must be written to the cache again |
| **The summary travels along** | 600 tokens in every later call |
| **Detours** | The agent looks something up again because the summary left it out |
| **Mistakes** | The nut allergy is missing |
| **Waiting** | The summary takes seconds, in the middle of the chat. Do it in the background |
| **Storage and search** | For lasting memory: embeddings, a database |

With the *large* model, the summary costs about twelve times as much as in the table. That's still little, if it's done rarely.

**Is it worth it?** Shortening pays off if:

```text
tokens removed × price of reading them from the cache × turns still to come
    >  the extra call + writing the new beginning
```

Ten thousand tokens cost $0.003 per turn from the cache. Writing the new beginning of about 5,600 tokens costs $0.021, and a small model's summary $0.003. So it pays after about **nine more turns**. If the chat ends after two, do nothing.

## Does memory beat a long context?

[One study](https://arxiv.org/html/2603.04814) compared a memory of facts with simply sending everything, 100,000 tokens, with a cache:

| | Memory | Everything |
| --- | --- | --- |
| First question | $0.045 | **$0.027** |
| After 10 questions | **$0.057** | $0.059 |
| After 20 questions | **$0.070** | $0.095 |
| Right answers, two tests | 58%, 49% | **93%, 82%** |

Cheaper from the tenth question on, but clearly *less right*. It tested only one memory system, and a better one may do better. Still: cheap and wrong isn't cheap. Measure both on your own questions.

## The person who comes back

Somebody has a chat of 102,000 tokens, and writes "thanks!" the next morning. The cache is long gone:

| | This one message |
| --- | --- |
| Everything, cache expired | $0.38 |
| Everything, still cached | $0.03 |
| With a summary | $0.03 |

**So summarize when a chat falls asleep,** and not when it wakes up. If you do it while the cache is still warm, reading is cheap as well.

## Settings to start with

| Setting | Chat | Agent with tools |
| --- | --- | --- |
| Keep word for word | The last 10 to 20 messages | The last 3 to 5 tool results |
| Shorten when | About 30,000 to 50,000 tokens | About 50,000 to 100,000 |
| Shorten to | A third or less | A third or less |
| First step | Summary | Empty old tool results, and then a summary |
| Model for summaries | Small, tested | Small, tested. Large for difficult code |
| Never shorten | Instructions, limits, allergies, budgets | Instructions, the plan, names of files |

These are starting points and not laws. Test them.

## From your provider

Some APIs do it for you. With Claude, for example, as a beta feature that you switch on with a header:

```python
context_management={"edits": [
    {"type": "compact_20260112", "trigger": {"type": "input_tokens", "value": 150_000}}
]}
```

[Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction-threshold) writes the summary on the server. [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) empties old tool results, and its setting `clear_at_least` prevents breaking the cache for a few tokens.

**A trap in the bill:** the summary is an extra call, and you pay for it. But in the answer, the usual fields `input_tokens` and `output_tokens` *don't include it*. You have to add up the list `usage.iterations`. In the example from the documentation, the usual fields show 24,000 tokens, and the compaction took another 183,500. *Checked January 2027.*

## Cheaper without any technique

- **Start a new chat for a new topic.** Offer it: "This is something else. Start fresh?"
- **Shorter tool results.** Return 5 fields, and not 50. Often the biggest saving of all.
- **Short answers.** Today's answer is part of every later question.
- **Files by name.** Attach a long document once, and search in it.
- **[A helper](20-deep-agents.md)** for side tasks. Its 50 steps never reach the main chat.
- **Limits:** tokens per chat, and [money per user](../10-production/02-cost-control-and-budgets.md).

## Watch these numbers

| Number | Look closer if |
| --- | --- |
| Tokens per call, by turn | It rises without a bend |
| Share of input from the cache | Under about 70% in long chats |
| Cost per chat, the most expensive 1% | They make up most of the bill. Often so |
| Number of summaries per chat | Several within a few turns |
| Cost of extra calls, with a label of its own | Over about 10% of the answers |
| Right answers after a summary | Lower than before it |

## Key points

- Without a cache, cost grows with the square of the length. Turn on caching first.
- Shorten rarely, and by a lot. A little at each turn breaks the cache and costs more.
- Count everything: the extra call, the rewritten cache, and the mistakes.

---

**Next:** [section 9. Evaluating AI systems](../09-evaluation/README.md) · [Section overview](README.md) · [Home](../README.md)
