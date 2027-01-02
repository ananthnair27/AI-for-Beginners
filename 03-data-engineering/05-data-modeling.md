# Organizing data for questions

> **In one line:** Data modeling decides which tables exist and how they connect, so that questions are easy to ask and hard to get wrong.

## Two goals, two designs

**For applications: normalize.** Store each fact once. A customer's address lives in one table, and orders point to it. Change it once and it's right everywhere.

**For analysis: denormalize.** Accept some repetition, so that a question needs fewer joins and runs faster.

Think of a phone. Your contacts list stores each number once (normalized). A printed invitation list repeats names, addresses and table numbers on one page, because that's handy on the day (denormalized).

## The star schema

The classic design for analysis has one table of events in the middle and descriptions around it:

```mermaid
graph TD
    F["FACT: sales<br/>date, product, store, customer<br/>quantity, amount"]
    D1["DIM: date"] --- F
    D2["DIM: product"] --- F
    D3["DIM: store"] --- F
    D4["DIM: customer"] --- F
```

- **Fact tables** record events, with numbers you can add up: one row per sale. They're long.
- **Dimension tables** describe the who, what, where and when. They're wide, and much shorter.

Most business questions then sound the same: *sum a fact, grouped by a dimension*. "Sales amount by store region by month."

A **snowflake schema** splits dimensions further, for example product into product and category. It's a design pattern, and has nothing to do with the company Snowflake.

## Grain: the question to ask first

The **grain** is what one row means. One row per order, or per item in an order? Mixing them is a classic source of wrong totals. If each order row is joined to its three items, the order total is counted three times.

Write the grain down before you build the table.

## When descriptions change

Ana moves from Lagos to Accra in June. Which city do her March orders belong to? This is called a **slowly changing dimension (SCD)**:

| Type | What you do | Result |
| --- | --- | --- |
| **Type 1** | Overwrite | Simple, and history is lost: March now says Accra |
| **Type 2** | Add a new row with start and end dates | History is kept: March says Lagos |

Type 2 matters for ML. Training on today's address for last year's events is [data leakage](../02-machine-learning/03-from-data-to-model.md).

## Keys

- **Primary key:** uniquely identifies a row.
- **Foreign key:** points to a row in another table.
- **Surrogate key:** an artificial ID that you make up, so you don't depend on the source system's numbering.

## Making big tables fast

- **Partitioning** splits a table into parts, often by date, so a query for one day skips the rest.
- **Clustering** (or *sorting*) keeps similar rows near each other, so more can be skipped.
- **Materialized views** store the result of a common query and refresh it.

Too many tiny partitions slow things down. This is called the **small files problem**.

## One meaning for each number

Ask three teams for "active customers" and you may get three answers. A **semantic layer** (or *metrics layer*) defines each measure once, in one place, and every dashboard uses it.

This now matters for AI too. When an assistant turns "how many active customers?" into SQL, it needs to know what your company means by *active*. Without that, it will guess. [The semantic layer](14-semantic-layer.md) has a whole lesson, with code and the usual traps.

## Key points

- Normalize to store, denormalize to analyze.
- Facts are events, and dimensions describe them.
- Decide the grain first, and keep history when you need it.

---

**Next:** [Quality, lineage and governance](06-quality-lineage-and-governance.md) · [Section overview](README.md) · [Home](../README.md)
