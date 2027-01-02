# Semantic similarity

> **In one line:** Semantic similarity measures how close two texts are in *meaning*, even when they share no words.

"Semantic" means "about meaning". It's the idea behind smart search, RAG, recommendations and finding duplicates.

## Same words or same meaning?

| Pair | Same words? | Same meaning? |
| --- | --- | --- |
| "How do I get my money back?" and "Our refund policy" | No | Yes |
| "How do I get my money back?" and "How do I get my hair back?" | Nearly all | No |

Comparing letters or words is **lexical** similarity. Comparing meaning is **semantic** similarity.

## An analogy: a party with no name tags

Guests find their own place to stand. Gardeners drift toward gardeners, and musicians toward musicians. Someone who gardens *and* plays the piano stands between the two groups. Nobody gives out labels, but by the end of the evening, **where you stand says who you are**.

An [embedding](01-tokens-and-embeddings.md) is a text's place in that room. Semantic similarity is how near two of them stand.

**Where the analogy breaks:** a room has two directions. The model below uses 384.

## How it's calculated

```mermaid
graph LR
    A["Text A"] --> M["Embedding model"]
    B["Text B"] --> M
    M --> VA["List of numbers A"]
    M --> VB["List of numbers B"]
    VA --> C["Cosine similarity"]
    VB --> C
    C --> S["0.86"]
```

**Cosine similarity** compares the *direction* of two lists of numbers. Picture two arrows from the same point: the same direction gives 1, a right angle gives 0.

With two small lists, `a = (3, 4)` and `b = (4, 3)`:

```text
multiply in pairs and add:  3×4 + 4×3        = 24
length of a:                √(3² + 4²)       = 5
length of b:                √(4² + 3²)       = 5
cosine similarity:          24 ÷ (5 × 5)     = 0.96
```

Length is divided away, so a long and a short text about the same subject can still match. If all vectors already have length 1, which is common, the first line alone is enough.

## Real examples

These scores come from a small, free model, all-MiniLM-L6-v2:

| | cat | kitten | dog | car | truck | banana |
| --- | --- | --- | --- | --- | --- | --- |
| **cat** | 1.00 | 0.79 | 0.66 | 0.46 | 0.45 | 0.39 |
| **car** | 0.46 | 0.43 | 0.48 | 1.00 | 0.69 | 0.39 |

Cat is nearest to kitten, then dog. Car is nearest to truck. Also notice that cat and banana aren't at 0. **There is no natural zero in practice**, so compare scores with each other, and don't read them as percentages.

| Text A | Text B | Score |
| --- | --- | --- |
| car | automobile | 0.86 |
| The cat sat on the mat. | A kitten is resting on a rug. | 0.61 |
| How do I get my money back? | Our refund policy | 0.47 |
| The cat sat on the mat. | The stock market fell today. | 0.10 |

### Searching with it

Someone asks "I want my money back". Here is how five help pages rank:

```text
0.53 How to return an item for a refund
0.32 Reset your password
0.28 Money transfer between accounts
0.11 Careers at our company
0.03 Delivery times and shipping costs
```

The right page wins, and it shares no important word with the question. The word "money" in the third page didn't fool the model.

## Where it goes wrong

The same model, on pairs that *should* worry you:

| Text A | Text B | Score |
| --- | --- | --- |
| The dog bit the man. | The man bit the dog. | **0.98** |
| Smoking is allowed here. | Smoking is not allowed here. | **0.95** |
| The patient should take aspirin. | The patient should not take aspirin. | **0.83** |
| It costs $100. | It costs $900. | **0.75** |
| Where is my parcel? | ¿Dónde está mi paquete? (the same, in Spanish) | **0.12** |
| I sat on the river bank. | I opened a bank account. | **0.42** |
| I sat on the river bank. | We rested beside the stream. | **0.36** |

What these teach:

- **Similar means "about the same thing", and not "agrees with".** "Allowed" and "not allowed" are about the same thing.
- **Small words get lost:** not, never, who did what to whom.
- **Numbers and codes are weak spots.** For product codes, use [keyword search](../07-rag/02-finding-the-right-passages.md) as well.
- **Languages need a multilingual model.** This one learned mostly English.
- **Shared words still pull.** The two banks scored higher than the river and the stream.

Larger models do better on all of these, and none is perfect. Test the pairs that matter to *you*.

## Three ways to compare two texts

| | How | Speed | Accuracy | Use |
| --- | --- | --- | --- | --- |
| **Embeddings** (bi-encoder) | Each text alone, then compare the numbers | Millions per second | Good | Searching a large collection |
| **Cross-encoder** (reranker) | Both texts read together | Hundreds per second | Better | Sorting the best 50 |
| **LLM** | Ask "do these mean the same?" | A few per second | Best with nuance | Final checks, and explaining |

It's like hiring: first scan the résumés, then interview a few, then hold a long talk with the last two. Use the cheap method first, and the careful one on what's left.

## What people build with it

| Use | How |
| --- | --- |
| **[Semantic search](../07-rag/12-semantic-search.md) and [RAG](../07-rag/README.md)** | Find the passages nearest to the question |
| **Recommendations** | "More like this" |
| **Finding duplicates** | Support tickets that say the same thing |
| **Grouping** | Cluster 10,000 comments into themes |
| **Classifying** | Is this nearer to the "billing" examples, or to "technical"? |
| **Staying on topic** | Is the question [near the assistant's subject](../11-guardrails-and-security/05-staying-on-topic.md)? |
| **Semantic cache** | A nearly identical question gets the saved answer. Risky, as the "not" examples show |

## Choosing a threshold

"Same if above 0.8" sounds simple. But every model has its own scale, so a number copied from a blog post is useless. Do this:

1. Collect 100 pairs from your data, and mark each "same" or "different".
2. Score them all.
3. Choose the cut-off that makes the [kind of mistake](../02-machine-learning/04-evaluating-models.md) you can live with.
4. Do it again when you change the model.

## Searching millions quickly

Comparing a question with 50 million vectors one by one is slow. An **approximate nearest neighbor (ANN)** index takes shortcuts. The popular one, **HNSW**, works like finding a house in a foreign country: highway to the right region, main road to the right town, small streets at the end. It may occasionally miss the very best match, and in return it's hundreds of times faster.

To save memory:

- **Shorter vectors.** Some models are trained so that the first part of the list works by itself. These are **Matryoshka** embeddings, named after the nesting dolls.
- **Smaller numbers.** One byte per number in place of four takes [a quarter of the space, and one bit takes a 32nd](https://www.mongodb.com/docs/voyageai/tutorials/dimensions-and-quantization/).

Both cost a little accuracy. Measure it on your own questions.

## Key points

- Semantic similarity compares meaning by comparing directions of embeddings.
- High similarity means the same *subject*. It doesn't mean the same *claim*.
- Scores are only comparable within one model, so set thresholds with your own data.

---

**Next:** [The numbers behind an LLM](08-the-numbers-behind-an-llm.md) · [Section overview](README.md) · [Home](../README.md)
