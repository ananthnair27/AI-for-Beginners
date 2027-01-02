# Surviving failures

> **In one line:** Everything you depend on will fail some day, so decide now what your users will see when it does.

## An analogy: a ship

A ship has separate watertight rooms, so that one hole doesn't sink it. It has lifeboats, and the crew practices. Nobody plans to hit a rock.

**Where the analogy breaks:** a ship hits a rock rarely. A busy AI service meets a failed or slow model call every few minutes.

## The seven tools

| Tool | What it does | For AI |
| --- | --- | --- |
| **Timeout** | Stop waiting | One for the *first token*, one for the *whole answer*, one for the *whole task* |
| **Retry** | Try again | Only for temporary errors, with growing, slightly random pauses |
| **Circuit breaker** | Stop calling something that keeps failing, and test it now and then | For each provider and tool |
| **Fallback** | Plan B | Another model, a simpler answer, a person |
| **Bulkhead** | Separate rooms | A nightly batch job mustn't use up the limits that live users need |
| **Load shedding** | Refuse some to save the rest | Turn away free users and background jobs first |
| **Idempotency** | Safe to repeat | Before a retry, be sure the payment doesn't go out twice |

### Retry with care

```python
def call_with_retry(call, tries=3):
    for attempt in range(tries):
        try:
            return call(timeout=20)
        except Temporary as error:                 # limits, overload, timeouts
            if attempt == tries - 1:
                raise
            pause = error.retry_after or 2 ** attempt
            time.sleep(pause + random.random())    # the random part matters
```

- **Don't retry** "bad request" or "not allowed". The answer won't change.
- **The random part** stops a thousand clients from all returning in the same second.
- **Retries multiply.** Three layers that each try three times make 27 calls. Retry in *one* place only.
- **Retries cost tokens.** Count them in the [budget](../10-production/02-cost-control-and-budgets.md).
- If a provider says how long to wait (`retry-after`), believe it.

## Losing the model provider

It's your most important dependency, and you don't control it.

```mermaid
graph TD
    A["Request"] --> B{"Main model working?"}
    B -->|Yes| C["Normal answer"]
    B -->|No| D{"Second model working?"}
    D -->|Yes| E["Answer from the second model"]
    D -->|No| F{"Saved answer?"}
    F -->|Yes| G["Saved answer, marked with its date"]
    F -->|No| H["Honest message, and a way to reach a person"]
```

Two independent providers at 99.5% each are both down only 0.5% × 0.5% = 0.0025% of the time. "Independent" is the catch: two companies may share the same cloud region.

**A second model isn't a light switch.** It reads your prompt differently, and calls tools differently. So:

- Keep a version of the prompt for it.
- Run your [evaluation](../09-evaluation/README.md) on it regularly.
- Send it 1% of real traffic all the time, so you *know* that it works.
- Check that your data may go there.

Losing a whole region, or your data, is the subject of [High availability and disaster recovery](08-high-availability-and-disaster-recovery.md).

## Failing gracefully

Between "perfect" and "down" there are many useful steps:

| Trouble | Still useful |
| --- | --- |
| The best model is overloaded | A smaller model, with shorter answers |
| The reranker is slow | Skip it. Results are slightly worse |
| The search index is down | Say so, and link to the documents. **Don't** answer from memory |
| A tool is down | Do the rest, and say what's missing |
| Everything is slow | Accept the request and email the answer |

The third row matters most. Without its sources, a RAG assistant that carries on will make things up in a confident voice. Sometimes stopping *is* the graceful way.

## Long-running agents

A ten-minute task will meet a restart sooner or later.

- **Save the state after each step,** so that it can [continue](../08-agentic-ai/08-langchain-langgraph-langfuse.md).
- **Use a queue.** Accept the job, do it in the background, and report back.
- **Record before and after each action** that changes something: "about to pay", "paid".
- **When you aren't sure** whether the payment went through, *check*. Don't repeat it.
- **Detect being stuck:** no progress in N steps means stop and ask.
- **Shut down politely.** On a restart, finish the current step and save, instead of dying in the middle.

More on this: [Agents that survive failures](09-agents-that-survive-failures.md).

## Surprises from suppliers

| Surprise | Protection |
| --- | --- |
| A model is switched off | Read the notices, keep a list of every model you use with its end date, and test the successor months ahead |
| The "latest" model changes | Pin an exact version |
| Lower limits | Know your limits, and alert at 70% |
| A price rise | Cost per task on a chart |
| Slower at busy times | Timeouts, a second model |

A real case: when OpenAI [closed its fine-tuning service](https://developers.openai.com/api/docs/deprecations) in December 2026, customers had been told months ahead. Those who kept a list were ready.

## Break it on purpose

**Chaos engineering** means causing failures in a controlled way, to see whether plan B works. Begin in a test system, in office hours:

1. Block the model provider. What does a user see?
2. Make every model call take 30 seconds.
3. Return an empty search result for everything.
4. Make a tool return nonsense.
5. Kill an agent halfway through a task.
6. Use up the token limit.

A fallback that has never been used is only a theory.

## Key points

- Give every outside call a timeout, a limited retry and a plan B.
- A second model must be tested and in use *before* the bad day.
- If the sources are missing, don't let it answer from memory.

---

**Next:** [Changing things safely](04-changing-things-safely.md) · [Section overview](README.md) · [Home](../README.md)
