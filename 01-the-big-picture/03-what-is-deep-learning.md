# What is deep learning?

> **In one line:** Deep learning (DL) is machine learning that uses neural networks with many layers, so the machine learns what to look for as well as how to decide.

## What it adds

In the mango example, you had already decided that softness, smell and color mattered. In classic machine learning a person usually picks those features by hand.

That works for a spreadsheet. It fails for a photo, which to a computer is just millions of numbers for pixel brightness. Which pixels matter for "cat"? No single one does.

Deep learning removes that step. You give it the raw pixels, and it learns useful features by itself.

```mermaid
graph LR
    subgraph D["Deep learning"]
        I2["Photo"] --> N["Many layers learn the features and the decision"] --> O2["Cat"]
    end
    subgraph C["Classic machine learning"]
        I1["Photo"] --> H["A person designs features"] --> M1["Model"] --> O1["Cat"]
    end
```

## An analogy: a newsroom

Picture a story moving through a newsroom:

1. **Reporters** collect raw facts.
2. **Desk editors** turn the facts into paragraphs.
3. **Section editors** turn the paragraphs into stories.
4. **The editor-in-chief** looks at the stories and decides the front page.

Nobody at the top reads every raw note. Each level works with a more meaningful summary from the level below.

A deep network for images behaves in a similar way. Early layers respond to edges. Middle layers combine edges into shapes such as ears and eyes. Later layers combine shapes into "cat".

**Where the analogy breaks:** people assign newsroom jobs. Nobody tells a layer to find ears. The roles emerge from training, they're often hard to interpret, and many don't match any human idea.

## Why "neural" and why "deep"

- **Neural:** the building block, an artificial neuron, was loosely inspired by brain cells. In practice it is a bit of arithmetic: multiply some numbers, add them up, and apply a simple curve. Treat "works like the brain" as a loose comparison only.
- **Deep:** there are many layers between input and output.

The numbers a network learns are called **parameters**, or *weights*. A small network has hundreds. Large language models have billions.

## Why it took off around 2012

Neural networks date back to the 1940s and 1950s. They needed three things that arrived late:

1. **Data.** The internet produced millions of labeled images and huge amounts of text.
2. **Hardware.** GPUs, chips built for video game graphics, turned out to be ideal for the arithmetic involved.
3. **Better techniques.** Researchers found ways to train many layers without the learning signal fading out.

## Classic ML or deep learning?

| | Classic ML | Deep learning |
| --- | --- | --- |
| Best with | Tables, such as sales or sensor readings | Images, audio, text, video |
| Data needed | Hundreds to thousands of rows can be enough | Usually far more, unless you start from a pre-trained model |
| Hardware | An ordinary computer | Usually GPUs for training |
| Explaining a decision | Often possible | Hard |
| Features | Chosen by a person | Learned |

Deep learning is not simply the better option. For tabular data, classic methods such as gradient-boosted trees remain very strong, and they're cheaper to run.

## The inbox example

The ML filter counted words. A deep model reads the message in order, so it can tell "I can't wait to see you" from "see you can't wait, act now". It can also read text hidden inside an image, a trick spammers use to dodge word filters.

## Key points

- Deep learning is a kind of machine learning that uses many-layered neural networks.
- Its main advantage is learning features from raw data.
- It wins on images, sound and language, and often doesn't on tables.

Want the mechanics? [Section 4](../04-deep-learning/README.md) opens up the network.

---

**Next:** [What is generative AI?](04-what-is-generative-ai.md) · [Section overview](README.md) · [Home](../README.md)
