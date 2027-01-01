# ETL and ELT

> **In one line:** Both move data from where it's made to where it's used. ETL cleans it on the way, and ELT cleans it after it arrives.

The letters stand for:

- **Extract:** copy data out of the source.
- **Transform:** clean, join and reshape it.
- **Load:** write it to the destination.

## An analogy: groceries

- **ETL** is washing and chopping the vegetables *before* they go in the fridge. The fridge stays neat and holds only what you planned for. If you wanted the carrots whole, it's too late.
- **ELT** is putting everything in the fridge as it is, and chopping when you cook. You need a bigger fridge, but you can make any dish later.

```mermaid
graph LR
    subgraph L["ELT"]
        S2["Source"] --> L2["Load raw"] --> T2["Transform inside the warehouse"]
    end
    subgraph T["ETL"]
        S1["Source"] --> T1["Transform on a separate server"] --> L1["Load into the warehouse"]
    end
```

## Why ELT became common

ETL grew up when warehouse storage and computing were expensive, so you loaded only what you needed. Cloud warehouses made storage cheap and let you add computing power for a few minutes at a time. Loading everything and transforming it there became practical.

| | ETL | ELT |
| --- | --- | --- |
| **Raw data kept?** | Often not | Yes |
| **Changing your mind later** | Extract everything again | Re-run the transformation |
| **Where the work happens** | A separate system | The warehouse or lakehouse |
| **Skills** | Often special tools | Mostly SQL |
| **Good when** | Sensitive data must be removed *before* it lands, or the destination is small | You have a cloud platform, and needs keep changing |
| **Watch out for** | Slow to change | Raw personal data sitting in the warehouse, and rising compute bills |

Many teams do both: mask personal details before loading (a small "T"), then do the rest inside.

## Extracting: full or incremental

- **Full load:** copy everything every time. Simple, and fine for small tables.
- **Incremental load:** copy only what changed since last time. You remember the latest timestamp you've seen, called a **high-water mark**.
- **Change data capture (CDC):** read the database's own log of changes. It catches every insert, update and **delete**, with little load on the source. A timestamp check misses deleted rows, because they're gone.

## What "transform" usually means

- Remove duplicates
- Fix types and formats, so that `"20.50"` becomes a number
- Standardize, so that `" Ana@Example.com "` becomes `ana@example.com`
- Handle missing values
- Join tables, such as orders with customers
- Summarize, such as sales per day
- Mask or remove personal data

## See one run

[`09_mini_etl.py`](../examples/09_mini_etl.py) is a working pipeline in about 90 lines, with SQLite as the warehouse:

```text
day 1      : extracted 5, loaded 2, quarantined [(3, 'missing email'), (4, 'negative amount')]
    warehouse now has 2 orders worth 35.50
day 1 again: extracted 0, loaded 0, quarantined []
    warehouse now has 2 orders worth 35.50
day 2      : extracted 2, loaded 2, quarantined []
    warehouse now has 3 orders worth 80.50
```

Five rows came in on day 1. One was a duplicate and two were bad, so two were loaded. Running it again changed nothing.

## Habits of a dependable pipeline

| Habit | Why |
| --- | --- |
| **Idempotent** | Running twice gives the same result. Use an **upsert** (update if it exists, insert if not) instead of blindly adding rows |
| **Quarantine bad rows** | Dropping them silently hides problems. Set them aside with a reason |
| **Keep the raw copy** | You can rebuild after a bug |
| **Backfill** | Be able to re-run for past dates when the logic changes |
| **Alert on silence** | "Zero rows arrived" is a failure, even though nothing crashed |
| **Retry** | Networks fail. Try again, waiting a little longer each time |

The example's high-water mark has a known weakness: a row that arrives late with an old timestamp is missed. Real pipelines re-read a short overlap, which is safe because loading is idempotent.

## Orchestration

Real pipelines have many steps that depend on each other. An **orchestrator** runs them in order, retries failures and alerts someone. The steps form a **DAG** (directed acyclic graph), which means a flowchart with no loops.

## Related terms

- **Reverse ETL:** sends finished data from the warehouse *back* to business tools, such as a customer score into the sales app.
- **Zero-ETL:** a platform connects two systems so that data appears without a pipeline you maintain. It's convenient, mostly within one vendor's products. You still have to clean and model the data.

## Key points

- ETL transforms before loading, and ELT after.
- ELT keeps the raw data, so you can change your mind.
- Build every pipeline expecting it to fail halfway and be run again.

---

**Next:** [Batch and streaming](04-batch-and-streaming.md) · [Section overview](README.md) · [Home](../README.md)
