# RAG with PostgreSQL and pgvector

> **In one line:** pgvector adds a column for meaning to an ordinary PostgreSQL database, so that texts, vectors, permissions and dates live in one place and change together.

## An analogy: a new drawer in the old cabinet

Your office has a good filing cabinet, with locks, labels and a caretaker. Now you need to file things by *meaning*. You could rent a second building for that. Or you could add a drawer to the cabinet, and the locks, labels and caretaker are already there.

**Where the analogy breaks:** a drawer doesn't slow down the others. In a database, a large vector index competes with everything else for memory.

## When it fits

| Situation | Choice |
| --- | --- |
| You already run PostgreSQL, and have up to a few million passages | **pgvector.** Start here |
| Permissions, prices and dates are in the same database | **pgvector.** One query joins them all |
| Tens of millions | Still possible, with half precision, partitions and enough memory. Measure |
| Hundreds of millions, or many thousand searches per second | Look at disk-based indexes such as [pgvectorscale](https://docs.digitalocean.com/products/vector-databases/postgresql/concepts/advanced-workloads/), or a dedicated vector database |

These limits are rough. What decides is whether the index [fits into memory](https://clickhouse.com/resources/engineering/scale-vector-search-postgres).

## The whole picture

```mermaid
graph TD
    D["Document"] --> S["Split into passages"]
    S --> E["Embedding model"]
    E --> T[("PostgreSQL: documents, chunks, vectors")]
    Q["Question and user"] --> V["Same embedding model"]
    V --> M["Semantic search: vector index"]
    Q --> W["Keyword search: full-text index"]
    T --> M
    T --> W
    M --> F["Merge both lists"]
    W --> F
    F --> P["Best passages, with title and date"]
    P --> L["LLM answers, with sources"]
```

## Run it

The whole lesson is a small lab: [labs/pgvector](../labs/README.md#rag-on-postgresql-with-pgvector). It installs its own PostgreSQL, so you need neither Docker nor a key.

## Step 1: three tables

```sql
CREATE EXTENSION vector;

CREATE TABLE documents (
    id text PRIMARY KEY,  title text NOT NULL,
    readers text[] NOT NULL,                 -- who may see it, stored here and only here
    updated_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE chunks (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    document_id text NOT NULL REFERENCES documents ON DELETE CASCADE,
    position int NOT NULL,  text text NOT NULL,
    fingerprint text NOT NULL,               -- hash of what was embedded
    words tsvector GENERATED ALWAYS AS (to_tsvector('english', text)) STORED
);
CREATE TABLE vectors_toy_1 (                 -- one table per embedding model
    chunk_id bigint PRIMARY KEY REFERENCES chunks ON DELETE CASCADE,
    embedding vector(1024) NOT NULL
);
```

Three decisions in there are worth more than they look:

- **`ON DELETE CASCADE`**: if a document goes, its passages and vectors go too. Nobody can forget it.
- **Permissions in one place.** If somebody loses access, one row changes, and the next search knows.
- **A table for each model.** Changing the model later means filling a new table, and [dropping the old one](11-keeping-the-index-fresh.md).

## Step 2: the indexes

```sql
CREATE INDEX ON vectors_toy_1 USING hnsw (embedding vector_cosine_ops);   -- meaning
CREATE INDEX ON chunks USING gin (words);                                 -- words
```

| Operator | Distance | Index class |
| --- | --- | --- |
| `<=>` | Cosine. The usual choice for text | `vector_cosine_ops` |
| `<#>` | Inner product. Same order, if all vectors have length 1 | `vector_ip_ops` |
| `<->` | Straight line | `vector_l2_ops` |

**Operator and index class must match.** If they don't, PostgreSQL silently reads the whole table. `EXPLAIN` shows whether the index is used.

| | HNSW | IVFFlat | No index |
| --- | --- | --- | --- |
| **Idea** | A network of neighbors | Groups, built from the data that's there | Compare with all |
| **Strong** | Accurate and fast, and new rows join in | Quick to build, smaller | Always exactly right |
| **Weak** | Memory, slow to build | Ages when the topics change | Slow for large amounts |
| **Use it** | Normally | Large collections that rarely change | Up to [10,000 to 50,000](https://aws.amazon.com/blogs/database/running-pgvector-in-production-on-amazon-aurora-postgresql/) vectors |

For a first large load: load first, and build the index afterwards. Later, use `CREATE INDEX CONCURRENTLY`, so that the app can go on writing.

## Step 3: semantic search and keyword search

The shortened query. The full one is in [search.sql](../labs/pgvector/search.sql):

```sql
WITH by_meaning AS (
    SELECT id, row_number() OVER (ORDER BY distance) AS place FROM (
        SELECT c.id, v.embedding <=> :question_vector AS distance
        FROM vectors_toy_1 v JOIN chunks c ON c.id = v.chunk_id JOIN documents d ON d.id = c.document_id
        WHERE d.readers && :groups_of_this_user        -- permission, inside the search
        ORDER BY distance LIMIT 20) nearest
    WHERE distance < 0.95                              -- too far away is no result
),
by_words AS ( ...the same with websearch_to_tsquery and ts_rank_cd... )
SELECT id, coalesce(1.0 / (60 + m.place), 0) + coalesce(1.0 / (60 + w.place), 0) AS score
FROM by_meaning m FULL JOIN by_words w USING (id) ORDER BY score DESC LIMIT 5;
```

The last lines are [reciprocal rank fusion](02-finding-the-right-passages.md). From the lab:

```text
How do I return a defect notebook?   (asked by: staff)
  0.0164  semantic: 1  keyword: -  Return policy: You can send a product back within 30 days and g

RT-17   (asked by: staff)
  0.0328  semantic: 1  keyword: 1  Return policy: For a broken product we pay the postage. Use for

What do engineers earn?   (asked by: hr)
  0.0328  semantic: 1  keyword: 1  Salary bands 2027: Engineers earn between 70,000 and 110,000 euros.
```

If *staff* ask the last question, the salary document doesn't appear at all.

**A trap with words:** `websearch_to_tsquery` wants *every* word of the question in the passage. For a whole question, that's nearly never true. Join the words with `or`, and the ranking sorts the rest. And `ts_rank_cd` isn't BM25, because it doesn't know which words are rare. If keyword search matters a lot to you, look at an extension or a search engine with BM25.

## Step 4: the prompt

Give the model the passages with title and date, and permission to find nothing. See [Running and fixing RAG](06-running-and-fixing-rag.md).

## The trap with filters

An index finds the nearest 40 passages *first*, and the filter looks at them *afterwards*. If one customer owns 1% of the rows, hardly any of the 40 are theirs. Measured in the lab, with 100 customers, when ten results were asked for:

| Way | Rows found | Share of the true best ten |
| --- | --- | --- |
| HNSW, `iterative_scan = off` | 0.3 | 3% |
| HNSW, `iterative_scan = strict_order` | 10 | 71% |
| Ordinary index on the customer, then compare all theirs | 10 | **100%**, and the fastest |

```mermaid
graph TD
    A{"How much is left after the filter?"} -->|"a few thousand rows"| B["Ordinary index on the filter column. No vector index needed"]
    A -->|"a lot, and few different values"| C["A partial index for each value"]
    A -->|"a lot, and many customers"| D["Partitions by customer"]
    A -->|"nearly everything"| E["HNSW with iterative scan"]
```

Up to version 0.8, iterative scan is *off* unless you switch it on. Since [version 1.0](https://pgxn.org/dist/vector/CHANGELOG.html), from December 2026, it's on for HNSW. Check which version your cloud offers.

## Three settings that matter

| Setting | Meaning | Start with |
| --- | --- | --- |
| `hnsw.ef_search` | How many candidates are looked at. More is more accurate and slower | 40 is the default, and 100 often better |
| `m`, `ef_construction` | How dense the network is | 16 and 64, the defaults |
| `maintenance_work_mem` | Memory for building the index | Enough for the index, but never all of it |

The lab, with 30,000 invented vectors:

```text
  ef_search  10: recall 0.90, 0.5 ms
  ef_search  40: recall 0.97, 0.6 ms
  ef_search 100: recall 0.99, 0.9 ms
```

**Recall** here means: how many of the true ten nearest did the index find? You get the truth by searching once without an index. Measure it with *your* vectors, because these numbers are only an example.

## Make it smaller

An index for vectors needs memory. With 1,024 dimensions, we measured:

| Column | Index per vector | For 4 million |
| --- | --- | --- |
| `vector(1024)` | 8.2 KB | 33 GB |
| `halfvec(1024)` | 2.7 KB | 11 GB |

Half the precision, and a *third* of the size. The reason is that PostgreSQL stores data in pages of 8 KB. Only one full vector fits on a page, but three halves do. In the lab, recall stayed the same at 128 dimensions. Test it with your own.

- **`vector`** can be indexed up to 2,000 dimensions, and **`halfvec`** up to 4,000. If your model gives 3,072, you need `halfvec`, or a shorter vector if the model allows it.
- **`binary_quantize`** keeps one bit per number. Fetch 100 to 200 candidates with it, and sort those again with the full vectors.

## Permissions that nobody can forget

The filter in the query is good, until somebody writes a second query without it. **Row-level security** moves the rule into the database:

```sql
ALTER TABLE documents ENABLE ROW LEVEL SECURITY;
CREATE POLICY only_mine ON documents FOR SELECT
    USING (readers && string_to_array(current_setting('app.groups', true), ','));
```

The app sets `app.groups` at the start of each transaction, from the login and never from the prompt. The app's database user mustn't own the table, because owners aren't bound by the rule. The same has to hold for `chunks`, since the text is there.

## Before it goes live

- [ ] `EXPLAIN` shows the index for the real query, with the real filter.
- [ ] Recall is measured against exact search, and quality with [your own questions](04-rag-metrics.md).
- [ ] The index fits into memory. Watch the share of reads that come from memory, and aim above 99%.
- [ ] Heavy searches go to a read replica, if the same database runs the shop.
- [ ] Autovacuum keeps up with changes. See [Keeping the index fresh](11-keeping-the-index-fresh.md).
- [ ] The extension is up to date. Versions [0.8.2 to 0.8.7](https://pgxn.org/dist/vector/CHANGELOG.html) repaired errors in index building and cleaning.
- [ ] A backup was really restored once. See [High availability and disaster recovery](../12-sre-for-ai/08-high-availability-and-disaster-recovery.md).

> **Changing quickly.** The lab ran with PostgreSQL 16.15 and pgvector 0.8.7. Version 1.0 was new when we wrote this, and we haven't run the lab with it. Facts are from pgvector's [documentation](https://pgxn.org/dist/vector) and [AWS's advice for production](https://aws.amazon.com/blogs/database/running-pgvector-in-production-on-amazon-aurora-postgresql/). *Checked January 2027.*

## Key points

- One database for text, vectors, words and permissions. That's the whole advantage, so use it.
- Filters and vector indexes don't get along by themselves. Small customers need no vector index at all.
- Measure recall against exact search, and use `halfvec` to save memory.

---

**Next:** [Keeping the index fresh](11-keeping-the-index-fresh.md) · [Section overview](README.md) · [Home](../README.md)
