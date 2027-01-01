# Observability: knowing what's going on

> **In one line:** Monitoring tells you that something is wrong, and observability lets you find out why, even if it's a question nobody thought of before.

[Monitoring and tracing](../10-production/03-monitoring-and-tracing.md) introduced metrics, logs and traces. Here we build the system that collects them.

## An analogy: a doctor

A thermometer says 39 degrees. That's **monitoring**: a known number with a known limit. The doctor then asks when it began, listens, and takes blood. That's **observability**: enough ways of looking to find a cause that wasn't on a list.

**Where the analogy breaks:** a doctor can examine you again tomorrow. Yesterday's failed request is gone, unless you recorded it at the time.

## Four kinds of signal

| Signal | What it is | Best question | Cost |
| --- | --- | --- | --- |
| **Metrics** | Numbers over time | *Is* something wrong? Since when? | Low, and the same for 10 or 10 million requests |
| **Traces** | The path of one request | *Where* is it slow or broken? | Grows with traffic, so keep a sample |
| **Logs** | What a program wrote down | *What* exactly happened? | High, if you aren't careful |
| **Evaluations** | Scores for the quality of answers | Is it *right*? | One more model call per score |

The fourth is special to AI. The first three can be perfect while the assistant gives wrong refund rules to everybody.

**How they work together:** a metric raises the alarm, a trace shows the place, and a log or the recorded prompt shows the reason.

```mermaid
graph TD
    A["Alarm from a metric: P95 is 4 seconds"] --> B["Dashboard: only the refunds feature, since 14:05"]
    B --> C["Trace of one slow request: the search took 3.1 s"]
    C --> D["Log of the search: index is being rebuilt"]
    D --> E["Repair, and a test or alert for next time"]
```

## The stack

Each tool has one job. Here is the common open source set:

```mermaid
graph TD
    A["Application and agents"] -->|"traces"| C["OpenTelemetry Collector"]
    G["LLM gateway"] -->|"traces"| C
    C -->|"all kinds of request"| J["Jaeger: traces"]
    C -->|"LLM calls"| L["Langfuse: prompts, scores, cost"]
    P["Prometheus: numbers and alerts"] -->|"asks every 15 seconds"| A
    P -->|"asks"| G
    P -->|"asks"| V["GPU and model servers"]
    F["Grafana: dashboards"] --> P
    F --> J
    P --> M["Alertmanager: who gets woken?"]
```

| Tool | Job | Lesson |
| --- | --- | --- |
| **OpenTelemetry** | The common language, and libraries to speak it | This one |
| **Collector** | Receives, cleans, and passes on | This one |
| **Prometheus** | Stores numbers, evaluates alert rules | [8](08-prometheus-and-grafana.md) |
| **Grafana** | Shows them | [8](08-prometheus-and-grafana.md) |
| **Jaeger** | Stores and shows traces of any software | [9](09-jaeger-and-langfuse.md) |
| **Langfuse** | Traces made for LLMs, with prompts and scores | [9](09-jaeger-and-langfuse.md) |
| **Loki** or Elasticsearch | Stores logs | |
| **Alertmanager** | Groups alerts, and sends them to the right person | [8](08-prometheus-and-grafana.md) |

You can run most of it on your own computer: [labs/observability](../labs/README.md).

## OpenTelemetry

Before it existed, each monitoring product had its own library. Changing the product meant changing all your code. OpenTelemetry (OTel) separates the two: your code speaks one language, and you choose the tools behind it.

### Spans

A trace is a tree of **spans**. Each has a name, a start and an end, a parent, and **attributes**:

```python
with tracer.start_as_current_span("chat small-model") as span:
    answer = call_model(question)
    span.set_attribute("gen_ai.operation.name", "chat")
    span.set_attribute("gen_ai.request.model", "small-model")
    span.set_attribute("gen_ai.usage.input_tokens", answer.tokens_in)
    span.set_attribute("gen_ai.usage.output_tokens", answer.tokens_out)
```

Many libraries create spans for you (*auto-instrumentation*). Add your own for the steps that matter in *your* product.

### Names for AI

Because everyone uses the same names, tools understand them. Jaeger shows small icons for agents, searches and model calls, only because of these:

| Kind | Examples |
| --- | --- |
| **Names of spans** | `chat {model}`, `invoke_agent {name}`, `execute_tool {name}` |
| **Attributes** | `gen_ai.operation.name`, `gen_ai.provider.name`, `gen_ai.request.model`, `gen_ai.usage.input_tokens` |
| **Metrics** | `gen_ai.client.token.usage`, `gen_ai.client.operation.duration` |

> **Changing quickly.** These [conventions](https://www.dash0.com/knowledge/opentelemetry-genai-semantic-conventions-explained) are still marked as *in development* and have their own repository since June 2026, so names can change. Set them in one helper function, and not in fifty places. *Checked January 2027.*

### Following a request across services

How does the trace stay whole when the app calls the gateway, and the gateway calls a model server? Each call carries a small header, `traceparent`, with the trace's number and the parent span. It's called **context propagation**. If a trace ends suddenly in the middle, somebody didn't pass that header on. Queues are a common place to lose it.

## The Collector

Applications could send straight to Jaeger. Put a collector in between, and you get one place to:

- **remove private data** before anyone stores it
- **choose which traces to keep**
- **send the same data to two tools**, or change a tool, without touching any application
- **hold data for a moment** when a tool is down

This is the heart of [our collector's settings](../labs/observability/collector.yaml):

```yaml
processors:
  attributes/private:                 # remove what should never be stored
    actions:
      - {key: user.email, action: delete}
      - {key: gen_ai.input.messages, action: delete}
  tail_sampling:                      # decide after the whole trace has arrived
    decision_wait: 5s
    policies:
      - {name: errors, type: status_code, status_code: {status_codes: [ERROR]}}
      - {name: slow, type: latency, latency: {threshold_ms: 1000}}
      - {name: a-few-normal-ones, type: probabilistic, probabilistic: {sampling_percentage: 10}}
```

### Head or tail sampling?

Keeping every trace is expensive, so you keep some.

| | Decides | Good | Bad |
| --- | --- | --- | --- |
| **Head** | At the start, by luck | Simple and cheap | Throws away most errors, since it doesn't know them yet |
| **Tail** | At the end | Keeps errors and slow ones | The collector must hold all traces in memory, and all spans of a trace must reach the *same* collector |

Count your metrics from **all** requests, before any sampling. Otherwise your error rate is that of your selection: here it would look far too high.

## Key points

- Metrics say that, traces say where, logs say why, and evaluations say whether it's right.
- Let your code speak OpenTelemetry, and put a collector in front of the tools.
- Keep all errors and slow requests, and a small part of the normal ones.

---

**Next:** [Prometheus and Grafana](08-prometheus-and-grafana.md) · [Section overview](README.md) · [Home](../README.md)
