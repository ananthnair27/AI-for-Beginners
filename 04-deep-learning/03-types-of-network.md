# Types of network

> **In one line:** Different network shapes build in different assumptions about the data, and the transformer won for language because it can connect any word to any other directly.

## The main families

| Type | How it looks at data | Best for |
| --- | --- | --- |
| **Feedforward (MLP)** | Everything at once, no notion of order | Simple tasks, and a part inside other networks |
| **Convolutional (CNN)** | A small window slides across the input | Images |
| **Recurrent (RNN, LSTM)** | One step at a time, carrying a memory | Sequences, before about 2018 |
| **Transformer** | Every item looks at every other item | Language, and now images, audio and more |
| **Diffusion model** | Removes noise step by step | Generating images and video |

Diffusion is really a *way of generating*, not a wiring pattern. Inside a diffusion model there is usually a CNN or a transformer. It has [its own lesson](../05-generative-ai-and-llms/05-images-and-multimodal.md).

## CNNs: a magnifying glass over a photo

Slide a small magnifying glass across a photo, looking for one pattern, such as a vertical edge. Use the same glass everywhere, because an edge is an edge wherever it appears. Then use many glasses, one per pattern, and stack layers so that later ones look for patterns *of* patterns.

Reusing the same small filter everywhere gives two benefits: far fewer weights, and a cat is recognized in any corner of the picture.

## RNNs: reading through a keyhole

An RNN reads a sentence one word at a time and keeps a summary in its head. By the end of a long paragraph the summary has lost the beginning. Consider:

> The **keys** that I left on the table next to the old photographs of my grandparents **are** missing.

To choose "are" and not "is", you have to remember "keys" from fifteen words back.

The **LSTM** (1997) helped by adding gates that choose what to keep and what to forget. But reading one word at a time stayed slow, because word 50 has to wait for words 1 to 49.

## Transformers: the whole page at once

The transformer (2017) dropped the one-at-a-time rule. It looks at every word together and lets each word pull information directly from any other. That is **attention**.

```mermaid
graph TD
    subgraph T["Transformer: direct links"]
        direction LR
        B1["keys"] --> B4["are"]
        B2["..."] --> B4
        B3["..."] --> B4
    end
    subgraph R["RNN: passed along a chain"]
        direction LR
        A1["keys"] --> A2["..."] --> A3["..."] --> A4["are"]
    end
```

Two things followed:

1. **Long-distance connections** became easy. "Keys" and "are" are one hop apart.
2. **Parallel work** became possible. All words are processed at once, which is exactly what GPUs do well, so models could grow enormously.

The price is that comparing every word with every other gets expensive. Twice the text means about four times the comparisons. Much current research is about reducing that cost.

Attention gets a full explanation in [the transformer lesson](../05-generative-ai-and-llms/02-transformers-and-attention.md).

## Key points

- CNNs slide a window, RNNs read in order, and transformers look at everything at once.
- Transformers won because they handle long distances and suit parallel hardware.
- Their weakness is cost on long inputs.

---

**Next:** [CPU, GPU and TPU: the chips behind AI](04-why-gpus.md) · [Section overview](README.md) · [Home](../README.md)
