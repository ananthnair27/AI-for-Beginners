# Batch and streaming

> **In one line:** Batch processes a pile of data on a schedule, and streaming processes each event soon after it happens.

## An analogy: laundry and dishes

You do **laundry in batches**. You wait for a full basket, because running the machine for one sock is wasteful. A **sushi conveyor belt** is streaming. Plates keep coming, and you deal with each as it passes.

| | Batch | Streaming |
| --- | --- | --- |
| **Data is** | Bounded: it has an end | Unbounded: it never ends |
| **Runs** | Hourly, nightly | All the time |
| **Delay** | Minutes to hours | Milliseconds to seconds |
| **Cost and effort** | Lower | Higher |
| **Fixing a mistake** | Run it again | Harder: replay the events |
| **Examples** | Payroll, monthly reports, model training | Fraud checks, live tracking, sensor alarms |

**Micro-batch** sits in between: a small batch every few seconds or minutes. It's often fresh enough.

## Which one do I need?

Ask: **what would somebody do differently if this data were an hour fresher?** If the answer is "nothing", use batch. Many requests for "real time" are satisfied by every 15 minutes.

Choose streaming when the value disappears quickly. Spotting a stolen card tomorrow is no use.

## How streaming works

```mermaid
graph LR
    P1["App"] --> K["Event log<br/>for example Kafka"]
    P2["Sensor"] --> K
    K --> S["Stream processor<br/>for example Flink"]
    S --> A["Alert"]
    S --> D["Lakehouse table"]
    K --> D
```

- An **event** is a record that something happened: "card 123 paid $40 at 10:02:07".
- **Producers** write events, and **consumers** read them.
- A **topic** is a named stream, such as `payments`. It's split into **partitions** so that many machines can share the work. Order is kept within a partition, not across all of them.
- The log **keeps events for a while**. A new consumer can start from the beginning, and a fixed consumer can replay.

[Apache Kafka](https://kafka.apache.org/) is the best-known event log. Since [version 4.0](https://kafka.apache.org/blog/2025/03/18/apache-kafka-4.0.0-release-announcement/) it no longer needs ZooKeeper, a separate system that older tutorials tell you to set up first.

## The tricky part: late data

A phone goes through a tunnel. A click made at 10:00:55 arrives at 10:02. So there are two clocks:

- **Event time:** when it happened.
- **Processing time:** when it reached you.

To count clicks per minute, group by *event* time. But how long do you wait before declaring a minute finished? A **watermark** is the system's estimate: "I've probably seen everything up to this time."

[`10_streaming_windows.py`](../examples/10_streaming_windows.py) shows it happening:

```text
click at  62s  watermark  42s
click at  55s  watermark  42s  (out of order, still counted)
click at  70s  watermark  50s
click at  85s  watermark  65s
    window 0-60s closes with 3 clicks
click at 125s  watermark 105s
click at  40s  too late, window 0-60s already closed
```

Waiting longer is more accurate and slower. There's no perfect setting, only a choice.

### Kinds of window

- **Tumbling:** back to back, such as every minute.
- **Sliding** (or *hopping*): overlapping, such as the last 5 minutes, updated each minute.
- **Session:** a burst of activity, ended by a quiet gap.

## Delivery promises

| Promise | Meaning | Risk |
| --- | --- | --- |
| **At most once** | Sent once, never retried | Lost events |
| **At least once** | Retried until confirmed | Duplicates |
| **Exactly once** | The *effect* happens once | Most complex, and only within systems that support it |

A practical recipe is at-least-once delivery with [idempotent](03-etl-and-elt.md) writes, so that duplicates do no harm.

## Lambda and kappa

- **Lambda architecture:** run a batch path for accuracy and a streaming path for speed. You write the logic twice.
- **Kappa architecture:** use only streaming, and replay the log when you need to recompute.

Newer tools blur the line by letting one piece of code run either way.

## Streaming and AI

- **Fraud and recommendations** need features computed from the last few minutes.
- **RAG** needs the index updated when a document changes, or answers go stale.
- **Agents** can be triggered by events, such as a new support ticket.

## Key points

- Start with batch, and stream when the delay really costs something.
- Event time and processing time differ, and watermarks decide how long to wait.
- Assume duplicates, and make writes idempotent.

---

**Next:** [Organizing data for questions](05-data-modeling.md) · [Section overview](README.md) · [Home](../README.md)
