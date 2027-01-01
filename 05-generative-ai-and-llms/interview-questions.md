# Interview questions: Generative AI and LLMs

The core of most GenAI interviews. Practice saying the attention answer out loud.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>What is a token, and why does it matter?</summary>

A chunk of text, such as a word or part of one. Models read and write tokens, and price, speed and context limits are all counted in them. It also explains why models can stumble over spelling: they don't see the letters.

*Read more:* [Tokens and embeddings](01-tokens-and-embeddings.md)
</details>

<details><summary>What is an embedding?</summary>

A list of numbers that represents meaning, arranged so that similar things are close together. It makes search by meaning possible, which is the basis of most RAG.

*Read more:* [Tokens and embeddings](01-tokens-and-embeddings.md)
</details>

<details><summary>Explain attention simply.</summary>

For each token, the model works out which other tokens matter and blends in information from them. In "the bank of the river", "bank" draws on "river". Technically, each token's *query* is compared with the other tokens' *keys*, and the match decides how much of their *values* to mix in.

*Read more:* [Transformers and attention](02-transformers-and-attention.md)
</details>

<details><summary>What does temperature do?</summary>

It changes how adventurous the choice of the next token is. Low favors the most likely token, high allows more variety. Low temperature makes output steadier, not truer.

*Read more:* [How LLMs write answers](04-how-llms-write-answers.md)
</details>

## Going deeper

<details><summary>How is a chat model made?</summary>

Pre-training on a huge amount of text teaches it to predict the next token. Supervised fine-tuning on good conversations teaches it to follow instructions. Preference training, such as RLHF or DPO, teaches which answers people prefer. Reasoning models add reinforcement learning on problems whose answers can be checked.

*Read more:* [How LLMs are trained](03-how-llms-are-trained.md)
</details>

<details><summary>What is the difference between RLHF and DPO?</summary>

Both learn from people's preferences between answers. RLHF first trains a reward model and then improves the LLM against it. DPO learns from the pairs directly, which is simpler and steadier to run.

*Read more:* [How LLMs are trained](03-how-llms-are-trained.md)
</details>

<details><summary>What is the KV cache?</summary>

Saved attention results for the tokens already processed, so that the model doesn't recompute them for each new token. It makes writing much faster, and uses a lot of memory with long contexts.

*Read more:* [How LLMs write answers](04-how-llms-write-answers.md)
</details>

<details><summary>Why do transformers need positional information?</summary>

Attention by itself has no sense of order: "dog bites man" and "man bites dog" would look alike. Position is therefore added, often with a method such as rotary embeddings (RoPE).

*Read more:* [Transformers and attention](02-transformers-and-attention.md)
</details>

<details><summary>What is a mixture of experts?</summary>

A model with many specialist parts, where a small router picks a few for each token. You get the knowledge of a large model with the computing of a smaller one. All the parts still have to fit in memory.

*Read more:* [Transformers and attention](02-transformers-and-attention.md)
</details>

<details><summary>How does a diffusion model make an image?</summary>

It learns to remove noise. It then starts from pure noise and cleans it up step by step, guided by your text.

*Read more:* [Images and multimodal models](05-images-and-multimodal.md)
</details>

<details><summary>Why would a company put a gateway in front of its models?</summary>

One place for keys, limits, cost, logs and fallbacks, and an easy switch to another model. The cost is one more service that must never be down, so run several copies of it.

*Read more:* [Two viewpoints](two-viewpoints.md)
</details>

## Scenarios

<details><summary>Your assistant gives wrong facts. How do you reduce that?</summary>

Find out which kind first. Is the knowledge missing, out of date, or ignored? Ground answers in sources with RAG, ask for citations, allow "I don't know", and check important facts in code. Measure faithfulness before and after. **A strong answer** says it can be reduced and not eliminated, and designs for the errors that remain.

*Read more:* [How LLMs write answers](04-how-llms-write-answers.md)
</details>

<details><summary>A model has a million-token context window. Why not put everything in it?</summary>

Cost and waiting time grow with the input. Models can also overlook things in a very long context, and you lose control over who may see what. For a small, stable collection it may still be the simplest choice. Test both.

*Read more:* [Advanced RAG patterns](../07-rag/03-advanced-patterns.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
