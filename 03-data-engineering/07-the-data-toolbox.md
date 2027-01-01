# The tools

> **In one line:** There are hundreds of data tools and only about eight jobs, so learn the jobs first.

## The jobs

| Job | What it does | Common tools |
| --- | --- | --- |
| **Ingest** | Copies data from sources | Fivetran, [Airbyte](https://github.com/airbytehq/airbyte), [dlt](https://github.com/dlt-hub/dlt), [Debezium](https://github.com/debezium/debezium) (change data capture) |
| **Stream** | Carries events in real time | [Apache Kafka](https://github.com/apache/kafka), Redpanda, Amazon Kinesis, Azure Event Hubs, Google Pub/Sub |
| **Store** | Keeps files and tables | Amazon S3, Azure Data Lake Storage, Google Cloud Storage, with [Iceberg](https://github.com/apache/iceberg) or [Delta Lake](https://github.com/delta-io/delta) |
| **Process** | Does heavy computing | [Apache Spark](https://github.com/apache/spark), [Apache Flink](https://github.com/apache/flink) (streaming) |
| **Query** | Answers SQL questions | Snowflake, Databricks SQL, BigQuery, Redshift, Microsoft Fabric, [Trino](https://github.com/trinodb/trino), [DuckDB](https://github.com/duckdb/duckdb) |
| **Transform** | Turns raw tables into clean ones | [dbt](https://github.com/dbt-labs/dbt-core), SQLMesh, Spark |
| **Orchestrate** | Runs steps in order, retries, alerts | [Apache Airflow](https://github.com/apache/airflow), [Dagster](https://github.com/dagster-io/dagster), [Prefect](https://github.com/PrefectHQ/prefect) |
| **Trust** | Tests, catalogs, tracks lineage | [Great Expectations](https://github.com/great-expectations/great_expectations), [Soda](https://github.com/sodadata/soda-core), [DataHub](https://github.com/datahub-project/datahub), [OpenMetadata](https://github.com/open-metadata/OpenMetadata), Unity Catalog, [Apache Polaris](https://github.com/apache/polaris) |

Then people *use* the data through dashboards such as Power BI, Tableau or Looker, through notebooks, and more and more through AI assistants.

## Five worth understanding first

**SQL.** The language of data for fifty years, and still the most useful skill here. Everything else builds on it.

**dbt.** You write a `SELECT` statement for each clean table. dbt works out the order, runs them, tests the results and writes documentation. It brought software habits such as version control and testing to analytics.

**Spark.** Splits a big job across many machines. Your laptop can sort a million rows. Spark is for when you have a hundred billion.

**Airflow.** You describe the steps in Python, and it runs them on schedule.

**DuckDB.** An analytical database that runs inside your own program, with nothing to set up. You can query a Parquet file on your laptop in seconds. It's a wonderful way to learn, and a reminder that most data isn't "big".

## How they fit together

```mermaid
graph LR
    A["App database"] -->|"Fivetran or Airbyte"| B["Raw tables"]
    K["Click events"] -->|"Kafka"| B
    B -->|"dbt"| C["Clean tables"]
    C --> D["Dashboard"]
    C --> E["ML model"]
    F["Airflow: runs it all on schedule"] -.-> B
    F -.-> C
```

## What changed recently

> **Changing quickly.** *Checked January 2027.*

- **Companies are merging.** [Fivetran and dbt Labs became one company](https://www.getdbt.com/blog/fivetran-and-dbt-are-one-company-now-here-s-what-that-means) in June 2026, and dbt Core remains open source under Apache 2.0. [IBM bought Confluent](https://www.confluent.io/press-release/ibm-completes-acquisition-of-confluent/), the company founded by Kafka's creators, in March 2026. Salesforce [bought Informatica](https://www.kai-waehner.de/landscapes/data-integration-landscape-2026/).
- **Airflow 2 is out of support.** It [ended in April 2026](https://xebia.com/blog/airflow-2-reaches-end-of-life/). Learn version 3, and be careful with older tutorials.
- **AI writes pipelines.** Most platforms now include an assistant that drafts SQL and pipelines. It saves time, and it doesn't know your business rules, so tests matter more than before.

## Choosing without regret

1. **Start small.** One warehouse, one ingestion tool, dbt, and a scheduler cover most companies.
2. **Prefer open formats,** so that you can change engines without moving data.
3. **Count the people, not just the license.** A free tool that needs a full-time engineer isn't free.
4. **Don't copy a giant's setup.** Netflix has Netflix's problems.

## Key points

- Learn the job before the brand.
- SQL first, then Python, then one tool per job.
- Most teams need far fewer tools than the diagrams suggest.

---

**Next:** [Snowflake and Databricks](08-snowflake-and-databricks.md) · [Section overview](README.md) · [Home](../README.md)
