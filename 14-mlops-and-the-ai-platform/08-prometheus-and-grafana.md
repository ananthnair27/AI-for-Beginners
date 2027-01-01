# Prometheus and Grafana

> **In one line:** Prometheus collects numbers and raises alarms, and Grafana draws them so that people understand them in seconds.

## An analogy: a meter reader

Your gas meter only counts upward. A meter reader comes by regularly and writes down the number. From two readings you know how much you used in between. That's Prometheus: it walks past each service every 15 seconds and writes down its counters. Grafana is the neat yearly chart that comes with the bill.

**Where the analogy breaks:** your gas meter never goes back to zero. A program's counter does, at every restart. Prometheus notices this and corrects for it.

## How Prometheus works

Your application shows its numbers on a web page, `/metrics`:

```text
assistant_requests_total{feature="refunds",status="ok"} 106
assistant_requests_total{feature="refunds",status="error"} 2
```

Prometheus *fetches* that page (*pull*). So it also notices when a service doesn't answer at all: the built-in metric `up` becomes 0.

```mermaid
graph TD
    P["Prometheus: fetches and stores"] -->|"every 15 s"| A["Assistant /metrics"]
    P -->|"every 15 s"| V["vLLM /metrics"]
    P -->|"every 15 s"| D["GPU exporter /metrics"]
    G["Grafana"] -->|"PromQL"| P
    P -->|"a rule is true for 5 minutes"| M["Alertmanager"]
    M --> T["Phone, chat, ticket"]
```

### The types

| Type | Behaves like | Use for |
| --- | --- | --- |
| **Counter** | Only goes up | Requests, errors, tokens, dollars |
| **Gauge** | Up and down | Queue length, requests in progress, memory |
| **Histogram** | Counts in buckets: under 0.5 s, under 1 s... | Times and sizes, for P50 and P95 |

```python
REQUESTS = Counter("assistant_requests_total", "Finished requests", ["feature", "status"])
SECONDS = Histogram("assistant_request_seconds", "Time for a whole request", ["feature"],
                    buckets=(0.1, 0.25, 0.5, 1, 2, 4, 8))
```

A P95 from a histogram is an *estimate*, and can't be finer than the buckets. Put bucket borders near your limits. The usual defaults end at 10 seconds, which is too short for many LLM answers.

### The one big mistake: too many labels

Each combination of label values is stored as its own series:

```text
5 features × 3 statuses × 4 models            =         60 series
5 features × 3 statuses × 4 models × 1M users = 60,000,000 series
```

The second one brings Prometheus down. It's called a **cardinality explosion**. Never use a user ID, a request ID or a question as a label. Those belong in traces.

## PromQL: five patterns for nearly everything

| Question | Query |
| --- | --- |
| **How many per second?** | `sum by (feature) (rate(assistant_requests_total[5m]))` |
| **What share fails?** | `sum(rate(assistant_requests_total{status="error"}[5m])) / sum(rate(assistant_requests_total[5m]))` |
| **How slow are the slow ones?** | `histogram_quantile(0.95, sum by (le) (rate(assistant_request_seconds_bucket[5m])))` |
| **What does it cost per hour?** | `sum(rate(assistant_cost_usd_total[5m])) * 3600` |
| **Is it there?** | `up{job="assistant"} == 0` |

`rate` turns an ever-growing counter into "per second". Always take the `rate` first and the `sum` second, or a restart gives you nonsense.

And never average percentiles. The average of five servers' P95 isn't the P95 of all. Add up the buckets, as above, and calculate once.

## What to measure for AI

**From your application:** requests, errors, time, tokens, cost, tool failures, refusals, and the share of checked answers that pass.

**From the model server.** vLLM [offers these](https://docs.vllm.ai/en/latest/usage/metrics.html) by itself:

| Metric | Tells you |
| --- | --- |
| `vllm:time_to_first_token_seconds` | How long users see nothing |
| `vllm:inter_token_latency_seconds` | How smoothly it writes |
| `vllm:num_requests_waiting` | The queue. **The best number for autoscaling** |
| `vllm:kv_cache_usage_perc` | How full the memory for conversations is |
| `vllm:prefix_cache_hits` | Whether shared beginnings are reused |

**From the GPU:** use, memory, temperature and errors, with NVIDIA's DCGM exporter.

**From the gateway:** money and tokens by team, blocked requests, fallbacks. See [lesson 10](10-llm-gateway.md).

## Grafana

Grafana stores nothing itself. It asks Prometheus, Jaeger, Loki or a database, and draws. This is the dashboard from [our lab](../labs/README.md), after a few minutes with pretend traffic:

![Six charts: requests per second, errors, P50 and P95 time, quality, dollars per hour and tokens per second](../images/grafana-dashboard.png)

Look at the third chart. The typical answer takes 0.3 seconds, and the slow ones more than a second. An average would have hidden that one search in ten is slow.

### A dashboard that helps at 3 a.m.

1. **First row: are users fine?** Traffic, errors, time, quality. Compared with the target.
2. **Second row: what has changed?** Cost, tokens, releases marked as vertical lines.
3. **Below: causes.** Queue, GPU, each tool, each provider.
4. **Six to ten charts.** If nobody has used a chart for a year, delete it.
5. **Store it as a file** in Git, like our [assistant.json](../labs/observability/grafana/dashboards/assistant.json). Then it's reviewed, and can't be lost.

Two memory aids for what to show: **RED** for services (rate, errors, duration), and **USE** for machines (utilization, saturation, errors). The *four golden signals* are almost the same: latency, traffic, errors, saturation. For AI, add a fifth: **quality**.

## Alerts

```yaml
- alert: AnswersGettingWorse
  expr: assistant:quality:ratio_10m < 0.90
  for: 5m                                   # not for a single bad moment
  labels: {severity: page}
  annotations:
    summary: "Only {{ $value | humanizePercentage }} of checked answers pass"
    runbook: "https://wiki.example/runbooks/assistant-quality"
```

The [rules in the lab](../labs/observability/alerts.yaml) were tested with `promtool`, which can simulate half an hour of data in a second. Alerts are code. Test them.

- **Wake people for symptoms, not causes.** "Users wait 5 seconds" is worth it. "CPU is at 90%" isn't.
- **Each alert needs an action.** If the action is "look at it tomorrow", make it a ticket.
- **Link a runbook.**
- **Better than a fixed limit:** alert on how quickly you use up your [error budget](../12-sre-for-ai/02-slos-and-error-budgets.md).
- **Small numbers lie.** One bad answer of two checked is 50%. Require a minimum count.

*Alertmanager* then groups fifty alerts into one message, sends it to the right team, and stays quiet during planned work.

## When one Prometheus isn't enough

A single Prometheus keeps data on one disk, usually for some weeks. For many clusters or years of history, systems such as **Thanos**, **Mimir** or **VictoriaMetrics** store it centrally and understand the same PromQL.

## Key points

- Counters with `rate`, histograms for percentiles, and few label values.
- A good dashboard first says whether users are fine, and then why not.
- Alert on what users feel, with an action and a runbook.

---

**Next:** [Jaeger and Langfuse: two ways to see a request](09-jaeger-and-langfuse.md) · [Section overview](README.md) · [Home](../README.md)
