# Finding the right passages

> **In one line:** Cast a wide net with two kinds of search, then let a more careful model pick the best of the catch.

```mermaid
graph LR
    Q["Question"] --> R["Rewrite if needed"]
    R --> K["Keyword search"]
    R --> M["Semantic search"]
    K --> F["Fuse: top 50 to 150"]
    M --> F
    F --> X["Rerank"]
    X --> T["Best 5 to 20"]
    T --> L["LLM answers"]
```

## Two searches with opposite strengths

Imagine two librarians. One has memorized **every word** in every book, and has no idea what any of it means. The other has read everything and remembers the **gist**, but not the exact wording.

| | Keyword (sparse) | Semantic (dense) |
| --- | --- | --- |
| **How** | Matches words, giving rare words more weight. **BM25** is the standard formula | Compares embeddings |
| **Finds** | `XJ-4410`, names, exact phrases | "Money back" when the page says "refund" |
| **Misses** | Different words, same idea | Exact codes, rare names, sometimes "not" |
| **Cost** | Very cheap | Needs an embedding model, [the same one for question and passages](12-semantic-search.md) |

Ask both librarians. That's **hybrid search**.

### Combining the two lists

Their scores aren't comparable, so use the *positions*. **Reciprocal rank fusion (RRF)** gives each passage `1 / (60 + position)` from each list and adds them up. A passage that does well in both rises to the top.

[`11_rag_metrics.py`](../examples/11_rag_metrics.py) does this on a small made-up example:

```text
          recall@2  precision@2    MRR  nDCG@2
keyword       0.62         0.38   0.69    0.56
semantic      0.50         0.38   0.67    0.50
hybrid        1.00         0.62   0.75    0.82
```

The data was invented to show the effect clearly, so don't expect gains this large. The [metrics lesson](04-rag-metrics.md) explains the columns.

## Reranking

The first search compares the question with passages that were embedded *in advance*, separately. It's fast, and a bit rough.

A **reranker** (or *cross-encoder*) reads the question and one passage **together**, and scores how well they fit. That's much more accurate and much slower, so you use it only on the top 50 to 150.

It's like hiring: scan all the applications quickly, then interview the best few.

Adding a reranker is often one of the best returns for the effort in RAG.

### Late interaction

A middle path, known from **ColBERT**. Keep one small vector *per token*, not one per passage, and match the question's words against them. Close to a reranker in quality and much faster, at the price of far more storage.

## Improving the question

People write short, vague questions. Fix them before searching:

| Technique | Example |
| --- | --- |
| **Use the conversation** | "What about for interns?" becomes "How many vacation days do interns get?" |
| **Multi-query** | Search three different phrasings, and combine |
| **Break it down** | "Compare plan A and plan B" becomes two searches |
| **HyDE** | Ask an LLM to write a *pretend answer*, and search with that, because answers look more like other answers than questions do |
| **Step back** | Search for the general topic first |

Each adds a model call, and so time and cost. Use them for a problem you've measured.

## Filters

Use metadata before, or during, the search: only 2026 documents, only the German product, only what this user may read. A filter is cheap and exact. Don't hope that embeddings will work out dates.

## How many passages?

Too few and you miss the answer. Too many and the model gets [distracted](../05-generative-ai-and-llms/04-how-llms-write-answers.md), and you pay for it. Test 5, 10 and 20. Dropping passages below a minimum score helps too, and so does letting the system say "I found nothing relevant".

How BM25 counts, and all of these measured side by side: [Ranking in depth](16-ranking-in-depth.md). More on the question: [Understanding the question](17-understanding-the-question.md).

## Key points

- Keyword and semantic search fail differently, so combine them.
- Retrieve wide, then rerank narrow.
- Rewrite the question only when the question is the problem.

---

**Next:** [Advanced patterns](03-advanced-patterns.md) · [Section overview](README.md) · [Home](../README.md)
