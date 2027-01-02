# 5. Generative AI and LLMs

How a large language model works, from raw text to a finished answer. This is the section that turns "it's magic" into "I see how that could work".

**You need:** [section 4](../04-deep-learning/README.md), especially layers, backpropagation and why transformers replaced RNNs.

## Lessons

1. [Tokens and embeddings](01-tokens-and-embeddings.md): how text becomes numbers
2. [Transformers and attention](02-transformers-and-attention.md): how words share meaning
3. [How LLMs are trained](03-how-llms-are-trained.md): from raw text to helpful assistant
4. [How LLMs write answers](04-how-llms-write-answers.md): choosing words, context, and why they make things up
5. [Images and multimodal models](05-images-and-multimodal.md): beyond text
6. [The paper: "Attention Is All You Need"](06-attention-is-all-you-need.md): each concept, with an analogy
7. [Semantic similarity](07-semantic-similarity.md): real examples, and where it goes wrong
8. [The numbers behind an LLM](08-the-numbers-behind-an-llm.md): size, memory and speed by multiplication
9. [How modern LLMs differ](09-how-modern-llms-differ.md): what has changed since 2017
10. [Reinforcement learning for LLMs](10-reinforcement-learning-for-llms.md): graders, GRPO, and how models cheat
11. [Speech: how machines listen and talk](11-speech.md): recognition, voices, and word error rate

## The whole journey in one picture

```mermaid
graph LR
    A["Your text"] --> B["Tokens"]
    B --> C["Embeddings"]
    C --> D["Transformer layers"]
    D --> E["Odds for the next token"]
    E --> F["Pick one"]
    F -->|"add it and repeat"| B
    F --> G["Answer"]
```

## Check yourself

<details><summary>Why can an LLM write an essay but struggle to count the letters in a word?</summary>

It sees tokens, not letters. A word may be one or two chunks to it, so the individual letters aren't directly visible.
</details>

<details><summary>What does attention do?</summary>

It lets each token look at the others, decide which are relevant, and mix in their information. That is how "bank" can come to mean a river bank.
</details>

<details><summary>What is the difference between a base model and a chat model?</summary>

A base model only continues text. A chat model has had further training to follow instructions, hold a conversation, and decline harmful requests.
</details>

<details><summary>Does temperature 0 stop hallucinations?</summary>

No. It makes the model choose its most likely answer each time, but the most likely answer can still be wrong.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
