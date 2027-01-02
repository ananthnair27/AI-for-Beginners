# Transformers and attention

> **In one line:** Attention lets every word look at the others and absorb what is relevant, and a transformer repeats that many times over.

## The problem attention solves

What does "bank" mean?

- "The river **bank** flooded."
- "The **bank** approved my loan."

The [embedding](01-tokens-and-embeddings.md) for "bank" starts out the same in both. Its meaning has to come from its neighbors. Attention is how it asks them.

## An analogy: a library visit

You go to a library with a question.

- Your question is the **query**: "something about rivers?"
- Each book has a label on its spine, the **key**.
- The content inside the book is the **value**.

You compare your question with every spine. Good matches get most of your time, poor matches get almost none. You leave with a blend of the contents, weighted by how well each book matched.

In self-attention, **every token does this at once**, and every token is also a book for the others.

**Where the analogy breaks:** you'd pick two or three books. Attention takes a little from all of them, even if most contributions are close to zero.

## A worked example

[`05_self_attention.py`](../examples/05_self_attention.py) gives each word just two numbers, *water* and *money*. "Bank" starts exactly in between.

```text
how much 'bank' attends to each word:
  the      0.06  ##
  river    0.47  ###################
  bank     0.23  #########
  flooded  0.23  #########
'bank' before: water 1.00, money 1.00
'bank' after:  water 2.13, money 0.23
```

After one round of attention, "bank" has become watery. Nobody wrote a rule about rivers.

### The four steps

1. **Score:** compare the word's query with every key. A dot product does this, and a higher number means a better match.
2. **Scale:** divide by the square root of the vector length, which keeps the numbers in a comfortable range.
3. **Softmax:** turn the scores into weights that add up to 1.
4. **Mix:** add up the values using those weights.

<details><summary>The formula, if you'd like it</summary>

```text
Attention(Q, K, V) = softmax(Q × Kᵀ / √d) × V
```

`Q`, `K` and `V` are the queries, keys and values stacked into grids. `d` is the length of each key. A real model makes Q, K and V by multiplying the embeddings by three grids of learned weights. The example skips that and uses the same vector for all three.
</details>

## Many heads

One sentence contains many kinds of relationship: who did it, when, what "it" refers to. So attention runs several times in parallel, each with its own learned weights. These are **heads**, and together they're **multi-head attention**.

Imagine several editors reading the same page, one checking grammar, one checking names, one checking dates, then pooling their notes. In a real model the roles aren't assigned, and many heads do things that are hard to describe.

## Inside one transformer block

```mermaid
graph TD
    A["Tokens in"] --> B["Multi-head attention: gather information from other tokens"]
    B --> C["Add the shortcut and normalize"]
    C --> D["Feedforward network: process what was gathered"]
    D --> E["Add the shortcut and normalize"]
    E --> F["To the next block"]
```

- **Attention** is the meeting, where tokens exchange information.
- **The feedforward network** is the desk work afterwards, where each token processes what it heard.
- **The shortcuts** are the residual connections from [the earlier lesson](../04-deep-learning/02-how-networks-learn.md). They keep training stable. Many modern models normalize *before* each step, not after.

Stack dozens of these blocks and you have an LLM.

## Three layouts

| Layout | Each token can see | Good at | Examples |
| --- | --- | --- | --- |
| **Encoder only** | The whole text, both directions | Understanding: classifying, searching | BERT |
| **Decoder only** | Only what came before | Generating text | GPT, Claude, Llama |
| **Encoder and decoder** | The encoder sees all the input, and the decoder writes the output | Turning one text into another, such as translation | T5, the original transformer |

Decoder models hide future words during training. This is **causal masking**. Without it, predicting the next word would be like sitting an exam with the answers showing.

Nearly all of today's chat models are decoder only.

## Mixture of experts

Some large models split the feedforward part into many "experts" and use only a few per token. Like a hospital, there are many specialists, but each patient sees only one or two. The model can hold a lot of knowledge while doing far less work per token.

What attention does to one word in a real model, measured: [How embeddings capture meaning and context](../07-rag/14-how-embeddings-capture-meaning.md).

## Key points

- Attention updates a word's meaning using its context.
- Query is the question, key is the label, value is the content.
- A transformer block gathers information, then processes it, and the model stacks many blocks.

**Go further:** the idea comes from one paper, [Attention Is All You Need](https://arxiv.org/abs/1706.03762) (2017). [This lesson](06-attention-is-all-you-need.md) walks through it, with an analogy for each part.

---

**Next:** [How LLMs are trained](03-how-llms-are-trained.md) · [Section overview](README.md) · [Home](../README.md)
