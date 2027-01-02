# How LLMs are trained

> **In one line:** An LLM first learns language by predicting the next token across a huge amount of text, and is then taught to be helpful and safe.

## An analogy: becoming a doctor

| Stage | A doctor | An LLM |
| --- | --- | --- |
| 1 | Years of broad study | **Pre-training** |
| 2 | Watching experts handle real patients | **Supervised fine-tuning** |
| 3 | Practicing with feedback on what went well | **Preference tuning and reinforcement learning** |

**Where the analogy breaks:** a doctor checks beliefs against the real world. In pre-training, a model learns what people *write*, which includes errors, fiction and arguments.

## Stage 1: pre-training

Take an enormous amount of text: web pages, books, code. Hide the next token, ask the model to predict it, measure the loss, and adjust. Repeat trillions of times.

It is the [self-supervised trick](../02-machine-learning/02-types-of-learning.md) from section 2. It sounds too simple to produce anything clever, but consider what it takes to predict well:

- "The capital of Kenya is ___" needs a fact.
- "She dropped the glass, and it ___" needs some sense of how the world works.
- "17 + 25 = ___" needs arithmetic.

Getting better at prediction pushes the model to pick up all of these.

The result is a **base model**. It can continue any text, but it isn't an assistant. Ask it "What is the capital of France?" and it may reply with "What is the capital of Spain?", because lists of quiz questions look like that.

Pre-training takes most of the money: thousands of GPUs, for weeks or months.

### Data quality

Raw web text is messy. Before training, teams remove duplicates, spam, and personal or harmful material, and they balance the sources. This careful work makes a large difference to the final model.

### Scaling laws

Researchers found that loss falls in a smooth, predictable way as you increase model size, data and computing power together. That predictability is why companies were willing to invest so much. It doesn't say which specific skills will appear, or that the trend lasts forever.

## Stage 2: supervised fine-tuning (SFT)

Show the model many examples of good conversations: an instruction, then an excellent reply. It learns the *shape* of being an assistant, which means answering the question, following the format, and stopping when finished.

This is also called **instruction tuning**. It needs far less data than pre-training, and quality counts more than quantity.

## Stage 3: learning what people prefer

It's hard to write the perfect answer, but easy to say which of two is better. So:

**RLHF (reinforcement learning from human feedback)**

1. The model writes several answers.
2. People rank them.
3. A second model, the **reward model**, learns to predict those rankings.
4. The LLM is trained to produce answers that score highly.

Variations you'll come across:

- **DPO (direct preference optimization)** skips the reward model and learns straight from the pairs. It is simpler to run.
- **RLAIF and Constitutional AI** use an AI, guided by written principles, to give some of the feedback.

There's a side effect to know about. People tend to prefer agreeable answers, so a model can learn to flatter. This is called **sycophancy**.

## Reasoning models

Some models are trained further to work through a problem before answering. A common method is reinforcement learning on tasks with checkable answers, such as math and code. The model tries, a program checks the result, and successful approaches are reinforced.

These models use extra tokens to "think" first. That makes them better at hard, multi-step problems, and also slower and more expensive. Spending more effort at answer time is called **test-time compute**.

All the stages in order:

```mermaid
graph LR
    A["Huge amount of text"] --> B["Pre-training"] --> C["Base model: continues text"]
    C --> D["Supervised fine-tuning"] --> E["Follows instructions"]
    E --> F["Preference training"] --> G["Chat model"]
    G --> H["Reinforcement learning on checkable problems"] --> I["Reasoning model"]
```

[Reinforcement learning for LLMs](10-reinforcement-learning-for-llms.md) explains the grading, step by step.

How much a model should think is a setting: [Thinking effort and batch jobs](../06-using-llms/15-thinking-effort-and-batch-jobs.md).

## Open and closed

| Kind | What you get | Trade-off |
| --- | --- | --- |
| **Closed**, through an API | Access to the service | Easy and often very capable, but your data goes to a provider and the model can change |
| **Open weights** | The trained model to download and run | Control and privacy, but you run it yourself |
| **Fully open source** | Weights, code and training data information | Most transparent, and less common |

"Open" is often used when only the weights are available. Read the license.

## Key points

- Pre-training gives knowledge, SFT gives manners, and preference tuning gives judgment.
- A base model continues text. An assistant has had extra training.
- Knowledge stops at the **training cutoff**. Anything later needs to come from search, documents or tools.

---

**Next:** [How LLMs write answers](04-how-llms-write-answers.md) · [Section overview](README.md) · [Home](../README.md)
