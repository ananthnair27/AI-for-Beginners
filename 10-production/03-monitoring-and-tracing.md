# Monitoring and tracing

> **In one line:** Record every step an agent takes, because when it goes wrong, the final answer won't tell you why.

## An analogy: the flight recorder

When a flight has a problem, investigators don't only look at where the plane landed. They replay the recorder: every instrument reading, in order.

An agent can take fifteen steps and give a wrong answer with no error message. Without a recording, you're guessing.

## Three kinds of signal

| Signal | Answers | Example |
| --- | --- | --- |
| **Metrics** | How much, how often? | Cost per day, error rate, P95 latency |
| **Logs** | What happened at this moment? | "Calendar tool timed out" |
| **Traces** | What was the whole journey? | All fifteen steps of one task |

For agents, traces are the most useful.

## What a trace looks like

A trace is made of nested **spans**, each one a timed piece of work:

```text
invoke_agent  meeting-helper                 6.2 s
├── chat  (choose the next step)             1.1 s    900 tokens in,  40 out
├── execute_tool  read_calendar              0.2 s
├── chat  (choose the next step)             1.3 s  1,000 tokens in,  45 out
├── execute_tool  send_email                 2.4 s   ← waiting for approval
└── chat  (write the final answer)           1.2 s  1,100 tokens in,  60 out
```

You can see at a glance that most of the time went on approval, not on the model.

## A common format

**OpenTelemetry** is the open standard for traces, metrics and logs across all kinds of software. It defines names for AI work too, such as the `invoke_agent`, `chat` and `execute_tool` used above. Using a standard means you can change monitoring tools without rewriting your code.

> **Changing quickly.** The AI part of OpenTelemetry is still marked as *in development*, so names may change between versions. *Checked January 2027.*

Tools that display AI traces include [Langfuse](https://github.com/langfuse/langfuse), [Arize Phoenix](https://github.com/Arize-ai/phoenix) and LangSmith. General platforms such as Grafana and Datadog also support them.

## What to watch

| Area | Examples |
| --- | --- |
| **Quality** | Thumbs up or down, a judge's score on a sample of answers |
| **Reliability** | Tool errors, step limits reached, tasks abandoned |
| **Cost and speed** | Tokens per task, P95 latency, most expensive tasks |
| **Safety** | Blocked requests, declined approvals, unusual tool use |

Pick a few numbers that would make you act. If nobody would do anything when the number changes, drop the alert.

Remember that a model can fail *politely*. The request succeeds, the status is green, and the answer is wrong. This is why you need quality signals and not just technical ones.

## Privacy

Traces can contain everything users typed, including passwords and health details. Decide what to record, mask sensitive data *before* storing it, limit who can look, and delete old traces.

## The improvement loop

```mermaid
graph LR
    A["Real use"] --> B["Traces"]
    B --> C["Find failures"]
    C --> D["Add them to the tests"]
    D --> E["Fix the prompt, tool or model"]
    E --> F["Run all the tests"]
    F --> A
```

Reading twenty real traces by hand will often teach you more than a dashboard.

## Want to build it?

[Section 14](../14-mlops-and-the-ai-platform/07-observability-foundations.md) goes deeper, with Prometheus, Grafana, Jaeger and Langfuse, and a [stack you can run](../labs/README.md) on your own computer.

## Key points

- For agents, trace everything from day one.
- Success codes don't mean correct answers.
- Protect the data inside your traces.

---

**Next:** [Containers and Kubernetes](04-containers-and-kubernetes.md) · [Section overview](README.md) · [Home](../README.md)
