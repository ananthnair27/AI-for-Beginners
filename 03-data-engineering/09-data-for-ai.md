# Data for AI

> **In one line:** Models and agents are a new kind of reader, one that never complains when the data is wrong.

A person looking at a dashboard may say "that can't be right". A model won't. So data for AI needs the usual care, plus a few extra things.

*Some terms here, such as embeddings and RAG, get full lessons later. A one-line explanation is enough for now.*

## What each kind of AI needs

| | Classic ML | LLM training and fine-tuning | RAG | Agents |
| --- | --- | --- | --- | --- |
| **Data** | Tables of features | Large amounts of text, or good examples | Your documents | Live systems |
| **Watch for** | Leakage, drift | Duplicates, private data, licensing | Old versions, permissions | Wrong records leading to wrong actions |
| **Freshness** | At retraining | At training | Whenever a document changes | Now |

## Features and feature stores

A **feature** is an input to a model, such as "number of purchases in the last 30 days".

The classic bug is **training-serving skew**. A data scientist computes the feature one way in a notebook, and an engineer computes it slightly differently in the app. The model sees one thing in training and another in real life.

A **feature store** defines each feature once and serves it to both. It also gives **point-in-time correct** data: what you would have known *on that day*, not what you know now. [Feast](https://github.com/feast-dev/feast) is an open source example.

## Labels

Supervised learning needs [answers](../02-machine-learning/02-types-of-learning.md). Ways to get them:

- **People label them.** Write clear guidelines, and have two people label the same items. If they often disagree, the task is unclear. **Cohen's kappa** measures agreement beyond chance.
- **Use what happened.** The customer did cancel. Free labels, which arrive late.
- **Active learning.** The model asks for labels on the items it's least sure about.
- **Let an LLM label, and check a sample.** Fast and cheap, but it copies the LLM's mistakes.

## Synthetic data

Made-up data that looks like the real thing. It's useful when examples are rare or private, such as unusual fraud. The risks: it can miss the strange cases that matter most, it can still leak private details, and training again and again on model output can make models worse, which is called **model collapse**. Always test on real data.

## Unstructured data

Documents need their own pipeline:

```mermaid
graph LR
    A["Files"] --> B["Extract text, tables, images"]
    B --> C["Clean: remove headers, duplicates, private data"]
    C --> D["Split into passages"]
    D --> E["Embed: turn meaning into numbers"]
    E --> F[("Vector index")]
    A -->|"permissions, dates, owner"| F
```

It's ETL again, with new steps. All the same habits apply: make it idempotent, keep the originals, track lineage, and handle **deletes**. A document removed from the source must also leave the index, or the AI will go on quoting it. Details are in [preparing documents for RAG](../07-rag/01-preparing-documents.md).

## Version your data

Code has Git. Data changes too, and without versions you can't explain why March's model differs from April's. Record which snapshot trained which model. Table formats offer time travel, and tools such as [DVC](https://github.com/iterative/dvc) and [lakeFS](https://github.com/treeverse/lakeFS) add Git-like versioning.

## Agents reading your data

- Give them **read-only** access by default, limited to what the user they act for may see.
- Point them at **clean, documented tables**, not raw ones with names like `tbl_cust_v2_final`.
- Provide definitions through a [semantic layer](14-semantic-layer.md), so "revenue" means one thing.
- Good column descriptions used to be a courtesy. Now they are instructions.

## "Is our data ready for AI?"

- [ ] Can people find it, and does it have an owner?
- [ ] Do we know where it came from, and are we allowed to use it this way?
- [ ] Are quality checks running, and does someone act on them?
- [ ] Is it fresh enough for this use?
- [ ] Are permissions enforced for AI just as they are for people?
- [ ] Can we delete one person's data everywhere, including indexes and training sets?
- [ ] Are terms defined in writing?

You don't need all of it perfect. Pick one use case and make *its* data good.

## Key points

- AI doesn't notice bad data, so the checks must.
- Compute features the same way for training and for real use.
- Documents need pipelines, permissions and deletion, just like tables.

---

**Next:** [Pipelines for RAG and agents](10-pipelines-for-rag-and-agents.md) · [Section overview](README.md) · [Home](../README.md)
