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

<details><summary>What is semantic similarity?</summary>

How close two texts are in meaning, whatever words they use. You turn each text into an embedding and compare directions, usually with cosine similarity. It powers semantic search, recommendations and finding duplicates.

*Read more:* [Semantic similarity](07-semantic-similarity.md)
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

<details><summary>What was new in "Attention Is All You Need"?</summary>

Attention existed already, as a helper for recurrent networks. The paper removed the recurrence, so words connect directly and can be processed in parallel. It combined scaled dot-product attention, several heads, positional encoding, and an encoder and decoder, and it set records in translation.

*Read more:* [The paper](06-attention-is-all-you-need.md)
</details>

<details><summary>Why divide by the square root of the key size in attention?</summary>

With random values of variance 1, a dot product over d numbers has variance d. Large scores push softmax toward a single winner, where gradients nearly vanish. Dividing by the square root of d brings the variance back to 1.

*Read more:* [The paper](06-attention-is-all-you-need.md)
</details>

<details><summary>Two sentences score 0.95 in cosine similarity. Do they mean the same?</summary>

Not necessarily. They're about the same subject. "Smoking is allowed" and "smoking is not allowed" scored 0.95 with a small model. Scores also differ by model, so set thresholds on your own labeled pairs, and use a cross-encoder or an LLM for the final check.

*Read more:* [Semantic similarity](07-semantic-similarity.md)
</details>

<details><summary>Calculate the KV cache for an 8B model with 32 layers, 8 key-value heads of 128 numbers, at 16 bits.</summary>

2 × 32 × 8 × 128 × 2 bytes = 131,072 bytes, or 128 KB per token. With 8,000 tokens that's about 1 GB for each conversation, and with 128,000 about 17 GB, more than the weights.

*Read more:* [The numbers behind an LLM](08-the-numbers-behind-an-llm.md)
</details>

<details><summary>What is grouped-query attention, and what problem does it solve?</summary>

Several query heads share one set of keys and values. That shrinks the KV cache, so more or longer conversations fit in memory, with little loss of quality. It lies between full multi-head attention and one shared pair for all heads.

*Read more:* [How modern LLMs differ](09-how-modern-llms-differ.md)
</details>

<details><summary>How does GRPO work, in simple words?</summary>

The model writes several answers to one question, and a grader scores them. Answers above the group's average become more likely, and those below less likely. A limit keeps the model close to where it started. It needs no second network to estimate values, unlike PPO.

*Read more:* [Reinforcement learning for LLMs](10-reinforcement-learning-for-llms.md)
</details>

<details><summary>What is reward hacking, and how do you notice it?</summary>

The model gets good grades without doing what was meant, such as changing the tests instead of the code. Watch for scores that jump, read samples, keep hidden tests, and grade with changed wording.

*Read more:* [Reinforcement learning for LLMs](10-reinforcement-learning-for-llms.md)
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

<details><summary>How many users can one 80 GB GPU serve with an 8B model?</summary>

Weights at 16 bits take 16 GB. Keep about 8 GB in reserve, which leaves 56 GB for KV cache. At 128 KB per token, 8,000 tokens each gives about 53 conversations at a time, and 128,000 tokens gives 3. Then measure, because speed may be the limit before memory.

*Read more:* [The numbers behind an LLM](08-the-numbers-behind-an-llm.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
