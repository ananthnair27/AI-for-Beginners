# Knowledge graphs

> **In one line:** A knowledge graph stores facts as things and the connections between them, which is the best shape when the connections are what you're asking about.

## An analogy: the detective's wall

Photos on a wall, joined by red string. Each photo is a person or a place. Each string has a label: "works for", "was seen with". A pile of reports holds the same facts. But only on the wall can you *follow the string* from the victim, to a company, to its owner, to the suspect.

**Where the analogy breaks:** a detective pins up ten photos. A real graph has millions, and nobody looks at it as a whole. You ask it questions.

## Facts in threes

Each fact is a **triple**: a thing, a relation, another thing.

| Subject | Relation | Object |
| --- | --- | --- |
| Northwind Foods | buys from | Glasco |
| Glasco | produces in | Brno plant |
| Brno plant | buys from | Dune Mining |
| Dune Mining | has status | stopped |

```mermaid
graph LR
    N["Northwind Foods"] -->|"buys from"| G["Glasco"]
    G -->|"produces in"| B["Brno plant"]
    B -->|"buys from"| D["Dune Mining"]
    D -->|"has status"| S["stopped"]
```

*"Is Northwind affected by a supplier that stopped?"* No single sentence says so. The answer is the *path*, four steps long.

## Why ordinary search misses it

[examples/29_knowledge_graph.py](../examples/29_knowledge_graph.py) asks this question in both ways:

```text
Search finds the two most similar sentences:
  [1] Northwind Foods buys its jars from Glasco.
  [4] Dune Mining stopped all deliveries on Monday.

The graph, with names merged:
  northwind foods --buys_from--> glasco   [1]
  glasco --produces_in--> brno plant   [2]
  brno plant --buys_from--> dune mining   [3]
  dune mining --has_status--> stopped   [4]
```

Search found the beginning and the end. The middle doesn't *look* like the question, so it stayed in the pile. And the graph shows its reasons, with a source for each step.

## Two families

| | **Property graph** | **RDF graph** |
| --- | --- | --- |
| **Idea** | Things and arrows, both with details attached | Everything is a triple, with worldwide unique names |
| **Language** | Cypher, and the ISO standard GQL | SPARQL |
| **Strong at** | Applications, paths, speed of building | Sharing data between organizations, formal rules |
| **Found in** | Fraud, recommendations, most AI projects | Medicine, libraries, public data, Wikidata |

The same question in both:

```cypher
MATCH (:Company {name: "Northwind Foods"})-[:BUYS_FROM*1..5]->(s:Company {status: "stopped"})
RETURN s.name
```

```sparql
SELECT ?supplier WHERE { :northwind :buysFrom+ ?supplier . ?supplier :status "stopped" }
```

`*1..5` and `+` mean "follow this arrow several times". In SQL, that takes a recursive query.

**Ontology** is the word for the agreed list of types and relations: there are companies and plants, and only companies buy. Think of it as the schema.

## How an LLM uses it

| Pattern | How | Good at |
| --- | --- | --- |
| **Search, then follow** | Find a starting point by meaning, then collect its neighbors | Most questions. Start here |
| **Text to query** | The model writes Cypher or SPARQL | Counting, filters, exact paths |
| **Summaries of clusters** | Groups are summarized in advance | "What are the main themes in all this?" |
| **Memory for an agent** | Facts about a user, each with a *from* and *until* | "Where did Ana work *last year*?" |

If a model writes queries: a read-only account, a time limit, and only the part of the graph that this user may see.

## Does it help? The numbers

A [study at ICLR 2026](https://arxiv.org/html/2506.05690v3) compared both on novels. These are the correct answers, in percent:

| Question | Good ordinary RAG | Microsoft's GraphRAG |
| --- | --- | --- |
| **Find one fact** | **60.9** | 49.3 |
| **Combine several facts** | 42.9 | **50.9** |
| **Summarize across the text** | 51.3 | **64.4** |

And the price: about **900** tokens for each question with ordinary RAG, **38,700** with GraphRAG's local search, and **331,000** with its global search. Lighter methods lie in between: HippoRAG 2 needed about 1,000.

So the graph wins where facts must be *connected*, and loses on simple questions, which are usually most of them.

## When is it right, and when is it overkill?

```mermaid
graph TD
    A{"Do real questions need two or more connected facts?"} -->|"No, or rarely"| B["Ordinary RAG"]
    A -->|Yes| C{"Are the connections already in a database?"}
    C -->|Yes| D["Try SQL first. A graph if paths get long"]
    C -->|"No, they're in texts"| E{"Is the area narrow, with stable types?"}
    E -->|Yes| F["Build a small graph, and measure"]
    E -->|No| G["Improve search first"]
```

| A good fit | Overkill |
| --- | --- |
| Supply chains: who is affected? | A help center or a handbook |
| Fraud: accounts that share a phone | Questions answered by one page |
| Medicine: drug, gene, side effect | A few hundred documents |
| IT: what breaks if this server stops? | Data that changes completely each day |
| Research: who worked with whom, on what? | Nobody can name ten questions that need it |
| Answers that must show their chain of reasons | "Because GraphRAG is the modern way" |

**The test:** write down 30 real questions. Mark those that ordinary RAG gets wrong *because facts from different places must be joined*. Fewer than five? Don't build a graph. Fix your [search](02-finding-the-right-passages.md) first.

**The cheaper step in between:** store a few fields with each passage, such as customer, product and date, and filter by them. That gives you a surprising part of the benefit.

## Common misunderstandings

- **"A graph stops made-up answers."** It contains what a model extracted, errors included. A wrong arrow looks as convincing as a right one.
- **"We need a graph database."** Up to some hundred thousand facts, two tables in PostgreSQL will do.
- **"Graph *or* vectors."** Real systems use both: vectors to find the start, arrows to go on.
- **"It's the same as an agent graph."** No. [That one](../08-agentic-ai/19-agent-workflows-as-graphs.md) shows steps, and this one shows facts.

## Key points

- Use a graph when the answer is a path, and not a passage.
- It costs more to build, to run and to keep up to date, and is worse at simple questions.
- Count the questions that need it before you build it.

---

**Next:** [Building a knowledge graph](08-building-a-knowledge-graph.md) · [Section overview](README.md) · [Home](../README.md)
