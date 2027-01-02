# How embeddings capture meaning and context

> **In one line:** A model gives each word a starting point, lets it listen to the words around it, and squeezes the result into one point, after learning from millions of pairs which texts belong together.

## An analogy: a new colleague named Bank

You hear that "Bank" is joining your team. You know nothing yet. Then you hear the sentence around the name: "Bank will handle the loans", or "Bank will check the river levels". Now you have a picture of the person. Same name, other neighbors, another picture.

Words work like that. A word alone is a rough guess. Its **neighbors** decide what it means here.

**Where the analogy breaks:** you understand what a loan is. The model only knows how words are used together. That turns out to be surprisingly much, and it's also why it makes strange mistakes.

## The idea is older than computers

"You shall know a word by the company it keeps", wrote the linguist J. R. Firth in 1957. Coffee and tea appear beside "cup", "hot" and "drink". So a program that only looks at neighbors will place coffee close to tea, though nobody told it what either one is.

## Two generations

| | One vector per word | One vector per word **in its sentence** |
| --- | --- | --- |
| **Known as** | Static. Word2vec, GloVe (2013, 2014) | Contextual. BERT and what followed (since 2018) |
| **"bank"** | Always the same point, somewhere between river and money | Another point in each sentence |
| **How** | A big table to look up | A [transformer](../05-generative-ai-and-llms/02-transformers-and-attention.md) reads the whole text |
| **Used for search today** | Rarely | Nearly always |

## From a sentence to one vector

```mermaid
graph TD
    A["'The grassy bank was muddy'"] --> B["1. Tokens: the, grassy, bank, was, muddy"]
    B --> C["2. Starting vectors from a table. 'bank' is the same in every sentence"]
    C --> D["3. Attention: each token listens to the others, layer after layer"]
    D --> E["4. 'bank' has moved toward river and mud"]
    E --> F["5. Pooling: the average of all tokens, or one special token"]
    F --> G["6. Length 1, and into the index"]
```

**Step 3 is where context comes in.** In each layer, "bank" asks all other tokens: who here matters for me? "Grassy" and "muddy" answer strongly, "the" hardly at all. "bank" then takes over a little of them. After six layers in a small model, or dozens in a large one, its vector is no longer "bank" but "this bank, here". [How attention calculates that](../05-generative-ai-and-llms/02-transformers-and-attention.md) has an example with numbers.

**Step 5 loses something.** Ten or 300 token vectors become a single one. That's why long passages get [blurred](13-embedding-and-rag-gotchas.md#4-too-much-in-one-passage).

## Watch it happen

[`words_in_context.py`](../labs/README.md#embeddings-measured) takes the word "bank" out of four sentences, *after* a small model (MiniLM) has read each one. At the start, all four were identical, because they came from the same row of the table. Now:

| | river, boats | grassy, muddy | account | interest, loans |
| --- | --- | --- | --- | --- |
| **I sat on the bank of the river** and watched the boats. | 1.00 | **0.86** | 0.73 | 0.76 |
| **The grassy bank was muddy** after the flood. | **0.86** | 1.00 | 0.69 | 0.75 |
| **I opened an account at the bank** this morning. | 0.73 | 0.69 | 1.00 | **0.82** |
| **The bank raised its interest rates** on loans. | 0.76 | 0.75 | **0.82** | 1.00 |

The two river banks are closest to each other, and so are the two money banks. Nobody gave the model a dictionary.

The same with "charge": charging a phone and a battery score 0.84, and a battery and a delivery fee 0.62.

It isn't a clean cut. The wrong pairs still score around 0.7, because it's the same word, after all. Small models separate meanings less sharply than large ones.

### And for whole sentences

| Question | Nearest first |
| --- | --- |
| Which firms make electronics? | 0.43 The company presented its latest device. · 0.26 **Apple** released a new phone in September. · 0.03 She had a pear and some grapes. · 0.02 I ate an **apple** with my lunch. |
| What fruit did people eat? | 0.63 She had a pear and some grapes. · 0.56 I ate an **apple** with my lunch. · 0.11 **Apple** released a new phone in September. · 0.10 The company presented its latest device. |

The pear beats the apple, and the phone company is far away from both. Keyword search for "apple" would return both apple sentences for either question.

## How the model learned it

Reading a lot isn't enough. A model that only learned to fill in missing words puts sentences close together that *look* alike, and not ones that *answer* each other. So it's trained a second time, with **pairs that belong together**: a question and its answer, a title and its article, two questions that mean the same.

```mermaid
graph LR
    subgraph "One batch: four pairs"
    Q1["Question 1"] ---|"pull together"| A1["Answer 1"]
    Q1 -.-|"push apart"| A2["Answer 2"]
    Q1 -.-|"push apart"| A3["Answer 3"]
    Q1 -.-|"push apart"| A4["Answer 4"]
    end
```

This is called **contrastive learning**. For each question, its own answer should score highest, and the answers of the *others* in the same batch serve as wrong ones, for free. A group that trained such models with [about a billion pairs](https://huggingface.co/blog/1b-sentence-embeddings) describes two things that help:

- **Larger batches,** because there are more wrong answers to tell apart.
- **Hard negatives:** wrong answers that look right. "What's the capital of France?" against a text about the capital of *Italy*. They teach the fine differences.

**What follows for you:** a model finds close what its *pairs* called close. If it was trained on questions and answers from the web, it knows what an answer looks like. It has never seen your part numbers, your abbreviations, or your idea of "the same case".

## What it captures, and what it doesn't

| | How well | Why |
| --- | --- | --- |
| **Topic** | Very well | That's what pairs share |
| **Other words for the same thing** | Well | Same neighbors |
| **Which meaning of a word** | Well, with enough words around it | Attention |
| **A single word as a question:** "bank" | Poorly | There's no context to listen to |
| **"Not", "never", "except"** | [Poorly](../05-generative-ai-and-llms/07-semantic-similarity.md#where-it-goes-wrong) | One small word among many, and the topic stays the same |
| **Who did what to whom** | Poorly | The same words, in another order |
| **Numbers and codes** | Poorly | They're cut into pieces |
| **New or company words** | By guessing | Also pieces |

The pieces, from the same model:

```text
  limescale  ['lime', '##sca', '##le']
  pgvector   ['pg', '##ve', '##ctor']
  XJ-4410    ['x', '##j', '-', '441', '##0']
```

To this model, `XJ-4410` and `XJ-4411` differ only in the last of five pieces. That's the deeper reason for [adding keyword search](16-ranking-in-depth.md).

## Use it

- **Give words some company.** A passage that begins with "Aero 5 headphones, battery:" tells the model what "it lasts 30 hours" is about.
- **Write out abbreviations** the first time: "PTO (paid time off)".
- **Expand very short questions.** "bank" is a guess. "bank opening hours" isn't.
- **Keep one subject per passage,** so that the average means something.
- **If your field has its own language,** test a model made for it, or [fine-tune one](../06-using-llms/05-how-to-fine-tune.md) with your own pairs of questions and passages. But do that after hybrid search and reranking, because those are cheaper.

## Key points

- Attention moves a word's vector toward its neighbors, so the same word gets another vector in another sentence.
- Pooling turns all tokens into one vector, and loses detail on the way.
- Training with pairs teaches what "belongs together" means. Your idea of it may differ.

---

**Next:** [Chunking in depth](15-chunking-in-depth.md) · [Section overview](README.md) · [Home](../README.md)
