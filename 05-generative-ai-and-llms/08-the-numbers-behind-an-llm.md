# The numbers behind an LLM

> **In one line:** With a few published settings and some multiplication, you can work out a model's size, its memory needs and why long prompts are expensive.

You don't need this to use an LLM. You do need it to choose hardware, understand a price list, or read a technical report without guessing.

## An analogy: a recipe card

A model's **configuration file** is like a recipe card: how many layers, how wide, how many heads. The card fits on a screen. The cake weighs 16 gigabytes. From the card, you can work out the weight of the cake.

**Where the analogy breaks:** the card gives the size, and says nothing about the taste. Two models with the same settings can differ greatly, because of their training data.

## Where the parameters are

[`19_llm_numbers.py`](../examples/19_llm_numbers.py) uses the published settings of Llama 3 8B: 32 layers, 4,096 numbers per token, and a vocabulary of 128,256.

```text
embedding table   0.525 billion    6.5%
attention         1.342 billion   16.7%
feedforward       5.637 billion   70.2%
normalization     0.000 billion    0.0%
output layer      0.525 billion    6.5%
total             8.030 billion
```

The surprise is that the famous part, attention, is small. About 70% sits in the feedforward layers. That's also why [mixture of experts](02-transformers-and-attention.md) splits *those* layers.

## Memory, part 1: the weights

Parameters × bytes per parameter. At 16 bits that is 8.03 billion × 2 = **16.1 GB**. At 4 bits, about 4 GB.

## Memory, part 2: the KV cache

For each token it has read, the model keeps a key and a value in every layer, so it needn't read the text again ([why](04-how-llms-write-answers.md)).

```text
2 (key and value) × layers × heads × numbers per head × bytes
2 × 32 × 8 × 128 × 2 = 131,072 bytes = 128 KB for EACH token
```

```text
    1,000 tokens:   0.13 GB   (without shared heads:   0.52 GB)
    8,000 tokens:   1.05 GB   (without shared heads:   4.19 GB)
  128,000 tokens:  16.78 GB   (without shared heads:  67.11 GB)
```

Look at the last line. One user with a very long document needs **more memory than the model itself**. And this is *per conversation*. That explains a lot:

- why long contexts cost more
- why a server can handle many short chats, or few long ones
- why newer models work hard to shrink this cache ([next lesson](09-how-modern-llms-differ.md))

### How many users fit on one GPU?

A GPU with 80 GB, this model at 16 bits, and some space kept free:

```text
80 GB - 16 GB (weights) - 8 GB (reserve) = 56 GB for caches
8,000 tokens each: 56 ÷ 1.05 ≈ 53 conversations at a time
128,000 tokens each: 56 ÷ 16.78 ≈ 3 conversations at a time
```

Real servers do better by sharing identical beginnings and dropping idle chats. As a first estimate, this is fine.

## Speed: two different limits

```mermaid
graph LR
    A["Your prompt"] --> B["Prefill: reads it all at once"]
    B -->|"limited by calculating power"| C["First token"]
    C --> D["Decode: one token at a time"]
    D -->|"limited by memory speed"| E["Rest of the answer"]
```

For each new token, the GPU has to read all the weights from its memory. So for one user, there's a hard ceiling:

```text
tokens per second ≤ memory speed ÷ size of the weights
3,000 GB/s ÷ 16 GB ≈ 190 tokens per second
```

Use 4-bit weights, and the ceiling rises about four times. That's why a [quantized](../06-using-llms/04-fine-tuning.md) model is also a *faster* one. Serving many users together shares each trip to memory, which is why batching saves so much.

## What training takes

Two rules of thumb that researchers use:

1. **Calculations** ≈ 6 × parameters × training tokens.
2. **Data:** in 2022, DeepMind's [Chinchilla](https://arxiv.org/abs/2203.15556) study found that when a model doubles in size, its training text should double too. That works out at roughly 20 tokens for each parameter.

Try it with 8 billion parameters and 160 billion tokens:

```text
6 × 8 billion × 160 billion = 7.7 × 10²¹ calculations
One GPU at 4 × 10¹⁴ useful calculations per second: 19 million seconds, about 220 days
256 GPUs: about 21 hours, if nothing goes wrong
```

Today's makers go far beyond 20 tokens per parameter for small models. More training makes the model more expensive *once*, and a small model is cheaper *every time it's used*.

## Reading a model card with these eyes

| You read | Now you know |
| --- | --- |
| "70B, 16-bit" | About 140 GB, so more than one GPU |
| "MoE, 400B total, 17B active" | Needs memory for 400B, and has the speed of something much smaller |
| "1M context" | Ask what it costs to fill, and how well it still reads |
| "GQA", "MLA" | A smaller KV cache, so more users per GPU |
| "4-bit, AWQ or GGUF" | About a quarter of the 16-bit size. Test the quality |

## Key points

- Most parameters are in the feedforward layers. Most of the memory trouble comes from the KV cache.
- Long contexts cost memory per user, and not only per request.
- Reading is limited by calculating power, and writing by memory speed.

---

**Next:** [How modern LLMs differ](09-how-modern-llms-differ.md) · [Section overview](README.md) · [Home](../README.md)
