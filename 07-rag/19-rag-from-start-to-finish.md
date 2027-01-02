# A RAG system from start to finish

> **In one line:** Follow one question through every step of a small system that runs, and then see what changes when it gets big.

This lesson ties the section together. Each step links to the lesson that explains it.

## The whole thing

```mermaid
graph TD
    subgraph "A. When a document changes"
    D["Document"] --> P["Parse and clean"]
    P --> S["Split at headings, title in front"]
    S --> E["Embed what's new"]
    E --> I[("Index: text, vector, words, source, date, readers")]
    end
    subgraph "B. For each question"
    Q["Question, and who asks"] --> U["Understand: complete it, find filters"]
    U --> F["Filter: rights, valid version"]
    F --> H["Hybrid search"]
    H --> R["Rerank, drop the weak ones"]
    R --> B["Build the prompt"]
    B --> L["LLM writes, with sources"]
    L --> C["Check sources and figures"]
    C --> A["Answer"]
    end
    I --> F
    subgraph "C. Every day"
    A --> M["Record each step"]
    M --> T["Test set, and numbers"]
    T -->|"what to repair"| S
    end
```

## One question, step by step

[`51_rag_end_to_end.py`](../examples/51_rag_end_to_end.py) has all of B in about 200 lines, without a key or a package. Two parts are stand-ins: a list of related words plays the embedding model, and a few lines play the LLM. The rest is how it works for real.

Someone asked "How many days of holiday do I have?" and now writes:

```text
Question    And for interns?
Understood  {'question': 'How many days of holiday do I have, interns?', 'year': None}
Found       ['leave#2', 'leave#1']
Prompt      Answer only from the sources, and cite them like [1]. If they don't contain the answer, say "I couldn't find this".
            <sources>
            [1] (leave, valid from 2026-03-01) Time off, Interns: Interns have 2 days of vacation for each month they work.
            [2] (leave, valid from 2026-03-01) Time off, Vacation: Employees have 28 days of vacation per year.
            </sources>
            Question: How many days of holiday do I have, interns?
Answer      Interns have 2 days of vacation for each month they work. [1]
```

| Step | What happened | Without it | More |
| --- | --- | --- | --- |
| **Split** | "Interns" and "Vacation" are two passages, each with "Time off" in front | One blurred passage | [15](15-chunking-in-depth.md) |
| **Understand** | The last question was added | A search for "interns" alone | [17](17-understanding-the-question.md) |
| **Filter** | Only what this person may read, and only valid versions | Salaries for everyone, and last year's limits | [10](10-rag-with-pgvector.md) |
| **Semantic search** | "holiday" finds "vacation" | Nothing found | [12](12-semantic-search.md), [14](14-how-embeddings-capture-meaning.md) |
| **Keyword search** | "interns" is rare, so it weighs more | The general rule on top | [16](16-ranking-in-depth.md) |
| **Fusion** | The passage that both like is first | One list, with its weakness | [16](16-ranking-in-depth.md) |
| **Prompt** | Number, source and date for each | No citations | [18](18-from-passages-to-an-answer.md) |
| **Check** | "2" occurs in source 1 | Invented figures get through | [18](18-from-passages-to-an-answer.md) |

## The test set comes with it

Nine questions, run on every change. The left mark says whether the right passage came first, the second one whether the answer was right:

```text
  ok  ok  What may a hotel cost?               Hotels cost at most 140 euros per night. [1]
  ok  ok  What was the hotel limit in 2025?    Hotels cost at most 120 euros per night. [1]
  ok  ok  How many days of holiday do I have?  Employees have 28 days of vacation per year. [1]
  ok  ok  And for interns?                     Interns have 2 days of vacation for each month they work. [1]
  ok  ok  What does E-4410 mean?               Error E-4410 means that the VPN certificate has expired. [1]
  ok  ok  I'm locked out of my account         A forgotten login can be reset on the sign-in page. [1]
  ok  ok  What do engineers earn?              I couldn't find this.
  ok  ok  What do engineers earn?              Engineers earn 70,000 to 110,000 euros. [1]
  ok  ok  Where can I park my car?             I couldn't find this.
```

Each one tests something else: an old version, other words, a follow-up, a code, a right, and a question without an answer. The same question about salaries gets two different answers, because two different people ask.

**Don't let nine out of nine impress you.** The program and the questions were written together. Yours will start at perhaps half, and that's normal.

**Try it:** break one step on purpose, and watch which tests fail. Empty `NEWER_VERSION`, and the old hotel rule sits in the prompt beside the new one, but *no test notices*. Write one that does. Let `embed` return only zeros, and "locked out" finds nothing. Set both limits for "too weak" to -1, and even the question about parking gets sources. There's no better way to learn what each part is for.

## Build your own, in this order

| Week | Build | Good enough, if |
| --- | --- | --- |
| **1** | 50 real questions with answers. Read 20 parsed documents. Keyword search | You have a number to beat |
| **2** | Splitting at headings, semantic search, fusion | The right passage is in the first five for four of five questions |
| **3** | Prompt with sources, "I couldn't find this", checks in code | No invented source in 50 answers |
| **4** | Rights, valid versions, updates and deletions | User A never finds what only B may see |
| **5** | Ten friendly users, records of each step | You've read 100 real questions |
| **6** | Repair the three most common failures | Better than in week 5, on *new* questions |

The time and the limits are examples. The order isn't by chance: each step is measured with what the one before delivered.

## From small to big

| | A team: 1,000 documents | A company: 1 million | The world: 1 billion passages |
| --- | --- | --- | --- |
| **Storage** | [PostgreSQL](10-rag-with-pgvector.md), one machine | PostgreSQL with a lot of memory, or a search engine | [Split over many machines](../15-big-tech-interviews/12-four-rag-designs-with-a-catch.md) |
| **Updates** | A nightly run | [Events and a queue](11-keeping-the-index-fresh.md) | Streams |
| **Ranking** | Hybrid | Hybrid and a reranker | Several rounds, each more careful |
| **Rights** | A list of groups per document | Kept in step with each source | In the index, for each part |
| **Who runs it** | You, on the side | A team | Several teams |
| **What fails first** | Nobody updates the documents | Rights, and old versions | Cost, and the slowest machine |

## What to record for each question

```text
id, time, user's group, original question, completed question, filters,
passages found (id, place, score), passages used, prompt version, model version,
answer, sources cited, result of checks, tokens, time for each step, feedback
```

With this, "Why did it say that?" takes two minutes to answer. Without it, you can only guess. [Mask private data](../10-production/03-monitoring-and-tracing.md), and delete it after a fixed time.

## Explain it in an interview

Two minutes, in six sentences: *what comes in and is split, how both searches work and are fused, what filters do for rights and versions, how the answer stays with its sources, how you measure finding and answering separately, and what you'd do first if it's wrong.* Then stop, and let them choose where to go deeper. For designs, see [four on real platforms](../15-big-tech-interviews/11-four-rag-designs-on-real-platforms.md) and [four with a catch](../15-big-tech-interviews/12-four-rag-designs-with-a-catch.md).

## Key points

- RAG is a chain of simple steps, and each can be tested by itself.
- Filters do what embeddings can't: rights, dates and versions.
- Start with questions and a measurement, and not with a vector database.

---

**Next:** [section 8. Agentic AI](../08-agentic-ai/README.md) · [Section overview](README.md) · [Home](../README.md)
