# Running AI for real: two viewpoints

> **In one line:** This is where the two meet every day.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **Latency** | Sends less, streams, runs steps side by side | Keeps models warm, close to users, and with enough copies |
| **Cost** | Uses a small model where it passes, and sets a cap per task | Shows cost by team, and enforces limits for users and teams |
| **Caching** | Puts fixed text first in the prompt | Turns on prompt caching, and runs the answer cache |
| **Tracing** | Names the steps, adds task and user IDs | Runs the collector and storage, samples, masks and deletes |
| **Alerts** | Says which number means trouble | Sends it to the right person, once |
| **Containers** | Writes a small image that saves and stops cleanly | Scans images, runs the cluster, sets limits |

## How it fits together

```mermaid
graph TD
    A["Developer's app"] -->|"trace with task, user, release"| C["Platform: collector"]
    C --> M["Mask private data"]
    M --> T[("Traces")]
    M --> P[("Metrics")]
    P --> AL["Alerts"]
    P --> CO["Cost for each team"]
    T --> EV["Samples for evaluation"]
```

## The same thing, from both sides

**The developer's half: labels that will be useful later:**

```python
with tracer.start_as_current_span("invoke_agent refund-agent") as span:
    span.set_attribute("app.release", RELEASE)
    span.set_attribute("app.feature", "refunds")
    span.set_attribute("app.team", "support")
    result = run(task, user)
    span.set_attribute("app.task_success", result.ok)
    span.set_attribute("app.cost_usd", result.dollars)
```

**The platform engineer's half: an alarm on the rate of spending:**

```yaml
groups:
  - name: ai-cost
    rules:
      - alert: TokenSpendSpike
        expr: |
          sum by (team) (rate(ai_cost_usd_total[1h]))
            > 3 * sum by (team) (rate(ai_cost_usd_total[1h] offset 1w))
        for: 15m
        labels: {severity: page}
        annotations:
          summary: "{{ $labels.team }} spends three times as much as last week"
```

*These are sketches with invented names, to show the split. They haven't been run.*

## Agree on this first

The labels on each trace: release, feature, team, task. Without them nobody can answer "what got expensive?"

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
