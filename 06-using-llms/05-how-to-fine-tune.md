# How to fine-tune, step by step

> **In one line:** Most of the work is collecting good examples and testing honestly. The training itself is a few lines of code.

Read [when fine-tuning fits](04-fine-tuning.md) first. This lesson assumes you have decided to do it.

## The whole process

```mermaid
graph TD
    A["1. Write the test and score the original model"] --> B["2. Collect and clean examples"]
    B --> C["3. Pick a base model and a method"]
    C --> D["4. Train a small first version"]
    D --> E{"5. Better on the test?"}
    E -->|No| B
    E -->|Yes| F["6. Check what got worse"]
    F --> G["7. Release, watch, retrain"]
```

The arrow from step 5 goes back to the *data*, not to the settings. That is where most improvements come from.

## 1. Test first

Build the [test set](../09-evaluation/01-building-an-evaluation.md) before the training set, and score the original model with your best prompt. Without that number, you can't know whether fine-tuning helped.

## 2. Prepare the examples

The usual format is JSONL, one conversation per line. Each example shows the answer you wish the model had given:

```json
{"messages": [{"role": "user", "content": "Patient reports headache for 3 days, no fever."}, {"role": "assistant", "content": "SYMPTOM: headache\nDURATION: 3 days\nFEVER: no"}]}
```

- **Start with 100 to 500 excellent ones.** Add more only if the test says it helps.
- **Cover the odd cases**, including ones where the right answer is "I can't tell".
- **Be consistent.** If two examples disagree about the format, the model learns to be unsure.
- **Keep the test set separate.** Near-copies in both are [leakage](../02-machine-learning/03-from-data-to-model.md).
- **Remove personal data.** A model can repeat what it was trained on.

## 3. Pick a method

| Method | You provide | Use it when |
| --- | --- | --- |
| **SFT** (supervised fine-tuning) | Questions with ideal answers | You can show what good looks like. Start here |
| **DPO** (preference tuning) | Pairs: a better and a worse answer | Good is a matter of taste, such as tone |
| **RFT** (reinforcement fine-tuning; GRPO is a common algorithm) | Questions and an automatic grader | Many answers can be right, and code can check them, as in math or programming |
| **Distillation** | Questions, answered by a large model | You want a small, cheap model for one job |

For each of these, [LoRA or QLoRA](04-fine-tuning.md) is the usual way to keep the cost down.

## Which models do people fine-tune?

Mostly **open-weight models**, because you can download the result and run it anywhere. Start with the *smallest one that might work*.

| Family | Sizes worth starting with | License | Consider it for |
| --- | --- | --- | --- |
| **Qwen** (Alibaba) | 0.8B to 27B | Apache 2.0 | A strong default, many languages |
| **Gemma** (Google) | About 2B to 31B | Apache 2.0 since Gemma 4 | Phones and laptops, many languages |
| **Ministral** (Mistral AI) | 3B, 8B, 14B | Apache 2.0 | Small devices |
| **gpt-oss** (OpenAI) | 20B, 120B | Apache 2.0 | Reasoning |
| **Phi** (Microsoft) | About 4B | MIT | Small, mostly English |
| **Granite** (IBM) | 3B to 30B | Apache 2.0 | Business use |
| **Llama** (Meta) | 8B, 70B | Meta's own license, with conditions | Existing Llama projects, lots of tutorials |

"B" means billion parameters. Choose the *instruct* version unless you have a reason not to. Read the license of the exact model on its model card.

> **Changing quickly.** *Checked January 2027, using [this guide](https://dev.to/viswaretas_kotra/which-open-source-model-is-best-to-fine-tune-in-2026-5g83) for the models above.*
>
> - **OpenAI closed its own fine-tuning service** on [December 15, 2026](https://developers.openai.com/api/docs/deprecations). Models already tuned keep working only until their base model is retired. Many older tutorials still teach that service.
> - **The clouds still offer it.** [Microsoft Foundry](https://learn.microsoft.com/en-gb/azure/foundry/fine-tuning/overview) can tune some GPT models as well as open ones, [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/custom-model-fine-tuning.md) tunes Nova, Llama and an older Claude Haiku, and [Google](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning) tunes Gemini and open models. See [AI cloud platforms](08-cloud-ai-platforms.md).

The lesson in that first point: a model tuned inside someone else's service can disappear with the service. Always keep your training data.

## What hardware do I need?

A rough rule for the weights alone is [parameters × bytes](../04-deep-learning/04-why-gpus.md):

| Model | Full precision (16-bit) | QLoRA (4-bit) |
| --- | --- | --- |
| 3B | 6 GB | 1.5 GB |
| 8B | 16 GB | 4 GB |
| 30B | 60 GB | 15 GB |

Training needs several more gigabytes on top, depending on how long your examples are. In practice, QLoRA on a model of up to 8B often fits a gaming GPU or a free notebook. You can also rent a GPU by the hour.

## 4. Train

With Hugging Face's [TRL](https://github.com/huggingface/trl) library, a LoRA run looks like this. It needs a GPU and `pip install trl peft`, so unlike our other examples it isn't in the `examples` folder.

```python
from datasets import load_dataset
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer

trainer = SFTTrainer(
    model="Qwen/Qwen2.5-0.5B-Instruct",       # a tiny model for a first try
    train_dataset=load_dataset("json", data_files="train.jsonl", split="train"),
    args=SFTConfig(output_dir="my-first-tune", learning_rate=2e-4, num_train_epochs=3),
    peft_config=LoraConfig(r=16, lora_alpha=16, target_modules="all-linear",
                           task_type="CAUSAL_LM"),
)
trainer.train()
trainer.save_model()                          # saves only the small add-on
```

*This sketch follows TRL's documentation and wasn't run here. Check the [current guide](https://huggingface.co/docs/trl/main/en/peft_integration) if something has moved.*

| Setting | What it does | Sensible start |
| --- | --- | --- |
| **Learning rate** | Size of each step | 2e-4 for LoRA, about ten times lower for full tuning |
| **Epochs** | Passes through the data | 1 to 3. More leads to [overfitting](../02-machine-learning/04-evaluating-models.md) |
| **Rank (r)** | Size of the add-on | 8 to 32 |
| **Batch size** | Examples per step | What fits in memory |

### Other ways to run it

| Tool | For whom |
| --- | --- |
| [Unsloth](https://github.com/unslothai/unsloth) | One GPU, or a free notebook. Built for speed and low memory |
| [Axolotl](https://github.com/axolotl-ai-cloud/axolotl) | People who prefer a settings file to code |
| [TRL](https://github.com/huggingface/trl) with [PEFT](https://github.com/huggingface/peft) | Python users who want control |
| Cloud services | Teams that want no hardware to manage |

## 5 and 6. Compare, and look for damage

Score the tuned model against the original **with its best prompt**. Then check what may have got worse:

- General ability: can it still answer ordinary questions?
- Safety: does it still refuse what it should? Fine-tuning can weaken this, even with harmless data.
- Memorizing: does it repeat training examples word for word?

| What you see | Likely cause |
| --- | --- |
| Training loss falls, test score doesn't | Overfitting. Fewer epochs, or more varied data |
| Nothing changes | Learning rate too low, or the wrong chat template |
| It repeats or writes nonsense | Learning rate too high, or broken examples |
| Good on your task, worse at everything else | Too much training on a narrow set |

A **chat template** is the exact pattern of markers a model expects around each message. Using the wrong one is among the most common mistakes, and it fails silently.

## 7. Release

Keep the add-on separate, or **merge** it into the base model for simpler serving. Save the data, the settings and the base model's exact version together, so that you can repeat the run. Release [in steps](../02-machine-learning/06-comparing-models-fairly.md), and plan for retraining.

## Key points

- Test set first, then data, then training.
- Start with SFT, LoRA and a small open-weight model.
- Compare with the original model at its best, and check what got worse.

---

**Next:** [Hugging Face](06-hugging-face.md) · [Section overview](README.md) · [Home](../README.md)
