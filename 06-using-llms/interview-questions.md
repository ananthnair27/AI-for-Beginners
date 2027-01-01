# Interview questions: Using LLMs

The most common question here is some form of "prompt, RAG or fine-tune?"

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>Prompting, RAG or fine-tuning: how do you choose?</summary>

Start with a good prompt. If the model lacks facts, add RAG. If its *behavior* is unreliable, such as style, format or a narrow skill, consider fine-tuning. They work together, so it isn't always one or the other.

*Read more:* [Fine-tuning and shrinking models](04-fine-tuning.md)
</details>

<details><summary>Name some types of prompt engineering and when you'd use them.</summary>

Few-shot for formats that are hard to describe. Chain of thought for logic, on models that don't already reason. Prompt chaining for big jobs. Self-consistency for questions with one right answer. ReAct when tools are needed. Then say how you'd test that it helped.

*Read more:* [Types of prompt engineering](02-types-of-prompt-engineering.md)
</details>

<details><summary>What is the difference between a system prompt and a user prompt?</summary>

The system prompt holds the developer's standing instructions. The user prompt is one request. Neither is a security barrier, so real limits belong in code.

*Read more:* [Prompting](01-prompting.md)
</details>

<details><summary>What is Hugging Face, and how have you used it?</summary>

A place to share open models and datasets, plus widely used libraries: Transformers to run models, Datasets for data, PEFT for LoRA, TRL for training. Describe one thing you actually did, even a small one.

*Read more:* [Hugging Face](06-hugging-face.md)
</details>

## Going deeper

<details><summary>Explain LoRA. Why is it so much cheaper than full fine-tuning?</summary>

The original weights are frozen, and two small matrices are trained whose product is added to them. For a 4,096 by 4,096 layer at rank 16, that's under 1% as many numbers. You store one base model and swap small add-ons. QLoRA also holds the frozen part in 4 bits.

*Read more:* [Fine-tuning and shrinking models](04-fine-tuning.md)
</details>

<details><summary>When should you not fine-tune?</summary>

When the problem is missing or changing facts, when a good prompt hasn't been tried, when there's no test set, when there are few examples, or when volume is too low to repay the effort. You would also own a model that needs retraining when a better base appears.

*Read more:* [Fine-tuning and shrinking models](04-fine-tuning.md)
</details>

<details><summary>Walk me through a fine-tuning project.</summary>

Build the test set and score the original model with its best prompt. Collect a few hundred clean, consistent examples. Choose a small open-weight model and LoRA. Train, and compare on the test set. Check what got worse, including safety. Release in steps, and keep the data and settings so you can repeat it.

*Read more:* [How to fine-tune, step by step](05-how-to-fine-tune.md)
</details>

<details><summary>What are the trade-offs of quantization?</summary>

Fewer bits per number means less memory and usually more speed, with some loss of quality. Eight bits usually costs little. Four is often fine but varies, so test on your own task.

*Read more:* [Fine-tuning and shrinking models](04-fine-tuning.md)
</details>

<details><summary>Compare Microsoft Foundry, Amazon Bedrock and Google's platform.</summary>

They do the same job: many models behind one API, with agents, guardrails, evaluation and company logins. Foundry sits on Azure, Bedrock on AWS with AgentCore for agents, and Gemini Enterprise Agent Platform, formerly Vertex AI, on Google Cloud. The usual deciding factor is where your data and logins already are.

*Read more:* [AI cloud platforms](08-cloud-ai-platforms.md)
</details>

<details><summary>How does a provider guarantee JSON that fits a schema?</summary>

With constrained decoding: at each step, tokens that would break the schema get a probability of zero. It guarantees the shape, and not the truth. Still handle refusals, answers cut off at the token limit, and schema features that the provider doesn't enforce.

*Read more:* [Structured output](09-structured-output.md)
</details>

<details><summary>Why put an evidence field before the verdict in a schema?</summary>

The model writes in order, so the verdict can build on the evidence. It also gives you something to check: does the quote really appear in the input?

*Read more:* [Structured output](09-structured-output.md)
</details>

## Scenarios

<details><summary>A prompt works in testing and fails on 10% of real inputs. What do you do?</summary>

Collect the failures, read them, and group them by cause. Add them to the test set. Fix the largest group with one change at a time, and rerun everything, because a fix for one case can break another. If a group can't be fixed by wording, change the approach: code, retrieval or a different model.

*Read more:* [Prompting](01-prompting.md)
</details>

<details><summary>How would you choose between a large closed model and a small open one?</summary>

Score both on your own examples. Compare quality, speed, cost at your real volume, privacy and license. Include the people needed to run the open one. Consider routing: the small one for easy requests, and the large one for hard ones.

*Read more:* [Choosing and testing a model](07-choosing-a-model.md)
</details>

<details><summary>Design the error handling for an application that calls an LLM.</summary>

Set one time limit for the whole request. On 429, wait as told. On 5xx or a timeout, retry once or twice with growing, random gaps, then use a tested second model, then an honest message. Don't retry a 400. Check the stop reason for cut-off and refused answers.

*Read more:* [Building an LLM application](10-building-an-llm-application.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
