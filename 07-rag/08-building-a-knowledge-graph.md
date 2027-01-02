# Building a knowledge graph

> **In one line:** Decide on a few types, pull facts out of your data, merge the names that mean the same, keep the source of each fact, and check a sample before you trust it.

## An analogy: a family tree

You write to your relatives, and facts come back in letters. One mentions "Aunt Liz", another "Elizabeth Brown", a third "E. Brown, born Miller". If you don't notice that they're one person, you have three lonely aunts and no family. Finding facts is easy. **Deciding who is who is the work.**

**Where the analogy breaks:** a family tree is finished one day. Company data changes every morning.

## Seven steps

```mermaid
graph TD
    Q["1. Questions it must answer"] --> S["2. Schema: a few types and relations"]
    S --> D["3. Load what's already in tables"]
    D --> E["4. Extract facts from texts, with a model"]
    E --> R["5. Merge names"]
    R --> C["6. Check a sample"]
    C --> U["7. Use, and keep up to date"]
    C -->|"too many errors"| S
```

### 1. Questions first

Ten real questions. They decide what goes in. Everything else stays out.

### 2. A small schema

Five to ten types, and about as many relations. For the supplier example:

| From | Relation | To |
| --- | --- | --- |
| Company | buys_from | Company or Plant |
| Company | produces_in | Plant |
| Company | has_status | Status |

Without a schema, a model invents relations freely: `buys_from`, `purchases`, `is_customer_of`. Then no question finds them all.

### 3. Tables first

Customers, products and orders are already in databases. Turning rows into facts is cheap, and there are no reading errors. Use a model only for what exists *only* as text.

### 4. Extract from texts

Cut the texts into pieces, and ask for facts in [a fixed format](../06-using-llms/09-structured-output.md):

```text
Find facts in the text. Use only these relations:
buys_from (Company to Company or Plant), produces_in (Company to Plant), has_status (Company to Status).
For each fact, copy the exact words that prove it.
If the text states no such fact, return an empty list. Don't use outside knowledge.
```

Then code, and not the model, throws away everything that isn't in the schema, and every quote that isn't really in the text. In [the example](../examples/29_knowledge_graph.py), the model made up "is_friends_with", and the schema refused it.

### 5. Merge names (*entity resolution*)

| Level | How | Catches |
| --- | --- | --- |
| **Clean up** | Small letters, no "Ltd." | "Glasco Ltd." and "Glasco" |
| **Known numbers** | Tax number, customer number, email | Nearly everything, if you have them |
| **Similar spelling** | Distance between words | "Glassco" |
| **Similar meaning and neighbors** | Embeddings, shared connections | "Big Blue" and "IBM" |
| **A person** | Looks at unclear pairs | The rest |

In the example, the path disappears completely if names aren't merged. But merging too much is worse. Two different people named "Ana Ruiz" become one, and it's hard to separate them again. So keep a record of each merge, and if in doubt, don't merge.

### 6. Check

Take 100 facts at random, and compare each with its source.

| Measure | Question |
| --- | --- |
| **Precision** | How many of the facts are right? |
| **Recall** | Of the facts in ten texts that a person read, how many were found? |
| **Duplicates** | How many things appear twice? |
| **Answers** | Do the ten questions from step 1 work? |

A chain is as weak as its links. If each fact is right 90% of the time, a path of four facts is right only about 66% of the time.

### 7. Keep it alive

- **Each fact knows** its source, the date, and the version of the prompt that found it.
- **If a document changes,** remove *its* facts and extract again.
- **Old facts get an end date** instead of being deleted, if "what was true in May?" matters.
- **Rights come along.** A fact from a secret document is secret too.

## The tools

### Where to store it

| Tool | Language | Fits when |
| --- | --- | --- |
| **Neo4j** | Cypher | The usual first choice, with the most teaching material. Free community edition |
| **Amazon Neptune** | openCypher, Gremlin, SPARQL | You're on AWS, and want it managed |
| **Google Spanner Graph** | GQL and SQL | Your tables are already in Spanner |
| **Memgraph**, **FalkorDB** | Cypher family | Speed. Look at the licenses |
| **GraphDB**, **Stardog** | SPARQL | RDF, ontologies, many data sources |
| **PostgreSQL** | SQL | Small graphs, and you already have it |
| **NetworkX** | Python | Learning, and trying things out |

Details and licenses are in [this comparison](https://resources.rework.com/tools/ai-data-infra/best-knowledge-graph-databases). One warning: **Kuzu**, a small graph database that many tutorials use, was [given up by its makers](https://www.theregister.com/2025/10/14/kuzudb_abandoned/) in October 2025.

### How to build it with a model

| Tool | What it does | Note |
| --- | --- | --- |
| **[Neo4j GraphRAG for Python](https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_kg_builder.html)** | The whole path from text to graph, with schema and merging | The builder is marked experimental |
| **[Microsoft GraphRAG](https://github.com/microsoft/graphrag)** | Graph, clusters and summaries | The best-known one, but now in maintenance mode, without new features |
| **LightRAG, HippoRAG 2** | Lighter versions of the idea | From research. Test on your data |
| **[Graphiti](https://github.com/getzep/graphiti)** | A graph that grows with each conversation, with dates on facts | Made for agent memory |
| **LlamaIndex, LangChain** | Parts for graphs, if you use them already | |

**Is there an industry standard?** For languages, yes: SPARQL from the W3C, and since 2024 GQL from ISO. For databases, Neo4j is the one that most job offers mean. For building graphs with LLMs, no. The tools change each year, so keep your schema, your facts and their sources in a simple format that you can take along.

> **Changing quickly.** *Checked January 2027.*

## What does it cost?

Loading tables is cheap. Extracting is not, because a model reads *every* page, writes long answers, and often reads twice to find more. Microsoft [once put](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/) the cost of making an ordinary search index at 0.1% of a full GraphRAG index. Smaller models and narrow schemas help a lot. Try 100 documents first, and calculate the rest.

## A plan for two weeks

| Days | Do | Stop if |
| --- | --- | --- |
| 1 to 2 | Collect 30 questions. Test ordinary RAG | It already answers them |
| 3 to 4 | Schema, tables into NetworkX or PostgreSQL | The tables alone are enough |
| 5 to 8 | Extract from 100 documents, merge, check | Fewer than 8 of 10 facts are right |
| 9 to 10 | Compare graph, search, and both together | The graph isn't clearly better |

Only then choose a database.

## Key points

- Questions, then schema, then data. Never the other way around.
- Merging names is the hardest step, and the one that makes paths possible.
- Each fact needs a source, a date and the rights of its document.

---

**Next:** [section 8. Agentic AI](../08-agentic-ai/README.md) · [Section overview](README.md) · [Home](../README.md)
