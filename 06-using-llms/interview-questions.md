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

<details><summary>What is the difference between open weights, open source and a closed model?</summary>

Open weights: you can download the finished model and run or tune it, within its license. Open source in the full sense also means the data and the recipe, which are usually missing. Closed: you only use it through a service.

*Read more:* [Can you change the weights?](12-can-you-change-the-weights.md)
</details>

<details><summary>On-premises, edge, hybrid or vendor hosted: when do you choose which?</summary>

On-premises when data may not leave or control matters most. Edge when there's no network, or an answer must be instant. Vendor hosted for the strongest models and little work. Hybrid when data differs in sensitivity, which is the usual case in large companies.

*Read more:* [Where should the model run?](13-where-should-the-model-run.md)
</details>

<details><summary>Which ways are there to deploy a hosted LLM?</summary>

Per token on shared machines, with priority for more money or flex for less. As a batch for about half, if it may take a day. Reserved capacity, paid by time. Or a dedicated endpoint with your own copy of a model. Separately, you choose where text is processed: worldwide, in an area such as the EU, or in one region.

*Read more:* [LLM deployment models](16-llm-deployment-models.md)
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

<details><summary>Can you change the weights of a very large model?</summary>

With open weights, yes. Full fine-tuning of 400 billion parameters needs terabytes of GPU memory, so people use LoRA, or tune a smaller model. With a closed model, only through a tuning service, if there is one for that exact model, and you never receive the weights.

*Read more:* [Can you change the weights?](12-can-you-change-the-weights.md)
</details>

<details><summary>How do vendors keep customers apart if they all share one model?</summary>

The weights are only read, so nothing of one customer stays in the model. The walls are around it: identity on each request, separate working memory and caches, private tuned versions, and separate encrypted storage. Name caches, because a shared one can leak through timing.

*Read more:* [How vendors protect your data](14-how-vendors-protect-your-data.md)
</details>

<details><summary>What is the difference between "not used for training" and "zero data retention"?</summary>

The first says that your text doesn't shape later models. It may still be stored, for example for 30 days to find abuse. The second says that it isn't stored after the answer. It often needs approval, and can depend on the model and the feature.

*Read more:* [How vendors protect your data](14-how-vendors-protect-your-data.md)
</details>

<details><summary>How do you choose the thinking effort?</summary>

Start low for sorting and extracting, medium for ordinary work, high for code, math and plans. Then measure on your own tasks: right answers, cost and time per level. Thinking is billed as output, so the highest level can cost many times more without being better.

*Read more:* [Thinking effort and batch jobs](15-thinking-effort-and-batch-jobs.md)
</details>

<details><summary>When is a batch job the right choice?</summary>

When nobody is waiting: tests, tagging an archive, training data. It usually costs half and may take up to a day. Try a few requests first, give each an ID because results come in any order, and repeat only the ones that failed.

*Read more:* [Thinking effort and batch jobs](15-thinking-effort-and-batch-jobs.md)
</details>

<details><summary>When does reserved (provisioned) capacity pay off?</summary>

When it's used enough of the day. Divide the unit's hourly price by what the same tokens cost when paid one by one: that's the break-even use, such as 56%. An office assistant that sleeps at night seldom reaches it for its peak. So reserve only the base, and let peaks overflow to pay per token.

*Read more:* [LLM deployment models](16-llm-deployment-models.md)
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

<details><summary>A hospital wants an assistant for patient files. Where do you run the model?</summary>

Ask first what the law and the contracts allow. Then compare an open model on-premises with a vendor that signs the needed agreement, on the hospital's own test cases. Describe rights per patient file, masking, logs, and what happens when the model is down: an error, and never a silent switch to a place that isn't approved.

*Read more:* [Where should the model run?](13-where-should-the-model-run.md)
</details>

<details><summary>You sell one AI product to 200 companies. How do you keep their data apart?</summary>

Take the client from the login, never from the prompt. Enforce the filter in the database, and put the client into cache keys, memory, files and traces. Give strict clients their own index and key. Test the border in each release by trying to cross it.

*Read more:* [How vendors protect your data](14-how-vendors-protect-your-data.md)
</details>

<details><summary>Your assistant returns 429 errors every morning at nine. What do you do?</summary>

Look at tokens per minute by hour, and at who uses them. Move background jobs to batch or to the night. Shorten prompts and use caching. Then choose: a wider region if the data allows it, priority for live users, or reserved capacity for the base with overflow. Retry once after the time given, and then use the next step in the gateway.

*Read more:* [LLM deployment models](16-llm-deployment-models.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
