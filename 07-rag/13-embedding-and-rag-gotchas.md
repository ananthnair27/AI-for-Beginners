# Gotchas in embeddings and RAG

> **In one line:** Most mistakes with embeddings raise no error, so you need to know them, and test for them.

## An analogy: a friendly guide who never says "I don't know"

You ask a guide for the museum. They always point somewhere, with a smile. If they misheard you, hold the map upside down, or the museum has closed, they still point. You only notice when you get there.

Vector search is that guide. It always returns the nearest passages, and it never says that something is off.

**Where the analogy breaks:** you can ask a guide whether they're sure. A score only *looks* like an answer to that.

The numbers below are from [measure.py](../labs/README.md#embeddings-measured), with three small models and the 274 interview questions of this repository. Yours will be different. The direction won't be a surprise.

## The ten that hurt most

### 1. Another model for the question

The [golden rule](12-semantic-search.md#the-golden-rule-one-model-for-both-sides). It usually happens like this: a new release updates the model in the app, and nobody thinks of the job that filled the index.

**Test:** embed one stored passage again in the live app, and compare it with its stored vector. They should be nearly identical, above 0.99.

### 2. An index that is half moved

While you change the model, old and new vectors stand side by side in one table. We moved half of the passages from MiniLM to E5:

| Passages | In the first five |
| --- | --- |
| Not yet moved | 69% |
| Already moved | **0%** |

The first half even looks *better*, because it has less competition. So half of your knowledge disappears, and a quick look finds nothing wrong. Use [a new table for each model](11-keeping-the-index-fresh.md#changing-the-embedding-model).

### 3. Text that is silently cut off

Every model reads only so much. What's longer is often dropped without a word. That's called **truncation**. [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) stops at 256 tokens. Voyage [cuts by default](https://docs.voyageai.com/reference/embeddings-api), and you can switch that off to get an error.

We put one fact, "Returns are possible within 30 days", into a longer and longer passage about something else, and asked for it:

| Words in the passage | Fact at the start | Fact at the end |
| --- | --- | --- |
| 6 | 0.71 | 0.71 |
| 100 | 0.40 | 0.21 |
| 194 | 0.33 | 0.28 |
| 241 | 0.32 | **0.09** |
| 335 | 0.32 | **0.09** |

Somewhere after 194 words, the end no longer exists for the model. A passage without the fact scores 0.09, too.

**Do:** count tokens with the *model's own* tokenizer before you embed, and raise an error if it's too long.

### 4. Too much in one passage

Look at the table once more. Even at the start, the score falls from 0.71 to 0.32. One vector has to stand for everything in the passage, so one fact among ten gets blurred. Smaller passages are sharper, but lack context. That's why [parent and child](01-preparing-documents.md) works: search the small piece, and hand over the large one.

### 5. Passages that don't say what they're about

Question: "How long is the battery life of the Aero 5 headphones?"

| Passage | Score |
| --- | --- |
| It lasts for up to 30 hours, and charges in 90 minutes. | 0.39 |
| **Aero 5 headphones, battery:** It lasts for up to 30 hours, and charges in 90 minutes. | 0.68 |
| **Aero 3 headphones, battery:** It lasts for up to 22 hours, and charges in 90 minutes. | 0.66 |

Put the title and section in front of each passage before you embed it. But look at the last line: the *wrong product* is only 0.02 behind. For product names, versions and years, add a **filter** or keyword search.

### 6. A limit copied from somewhere else

"Above 0.5 is a match." In which model?

| Model | Right pairs, on average | Wrong pairs, on average | Wrong pairs above 0.5 |
| --- | --- | --- | --- |
| MiniLM | 0.43 | 0.10 | 0% |
| BGE | 0.70 | 0.54 | **75%** |
| E5 | 0.86 | 0.81 | **100%** |

With E5, totally unrelated texts score 0.8. Its makers [say so themselves](https://huggingface.co/intfloat/e5-large-v2): the order counts, and not the number. Find [your own limit](../05-generative-ai-and-llms/07-semantic-similarity.md#choosing-a-threshold), and find it again for each new model.

### 7. No answer, but five results

Nearest doesn't mean near. If the documents say nothing about parking, a question about parking still gets five passages, and the LLM tries to make something of them. Put questions **without** an answer into your test set, and allow "I couldn't find this" in the [prompt](06-running-and-fixing-rag.md).

### 8. Dirty text

Menus, cookie notices and markup get embedded as well. Simply wrapping each of our answers in two HTML tags lowered the first five from 61% to 54%, and the first place from 41% to 32%. Read 20 passages exactly as they go into the model, and not as they look on the website.

### 9. Exact things

`XJ-4410` and `XJ-4401` are nearly the same to an embedding, and two different parts to a mechanic. Use [hybrid search](02-finding-the-right-passages.md).

But measure that too. In our test, simple keyword search alone found 38% in the first five, and mixing it in equally would have made the 61% *worse* (49%). With a fifth of the weight, it was 59%. Keyword search earns its place where people type codes and names. If it's much weaker on your questions, give it less weight.

### 10. The filter that comes too late

First the nearest 40, and *then* only this customer's documents: often nothing is left. Filter inside the search. [Measured here](10-rag-with-pgvector.md#the-trap-with-filters).

## The rest, by stage

### Embedding

| Gotcha | Do |
| --- | --- |
| **Instruction forgotten or swapped:** `query` and `passage`, `input_type` | One function for questions, one for passages, and nobody calls the model directly |
| **Shortened vectors without length 1.** Some models [do it for you, some don't](https://ai.google.dev/gemini-api/docs/embeddings.md.txt) | Cut, then bring to length 1. Only with models trained for it |
| **Distance doesn't fit.** Raw vectors with inner product prefer long vectors | Length 1 everywhere, then cosine and inner product give the same order |
| **Two programs, one model, different vectors** | Compare ten texts before you switch from one to the other |
| **An alias such as "latest"** | Name the exact version |
| **Mostly English training** | Test each of your languages, and questions in one about texts in another |
| **Company words and abbreviations** | Write them out in the text: "PTO (paid time off)" |
| **Sent one by one** | Send in groups, with retries. Make sure a retry doesn't store a passage twice |
| **A failed call stored as zeros** | Store nothing, and count what's missing |

### Searching

| Gotcha | Do |
| --- | --- |
| **The index finds *almost* the nearest** | Compare 50 questions with an exact search |
| **Five copies of the same passage** | Remove duplicates, so that five results say five things |
| **"And for interns?"** is embedded alone | Rewrite follow-up questions first |
| **Two questions in one** | Search for each |
| **Old and new version both found** | Mark versions, and filter |
| **Opposites look alike:** allowed and not allowed | A [reranker](02-finding-the-right-passages.md), and let the LLM read the text |
| **Questions that need two documents together** | The number of dimensions [limits which combinations](https://arxiv.org/html/2508.21038v2) one vector per text can find. Combine with keyword search, or [search in steps](09-agentic-rag-in-depth.md) |

### Answering

| Gotcha | Do |
| --- | --- |
| **The right passage is there, and the model ignores it** | Fewer passages, the best first. Ask for sources |
| **The model answers from memory** | "Only from the sources", and check [faithfulness](04-rag-metrics.md) |
| **A source that doesn't say that** | Check that the quoted words occur in the passage |
| **Instructions hidden in a document** | [Treat passages as data](../11-guardrails-and-security/02-attack-vectors.md) |

### Running it

| Gotcha | Do |
| --- | --- |
| **Deleted documents are still quoted** | [Delete vectors at once](11-keeping-the-index-fresh.md), and clear the cache too |
| **Rights checked only after the answer** | Check inside the search |
| **Vectors treated as harmless numbers** | Some text can be recovered from them. Protect them like the documents |
| **A saved answer for a "similar" question** | "Allowed" and "not allowed" are similar. Strict limit, and never across users |
| **The vendor retires the model** | Keep the texts, and note the end date |
| **Tested with the team's own questions** | The team knows the words in the documents. Use questions from real users |

## Which one is it? A short diagnosis

```mermaid
graph TD
    A["Answers got worse"] --> B{"Stored passage, embedded again: same vector?"}
    B -->|"no"| B1["Recipe differs: model, version, instruction, cleaning"]
    B -->|"yes"| C{"More than one model in the index?"}
    C -->|"yes"| C1["Half moved: finish it, or go back"]
    C -->|"no"| D{"Exact search finds it?"}
    D -->|"yes, but the index doesn't"| D1["Index settings, or filter too late"]
    D -->|"no"| E{"Read the passage as it was embedded: is the answer in it?"}
    E -->|"no"| E1["Cut off, badly split, or dirty"]
    E -->|"yes"| F["Blurred or missing context: smaller passages, titles, keyword search"]
```

And if the right passage *is* found, the problem is in [the prompt or the model](06-running-and-fixing-rag.md).

## Six tests that catch most of it

Run them on every release:

1. **Same vector:** ten stored passages, embedded by the live app, score above 0.99 with their stored vectors.
2. **One recipe:** the index has exactly one model, version and number of dimensions.
3. **Nothing cut:** no passage is longer than the model reads.
4. **Fixed questions:** 50 questions with known passages are still found as often as last time.
5. **No answer:** 10 questions that the documents can't answer get "I couldn't find this".
6. **Rights:** user A searches for a sentence that only user B may see, and finds nothing.

## Key points

- Search always returns something, so silence isn't proof that it works.
- Same recipe on both sides, nothing cut off, and passages that say what they're about: these three prevent the most trouble.
- Scores have no meaning across models. Order does, within one.

---

**Next:** [How embeddings capture meaning and context](14-how-embeddings-capture-meaning.md) · [Section overview](README.md) · [Home](../README.md)
