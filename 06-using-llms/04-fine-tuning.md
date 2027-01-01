# Fine-tuning and shrinking models

> **In one line:** Fine-tuning continues a model's training on your examples to change how it behaves, and other techniques make models smaller and cheaper.

## An analogy: the new chef

You hire an excellent chef for your restaurant.

- **Prompting** is telling them about tonight's order.
- **RAG** is handing them your recipe book.
- **Fine-tuning** is a month of working in your kitchen until your style becomes habit.

You wouldn't send the chef on a month-long course because tomatoes went up in price. In the same way, don't fine-tune for facts that change.

## When it fits, and when it doesn't

| Fine-tune when | Don't fine-tune when |
| --- | --- |
| You need a consistent style or format that prompts can't hold | The problem is missing or changing facts. Use [RAG](03-rag.md) |
| A narrow task runs at high volume, so a small tuned model can replace a big one | You haven't tried a good prompt with examples |
| You need a specialized way of judging, labeling or calling tools | You have only a handful of examples, or no way to measure success |
| The model must run on your own hardware, offline or on a phone | Volume is low, so the savings never pay for the work |
| You can show hundreds of examples of "done right" | The task changes every few weeks |

There is also a cost that people forget: **you now own a model**. When a better base model comes out, prompts move over in an afternoon. A fine-tuned model has to be trained and tested again.

### Five questions before you start

1. Have we tested the best prompt we can write, with examples?
2. Is the failure about *behavior*, not about *facts*?
3. Do we have a [test set](../09-evaluation/01-building-an-evaluation.md) that shows the failure?
4. Can we collect a few hundred excellent examples, and are we allowed to use them?
5. Who will retrain it next year?

If any answer is no, fix that first.

**Three examples.** A clinic wants notes in its own strict layout, thousands a day: a good fit. A shop wants a bot that knows today's prices: a bad fit, use RAG. A company wants the bot to "know our handbook": also a bad fit, because fine-tuning doesn't store facts reliably, and can't tell you which page an answer came from.

The decision as a picture:

```mermaid
graph TD
    A{"Good prompt with examples tried?"} -->|No| A1["Do that first"]
    A -->|Yes| B{"What is still wrong?"}
    B -->|"Missing or changing facts"| C["RAG"]
    B -->|"Behavior, style, format"| D{"Hundreds of good examples, and a test set?"}
    D -->|No| D1["Collect them first"]
    D -->|Yes| E{"Enough volume to repay the work?"}
    E -->|No| E1["Stay with prompting"]
    E -->|Yes| F["Fine-tune"]
```

## Ways to do it

### Full fine-tuning

Update every weight. It is powerful, costly, and creates a full-size copy for each task. It also risks **catastrophic forgetting**, where the model gets better at the new task and worse at others.

### LoRA

**LoRA** (low-rank adaptation) freezes the original weights and trains a small set of extra ones beside them. It is like putting transparent overlays on a printed map instead of reprinting the map. The overlay is small, and you can swap it: one for legal work, another for support.

Often less than 1% of the parameters are trained. **QLoRA** adds [4-bit quantization](../04-deep-learning/04-why-gpus.md) of the frozen part, so that quite large models can be tuned on a single GPU.

LoRA is the best-known kind of **parameter-efficient fine-tuning (PEFT)**.

[`13_lora_by_hand.py`](../examples/13_lora_by_hand.py) shows the idea on one tiny layer. The 64 original weights stay frozen, and 16 new numbers learn the task:

```text
before training: test error 0.2787
after 1 epoch(s): test error 0.2623
after 2 epoch(s): test error 0.0119
after 5 epoch(s): test error 0.0000
frozen weights changed: False
trained 16 numbers instead of 64
```

It works this neatly because the task was designed to suit it. For a realistic layer of 4,096 by 4,096, the script shows that a rank 16 LoRA trains only 0.8% as many numbers. The **rank** is the size of the add-on: higher means it can learn more, and costs more.

Is it as good as full fine-tuning? [Careful experiments](https://www.thinkingmachines.ai/blog/lora/) found that LoRA matched it on small and medium datasets, and fell behind when there was more to learn than the add-on could hold.

### Preference tuning

Instead of ideal answers, give pairs: this one is better than that one. Methods such as DPO learn from them. See [how LLMs are trained](../05-generative-ai-and-llms/03-how-llms-are-trained.md).

## Making models smaller

| Technique | What it does | Like... |
| --- | --- | --- |
| **Quantization** | Stores each number with fewer bits | Rounding prices to the nearest dollar |
| **Distillation** | A small "student" model learns to imitate a large "teacher" | An expert writing a short guide for apprentices |
| **Pruning** | Removes weights that hardly matter | Trimming branches that bear no fruit |

Quantizing to 8 bits usually costs little quality. At 4 bits the loss is often acceptable, but it varies, so test on your own task.

Before distilling from a commercial model, read its terms. Many providers restrict using their outputs to train competing models.

## All three together

These are not rivals. A support assistant could use a fine-tuned small model for tone, RAG for current policies, and a prompt for each situation.

| | Prompting | RAG | Fine-tuning |
| --- | --- | --- | --- |
| Changes | The request | The information | The model |
| Effort to start | Minutes | Days | Days to weeks |
| Updating it | Edit text | Edit documents | Train again |
| Best for | Almost everything, first | Facts | Behavior |

For twelve typical cases, and whether it's possible with very large or closed models, see [Can you change the weights, and should you?](12-can-you-change-the-weights.md)

## Key points

- Fine-tune for behavior, and retrieve for facts.
- LoRA gives most of the benefit at a fraction of the cost.
- Try prompting, then RAG, then fine-tuning, in that order.

---

**Next:** [How to fine-tune, step by step](05-how-to-fine-tune.md) · [Section overview](README.md) · [Home](../README.md)
