# Data terms in one place

> **In one line:** A reference for the words that come up in meetings, grouped by what they're about.

## Getting data

| Term | Meaning |
| --- | --- |
| **Data source** | Where data is first created, such as an app or sensor |
| **Data collection** | Gathering data in the first place, ideally with a purpose and permission |
| **Data ingestion** | Bringing data into your platform |
| **Connector** | Ready-made code that reads from one particular source |
| **API** | A way for one program to ask another for data |
| **Change data capture (CDC)** | Copying each insert, update and delete as it happens |
| **First, second, third-party data** | Collected by you, by a partner, or bought |
| **Batch / streaming** | [On a schedule, or as it happens](04-batch-and-streaming.md) |

## Storing data

| Term | Meaning |
| --- | --- |
| **Database** | Organized storage for an application's live records |
| **Data warehouse** | Clean, structured history for analysis |
| **Data lake** | Cheap storage for raw files of any kind |
| **Lakehouse** | [A lake with warehouse-style tables](02-warehouses-lakes-and-lakehouses.md) |
| **Data mart** | A slice of a warehouse for one team |
| **Data swamp** | A lake nobody can find anything in |
| **Object storage** | Cheap cloud storage for files, such as S3 |
| **Hot / cold storage** | Fast and expensive, or slow and cheap |
| **Schema** | The structure: columns, types, relationships |
| **Table format** | The layer that turns files into a proper table, such as Iceberg or Delta |
| **ACID** | Guarantees that changes are all-or-nothing and safe |

## Moving and shaping data

| Term | Meaning |
| --- | --- |
| **Data pipeline** | The automated steps that move and change data |
| **ETL / ELT** | [Transform before loading, or after](03-etl-and-elt.md) |
| **Transformation** | Cleaning, joining, summarizing |
| **Orchestration** | Running steps in the right order, with retries |
| **DAG** | The flowchart of steps, with no loops |
| **Idempotent** | Safe to run twice |
| **Backfill** | Re-running a pipeline for past dates |
| **Upsert** | Update if it exists, insert if it doesn't |
| **Reverse ETL** | Sending data from the warehouse back to business apps |
| **Latency** | The delay between something happening and the data being usable |

## Trusting data

| Term | Meaning |
| --- | --- |
| **Data quality** | [Accurate, complete, consistent, fresh, unique, valid](06-quality-lineage-and-governance.md) |
| **Data freshness** | How up to date it is |
| **Data cleansing** | Fixing or removing wrong data |
| **Data profiling** | Summarizing a dataset to see what's in it |
| **Data lineage** | The path from source to use, and every step between |
| **Data provenance** | The origin and history of a dataset |
| **Data observability** | Watching data automatically for problems |
| **Data contract** | An agreed promise about structure, meaning and freshness |
| **Schema drift** | The structure changing without warning |
| **SLA** | An agreed level of service, such as "ready by 7 a.m." |
| **Data downtime** | Time when data is missing or wrong |
| **Single source of truth** | The one agreed place for a fact |

## Managing and protecting data

| Term | Meaning |
| --- | --- |
| **Data governance** | The rules and roles for using data well and safely |
| **Data catalog** | A searchable inventory of data |
| **Metadata** | Data about data: owner, type, last update |
| **Data owner / steward** | Who is accountable / who looks after it day to day |
| **Master data management (MDM)** | Keeping one trusted record per customer or product |
| **Data residency** | Where data is physically stored |
| **Data sovereignty** | Whose laws apply to it |
| **Data localization** | A legal duty to keep data in a country |
| **Data retention** | How long it's kept |
| **PII** | Information that can identify a person |
| **Masking, anonymization** | Hiding, or permanently removing, identity |
| **Data minimization** | Collecting only what you need |
| **Right to erasure** | A person's right, under laws such as GDPR, to have data deleted in certain cases |
| **RBAC / ABAC** | Access by role / by attributes |

## Organizing teams around data

| Term | Meaning |
| --- | --- |
| **Data silo** | Data stuck in one team, invisible to others |
| **Data product** | A dataset treated like a product, with an owner, documentation and users |
| **Data mesh** | Each business area owns its data products, under shared rules. Mostly about people |
| **Data fabric** | One connected layer over many systems, driven by metadata. Mostly about technology |
| **DataOps** | Automation and testing for data, borrowed from software teams |
| **Data literacy** | How well people can read and question data |
| **Modern data stack** | A set of cloud tools built around a warehouse |

## Using data

| Term | Meaning |
| --- | --- |
| **Business intelligence (BI)** | Reports and dashboards |
| **KPI** | A number the business watches closely |
| **OLTP / OLAP** | Everyday transactions / large-scale analysis |
| **Fact / dimension** | [An event / a description](05-data-modeling.md) |
| **Grain** | What one row stands for |
| **[Semantic layer](14-semantic-layer.md)** | One shared definition for each measure |
| **Feature store** | Shared, consistent inputs for ML models |
| **Vector database** | Finds items by similar meaning |
| **Big data** | Too large, fast or varied for one ordinary machine. Often described by volume, velocity and variety |

## Key points

- Most jargon names a simple idea. Ask for the simple version.
- Agree on meanings in your own team, because usage varies.

---

**Next:** [The semantic layer](14-semantic-layer.md) · [Section overview](README.md) · [Home](../README.md)
