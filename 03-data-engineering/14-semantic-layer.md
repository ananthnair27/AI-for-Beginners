# The semantic layer

> **In one line:** A semantic layer sits between your tables and everyone who asks, and defines each business number once, so that people, dashboards and AI agents all get the same answer.

## An analogy: the menu in a restaurant

The storeroom is full of flour, eggs and boxes with strange labels. Guests don't go in there. They read the **menu**, which has dishes with names they know, and the kitchen knows exactly how each one is made. Two guests who order the same dish get the same dish.

Tables are the storeroom. The semantic layer is the menu, together with the recipes.

**Where the analogy breaks:** a menu only lists finished dishes. A semantic layer can combine: any measure, by any allowed grouping, with any allowed filter.

## The problem it solves

"What was our revenue in January?" sounds clear. It isn't:

- With or without tax and shipping?
- Do refunds count? Orders by test customers?
- January in which time zone? The date of the order, or of the payment?

The tables don't answer that. People who have worked there for years know. An AI model doesn't, and it will still give you a number.

[`48_semantic_layer.py`](../examples/48_semantic_layer.py) asks a tiny shop twice:

```text
  plausible SQL, guessed : revenue 690, shipping 43
  through the layer      : revenue 290, shipping 19
  the guess counts a refund and a test customer, and shipping once per item
```

The guessed SQL runs without any error. That's the danger.

## Where it sits

```mermaid
graph TD
    R[("Raw data")] --> T[("Clean tables: facts and dimensions")]
    T --> S["Semantic layer: measures, groupings, joins, names, rights"]
    S --> B["Dashboards"]
    S --> E["Spreadsheets and apps"]
    S --> A["AI agents"]
    S --> H["People who ask in plain words"]
```

It doesn't replace [good tables](05-data-modeling.md). It stands on them.

## What's inside

| Part | Example |
| --- | --- |
| **Measure** or **metric** | `revenue` = sum of goods sold, paid orders only |
| **Dimension:** what you may group and filter by | Country, month, product |
| **Entity and join:** how tables connect | One customer has many orders, one order has many items |
| **Time** | Which date counts, which time zone, when the business year starts |
| **Description and synonyms** | "Also called sales or turnover" |
| **Rights** | Store managers see only their store |
| **Owner** | Finance decides what revenue means |

Most tools let you write this as text in Git. Simplified, and not the format of any one tool:

```yaml
metric: revenue
description: Goods sold, without shipping, refunds and test customers
also_called: [sales, turnover]
calculation: sum(goods)
only_when: status = 'paid' and not is_test
one_row_is: an order
time: paid_at, in UTC
group_by: [country, month, product]
owner: finance
```

Because it's text in Git, a change gets a review, a history and a test, just like code.

## How a question runs through it

```mermaid
sequenceDiagram
    participant P as Person
    participant A as AI agent
    participant S as Semantic layer
    participant D as Warehouse
    P->>A: Sales in Kenya last month?
    A->>S: metric revenue, country Kenya, month 2027-01
    S->>S: Known? Allowed for this person?
    S->>D: SQL, built by code
    D->>S: 90
    S->>A: 90, with the definition of revenue
    A->>P: Revenue was 90, without shipping and refunds
```

**The model chooses, and code calculates.** The model only picks a metric, a grouping and a filter, which is an easy task for it. The SQL is always built in the same way.

And if something isn't defined, the answer is an error, and not an invention:

```text
ask('profit', None): 'profit' is not defined. Defined are: revenue, shipping_income, active_customers, average_order
```

A good agent then says so, or asks which of the known numbers would help.

## Or should the model just write SQL?

| | Model writes SQL (text-to-SQL) | Semantic layer |
| --- | --- | --- |
| **Can answer** | Anything in the tables | Only what's defined |
| **When it's wrong** | Silently, with a plausible number | Loudly, with an error |
| **Same question twice** | Perhaps different SQL | The same SQL |
| **Work before** | Little | Real work, and agreement between teams |
| **Good for** | Exploring, one-off questions by people who can read SQL | Official numbers: reports, goals, anything customers see |

Use both: the layer first, and SQL for the rest, clearly marked as "not an official number", with the query shown.

How big is the difference? [dbt Labs tested it in April 2026](https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026) with 11 questions, 20 runs each:

| On well-modeled tables | Model writes SQL | Semantic layer |
| --- | --- | --- |
| Claude Sonnet 4.6 | 90% | 98% |
| GPT-5.3 Codex | 84% | 100% |

Read it with care. dbt Labs sells a semantic layer, and the test is small. On the raw tables, the layer scored 0% on questions it didn't cover, where SQL got 70% and 100%. What's believable in any case: **modeling the tables well helped both ways a lot.**

## Gotchas

| Trap | What happens | Way out |
| --- | --- | --- |
| **Joins that multiply** (*fan-out*) | An order with three items counts its shipping three times | Say what one row is, and add up *before* joining |
| **Averages of averages** | In the example, the average order is 60.00, but the average of the countries' averages is 67.08 | Store the sum and the count, and divide at the end |
| **Distinct counts** | 3 active customers in January and 2 in February are 3 together, not 5 | Count again for each period. Never add them up |
| **Balances** | Adding up the stock of 31 days means nothing | Mark it: take the last value of the period |
| **Time zones** | Sales from late evening jump to another day | One rule, written in the definition |
| **A filter that hides** | "Revenue" silently leaves out test customers | Return the definition with the number |
| **Two metrics, nearly the same name** | The agent picks the wrong one | Fewer metrics, clear descriptions, and a question back when unsure |
| **Hundreds of metrics** | They don't fit in the prompt | Let the agent search them first, [by meaning](../07-rag/12-semantic-search.md) |
| **A way around it** | One team still queries the tables | Official numbers come from the layer, or they aren't official |
| **Rights only in the dashboard** | The agent sees more than the person may | Enforce rights in the layer or the database, for the *person* who asks |
| **Nobody owns it** | Definitions grow old | An owner for each metric |

## Things with similar names

| Name | What it is | Answers |
| --- | --- | --- |
| **Semantic layer** | Definitions of numbers over tables | "What was revenue in May?" |
| **[Semantic search](../07-rag/12-semantic-search.md)** | Finding texts by meaning | "What is our refund policy?" |
| **Data catalog** | A directory of tables, owners and descriptions | "Where is customer data?" |
| **[Knowledge graph](../07-rag/07-knowledge-graphs.md)** | Things, and how they're connected | "Which suppliers does this part depend on?" |
| **Feature store** | Calculated inputs for [machine learning](09-data-for-ai.md) | "Average order of this customer, as of that day" |
| **Ontology** | A formal description of the concepts in a field | "Is a tenant a customer?" |

Only the first one calculates. They work well together: an assistant sends questions about *numbers* to the semantic layer, and questions about *texts* to RAG.

```mermaid
graph TD
    Q["Question"] --> R{"A number, or a text?"}
    R -->|"How much? How many?"| S["Semantic layer"]
    R -->|"What is? How do I?"| T["Semantic search and RAG"]
    R -->|"Why did returns rise in May?"| B["Both: the number, then the reports that explain it"]
    S --> A["Answer with definition and source"]
    T --> A
    B --> A
```

## Tools

| Tool | Fits when |
| --- | --- |
| **dbt Semantic Layer** (with MetricFlow, which is open source) | You transform with dbt already |
| **Cube** | You want a layer of its own, with an API for apps |
| **[Snowflake semantic views](https://docs.snowflake.com/en/user-guide/views-semantic/overview.md)** | Your data is in Snowflake |
| **[Databricks metric views](https://learn.microsoft.com/en-us/azure/databricks/business-semantics/)** | Your data is in Databricks |
| **Looker (LookML), Power BI semantic models** | Your dashboards live there |
| **A few views in your database** | You have ten numbers and one team. That's a fine start |

Agents reach them through tools. dbt's [MCP server](https://docs.getdbt.com/docs/dbt-ai/mcp-available-tools), for example, can list metrics and query them.

> **Changing quickly.** Each vendor has its own format. A shared one, the Open Semantic Interchange, has been [Apache Ossie](https://ossie.apache.org/updates/) since July 2026, and is still an incubating project. Ask a vendor whether you can export your definitions. *Checked January 2027.*

## Build your first one

1. **Collect the ten numbers** that people really ask for. Look at dashboards and chat questions.
2. **Write down each definition** in one sentence, with the person who decides. Expect arguments. Solving them is the real work.
3. **Clean the tables below,** with one clear meaning for each row.
4. **Define** metrics, groupings, time and synonyms, in Git.
5. **Test** against known totals, such as the closed books of last year, on every change.
6. **Give agents a small tool:** list metrics, describe one, query one. Read-only, with a limit on rows, and with the rights of the person who asks.
7. **Measure:** 30 questions with known answers, and how often a question had no metric. Those tell you what to define next.

**When is it overkill?** One team, one dashboard, a handful of numbers. Then a few well-named views with comments are enough.

## Key points

- A semantic layer defines each number once, and code builds the SQL.
- Wrong SQL gives plausible numbers. A missing definition gives an error, which is much better.
- It's for numbers in tables. For meaning in texts, use semantic search.

---

**Next:** [section 4. Deep learning](../04-deep-learning/README.md) · [Section overview](README.md) · [Home](../README.md)
