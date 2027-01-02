# 3. Data engineering

Every model in this repository is built on data that somebody had to collect, clean, move and look after. That work is **data engineering**, and it often decides whether an AI project succeeds.

**You need:** [section 1](../01-the-big-picture/README.md). Reading [from data to a working model](../02-machine-learning/03-from-data-to-model.md) first helps.

## Lessons

1. [Why data matters](01-why-data-matters.md): garbage in, garbage out, and who does what
2. [Databases, warehouses, lakes and lakehouses](02-warehouses-lakes-and-lakehouses.md): where data lives
3. [ETL and ELT](03-etl-and-elt.md): how data gets there
4. [Batch and streaming](04-batch-and-streaming.md): all at once, or as it happens
5. [Organizing data for questions](05-data-modeling.md): facts, dimensions and history
6. [Quality, lineage and governance](06-quality-lineage-and-governance.md): trusting your data
7. [The tools](07-the-data-toolbox.md): what each one is for
8. [Snowflake and Databricks](08-snowflake-and-databricks.md): why everyone talks about them
9. [Data for AI](09-data-for-ai.md): what changes when the reader is a model
10. [Pipelines for RAG and agents](10-pipelines-for-rag-and-agents.md): keeping an index correct, fresh and private
11. [Preparing training data](11-preparing-training-data.md): cleaning, splitting, labeling
12. [Watching data for AI](12-watching-data-for-ai.md): checks, drift and alarms
13. [Data terms in one place](13-data-terms.md): a reference to come back to
14. [The semantic layer](14-semantic-layer.md): one definition for each number, for people and agents

## The whole journey in one picture

```mermaid
graph LR
    A["Sources<br/>apps, sensors, files"] --> B["Ingest<br/>batch or streaming"]
    B --> C["Store<br/>lake, warehouse, lakehouse"]
    C --> D["Transform<br/>clean, join, model"]
    D --> E["Serve"]
    E --> F["Dashboards"]
    E --> G["ML models"]
    E --> H["RAG and agents"]
```

Quality checks, lineage, security and scheduling run underneath every step.

## Check yourself

<details><summary>What is the difference between ETL and ELT?</summary>

The order. ETL cleans and reshapes data before loading it. ELT loads the raw data first and transforms it inside the warehouse, where computing power is easy to add.
</details>

<details><summary>A dashboard needs yesterday's sales each morning. Batch or streaming?</summary>

Batch. Nobody acts on the data until morning, so streaming would add cost and complexity for nothing.
</details>

<details><summary>What does a lakehouse add to a data lake?</summary>

A table format that tracks which files make up a table. That brings reliable updates, history and rules about structure, which a plain folder of files doesn't have.
</details>

<details><summary>Your data is stored in Germany by a company based in another country. Is that residency or sovereignty?</summary>

Where it's stored is residency. Which country's laws can reach it is sovereignty. Storing data in Germany settles the first question, not always the second.
</details>

<details><summary>Why should a pipeline be idempotent?</summary>

Because it will be re-run. Jobs fail halfway and get repeated, and an idempotent pipeline gives the same result however many times it runs, with no duplicates.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
