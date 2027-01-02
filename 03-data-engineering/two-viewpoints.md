# Data engineering: two viewpoints

> **In one line:** Here the "developer" is often a data engineer who writes the pipelines, and the platform engineer runs what they run on.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **ETL and ELT** | Writes the transformations and their tests | Runs the orchestrator, the warehouse and the schedules |
| **Streaming** | Writes the logic: windows, late events | Runs Kafka or its managed version, and watches the lag |
| **Quality checks** | Says what "correct" means for each table | Makes it easy to add checks, and stops bad data from being published |
| **Lineage** | Names inputs and outputs clearly | Collects lineage automatically from each run |
| **Residency and access** | Labels sensitive columns | Keeps data in the right region, and enforces access by role |
| **Index for RAG** | Writes extraction, splitting and metadata | Runs change events, the vector store, backups and blue-green switches |
| **Deletion** | Handles "deleted" as an event of its own | Proves that the data is gone, including from backups after the agreed time |
| **Semantic layer** | Writes metrics, synonyms and tests, and the agent's tool | Runs the layer, keeps rights and definitions the same for dashboards and agents |

## How it fits together

```mermaid
graph TD
    A["Source systems"] --> B["Platform: change events, storage, schedules"]
    B --> C["Developer: clean, join, test"]
    C --> D{"Checks pass?"}
    D -->|Yes| E["Platform: publish"]
    D -->|No| F["Platform: keep the last good version, alert the owner"]
    E --> G["Models, search, dashboards"]
```

## The same thing, from both sides

**The developer's half: a step that is safe to repeat:**

```python
def load_day(day):
    rows = transform(read_raw(day))
    assert rows, f"no rows for {day}"           # stop, and don't publish nothing
    replace_partition("clean_orders", day, rows)  # replace, never append
```

**The platform engineer's half: an alert on freshness:**

```yaml
groups:
  - name: data-freshness
    rules:
      - alert: CleanOrdersStale
        expr: time() - clean_orders_last_success_timestamp_seconds > 7200
        for: 10m
        labels: {severity: page, owner: orders-data}
        annotations:
          summary: "clean_orders has not been updated for over 2 hours"
```

*These are sketches with invented names, to show the split. They haven't been run.*

## Agree on this first

A data contract: fields, types, meaning, freshness, and who is called when it breaks.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
