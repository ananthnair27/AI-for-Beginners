# Load balancing and scaling agents

> **In one line:** An agent is a long conversation and not a quick request, so send each step to where its history is, keep its state outside the worker, and limit the slowest thing behind it.

## An analogy: a doctor's practice

With a cold, any doctor will do. With a long illness, you want the doctor who knows your file, because a new one has to read 200 pages first. But if your doctor is ill, you don't wait a month. You take another one, *and the file is in the office*, so that this is possible.

**Where the analogy breaks:** reading your file again costs a doctor minutes, once. For an agent without a cache, the whole file is read again at *every* step.

## Why ordinary load balancing isn't enough

| | A web request | An agent's task |
| --- | --- | --- |
| **Takes** | Milliseconds | Seconds to days |
| **Cost** | All about the same | One can cost 1,000 times another |
| **Waits for** | A database | Models, tools, people |
| **Number of requests tells you** | How busy you are | Almost nothing |

Google [describes the trap](https://developers.googleblog.com/scaling-real-time-ai-agents-with-session-aware-load-balancing/) for live agents: a server with 20 silent sessions looks idle, until everybody speaks at once. So count **active sessions** as well as processor use.

## Balance in three places

```mermaid
graph TD
    U["Users and events"] --> L1["1. Balancer: any worker will do"]
    L1 --> Q["Queue"]
    Q --> W1["Worker"]
    Q --> W2["Worker"]
    W1 <--> S[("State, saved after each step")]
    W2 <--> S
    W1 --> G["2. Model gateway: where is the cache?"]
    W2 --> G
    G --> M1["Model server A"]
    G --> M2["Model server B"]
    W1 --> T["3. Tool gateway: how much can this tool take?"]
    W2 --> T
```

### 1. Agent workers

Save the state after each step *outside* the worker. Then any worker can take the next step, and a crash costs one step. Use a queue, so that a rush waits in line instead of knocking the workers over.

**Add workers by the age of the oldest waiting task,** and not by processor use. An agent's worker mostly waits for answers, so its processor looks bored while the line grows.

### 2. Model calls

Each step sends the whole history again. A model server that answered the last step still has it in its [cache](../05-generative-ai-and-llms/08-the-numbers-behind-an-llm.md). So the order is: cache first, then the length of the line.

[examples/28_agent_load_balancing.py](../examples/28_agent_load_balancing.py) simulates 300 agents and four servers, with invented times:

```text
All servers are healthy
policy        cache used  mean wait  slowest 5%
round_robin          21%      11.4s      48.1s+
least_busy           22%       9.0s      16.4s+
sticky               91%       1.0s       1.5s+
cache_aware          91%       1.0s       1.5s+

One server becomes slow
policy        cache used  mean wait  slowest 5%
round_robin          13%     105.9s     681.6s+
least_busy           26%      15.3s      33.0s+
sticky               91%       1.6s       8.0s+
cache_aware          91%       1.5s       5.0s+
```

| Policy | Rule | Weak point |
| --- | --- | --- |
| **Round robin** | One after the other | Ignores everything |
| **Least busy** | The shortest line | Throws the cache away |
| **Sticky** | Always the same server | Stays with a slow or overloaded one |
| **Cache aware** | The same server, unless its line is much longer | More parts to run |

NVIDIA [measured cache use of 85 to 97%](https://docs.nvidia.com/dynamo/dev/digest/agentic-inference) for a coding agent that stays on the same worker. If you use a vendor's API, the vendor does this part. Your share is to keep the *beginning* of the prompt the same each time.

### 3. Tools

The agents scale, and your old order system doesn't. Ten agents that each start ten subagents are a hundred callers. So each tool needs:

- a limit on **calls at the same time**
- a **circuit breaker**: after several failures, stop asking for a while
- a cache for answers that don't change

MCP servers became easier here. Since [version 2026-07-28](14-mcp-in-depth.md) there are no sessions, and any copy can answer.

## Be fair

- **Limits per customer,** in tokens and in tasks at the same time. Otherwise one customer's 500 agents block everybody.
- **Two lines:** people who are waiting, and night jobs.
- **A limit on subagents:** how many, and how deep. An agent that starts agents that start agents is a bomb with a bill.
- **Say no early.** "Please try again in two minutes" is better than failing after nine paid steps.

## Long work: durable execution

An agent works for three hours, and the machine restarts. What now?

| Approach | After a crash | Tools |
| --- | --- | --- |
| **Nothing** | Starts again, and pays again | |
| **Checkpoints** | Continues from the last saved state | LangGraph |
| **Durable execution** | Each finished step is in a log, and isn't repeated. Also handles retries, timers and waiting for days | Temporal, DBOS, Inngest, Restate |

[This comparison](https://hackernoon.com/durable-execution-for-ai-agents-langgraph-dbos-inngest-and-temporal-compared) goes into detail. One problem stays with all of them: if the crash comes *after* the payment and *before* the note about it, the step runs twice. So give every action that changes something a unique number that the other side checks ([idempotency](12-agent-concepts.md)).

**When it's overkill:** if a task takes 20 seconds and can simply be started again, a retry is enough.

If a whole region fails: [Agents that survive failures](../12-sre-for-ai/09-agents-that-survive-failures.md).

## Changing versions

Old tasks are still running when you release a new version. Let them finish on the old one, and send new tasks to the new one. On shutdown, a worker stops taking work, finishes its step, and saves.

## What to measure

Age of the oldest task, active tasks per worker, cache use, time to the first word, calls waiting for each tool, tasks that were started twice, and cost per finished task.

## Key points

- State outside, workers disposable.
- For model calls, go where the cache is, unless the line there is too long.
- The weakest system behind the agents sets the limit, so protect it.

---

**Next:** [Agent identity, registries and payments](18-agent-identity-registries-and-payments.md) · [Section overview](README.md) · [Home](../README.md)
