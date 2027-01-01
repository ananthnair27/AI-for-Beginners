# Jaeger and Langfuse: two ways to see a request

> **In one line:** Jaeger shows where the time went in any kind of software, and Langfuse shows what was said, what it cost, and how good it was.

## An analogy: a parcel and a letter

Jaeger is parcel tracking: accepted at 9:02, in the van at 11:40, stuck in Cologne for three hours. Langfuse opens the letter and asks whether the text is any good.

**Where the analogy breaks:** nobody at the post office reads your letters. Langfuse is *made* for reading, so who may look, and for how long, matters a lot more.

## Jaeger

This is a real trace from [our lab](../labs/README.md):

![A trace with three bars: the agent took 1.0 seconds, of which the search took 848 ms and the model 186 ms](../images/jaeger-trace.png)

One look, and the discussion about a "faster model" is over. The search took 848 ms, and the model 186 ms.

**How to read a trace:**

- **Long bar without children:** the time was spent there, or you forgot to record the steps inside.
- **Bars like a staircase:** things happen one after the other. Could some run at the same time?
- **Many small equal bars:** a loop that asks for items one by one.
- **Gap between bars:** waiting, often in a queue.
- **The same tool five times:** an agent going in circles.

### How it's built

Since version 2, Jaeger [is itself built on the OpenTelemetry Collector](https://www.jaegertracing.io/docs/architecture/). For trying, one program does it all, and forgets everything at restart. In production, the jobs are separate:

```mermaid
graph TD
    A["Applications"] --> C["Collectors"]
    C -->|"when traffic is heavy"| K["Kafka"]
    K --> I["Ingesters"]
    I --> S["Storage: ClickHouse, Elasticsearch, OpenSearch or Cassandra"]
    C -->|"when it isn't"| S
    Q["Query service and website"] --> S
```

Jaeger isn't the only choice. **Grafana Tempo** does the same job with cheap object storage, and no search index to look after.

## Langfuse

[Langfuse](https://github.com/langfuse/langfuse) understands that a span is a *model call*. So it can show:

- the **prompt and the answer**, readable, and the whole conversation as a **session**
- **tokens and money** for each call, user and feature
- **scores:** from people, from rules, or from a judge that reads a sample of live answers
- **prompt versions**, and which version gave which score
- **data sets:** turn a bad answer into a test case with one click, and run experiments

```mermaid
graph TD
    A["Live traces"] --> B["Scores: judge, rules, thumbs"]
    B --> C["Bad ones become a data set"]
    C --> D["Try a new prompt on it"]
    D --> E["Release the better version"]
    E --> A
```

### Running it yourself

It's open source, and [needs](https://langfuse.com/self-hosting) a website and a worker, PostgreSQL for settings, ClickHouse for traces, Redis or Valkey for the queue, and object storage. That's six things to look after. Their cloud, or a small start, is fine for most.

## Which one do I need?

| Question | Jaeger | Langfuse |
| --- | --- | --- |
| Why was this request slow? | **Yes** | Partly |
| Which of our 30 services failed? | **Yes** | No |
| What exactly did the model answer? | Possible, and clumsy | **Yes** |
| What does the refunds feature cost? | No | **Yes** |
| Did the new prompt help? | No | **Yes** |
| Who uses it? | Developers, SRE | Also product people and subject experts |

**Only an LLM app?** Langfuse is enough. **Many services?** Jaeger or Tempo for everything, and Langfuse for the LLM part. They don't exclude each other, since both understand OpenTelemetry.

## Sending the same trace to both

The collector copies it. This is [collector-langfuse.yaml](../labs/observability/collector-langfuse.yaml):

```yaml
exporters:
  otlp_http/langfuse:
    endpoint: ${env:LANGFUSE_HOST}/api/public/otel
    headers:
      Authorization: "Bearer ${env:LANGFUSE_SECRET_KEY}"
      langfuse-project-id: ${env:LANGFUSE_PROJECT_ID}
      x-langfuse-ingestion-version: "4"

service:
  pipelines:
    traces:
      exporters: [otlp_grpc/jaeger, otlp_http/langfuse]
```

*(Based on [Langfuse's guide](https://langfuse.com/docs/opentelemetry/example-opentelemetry-collector). The collector accepts this file. It wasn't tried against a running Langfuse. Checked January 2027.)*

Two traps:

- **Don't filter away the first span** of a trace, or Langfuse can't put the rest together.
- Our lab's collector **deletes the prompts** before storing. Jaeger doesn't need them. Langfuse does, so in reality give it *its own pipeline*, which masks private data and keeps the text.

Or skip the collector, and use Langfuse's own library. One decorator is enough for a start:

```python
from langfuse import observe

@observe()
def answer(question):
    ...
```

## One ID to tie it all together

Write the **trace ID** into each log line, and show it in the error message that a user sees ("Reference: e504b74"). Then a complaint leads to the trace, the trace to the prompt, and the prompt to the version. Without it, you search by time and hope.

## Key points

- Jaeger for *where the time went*, Langfuse for *what was said and how good it was*.
- Both take OpenTelemetry, so record once and send twice.
- Prompts are private data. Decide who reads them, and when they're deleted.

---

**Next:** [The LLM gateway](10-llm-gateway.md) · [Section overview](README.md) · [Home](../README.md)
