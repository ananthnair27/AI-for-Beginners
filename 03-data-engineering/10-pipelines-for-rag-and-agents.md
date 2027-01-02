# Pipelines for RAG and agents

> **In one line:** An AI assistant is only as current, complete and discreet as the pipeline that feeds it.

*RAG means searching your documents first, and then having a model answer from what was found. [Section 7](../07-rag/README.md) covers the searching and answering. This lesson is about the plumbing.*

## An analogy: a library's catalog

A library can own every book and still fail you, if the catalog lists books that were thrown away, misses last month's arrivals, and shows the staff-only shelf to everyone. The search index is your AI's catalog. Keeping it honest is daily work.

**Where the analogy breaks:** a reader notices when the book isn't on the shelf. A model quotes the missing book with confidence.

## Four promises

| Promise | Broken when | Measure |
| --- | --- | --- |
| **Complete** | Some files were never read | Documents in the source, compared with documents in the index |
| **Fresh** | The old price is still quoted | Time from a change to the new answer |
| **Gone when deleted** | A removed policy still shows up | Deleted documents still in the index (should be 0) |
| **Private** | The intern reads the salary file | Access tests with real roles |

## The stages

```mermaid
graph LR
    A["Sources"] --> B["Detect changes"]
    B --> C["Extract text"]
    C --> D["Clean, remove duplicates"]
    D --> E["Split"]
    E --> F["Embed"]
    F --> G[("Index")]
    C --> Q["Quarantine: could not be read"]
    A -->|"who may read it"| G
```

### Detecting changes

| Way | How | Good when |
| --- | --- | --- |
| **Full scan** | Compare everything, each night | Small collections, and as a weekly safety net |
| **Modified date** | Ask for what changed since the last run | The source is reliable. **It misses deletions** |
| **Events** | The source tells you: "file updated" | You need it within seconds or minutes |
| **CDC** | Read the database's own [change log](03-etl-and-elt.md), for example with [Debezium](https://github.com/debezium/debezium) | The source is a database |

A good mixture is events for speed, plus a full comparison every night to catch the events that got lost.

### Extracting

Most quality problems begin here. Tables become soup, two columns get mixed, and scanned pages come out empty. Tools such as [Docling](https://github.com/docling-project/docling) and [Unstructured](https://github.com/Unstructured-IO/unstructured) help, and so do models that read pages as images.

- Keep the **original** and the **extracted text**, so you can improve later steps without starting over.
- Put failures in a **quarantine** and count them. A file that silently produces no text is worse than an error.
- Look at 20 extracted pages with your own eyes for every new kind of source.

### Do only what's needed

Embedding everything again each night is slow and costs money. Store a **fingerprint** (hash) of each document and compare. [`17_index_sync.py`](../examples/17_index_sync.py) does this:

```text
first run                       3 added
run again, nothing changed      3 skipped
after three changes             1 updated, 1 access changed, 1 deleted
new embedding model             2 updated
```

- Running it twice is harmless: it's [idempotent](03-etl-and-elt.md).
- A change of **access rights** doesn't need a new embedding, only new metadata. And it's urgent.
- **Deletion** needs its own step, because a deleted document never appears in the list of things to process.
- The fingerprint includes the **embedding model's name**, so changing the model updates everything.

## Changing the embedding model

Numbers from two different embedding models can't be compared, just as 20 degrees Celsius and 20 degrees Fahrenheit aren't the same. Mix them in one index, and search quietly gets worse. So replace the whole index at once:

1. Build a **second index** with the new model, while the old one keeps working.
2. Send changes to both.
3. Compare them on your [test questions](../07-rag/04-rag-metrics.md).
4. Switch over, in one step.
5. Keep the old one for a week, in case.

This is called a **blue-green** switch. Use it for a new way of splitting documents, too. [Keeping the index fresh](../07-rag/11-keeping-the-index-fresh.md) shows it with a real database.

## What to store beside each passage

| Field | Why |
| --- | --- |
| Document ID and version | Replace and delete correctly |
| Source link, title, section | Citations |
| Created, changed, valid until | Prefer the newest, hide the expired |
| Who may read it | Filter at search time |
| Language, product, region | Narrow the search |
| Fingerprint, embedding model, pipeline version | Know what to redo |

## Many customers in one system

If you serve several companies, one must never see another's data.

- **Separate indexes** are safest, and more to run.
- **One index with a customer ID on every row** is cheaper. The filter must then be added by your *code* on every query, where nobody can forget it.
- Test it: search as customer A for a sentence that only customer B has.

## Live data for agents

An index suits documents. It's the wrong place for facts that change by the minute, such as stock levels or an account balance. Let the agent [call a tool](../08-agentic-ai/02-tools-and-mcp.md) that asks the real system.

| Data | Use |
| --- | --- |
| Policies, manuals, past tickets | Search index |
| Order status, balance, stock | A tool, asking the live system |
| "How many orders last quarter?" | A query on a clean table, through a [semantic layer](14-semantic-layer.md) |
| What the user said last week | [Memory](../08-agentic-ai/03-memory-and-context.md), with their permission |

Give agents their own **read-only copy** or views, with limits on time and rows. One clumsy query from an agent shouldn't slow down the shop.

Agents also *produce* data: traces, decisions, feedback. Collect it from the first day in a proper table. It's tomorrow's test set.

## Key points

- Complete, fresh, gone when deleted, private: measure all four.
- Use fingerprints, and treat deletion and access as steps of their own.
- Documents go in the index, and live facts come through tools.

---

**Next:** [Preparing training data](11-preparing-training-data.md) · [Section overview](README.md) · [Home](../README.md)
