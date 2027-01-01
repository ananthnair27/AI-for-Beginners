# How LLMs write answers

> **In one line:** The model works out the odds for every possible next token, picks one, adds it to the text, and goes again.

## One token at a time

For "The cat sat on the", a model might produce:

```text
mat 41%   floor 18%   sofa 12%   roof 6%   ...thousands more
```

One token is chosen and added, then the whole process repeats. There is no finished answer waiting behind the scenes, which is why you see the reply appear word by word. This is called **autoregressive** generation.

```mermaid
graph LR
    A["Text so far"] --> B["Model"]
    B --> C["A probability for every possible next token"]
    C --> D["Pick one"]
    D --> E{"Finished?"}
    E -->|"No, add it to the text"| A
    E -->|Yes| F["Answer"]
```

## Choosing: the temperature dial

If the model always took the top choice, its writing would be safe and repetitive. **Temperature** controls how adventurous it is.

[`04_next_word_model.py`](../examples/04_next_word_model.py) builds a miniature language model that counts which word follows which. Here are its odds for the word after "the":

```text
after 'the' at temperature 0.3: cat 82%, dog 8%, rug 8%, mat 1%, mouse 1%
after 'the' at temperature 1.0: cat 40%, dog 20%, rug 20%, mat 10%, mouse 10%
after 'the' at temperature 2.0: cat 29%, dog 21%, rug 21%, mat 15%, mouse 15%
```

Low temperature makes the favorite almost certain. High temperature gives outsiders a chance.

| Setting | Effect | Use for |
| --- | --- | --- |
| **Low temperature** (near 0) | Focused and more repeatable | Extracting data, classification, code |
| **Higher temperature** (around 1) | More varied | Brainstorming, stories |
| **Top-k** | Consider only the k most likely tokens | Cutting off strange choices |
| **Top-p** | Consider the smallest set of tokens whose odds add up to p | The same, but adapts to how sure the model is |

Two cautions. Temperature 0 isn't perfectly repeatable in practice, because of how the computation is run. And some newer models, especially reasoning models, fix or ignore these settings, so check the documentation.

## The context window: a desk

The **context window** is everything the model can see at once: instructions, conversation, documents, and the reply being written. It is measured in tokens.

Think of a desk. Papers on the desk can be used. Papers that don't fit are out of sight, and the model has no idea they exist.

- **Each request starts with an empty desk.** The model itself remembers nothing between requests. Chat apps create the feeling of memory by sending the earlier conversation again each time.
- **A bigger desk isn't always better.** Models can overlook details buried in a very long context, sometimes called *lost in the middle* or *context rot*. Putting in only what matters often works better, and it costs less.

## Why LLMs make things up

A **hallucination** is a confident statement that is false or unsupported. It isn't a strange malfunction. It comes from the same process as the good answers:

- The model is built to produce *likely* text, and a false sentence can be very likely-sounding.
- For rare facts, it saw too little in training, so it fills the gap with something of the right shape. Invented book titles and citations are typical.
- Training and benchmarks often reward a guess more than "I don't know".

Picture a student in an oral exam who never admits to being stuck. Most answers are right, and the wrong ones are delivered in the same confident voice.

### What helps

| Approach | Why it helps |
| --- | --- |
| Give it the source text ([RAG](../06-using-llms/03-rag.md)) | It can read instead of recall |
| Give it tools, such as search or a calculator | It can check instead of guess |
| Say that "I don't know" is acceptable | Removes the pressure to guess |
| Ask for quotes from the source | Makes checking quick |
| Have a person review what matters | The final safeguard |

None of these removes the problem entirely.

## Why the first word takes longest

Generation has two phases:

1. **Prefill:** the model reads your whole prompt. A long prompt means a longer wait for the first token.
2. **Decode:** it writes one token after another.

To avoid rereading everything for each new token, it stores its earlier attention work in a **KV cache**, like keeping notes instead of rereading the book. The cache takes up GPU memory, and is a major reason that long contexts are expensive.

## Key points

- LLMs write one token at a time by sampling from odds.
- The model has no memory beyond its context window.
- Hallucination is a side effect of how generation works, so plan for it.

---

**Next:** [Images and multimodal models](05-images-and-multimodal.md) · [Section overview](README.md) · [Home](../README.md)
