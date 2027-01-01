# Can you change the weights, and should you?

> **In one line:** You can change a big model's weights if its maker gives you the weights or a tuning service, and most of the time you shouldn't need to.

[Fine-tuning and shrinking models](04-fine-tuning.md) explained what fine-tuning is. Here are the two questions that come next: *when is it worth it?* and *is it even possible with the big ones?*

## An analogy: a house

- **Prompting** is moving the furniture. You can do it in any house, and undo it in a minute.
- **RAG** is a bookshelf that you can fill again each day.
- **LoRA** is fitting new kitchen units. The walls stay.
- **Full fine-tuning** is moving walls.

Whether you may move walls depends on who owns the house. **Open-weight models** are houses you own. **Closed models** are hotels: you may rearrange the chairs, and some hotels let you order a custom room. Nobody lets you touch the walls, or shows you the plans.

**Where the analogy breaks:** a new wall stays where you put it. Changing weights for one task can quietly make the model worse at ten others.

## Should we fine-tune? Twelve cases

| Situation | Fine-tune? | Why, and what instead |
| --- | --- | --- |
| The bot should know our prices or policies | **No** | Facts change. [RAG](03-rag.md) |
| The bot should name its source | **No** | Tuned knowledge has no page number. RAG |
| A user may see only some of the documents | **No** | A model can't keep a secret from some users. RAG, filtered by rights |
| We haven't tried a good prompt with examples | **Not yet** | That's an afternoon, and often enough |
| We have 20 examples and no test | **Not yet** | Collect examples and [build a test](../09-evaluation/01-building-an-evaluation.md) |
| The task changes each month | **No** | You'd retrain each month. Prompting |
| The answer must fit a format | **Usually no** | [Structured output](09-structured-output.md) guarantees the shape |
| A strict house style, thousands of times a day | **Yes** | Behavior, stable, at high volume |
| Sorting messages into 40 categories of our own | **Yes** | Narrow, easy to measure. A small model will do |
| A large model works well, and costs too much | **Yes** | Teach a small one with good examples. Read the license first |
| It must run on a phone or in a factory without internet | **Often** | Small models gain the most from tuning |
| A rare language, or a very special notation | **Often** | The model has seen too little of it. Needs a lot of data |

**The pattern:** yes for *behavior* that's stable, measurable and frequent. No for *facts*, for anything that changes, and for anything you can't measure.

### Does it pay?

An example with invented prices. A large model with a long prompt costs $0.0135 per request. A tuned small one with a short prompt costs $0.00075. Preparing and training costs $20,000 once, and looking after it $2,000 a month.

| Requests a month | Saved on requests | After upkeep | Paid back after |
| --- | --- | --- | --- |
| 100,000 | $1,275 | −$725 | **Never** |
| 300,000 | $3,825 | $1,825 | 11 months |
| 1,000,000 | $12,750 | $10,750 | 2 months |

Eleven months is risky too. By then, a cheaper model may be out that needs no tuning.

## Is it possible with the big models?

**Yes for open weights, at any size. Sometimes for closed models, and only through their maker's or a cloud's service. For many of the newest closed models, no.**

```mermaid
graph TD
    A{"Are the weights published?"} -->|"Yes: open weights"| B{"Does it fit your GPUs, or a service's?"}
    B -->|Yes| C["You can change anything: LoRA, or all weights"]
    B -->|No| D["Rent, or take a smaller model"]
    A -->|"No: closed"| E{"Is there a tuning service for this model?"}
    E -->|Yes| F["You get a private tuned version. You never see the weights"]
    E -->|No| G["You can't. Use prompts, RAG, tools"]
```

| | Open weights | Closed, with a service | Closed, without one |
| --- | --- | --- | --- |
| **Examples** | Qwen, Gemma, gpt-oss, Mistral's open models, DeepSeek, Kimi, Llama | Amazon Nova, Gemini, some GPT models on Microsoft Foundry | The newest Claude models, and most of the newest GPT models |
| **Who changes the weights?** | You | The provider, with your data | Only the maker |
| **Can you take the result with you?** | Yes, it's a file | No. It lives in that service | |
| **What can you choose?** | Everything | Data, and a few settings | Prompt, examples, documents, tools |
| **What can go wrong?** | You run it and repair it | The service or the base model is retired | The model is updated, and your prompts behave differently |

> **Changing quickly.** *Checked January 2027.* OpenAI [closed its own tuning service](https://developers.openai.com/api/docs/deprecations) in December 2026. [Amazon's list](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.md) has Nova and Llama models, and of the Claude models only the old Claude 3 Haiku. Google [tunes Gemini](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini-supervised-tuning), and [Microsoft Foundry](https://learn.microsoft.com/en-gb/azure/foundry/fine-tuning/overview) some GPT models. Look up the exact model before you plan around it.

### Why do makers keep the weights closed?

The weights *are* the product: whoever has the file can copy the model for nothing. Tuning can also remove safety training, even by accident. And thousands of private versions are expensive to keep ready.

### What does it take for a really big one?

Memory decides. Rough numbers for the weights, and for what training adds:

| Model | Just the weights, 16-bit | Full fine-tuning (about 16 bytes each) | QLoRA (weights at 4 bits, plus some room) |
| --- | --- | --- | --- |
| **8B** | 16 GB | 128 GB | From about 6 GB |
| **70B** | 140 GB | 1,120 GB | From about 45 GB |
| **400B** | 800 GB | 6,400 GB | From about 250 GB |
| **1,000B** | 2,000 GB | 16,000 GB | From about 600 GB |

So changing *all* weights of a giant model is a project for a large cluster. Changing it *with LoRA* is within reach for a company. Services take the machines off your hands: [Tinker](https://tinker-docs.thinkingmachines.ai/tinker/), for example, offers LoRA on open models from 1 billion to over 1,000 billion parameters, and you can download the result.

And afterward you have to **run** it. A tuned giant needs giant servers, day and night. That's why the usual answer is a *smaller* model, tuned well.

### Mixture-of-experts models

Many large open models have, say, 1,000 billion parameters, of which only 30 to 100 billion work on each token. They *calculate* like a small model, and still need *memory* for all of it. They're also harder to tune, because training can upset which expert gets which token. Start with LoRA, and with a tool that supports your exact model.

## Common misunderstandings

- **"It learns from our chats."** No. Talking to a model changes no weights. What looks like learning is [memory](../08-agentic-ai/03-memory-and-context.md), which is text added to the prompt.
- **"We uploaded documents, so it's trained on them."** That's RAG. Delete the document, and it's gone. From weights, you can't simply delete a fact.
- **"Our tuned model is now private knowledge."** Whoever can ask it can draw out what it learned. Never train on secrets that some users mustn't see.
- **"Open weights means open source."** You get the finished file. The data and the recipe are usually missing, and [the license](../05-generative-ai-and-llms/03-how-llms-are-trained.md) may have limits.

## If you can't change the weights

You still have a lot of control. In this order: a better prompt, examples in the prompt, RAG, tools, a checking step, another model. Most products never need more.

## Key points

- Tune for stable, measurable, frequent behavior. Never for changing facts.
- Open weights: any size is possible, and memory sets the price. Closed: only if there's a service, and you never hold the result.
- Chatting with a model, or giving it documents, doesn't change its weights.

---

**Next:** [Where should the model run?](13-where-should-the-model-run.md) · [Section overview](README.md) · [Home](../README.md)
