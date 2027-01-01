# Databases, warehouses, lakes and lakehouses

> **In one line:** Databases run the business, warehouses answer questions about it, lakes keep everything cheaply, and lakehouses try to combine the last two.

## An analogy: food storage

- A **database** is the kitchen of a busy restaurant. It handles many small, quick actions: take one egg, put back one pan.
- A **data warehouse** is a supermarket. Everything is cleaned, labeled and on the right shelf, so shoppers find things fast.
- A **data lake** is a giant barn. Anything can be dropped off, in any form, at low cost. Finding something later is your problem.
- A **lakehouse** is that barn with proper shelving, labels and an inventory system.

**Where the analogy breaks:** in a barn, moving things around is hard work. In the cloud, all of these often sit on the same cheap storage underneath. The real difference is how the data is organized and managed.

## Two kinds of work: OLTP and OLAP

| | OLTP (transactions) | OLAP (analysis) |
| --- | --- | --- |
| Typical action | Save one order | Total sales by region for three years |
| Rows touched | A few | Millions or billions |
| Speed needed | Milliseconds, for many users at once | Seconds to minutes |
| Stored by | **Row** | **Column** |
| Examples | PostgreSQL, MySQL, Oracle | Snowflake, BigQuery, Redshift |

### Why columns are faster for analysis

A table with 50 columns is like a book with 50 facts about each customer, one customer per page. To add up one fact, a row store turns every page. A **column store** keeps each fact in its own list, so it reads one list and skips 49. Similar values side by side also compress very well.

That is why you don't run heavy reports on the database behind your website. It's slow, and it slows down your customers too.

## Data warehouse

Data is cleaned and given a fixed structure **before or as it's stored**. This is **schema on write**. It's reliable and fast for reports and SQL. It's less natural for images, audio or raw logs.

A **data mart** is a smaller slice for one team, such as finance.

## Data lake

Raw files of any kind go into cheap **object storage**, such as Amazon S3, Azure Data Lake Storage or Google Cloud Storage. You decide on a structure when you read them. This is **schema on read**.

It's cheap, flexible and good for ML. The danger is the **data swamp**: thousands of files that nobody can explain. Plain files also have no safe way to update one row, or to stop two jobs overwriting each other.

## Lakehouse

Keep the cheap files, and add a **table format** on top. It's a layer of records saying which files make up the table at this moment. That gives you:

- **ACID transactions:** a change happens completely or not at all, and readers never see half of it.
- **Time travel:** look at the table as it was last Tuesday.
- **Schema evolution:** add or rename a column safely.
- **Many engines, one copy:** different tools can read the same table.

The main open table formats are **Apache Iceberg**, **Delta Lake** and **Apache Hudi**. A **catalog** keeps track of all the tables and who may use them.

> **Changing quickly.** The formats are growing closer together. Iceberg version 3 became generally available on the major platforms in the first half of 2026, [including both Snowflake and Databricks](https://amdatalakehouse.substack.com/p/the-state-of-apache-iceberg-catalogs). The choice of catalog now matters as much as the choice of format. *Checked January 2027.*

## Side by side

| | Database | Warehouse | Lake | Lakehouse |
| --- | --- | --- | --- | --- |
| **Holds** | Current records | Clean, structured history | Anything, raw | Anything, with managed tables |
| **Main users** | Applications | Analysts | Data scientists, engineers | All of them |
| **Structure** | On write | On write | On read | Both |
| **Storage cost** | Higher | Medium | Low | Low |
| **Main risk** | Slow for big questions | Less natural for unstructured data | Becomes a swamp | More parts to manage |

## The medallion layout

A common way to organize a lakehouse is in three layers:

```mermaid
graph LR
    A["Bronze<br/>raw, exactly as it arrived"] --> B["Silver<br/>cleaned, duplicates removed"] --> C["Gold<br/>ready for reports and models"]
```

Keep bronze untouched. When you find a bug in your cleaning code, you can rebuild everything from the original.

## File formats

| Format | Stored by | Good for |
| --- | --- | --- |
| **CSV** | Row | Small exchanges. No types, and easily broken |
| **JSON** | Record | Flexible, nested data from apps |
| **Parquet** | Column | Analysis and ML. The common default in lakes |
| **ORC** | Column | Similar to Parquet, mostly in the Hadoop world |
| **Avro** | Row | Streaming messages, with the schema included |

Don't mix up the two levels: **Parquet** is a *file* format, and **Iceberg** is a *table* format that organizes many Parquet files.

## Key points

- Keep everyday transactions and heavy analysis apart.
- Warehouses are tidy, lakes are flexible, and lakehouses aim for both.
- Without a catalog and an owner, a lake turns into a swamp.

---

**Next:** [ETL and ELT](03-etl-and-elt.md) · [Section overview](README.md) · [Home](../README.md)
