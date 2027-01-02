# Gotchas: Generative AI and LLMs

> **In one line:** An LLM continues text plausibly. Most surprises come from expecting something else.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: sure and wrong

A model sounds the same when it knows something and when it makes it up. The tone carries no information. So neither does "Are you sure?": many models then apologize, and change a *right* answer.

What helps is outside the model: [give it the source](../06-using-llms/03-rag.md), let it say "I don't know", and check claims that matter in code or by a person. See [How LLMs write answers](04-how-llms-write-answers.md).

## Text and tokens

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Counting letters and words** | It miscounts something a child can count | It sees tokens. Let code count. [Tokens and embeddings](01-tokens-and-embeddings.md) |
| **Other languages cost more** | The same text, twice the bill | Count tokens in each language before you plan. [Tokens and embeddings](01-tokens-and-embeddings.md) |
| **Token counts from another model** | The prompt is suddenly too long | Count with the tokenizer of the model you use. [Tokens and embeddings](01-tokens-and-embeddings.md) |
| **The limit covers question *and* answer** | The answer ends in mid-sentence | Leave room, and check why it stopped. [How LLMs write answers](04-how-llms-write-answers.md) |
| **A long window used fully** | Something in the middle is overlooked | Send what's needed, and put the important part at the start or the end. [How LLMs write answers](04-how-llms-write-answers.md) |

## Answers

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Temperature 0 as a promise** | The same question, two answers | It gets steadier, and not identical. Don't build on equal text. [How LLMs write answers](04-how-llms-write-answers.md) |
| **The model describes itself** | It names a wrong version or date | Read the maker's page. It doesn't know itself. [How LLMs are trained](03-how-llms-are-trained.md) |
| **Its reasoning taken as proof** | A fine explanation that isn't how it got there | Check the result, and not the story. [Reinforcement learning for LLMs](10-reinforcement-learning-for-llms.md) |
| **Knowledge ends at a date** | Old prices, former ministers, in the present tense | Give it today's date and fresh sources. [How LLMs are trained](03-how-llms-are-trained.md) |
| **It agrees with you** | Your wrong assumption comes back, polished | Ask neutrally, or for reasons against it. [Reinforcement learning for LLMs](10-reinforcement-learning-for-llms.md) |
| **Arithmetic in the head** | Nearly right, which is the worst kind | Give it a calculator, or let it write code. [How LLMs write answers](04-how-llms-write-answers.md) |

## Meaning, pictures, sound

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Similar isn't the same claim** | "Allowed" and "not allowed" score 0.95 | Never decide by similarity alone. [Semantic similarity](07-semantic-similarity.md) |
| **Fine details in pictures** | A wrong number from a chart, or a wrong clock | Send a larger part of the picture, and check numbers. [Images and multimodal models](05-images-and-multimodal.md) |
| **Words heard in silence** | A transcript contains sentences that nobody said | Cut silence first, and check the confidence. [Speech: how machines listen and talk](11-speech.md) |
| **Names in speech** | A customer's name changes in each call | Give a list of names, and let people confirm. [Speech: how machines listen and talk](11-speech.md) |

## Numbers

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Size of the file taken as memory needed** | It loads, and crashes with ten users | Add the memory for each conversation (KV cache). [The numbers behind an LLM](08-the-numbers-behind-an-llm.md) |
| **Parameters compared across designs** | "Bigger" is slower and no better | In a mixture of experts, only a part works at a time. [How modern LLMs differ](09-how-modern-llms-differ.md) |
| **Smaller numbers, unmeasured** | Good in English, worse in code or Finnish | Test the compressed model with your tasks. [The numbers behind an LLM](08-the-numbers-behind-an-llm.md) |

## Before you move on, check

- [ ] Nothing important depends on the model's tone.
- [ ] Counting and calculating is done by code.
- [ ] We checked why each answer stopped.
- [ ] Today's date and the sources are in the prompt.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
