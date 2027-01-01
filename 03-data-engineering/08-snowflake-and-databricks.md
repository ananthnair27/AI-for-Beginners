# Snowflake and Databricks

> **In one line:** Snowflake started as a warehouse and Databricks as a place to run Spark, and both are now racing to be the platform where a company's data and AI live together.

## Where they came from

**Snowflake** (founded 2012) rethought the data warehouse for the cloud. Before it, storage and computing were usually sold as one box. To store more you bought more computing power, and the finance report slowed down the marketing report.

**Databricks** (founded 2013) was started by the creators of Apache Spark, for engineers and data scientists working on huge files with Python. It made the word *lakehouse* popular.

## The idea they share: separate storage from compute

Think of a library. The books (**storage**) sit in one building. Reading rooms (**compute**) can be opened when needed, each with its own desks. Ten teams can use the same books in ten rooms without disturbing each other, and you pay for a room only while it's open.

```mermaid
graph TD
    S["One shared copy of the data, on cheap storage"]
    S --- A["Compute for finance"]
    S --- B["Compute for data science"]
    S --- C["Compute for AI agents"]
```

This gives three things: size each team separately, avoid copies, and **switch compute off** when nobody needs it.

**Where the analogy breaks:** an empty reading room costs little. A forgotten cloud cluster keeps charging. Runaway bills are the most common complaint about both platforms, so set automatic shutoff and spending limits on day one.

## How they differ

| | Snowflake | Databricks |
| --- | --- | --- |
| **Started from** | The warehouse: SQL and reports | The lake: Spark, files and ML |
| **Feels like** | A managed product, little to tune | A workshop, more control |
| **First audience** | Analysts | Engineers and data scientists |
| **Home table format** | Its own, with strong support for Apache Iceberg | Delta Lake, with strong support for Apache Iceberg |
| **Governance** | Horizon Catalog | Unity Catalog |
| **ML heritage** | Newer | Long: it created MLflow |
| **You pay in** | Credits | DBUs (Databricks units), plus often the cloud machines underneath |

These are tendencies. Each has spent years building what the other was known for, and today either can do most jobs. Big companies often run both.

## Why they matter more now

1. **AI needs all the data in one governed place.** A model, a RAG system and an agent are only as good as what they can reach. These platforms already hold the data *and* the rules about who may see it.
2. **Bringing AI to the data is safer than sending data to AI.** If the model runs inside the platform, sensitive records don't have to leave, and existing permissions still apply.
3. **Unstructured data joined in.** Documents, images and calls can be processed with AI functions, straight from SQL.
4. **Open formats lowered the walls.** With Iceberg, both can work with the same tables, so they compete on tools and not on holding your data.
5. **Agents need a database too.** Both now offer PostgreSQL, the kind of database apps and agents use to remember things, next to the analytics.

> **Changing quickly.** From their 2026 conferences. Names and availability change often, so check the official pages.
>
> - **Snowflake:** [Snowflake CoWork](https://www.flexera.com/blog/perspectives/snowflake-summit-2026/) (previously Snowflake Intelligence) for asking questions of your data, *CoCo* (previously Cortex Code) for building, and general availability of Iceberg v3.
> - **Databricks:** [Agent Bricks](https://www.databricks.com/blog/agent-bricks-dais-2026) for building agents, *Genie* for asking questions in plain language, *Lakeflow* for pipelines, and *Lakebase*, its PostgreSQL database.
>
> *Checked January 2027.*

## The others

- **Google BigQuery:** no servers to manage at all, and tightly linked with Google Cloud.
- **Microsoft Fabric:** brings Microsoft's data tools and Power BI together. Natural for companies already using Microsoft.
- **Amazon Redshift,** with Athena, Glue and S3 Tables: natural on AWS.
- **DuckDB,** and ClickHouse for very fast analytics: worth a look before paying for something bigger.

## How to choose

| Your situation | Lean toward |
| --- | --- |
| Mostly SQL and dashboards, small team | Snowflake or BigQuery |
| Heavy data engineering, ML, lots of Python | Databricks |
| Everything is already in Microsoft | Fabric |
| A few hundred gigabytes, and a tight budget | PostgreSQL or DuckDB |

Try two on **your own** data and queries, and compare the total bill. Be wary of benchmarks published by vendors, including both of these.

Both offer a free trial, and Databricks has a [Free Edition](https://www.databricks.com/learn/free-edition) for learning.

## Key points

- Separating storage from compute is the idea that changed the industry.
- They began at opposite ends and are meeting in the middle.
- They matter for AI because governed data is there already.

---

**Next:** [Data for AI](09-data-for-ai.md) · [Section overview](README.md) · [Home](../README.md)
