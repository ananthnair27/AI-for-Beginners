# Ranking in depth: keyword, semantic, hybrid, reranking

> **In one line:** Keyword search counts rare shared words, semantic search compares places in meaning, fusion combines their lists, and a reranker reads the finalists properly.

## An analogy: filling a job

- **Keyword search** is the clerk who checks résumés for "forklift license". Exact, quick, and blind to "drove lift trucks for ten years".
- **Semantic search** is the colleague with a good feeling for people. Finds the lift truck driver, and sometimes someone who only *talks* about warehouses.
- **Fusion** is comparing both shortlists. Who's on both, gets invited.
- **Reranking** is the interview. Slow, and only for the last ten.

**Where the analogy breaks:** a clerk would ask when unsure. Each of these always returns a list, even if nobody fits.

## Keyword search: how BM25 thinks

BM25 is from the 1990s, and still hard to beat where words matter. It multiplies two things for each word of the question, and adds them up.

**1. Rare words count more.** Among 1,000 passages:

| Word | In how many | Weight |
| --- | --- | --- |
| E-4410 | 1 | 6.50 |
| warranty | 20 | 3.89 |
| battery | 50 | 2.99 |
| the | 950 | 0.05 |

**2. Repeating helps less and less, and long passages are toned down.** In a passage of average length:

| The word appears | Factor |
| --- | --- |
| 1 time | 1.00 |
| 2 times | 1.38 |
| 5 times | 1.77 |
| 20 times | 2.08 |

So a page that repeats "warranty" twenty times doesn't win by shouting. And one mention in a passage of half the usual length counts 1.26, in one of double length only 0.71.

**Example:** "battery warranty", with each word once in an average passage: 2.99 + 3.89 = **6.88**.

It's blind to other words for the same thing, to typing errors, and, without help, to word forms. **Stemming** cuts "batteries" and "battery" to the same form, and depends on the language. German compounds such as "Akkulaufzeit" need their own treatment.

## Semantic search

It compares the question's vector with each passage's, as in [Semantic search](12-semantic-search.md), and [this is how the vector gets its meaning](14-how-embeddings-capture-meaning.md). With an index, it looks at a small part of all vectors, and so it [finds *nearly* the best](10-rag-with-pgvector.md).

**One vector or many?** A third kind, **learned sparse** search such as SPLADE, sits between both worlds: a model decides which words matter, and adds related ones, and the result goes into a normal word index. And **late interaction** (ColBERT) keeps one vector for each token.

| | Stores per passage | Finds other words | Finds exact codes |
| --- | --- | --- | --- |
| **BM25** | Words | No | Yes |
| **Learned sparse** | Words, with weights, and related ones | Partly | Mostly |
| **One vector** | Hundreds of numbers | Yes | Hardly |
| **Late interaction** | A vector for *each token* | Yes | Better |

## Fusion: two lists become one

Scores of 6.88 and 0.53 can't be added. So use the places. **Reciprocal rank fusion** gives each passage 1 ÷ (60 + place), for each list:

| Passage | Semantic | Keyword | Sum |
| --- | --- | --- | --- |
| A | 1st: 0.0164 | 12th: 0.0139 | 0.0303 |
| **B** | 3rd: 0.0159 | 2nd: 0.0161 | **0.0320** |
| C | 2nd: 0.0161 | not found: 0 | 0.0161 |

B wins, though it's first in neither list, because **both agree on it**. The 60 makes sure that first place isn't worth wildly more than third.

You can also bring both scores to a range from 0 to 1 and mix them, such as 70% semantic. That can be a little better if you have enough test questions to find the right share, and worse if you guess.

## Reranking: read both together

```mermaid
graph TD
    subgraph "Search: each alone, in advance"
    Q1["Question"] --> E1["Model"] --> V1["Vector"]
    D1["Passage"] --> E2["Model"] --> V2["Vector"]
    V1 --> C["Compare"]
    V2 --> C
    end
    subgraph "Reranker: together, at the time of the question"
    Q2["Question + passage"] --> X["Model reads both"] --> S["How well does it fit?"]
    end
```

In the reranker, every word of the question [listens](14-how-embeddings-capture-meaning.md) to every word of the passage. So it notices that the passage is about the *other* model, or that it says "not". The price: it can't be prepared. 50 passages mean 50 times reading, for each question.

| Kind | Speed | Notes |
| --- | --- | --- |
| **Cross-encoder,** run yourself | Milliseconds each, on a GPU | Small and free ones exist |
| **Reranking service** | One call, for example 100 passages | Strong, no GPU, and your passages go to the vendor |
| **LLM as a judge** | Seconds | Understands instructions, such as "prefer the newest". Expensive |

## Measured, all in one table

The same 269 questions as in [Chunking in depth](15-chunking-in-depth.md), split at headings with titles:

| Ranking | First | In the first five | Within 1,000 words |
| --- | --- | --- | --- |
| Keyword (BM25, without small words) | 55% | 75% | 84% |
| Semantic, MiniLM | 58% | 80% | 87% |
| Semantic, BGE | 62% | 83% | 89% |
| **Hybrid:** BM25 and MiniLM | 61% | **86%** | **91%** |
| Hybrid, then rerank the best 10 | **65%** | 83% | **91%** |
| Hybrid, then rerank the best 20 | 63% | 83% | 90% |

- **Hybrid** lifted the small model above the better one. It costs next to nothing, since BM25 needs no GPU.
- **The reranker** brought more right ones to first place, and lost a few among the first five. It isn't magic. This one is small and learned from web search, and not from lessons on AI. A stronger one may do better. Only a test tells you.
- **It was also the slowest part by far:** about 13 milliseconds per passage, on an ordinary processor.

**And hybrid isn't always better.** In [another test](13-embedding-and-rag-gotchas.md#9-exact-things), with the answers themselves as passages and without dropping small words, mixing in keyword search equally made things *worse*. If one list is much weaker, it drags the other down. Measure, and change the weight.

## After ranking: variety

The best five may say the same thing five times. **MMR** (maximal marginal relevance) picks one after another, and subtracts points for being similar to what's already chosen:

```text
score = 0.7 × fits the question  −  0.3 × similar to one already chosen
```

Useful when documents repeat each other, and for questions such as "what are the arguments". For a question with *one* right passage, it does harm.

## More signals

Meaning isn't everything. Good systems also look at:

- **Is it valid, and may this person see it?** A filter, before ranking.
- **How new is it?** For news, a small bonus that shrinks with age.
- **Where is it from?** The official policy before a chat message.
- **Did it help others?** Clicks and ratings, with care: what's shown first gets clicked first.

## Where the time goes

| Step | Typical | Make it quicker |
| --- | --- | --- |
| Embed the question | 10 to 100 ms, mostly the way to the vendor | Cache frequent questions |
| Keyword and semantic search | 5 to 50 ms, at the same time | Index in memory |
| Rerank 50 | 50 to 500 ms | Fewer, smaller model, GPU |
| The LLM's first word | 300 to 2,000 ms | Shorter prompt, [prompt caching](../10-production/01-speed-and-cost.md) |

These are rough ranges to plan with. Measure your own.

## What to do, in this order

1. **Keyword search,** with filters. Measure.
2. **Semantic search,** and fuse both. Measure.
3. **Look at the failures.** Is the right passage in the first 50, but too low? Then a reranker can help. Isn't it there at all? Then it can't, and [the question](17-understanding-the-question.md) or [the splitting](15-chunking-in-depth.md) needs work.
4. **Rerank 20 to 50,** if the time allows it.

## Key points

- BM25 weighs rare words, and semantic search compares meaning. They fail on different questions.
- Fusion rewards agreement, and costs almost nothing.
- A reranker can only sort what the search has found. Check that first.

---

**Next:** [Understanding the question](17-understanding-the-question.md) · [Section overview](README.md) · [Home](../README.md)
