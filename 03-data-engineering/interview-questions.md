# Interview questions: Data engineering

Good AI answers often turn into data answers, so these come up in AI interviews too.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>ETL or ELT: what's the difference, and when would you use each?</summary>

ETL transforms data before loading it. ELT loads the raw data first and transforms it inside the warehouse. ELT is the common choice on cloud platforms, because you keep the raw data and can redo the transformation. ETL still fits when sensitive data must be cleaned before it's stored.

*Read more:* [ETL and ELT](03-etl-and-elt.md)
</details>

<details><summary>Compare a data warehouse, a data lake and a lakehouse.</summary>

A warehouse holds clean, structured tables for analysis. A lake holds raw files of any kind, cheaply. A lakehouse adds reliable tables on top of lake files, so that one copy serves both reporting and machine learning.

*Read more:* [Databases, warehouses, lakes and lakehouses](02-warehouses-lakes-and-lakehouses.md)
</details>

<details><summary>Batch or streaming: how do you decide?</summary>

Ask how quickly someone will *act* on the data. If the answer is tomorrow morning, use batch, which is simpler and cheaper. If a decision is needed in seconds, as with fraud, use streaming.

*Read more:* [Batch and streaming](04-batch-and-streaming.md)
</details>

<details><summary>What is the difference between OLTP and OLAP?</summary>

OLTP handles many small everyday transactions, such as placing an order. OLAP answers big questions over lots of rows, such as sales by region. They use different databases, because row storage suits the first and column storage the second.

*Read more:* [Databases, warehouses, lakes and lakehouses](02-warehouses-lakes-and-lakehouses.md)
</details>

<details><summary>What is a semantic layer?</summary>

One place, between the tables and everyone who asks, where each measure, grouping and join is defined once, in business words. Dashboards, people and AI agents ask for "revenue by country", and the layer builds the same correct SQL each time. Without it, every team and every model guesses what "revenue" means.

*Read more:* [The semantic layer](14-semantic-layer.md)
</details>

## Going deeper

<details><summary>What does idempotent mean, and why does it matter in a pipeline?</summary>

Running it twice gives the same result as running it once. Pipelines fail halfway and get retried, and without this you create duplicates. Common ways: replace a whole day's data at a time, or merge on a unique key instead of adding rows.

*Read more:* [ETL and ELT](03-etl-and-elt.md)
</details>

<details><summary>What is a star schema?</summary>

A central fact table of events, such as sales, surrounded by dimension tables that describe them, such as customer, product and date. Questions become simple and fast.

*Read more:* [Organizing data for questions](05-data-modeling.md)
</details>

<details><summary>How do you handle events that arrive late in a stream?</summary>

Group by when the event *happened*, and not by when it arrived. Use a watermark to decide how long to wait before closing a window, and have a rule for anything later: drop it, correct the result, or store it separately.

*Read more:* [Batch and streaming](04-batch-and-streaming.md)
</details>

<details><summary>What is the difference between data lineage, residency and sovereignty?</summary>

Lineage is the path data took from source to use. Residency is where it's physically stored. Sovereignty is which country's laws apply, which can depend on the company as well as the place.

*Read more:* [Quality, lineage and governance](06-quality-lineage-and-governance.md)
</details>

<details><summary>How do Snowflake and Databricks differ?</summary>

Snowflake grew out of the data warehouse and Databricks out of Apache Spark and machine learning. They now overlap a great deal, and both offer AI features next to governed data. The choice usually depends on the team's skills, existing tools and workload.

*Read more:* [Snowflake and Databricks](08-snowflake-and-databricks.md)
</details>

<details><summary>How do you keep a vector index in step with its source documents?</summary>

Process each change as it happens: add, change *and* delete, using a stable ID and a hash to skip what hasn't changed. Update access rights too. Then compare everything in full on a schedule, because events get lost.

*Read more:* [Pipelines for RAG and agents](10-pipelines-for-rag-and-agents.md)
</details>

<details><summary>What is contamination in training data, and how do you avoid it?</summary>

Test questions that slipped into the training data, so the score rewards memory. Remove duplicates, including near duplicates, *before* splitting, split by source or time, and check the test set against the training set.

*Read more:* [Preparing training data](11-preparing-training-data.md)
</details>

<details><summary>What does PSI measure?</summary>

How far the distribution of a feature has moved from a reference, by comparing the share in each bucket. A common rule of thumb: under 0.1 is calm, 0.1 to 0.25 deserves a look, and above that is a clear shift. It tells you that something moved, and not whether it matters.

*Read more:* [Watching data for AI](12-watching-data-for-ai.md)
</details>

## Scenarios

<details><summary>A dashboard shows yesterday's revenue at half its usual level. What do you check?</summary>

Check the data before the business. Is it fresh? Did every source load? Did the row count drop, or a column change? Lineage shows which steps feed the number. Tell the users while you look. **A strong answer** ends with a test that would have caught it.

*Read more:* [Quality, lineage and governance](06-quality-lineage-and-governance.md)
</details>

<details><summary>Design a pipeline that keeps a RAG assistant up to date with company documents.</summary>

Detect new, changed and *deleted* documents. Parse, clean and split them, attach the source, date and access rights, then embed and index them. Make each step safe to run again. Monitor freshness, meaning the time from a document changing to the answer changing. Forgetting deletions and permissions is the usual mistake.

*Read more:* [Data for AI](09-data-for-ai.md)
</details>

<details><summary>You change the embedding model. How do you avoid downtime?</summary>

Never mix two embedding models in one index. Build a second index beside the first, keep both up to date, compare them on your test questions, move traffic across, and keep the old one until you're sure. That's a blue-green switch.

*Read more:* [Pipelines for RAG and agents](10-pipelines-for-rag-and-agents.md)
</details>

<details><summary>Your data agent and the finance dashboard show different revenue. What do you do?</summary>

Compare the two queries, and look at the usual suspects: refunds, test customers, tax, time zones, and a join that counts an order once per item. Then agree on one definition with finance, and put it into a semantic layer that both must use. Give the agent a tool that takes a metric and a grouping, and not free SQL for official numbers. Add known totals as tests.

*Read more:* [The semantic layer](14-semantic-layer.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
