# Chunking in depth

> **In one line:** A chunk should be small enough to be about one thing and complete enough to be understood alone, and the cheapest way to get there is to follow the document's own headings.

## An analogy: cutting a film into clips

Cut every 60 seconds, and a joke loses its punchline. Cut at the scenes, and each clip makes sense. Keep whole films, and nobody finds the scene they're looking for.

**Where the analogy breaks:** film clips are watched one by one. A model gets five chunks from different films at once, so each one also needs a label saying where it's from.

## Why the size matters twice

```mermaid
graph LR
    S["Small chunks"] --> S1["Sharp: one subject, one clear vector"]
    S --> S2["But: 'it' and 'this' point to nothing"]
    L["Large chunks"] --> L1["Complete: rule and exception together"]
    L --> L2["But: blurred vector, and a full prompt"]
```

**Searching** likes small chunks. **Answering** likes large ones. Most clever methods try to have both.

## Measured on this repository

171 lessons, and 269 interview questions whose answers link to the right lesson. How often does a passage from the *right lesson* come up? With semantic search and a small model (MiniLM), from [this lab](../labs/README.md#embeddings-measured):

| How it's split | Passages | First | In the first five | Within 1,000 words |
| --- | --- | --- | --- | --- |
| Whole lesson, cut off at 256 tokens | 171 | 44% | 70% | 52% |
| Every 400 words | 461 | 46% | 75% | 68% |
| Every 200 words | 832 | 49% | 76% | 78% |
| Every 100 words | 1,589 | 51% | 77% | 86% |
| Every 100 words, 20 repeated | 1,927 | 52% | 77% | 84% |
| Every 50 words | 3,095 | 50% | 75% | **91%** |
| At headings, at most 150 words | 1,806 | 53% | 79% | **91%** |
| **The same, with title and heading in front** | 1,832 | **58%** | **80%** | 87% |

What this shows, and what it doesn't:

- **Headings beat any fixed length,** at no extra cost.
- **The title in front** brought more than any change of size.
- **Overlap** did next to nothing here, and made the index a fifth larger.
- **The last column is the fair one.** If you may only give the model 1,000 words, small chunks let you try more places.
- **Our test is kind to tiny chunks.** It only asks whether the *lesson* is right, and not whether the chunk contains the whole answer. Fifty words often don't.
- With 269 questions, differences of two or three points may be luck.

A [larger study from 2026](https://arxiv.org/html/2603.06976v1) compared 36 methods in six fields and points the same way: methods that respect the content were clearly better than cutting at fixed lengths. Which one was best depended on the field: whole paragraphs, grouped, in law and math, and flexible sizes in biology, physics and health.

## The methods, and how they work

We measured fixed lengths and the first method. The others are described from papers and practice, so test them yourself.

### 1. By structure: start here

Split at headings. If a part is too long, split it at paragraphs, and then at sentences. Put title and heading in front.

```python
def split(document, longest=300):
    for section in at_headings(document.text):
        for part in at_paragraphs_until_it_fits(section.body, longest):
            yield f"{document.title}, {section.heading}: {part}"
```

[`51_rag_end_to_end.py`](../examples/51_rag_end_to_end.py) has a version that runs.

### 2. Recursive

For text without clean headings: try the largest separator first (blank line), then the next smaller one (line, sentence, word), until the piece fits. The default in many libraries.

### 3. Semantic

Embed each sentence, and cut where two neighbors are suddenly far apart. Good for transcripts and long letters without headings. It needs one embedding per *sentence*, and it cuts in odd places when somebody makes a joke.

### 4. Parent and child

Search with small pieces, and hand over the larger part around them.

```mermaid
graph LR
    Q["Question"] --> C["Child: 'at most 220 euros in Zurich'"]
    C -->|"belongs to"| P["Parent: the whole section on hotels"]
    P --> L["LLM reads the parent"]
```

Store the parent's ID with each child. If three children of the same parent are found, hand over the parent **once**. This is the best answer to "sharp *and* complete", and only needs one more column.

### 5. Window around the sentence

The same idea without parents: find one sentence, and hand over the two before and after it.

### 6. Context added to each chunk

An LLM writes a sentence about where the chunk belongs, and that's embedded with it. This is [contextual retrieval](01-preparing-documents.md). Strong, and it costs one LLM call per chunk. Title and heading are the free version. Try those first.

### 7. Read the whole, then split

Normally each chunk is embedded alone, and "it" stays unclear. **Late chunking** turns that around: the model reads the *whole* document first, so that every token [listens to all the others](14-how-embeddings-capture-meaning.md), and only then the token vectors are averaged, chunk by chunk. So "it" already knows that it's the Aero 5. It needs a model that reads long texts. The idea is from a [paper of 2024](https://arxiv.org/html/2409.04701v3), and some vendors offer [models made for it](https://www.mongodb.com/docs/voyageai/models/contextualized-chunk-embeddings.md).

### 8. Statements

An LLM rewrites the text as single facts that stand alone: "Interns have 2 days of vacation for each month they work." Very precise to find. Expensive, and each fact needs a link to the original, because the rewriting can introduce errors.

## By kind of document

| Document | Split | Take care of |
| --- | --- | --- |
| **Manuals, wikis** | At headings | The path in front: "Aero 5, Battery, Replacing it" |
| **Contracts, laws** | At clauses | Definitions ("the Supplier means...") and references to other clauses |
| **Tables** | By rows, with the header repeated | A sentence that says what the table shows. For calculations, use [SQL](../03-data-engineering/14-semantic-layer.md) |
| **Questions and answers** | One pair, one chunk | Embedding the *question* often works best, because people ask in similar words |
| **Code** | By function or class | File name, and the comment above it |
| **Chat, tickets** | One case, or one topic | Who wrote it, and when. Summarize long ones |
| **Recordings** | By topic or speaker | Time stamps, so that the source can be played |
| **Slides** | One slide | Its title, notes, and a description of the picture |
| **Forms, invoices** | Don't. [Pull out the fields](../06-using-llms/09-structured-output.md) | Put them in a table |

## What to store with each chunk

| Field | For |
| --- | --- |
| `id`, `document`, `position` | Putting neighbors back together |
| `parent` | Handing over the larger part |
| `title`, `heading path` | Context and citing |
| `page`, `link` | A source that a person can open |
| `valid_from`, `version` | Only the valid rule |
| `language`, `product`, `kind` | Filters |
| `readers` | [Rights, inside the search](10-rag-with-pgvector.md) |
| `fingerprint` | [Embedding only what changed](11-keeping-the-index-fresh.md) |
| `recipe` | [Which embedding model](12-semantic-search.md#the-same-model-means-the-whole-recipe) |

## Find your size in an afternoon

1. Collect 50 questions, and mark for each the *sentence* that answers it.
2. Split in four ways: 100, 200 and 400 words, and at headings with the title.
3. For each, count how often that sentence is in what the model would get, **with the same number of words** each time.
4. Read the ten worst chunks with your own eyes.
5. Take the simplest way that's within a few points of the best.

## Key points

- Follow the headings, and put title and heading in front. This beat every fixed size we tried.
- Search small, and answer with the larger part around it.
- Compare sizes with the same number of words in the prompt, or the large ones win unfairly.

---

**Next:** [Ranking in depth: keyword, semantic, hybrid, reranking](16-ranking-in-depth.md) · [Section overview](README.md) · [Home](../README.md)
