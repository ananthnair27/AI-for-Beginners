# Tokens and embeddings

> **In one line:** Text is cut into pieces called tokens, and each token becomes a list of numbers that captures something about its meaning.

Neural networks only do arithmetic. Before a model can work with "Good morning", the words have to become numbers. That takes two steps.

## Step 1: cut the text into tokens

A **token** is a chunk of text: a whole word, part of a word, or a punctuation mark. A tokenizer might split a sentence like this:

```text
"Unbelievable results!"  →  ["Un", "believ", "able", " results", "!"]
```

(Real splits vary between models.) Each token has an ID number in the model's **vocabulary**, which typically holds tens or hundreds of thousands of entries.

### Why not whole words, or single letters?

Think of building with bricks. If every brick were a whole finished wall, you'd need an endless catalog, and any unusual house would be impossible. If every brick were a grain of sand, you could build anything, very slowly. Subword tokens are ordinary bricks: a manageable set that can still build any word, even one nobody has written before.

A common method is **byte-pair encoding (BPE)**. Start from single characters, find the pair that appears together most often, merge it into a new token, and repeat thousands of times. [`18_bpe_tokenizer.py`](../examples/18_bpe_tokenizer.py) does eight merges on a tiny text:

```text
merge 1: 't' + '_'  (seen 9 times)
merge 2: 's' + 't_'  (seen 9 times)
merge 3: 'e' + 'st_'  (seen 9 times)
merge 4: 'o' + 'w'  (seen 7 times)
merge 5: 'l' + 'ow'  (seen 7 times)
```

It discovers the ending "est" and the word "low" by counting alone. Then it can split "lowest", a word it has never seen, into `low` and `est_`.

### Why tokens matter to you

- **Cost.** AI services usually charge per token.
- **Limits.** A model can only hold so many tokens at once.
- **Odd failures.** Models can stumble on counting letters, because they see chunks, not letters.
- **Language.** In English, a token averages roughly four characters, or three quarters of a word. Many other languages need more tokens for the same meaning, so they cost more.

## Step 2: turn each token into a meaningful list of numbers

An ID such as 4821 says nothing about meaning. So each token is swapped for an **embedding**: a long list of numbers, often hundreds or thousands of them, which the model learned in training.

### An analogy: a map of meaning

On a map, two numbers place a city, and nearby cities have similar numbers. An embedding places a word on a map of *meaning*. "Cat" sits near "kitten", and far from "invoice".

A real map has two directions. An embedding has hundreds or more, so a word can be close to another in several different ways at once.

Here are some invented numbers to show the idea:

| | furry | vehicle | royal |
| --- | --- | --- | --- |
| cat | 0.9 | 0.0 | 0.1 |
| dog | 0.9 | 0.1 | 0.0 |
| car | 0.0 | 0.9 | 0.1 |
| queen | 0.0 | 0.0 | 0.9 |

**Where the analogy breaks:** real embedding directions don't come with neat labels such as "furry". The model finds its own, and most can't be named.

Directions can carry meaning too. In the well-known word2vec example from 2013, taking *king*, subtracting *man* and adding *woman* lands close to *queen*. It is a tendency, not a law, and it doesn't work for every set of words.

### Measuring similarity

The usual measure is **cosine similarity**, which compares the direction two embeddings point in:

- close to **1**: very similar meaning
- close to **0**: unrelated
- below **0**: pointing in opposite directions

This powers **semantic search**. Search for "money back" and find a page titled "refund policy", with no words in common. You'll use it in [RAG](../06-using-llms/03-rag.md), always with the [same model for questions and passages](../07-rag/12-semantic-search.md). [Semantic similarity](07-semantic-similarity.md) has real scores, including the ones that go wrong.

Both steps together:

```mermaid
graph LR
    A["The cat sat"] --> B["Tokens: The, cat, sat"]
    B --> C["Numbers in the vocabulary"]
    C --> D["Embeddings: one long list of numbers each"]
    D --> E["Transformer"]
```

## Word order

"Dog bites man" and "man bites dog" contain the same tokens. Transformers see all tokens at once, so order has to be added. This is **positional encoding**: each token also receives information about its position, like numbering the pages of a manuscript before dropping it on the floor. Many current models use a method called *rotary position embedding (RoPE)*, which captures how far apart two tokens are.

## Two things called "embedding"

- **Token embeddings** are the inputs inside an LLM, one per token.
- **Text embeddings** come from a dedicated embedding model, one list for a whole sentence or passage. These are what you store for search.

Same idea, different job.

## Key points

- Text becomes tokens, then IDs, then embeddings.
- Embeddings place similar meanings close together.
- Position information has to be added, because order matters.

---

**Next:** [Transformers and attention](02-transformers-and-attention.md) · [Section overview](README.md) · [Home](../README.md)
