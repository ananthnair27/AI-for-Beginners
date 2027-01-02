# Semantic search

> **In one line:** Semantic search turns the question and every passage into points on the same map of meaning, and returns the passages closest to the question.

## An analogy: two people, one map

A friend hides letters all over a city and notes the grid square of each: "C7", "F2". You look for the letter about the harbor. You find the harbor on your map, read its square, and go there.

It only works if **you both use the same map.** With another map, C7 is a real place too. You walk there, find a letter, and it's the wrong one. Nothing tells you so.

**Where the analogy breaks:** a city map has two directions. These maps have hundreds, and nobody can read them by eye.

(Some people say "meaning search" or "vector search". It's the same thing. **Semantic search** is the usual term, and its counterpart is **keyword search**, which compares exact words.)

## How a word gets its meaning

The model doesn't look words up in a dictionary. It reads the whole passage, and each word takes over something from its neighbors. So "bank" gets one vector beside "river", and another one beside "loan". In a real model, two river banks score 0.86 with each other, and a muddy bank and a bank with an account only 0.69. Then all words of the passage become one point.

That's why "I want my money back" lands near "refund", and why a single word without a sentence is a poor question. [How embeddings capture meaning and context](14-how-embeddings-capture-meaning.md) shows each step.

## What it can do that keyword search can't

| Question | The right passage | Words in common |
| --- | --- | --- |
| I want my money back | A product can be sent back for a refund within 30 days. | "back" |
| There is limescale in my espresso maker | Clean the coffee machine with vinegar once a month. | None that helps |
| Will this shirt fit my son? | Children's sizes run small, so order one size up. | None |

We asked a small, free model twelve such questions over twelve passages. It put the right passage first every time.

## The two halves

```mermaid
graph TD
    subgraph "Before: once for each passage"
    P["Passage"] --> E1["Embedding model"] --> V[("Vectors, with text and metadata")]
    end
    subgraph "For each question"
    Q["Question"] --> E2["The SAME embedding model"] --> N["Nearest vectors"]
    end
    V --> N
    N --> T["Texts of the best passages"]
    T --> L["LLM writes the answer"]
```

1. **Embed every passage,** and store the list of numbers with the text.
2. **Embed the question** with the same model.
3. **Compare** the question's numbers with the stored ones, usually by [cosine similarity](../05-generative-ai-and-llms/07-semantic-similarity.md).
4. **Return the *texts*** of the nearest ones. The LLM never sees the vectors.

In a few lines, with the library [sentence-transformers](https://www.sbert.net/):

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
passages = ["A product can be sent back for a refund within 30 days.",
            "Parcels arrive after three to five working days."]
stored = model.encode(passages, normalize_embeddings=True)                  # once

question = model.encode("I want my money back", normalize_embeddings=True)  # the same model
scores = stored @ question                                                  # higher is nearer
print(passages[scores.argmax()])
```

(We couldn't run exactly these lines, because our machine can't reach the model's download page. The numbers in this lesson come from the same kind of model through [another program](../labs/embeddings/measure.py).)

## The golden rule: one model for both sides

> **Passages and questions must be embedded with the same model, in the same way.**

An embedding model learns its own map. Direction 17 may have to do with travel in one model, and with nothing you could name in another. So a distance between points from two maps says nothing.

And there's **no error**. If both models have the same number of dimensions, the database happily compares them. [`49_same_embedding_model.py`](../examples/49_same_embedding_model.py) shows it with two toy models that know the same five topics in a different order:

```text
Passages: model-a. Questions: model-a. Right: 5 of 5
Passages: model-a. Questions: model-b. Right: 0 of 5
  1.00  Where is my package?           -> The warranty covers every fault for two years.
```

A perfect score, for the wrong page.

### Measured with real models

Three small models, all with 384 dimensions, and the 274 interview questions of this repository. The task: find each question's own answer. The table shows how often it was among the first five:

| | Passages by MiniLM | Passages by BGE | Passages by E5 |
| --- | --- | --- | --- |
| **Questions by MiniLM** | **61%** | 45% | 4% |
| **Questions by BGE** | 31% | **58%** | 1% |
| **Questions by E5** | 2% | 2% | **57%** |

- **On the diagonal,** it works. Small models, so there's room for better ones.
- **With E5 on one side only,** it's about as good as guessing.
- **MiniLM with BGE is the nastiest case:** 45% in place of 61%. It looks like a system that is just not very good. A few questions in a demo wouldn't show it.

So the sign of this mistake isn't always nonsense. It can be *quietly worse*.

### "The same model" means the whole recipe

| Must be the same | What goes wrong otherwise |
| --- | --- |
| **Model and version** | Another map |
| **Dimensions** | An error, if you're lucky. If both sides are shortened differently, nonsense |
| **Cleaning:** lower case, markup, language | The passages are about `<div>` |
| **How token vectors become one** (*pooling*) | The same model in two programs gives different vectors |
| **Vectors with length 1, or not** | Another order of results, depending on the [distance you chose](10-rag-with-pgvector.md) |

Keep this recipe **next to the index**, and compare it with every search. The example does, and then says:

```text
question and index differ in: model (model-b / model-a)
```

### What may be different: the instruction

Questions and passages look different. One is short and asks, the other is long and states. Many models are therefore trained with a small instruction in front, and want to know which side they're on:

| Model | For the question | For the passage |
| --- | --- | --- |
| **[Cohere Embed](https://docs.cohere.com/docs/embeddings)** | `input_type="search_query"` | `input_type="search_document"` |
| **[Voyage](https://docs.voyageai.com/reference/embeddings-api)** | `input_type="query"` | `input_type="document"` |
| **[Gemini Embedding 2](https://ai.google.dev/gemini-api/docs/embeddings.md.txt)** | Text begins with `task: search result \| query:` | Text begins with `title: … \| text:` |
| **[E5](https://huggingface.co/intfloat/e5-large-v2)** | Text begins with `query:` | Text begins with `passage:` |
| **Many others** | Nothing | Nothing |

It's still the same model and the same map. Read the model's page, and follow it on both sides. In our test with E5, the right way found 57% in the first five, and the wrong way around 50%. Leaving it out made no clear difference. One test with 274 questions can't settle such small gaps, so measure with yours.

### Is there an exception?

Yes, one: when the *maker* builds several models for one shared map. [Voyage 4](https://www.mongodb.com/products/updates/the-voyage-4-series-now-available) does that. You can embed passages once with the large model, and questions with a small, quick one. The same product line alone isn't enough. Google says plainly that the spaces of its two Gemini embedding models are [incompatible](https://ai.google.dev/gemini-api/docs/embeddings.md.txt).

**And the LLM that writes the answer?** It can be any model, from any vendor. It reads text.

> **Changing quickly.** Model names, and which ones share a map. *Checked January 2027.*

## Searching by example, not only by question

| You have | You search for | Called |
| --- | --- | --- |
| A question | Passages that answer it | Asymmetric search. What RAG does |
| A support ticket | Tickets like it | Symmetric search. Both sides use the *same* instruction |
| A sentence | Pictures | Needs a [model for both](../05-generative-ai-and-llms/05-images-and-multimodal.md), such as CLIP |

## Where it's weak

- **Codes, names, numbers.** Add keyword search: [hybrid search](02-finding-the-right-passages.md).
- **"Not", and who did what to whom.** [Shown here](../05-generative-ai-and-llms/07-semantic-similarity.md#where-it-goes-wrong).
- **Dates and permissions.** Use filters.
- **Counting and adding up.** "How many orders in May?" belongs to the [semantic layer](../03-data-engineering/14-semantic-layer.md).
- **Questions without an answer.** It *always* returns the nearest passage, even if nothing fits.

The next lesson goes through these and many more.

## Key points

- Semantic search compares places on a map of meaning, so both sides need the same map.
- Mixing models gives no error. It gives wrong or quietly worse results.
- Store the whole recipe with the index, and check it on each search.

---

**Next:** [Gotchas in embeddings and RAG](13-embedding-and-rag-gotchas.md) · [Section overview](README.md) · [Home](../README.md)
