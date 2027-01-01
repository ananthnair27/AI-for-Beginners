# Fine-tuning and shrinking models

> **In one line:** Fine-tuning continues a model's training on your examples to change how it behaves, and other techniques make models smaller and cheaper.

## An analogy: the new chef

You hire an excellent chef for your restaurant.

- **Prompting** is telling them about tonight's order.
- **RAG** is handing them your recipe book.
- **Fine-tuning** is a month of working in your kitchen until your style becomes habit.

You wouldn't send the chef on a month-long course because tomatoes went up in price. In the same way, don't fine-tune for facts that change.

## When it's worth it

| Good reasons | Poor reasons |
| --- | --- |
| A consistent style or format that prompts can't hold | Teaching facts that change often (use RAG) |
| A narrow task at high volume, so that a small model can replace a big one | You haven't tried a good prompt with examples yet |
| A specialized way of judging or labeling | You have only a handful of examples |

Quality matters more than quantity. A few hundred excellent examples can beat thousands of careless ones. Keep some aside for [testing](../02-machine-learning/03-from-data-to-model.md), and compare against the original model with a good prompt.

## Ways to do it

### Full fine-tuning

Update every weight. It is powerful, costly, and creates a full-size copy for each task. It also risks **catastrophic forgetting**, where the model gets better at the new task and worse at others.

### LoRA

**LoRA** (low-rank adaptation) freezes the original weights and trains a small set of extra ones beside them. It is like putting transparent overlays on a printed map instead of reprinting the map. The overlay is small, and you can swap it: one for legal work, another for support.

Often less than 1% of the parameters are trained. **QLoRA** adds [4-bit quantization](../03-deep-learning/04-why-gpus.md) of the frozen part, so that quite large models can be tuned on a single GPU.

LoRA is the best-known kind of **parameter-efficient fine-tuning (PEFT)**.

### Preference tuning

Instead of ideal answers, give pairs: this one is better than that one. Methods such as DPO learn from them. See [how LLMs are trained](../04-generative-ai-and-llms/03-how-llms-are-trained.md).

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

## Key points

- Fine-tune for behavior, and retrieve for facts.
- LoRA gives most of the benefit at a fraction of the cost.
- Try prompting, then RAG, then fine-tuning, in that order.

---

**Next:** [Choosing and testing a model](04-choosing-a-model.md) · [Section overview](README.md) · [Home](../README.md)
