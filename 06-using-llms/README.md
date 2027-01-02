# 6. Using LLMs

Getting useful, reliable work out of a model that already exists. Most people never train a model, and don't need to.

**You need:** [section 5](../05-generative-ai-and-llms/README.md), especially the context window and why models make things up.

## Lessons

1. [Prompting](01-prompting.md): asking well
2. [Types of prompt engineering](02-types-of-prompt-engineering.md): which technique for which problem
3. [RAG](03-rag.md): giving the model your documents. [Section 7](../07-rag/README.md) goes deeper
4. [Fine-tuning and shrinking models](04-fine-tuning.md): what it is, when it fits, and when it doesn't
5. [How to fine-tune, step by step](05-how-to-fine-tune.md): data, models, training, testing
6. [Hugging Face](06-hugging-face.md): where open models live, and the tools around them
7. [Choosing and testing a model](07-choosing-a-model.md): finding the right one
8. [AI cloud platforms](08-cloud-ai-platforms.md): Microsoft Foundry, Amazon Bedrock and Google's equivalent
9. [Structured output: answers a program can use](09-structured-output.md): shape and truth
10. [Building an LLM application](10-building-an-llm-application.md): everything around the call
11. [A prompt, improved step by step](11-a-prompt-step-by-step.md): six versions, one repair at a time
12. [Can you change the weights, and should you?](12-can-you-change-the-weights.md): twelve cases, and what is possible with open and closed models
13. [Where should the model run?](13-where-should-the-model-run.md): on-premises, edge, hybrid or vendor hosted, and which models fit
14. [How vendors protect your data](14-how-vendors-protect-your-data.md): storage, training, and how customers are kept apart
15. [Thinking effort and batch jobs](15-thinking-effort-and-batch-jobs.md): two settings that change the bill
16. [LLM deployment models](16-llm-deployment-models.md): pay per token, batch, reserved or your own endpoint, and which region

## Which should I use?

Start at the top and move down only when you have to.

```mermaid
graph TD
    A["Write a clear prompt"] --> B{"Good enough?"}
    B -->|Yes| Z["Stop here"]
    B -->|"No, it lacks facts"| C["Add documents with RAG"]
    B -->|"No, the style or format is unreliable"| D["Add examples, then consider fine-tuning"]
    B -->|"No, it needs to act"| E["Give it tools: see section 8"]
```

A useful way to remember it: **prompting** is a better briefing, **RAG** is an open-book exam, and **fine-tuning** is a training course.

## Check yourself

<details><summary>Your company's price list changes weekly. RAG or fine-tuning?</summary>

RAG. Update the document and the next answer is right. Fine-tuning would have to be repeated every week, and the model could still mix up old and new prices.
</details>

<details><summary>What is few-shot prompting?</summary>

Including a few examples of the input and the output you want, so the model can copy the pattern.
</details>

<details><summary>A model gets long jobs half right and loses track. Which technique would you try?</summary>

Prompt chaining. Split the job into smaller prompts, where each uses the last one's result. You can then also see which step went wrong.
</details>

<details><summary>Name two signs that you should not fine-tune yet.</summary>

Any two of: the problem is missing facts, you haven't tried a good prompt with examples, you have no test set, you have only a few examples, or the task keeps changing.
</details>

<details><summary>What do PEFT and TRL do?</summary>

They're Hugging Face libraries. PEFT provides light methods such as LoRA, and TRL provides the training methods, such as SFT and DPO.
</details>

<details><summary>What is Microsoft Foundry's closest match on AWS and Google Cloud?</summary>

Amazon Bedrock, with AgentCore for running agents, and Google's Gemini Enterprise Agent Platform, which used to be called Vertex AI.
</details>

<details><summary>A RAG system gives a wrong answer. What should you check first?</summary>

Whether the right passage was retrieved. If it wasn't, no prompt or better model will fix the answer.
</details>

<details><summary>Why is a model's leaderboard rank not enough to choose it?</summary>

Leaderboards measure general tasks, and some test questions leak into training data. Only a test on your own examples shows how it does on your job.
</details>

<details><summary>Can a company change the weights of a very large model?</summary>

If the weights are open, yes, at any size, and memory sets the price. LoRA makes it affordable. If the model is closed, only through a tuning service, and only if there is one for that model. The company never receives the weights.
</details>

<details><summary>A vendor says "we don't train on your data". What else do you ask?</summary>

Whether it's stored, for how long, and who can read it. Not training on data and not storing it are two different promises.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
