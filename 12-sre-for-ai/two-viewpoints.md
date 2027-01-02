# SRE for AI: two viewpoints

> **In one line:** The platform or SRE team runs the service, and the developer runs it with them. "You build it, you help run it."

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **SLOs** | Says what users need, above all for quality | Measures it, shows it, and raises the alarm |
| **Error budget** | Slows down when it's used up | Keeps the count that both accept |
| **Retries and fallbacks** | Makes actions safe to repeat, and prepares the prompt for model B | Offers timeouts, circuit breakers and a second provider at the gateway |
| **Releases** | Small changes, each with an evaluation | Shadow, canary and rollback, as one button |
| **Capacity** | Estimates requests and tokens before launch | Turns this into GPUs or limits, and adds room |
| **Incidents** | Explains strange answers, fixes the cause | Leads, communicates, and flips the switches |
| **Runbooks** | Writes the part about the feature | Keeps them short, tested and easy to find |
| **High availability** | Keeps state out of the app, and makes parts optional | Three zones, replicas, and automatic failover |
| **Disaster recovery** | Says which data can be made again, and repeats unfinished actions safely | Backups in another account, the second region, and drills with a stopwatch |

## How it fits together

```mermaid
graph TD
    A["Alarm: quality is burning"] --> B["Platform: leads, checks the last release"]
    B --> C{"Recent release?"}
    C -->|Yes| D["Platform: rolls back"]
    C -->|No| E["Developer: reads failing traces"]
    E --> F["Both: search, provider, data?"]
    D --> G["Developer: finds the cause, adds a test"]
    F --> G
```

## The same thing, from both sides

**The developer's half: a planned answer for bad days:**

```python
def answer(question, user):
    try:
        passages = search(question, user, timeout=2)
    except SearchDown:
        return Reply("I can't reach our documents right now. "
                     "I've asked a person to get back to you.", handover=True)
    if not passages:
        return Reply("I don't have that information.", handover=True)
    return write_answer(question, passages)      # never from memory
```

**The platform engineer's half: waking someone when quality burns:**

```yaml
groups:
  - name: assistant-slo
    rules:
      - alert: QualityBudgetBurn
        # 14.4 times too fast, over an hour and still in the last 5 minutes
        expr: |
          (1 - sum(increase(answers_passed_total[1h])) / sum(increase(answers_checked_total[1h]))) > 14.4 * 0.05
          and
          (1 - sum(increase(answers_passed_total[5m])) / sum(increase(answers_checked_total[5m]))) > 14.4 * 0.05
        labels: {severity: page}
        annotations:
          runbook: "https://wiki.example/runbooks/assistant-quality"
```

*These are sketches with invented names, to show the split. They haven't been run.*

## Agree on this first

Who may switch it off at 3 a.m. The answer should be: whoever is awake.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
