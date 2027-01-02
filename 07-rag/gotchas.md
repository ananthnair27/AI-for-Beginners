# Gotchas: RAG in depth

> **In one line:** Search always returns something and the model always writes something, so a broken RAG system looks like a working one.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## Start here

Embeddings have a lesson of their own: [Gotchas in embeddings and RAG](13-embedding-and-rag-gotchas.md), with measurements and six tests for each release. The most expensive one is [another embedding model for the question than for the passages](12-semantic-search.md#the-golden-rule-one-model-for-both-sides).

This page covers everything *around* that: documents, metrics, graphs, agents and the database.

## Documents

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Nobody read the parsed text** | Two columns are mixed, tables are number soup | Read 20 documents exactly as the model gets them. [Preparing documents](01-preparing-documents.md) |
| **Scans without text** | Some files are in the index, with nothing inside | Count the characters per page, and raise an alarm near zero. [Preparing documents](01-preparing-documents.md) |
| **A table cut in half** | Numbers without column names | Keep tables whole, or repeat the header. [Preparing documents](01-preparing-documents.md) |
| **Footnotes and exceptions cut off** | "Free shipping", without the small print | Keep the exception with its rule, or hand over the whole section. [Preparing documents](01-preparing-documents.md) |
| **Three versions of one rule** | A different answer each day | One valid version, with a date. [Preparing documents](01-preparing-documents.md) |

## Measuring

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **One score for everything** | It falls, and nobody knows why | Measure finding and answering separately. [RAG metrics](04-rag-metrics.md) |
| **Faithful, but to an old document** | 100% faithful, and wrong | Check the source's date, too. [RAG metrics](04-rag-metrics.md) |
| **The questions were written from the passages** | Excellent results, disappointed users | Take questions from real people, in their words. [RAG metrics](04-rag-metrics.md) |
| **Another judge model, other scores** | "We improved", on the day the judge changed | Fix the judge's version, and never compare across two. [Ragas, hands on](05-ragas-hands-on.md) |
| **No unanswerable questions** | It never says "I don't know" | Put in at least one in ten. [RAG metrics](04-rag-metrics.md) |

## Patterns

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Everything at once** | Rewriting, reranking, a graph and agents, and it's slow | One step at a time, and keep it only if the number rises. [Running and fixing RAG](06-running-and-fixing-rag.md) |
| **Agentic RAG without an end** | Nine searches for a question without an answer | A limit, and "not found" as a good result. [Agentic RAG in depth](09-agentic-rag-in-depth.md) |
| **A question rewritten wrongly** | "It" becomes the wrong product, and everything after is wrong | Log the rewritten question, and search with the original too. [Finding the right passages](02-finding-the-right-passages.md) |
| **More passages, worse answers** | The right one is there, lost among 30 | Try 5, 10 and 20. [Finding the right passages](02-finding-the-right-passages.md) |

## Graphs and databases

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **A graph because it looks impressive** | Months of work, and search would have done | Count how many questions really need connections. [Knowledge graphs](07-knowledge-graphs.md) |
| **One company, three nodes** | "Acme", "Acme Inc." and "ACME" know nothing of each other | Merge names, and check a sample. [Building a knowledge graph](08-building-a-knowledge-graph.md) |
| **Extracted facts without a source** | Nobody can check or delete them | Store source and date with each fact. [Building a knowledge graph](08-building-a-knowledge-graph.md) |
| **The vector index isn't used** | Slow, and no error | Look at `EXPLAIN`. Operator and index must match. [RAG with PostgreSQL and pgvector](10-rag-with-pgvector.md) |
| **Results vanish with a filter** | Ten wanted, one found | Filter inside the search, and test with the smallest customer. [RAG with PostgreSQL and pgvector](10-rag-with-pgvector.md) |
| **Permissions copied once** | A former team member still finds the salaries | Look rights up at search time. [Keeping the index fresh](11-keeping-the-index-fresh.md) |

## Before you move on, check

- [ ] I've read the text that gets embedded.
- [ ] Finding and answering have separate scores.
- [ ] The test has questions without an answer.
- [ ] Rights are checked inside the search, with the smallest customer in the test.
- [ ] Each extra step earned its place with a number.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
