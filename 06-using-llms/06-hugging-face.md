# Hugging Face

> **In one line:** Hugging Face is where the open AI world shares its models and data, plus the free software most people use to run and train them.

## An analogy: a public library with a workshop

The library's shelves hold models and datasets that anyone can borrow. Next door is a workshop with tools for using and changing what you borrowed. There are also small stages where people show what they built.

If you know GitHub, it's the same idea for models instead of code.

**Where the analogy breaks:** a librarian chooses what goes on a library's shelves. Anyone can upload to Hugging Face, so popular isn't the same as good, and not everything is safe.

## The place: the Hub

| Part | What it holds |
| --- | --- |
| **Models** | Weights you can download, each with a **model card** |
| **Datasets** | Training and test data, with a preview in the browser |
| **Spaces** | Small live demos that you can try without installing anything |
| **Inference** | Run a model through an API without hosting it. Free to try within limits, then paid |
| **Learn** | [Free courses](https://huggingface.co/learn) |

## The tools: the libraries

They're open source, and each does one job:

| Library | Job |
| --- | --- |
| **Transformers** | Load and run models. The common language that other tools understand |
| **Datasets** | Load and prepare data |
| **Tokenizers** | Turn text into [tokens](../05-generative-ai-and-llms/01-tokens-and-embeddings.md) |
| **PEFT** | LoRA and other light fine-tuning |
| **TRL** | SFT, DPO and reinforcement training |
| **Accelerate** | Use one GPU or many with the same code |
| **Diffusers** | Image and video models |
| **smolagents** | A tiny [agent framework](../08-agentic-ai/07-agent-frameworks.md) |

> **Changing quickly.** [Transformers version 5](https://huggingface.co/blog/transformers-v5) works with PyTorch only, dropping TensorFlow and Flax, so older tutorials may not run. *Checked January 2027.*

## Where it fits

```mermaid
graph LR
    A["Hub: pick a base model"] --> B["Datasets: load your examples"]
    B --> C["TRL and PEFT: fine-tune"]
    C --> D["Hub: store the result, private or public"]
    D --> E["vLLM, Ollama or a cloud: run it"]
```

It's a middle point, not a replacement for the rest. [vLLM](https://github.com/vllm-project/vllm) serves models from the Hub to many users, [Ollama](https://github.com/ollama/ollama) runs them on your laptop, and the [big clouds](08-cloud-ai-platforms.md) can deploy many of them.

**Do you need it if you only use closed models such as GPT, Claude or Gemini?** Not to call them. It's still handy for embedding models, datasets and tokenizers.

## Your first ten minutes

1. Open [the model list](https://huggingface.co/models) and filter by task, such as *text generation*.
2. Open a small model and read its card: what it's for, its limits, its license.
3. Try it in a Space or the built-in widget, if it has one.
4. On a computer with Python, run `pip install transformers torch`, then:

```python
from transformers import pipeline

helper = pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct")
messages = [{"role": "user", "content": "Explain overfitting in one sentence."}]
print(helper(messages, max_new_tokens=60)[0]["generated_text"][-1]["content"])
```

The first run downloads about a gigabyte. The model is tiny, so expect simple answers and some mistakes. *This snippet wasn't run here, because our own examples avoid downloads.*

## How to read a model's name

Take `Qwen2.5-7B-Instruct-GGUF`:

| Part | Meaning |
| --- | --- |
| `Qwen2.5` | Family and version |
| `7B` | 7 billion parameters |
| `Instruct` | Trained to follow instructions. Without it, it's often a **base model** that only continues text |
| `GGUF` | A file format for llama.cpp and Ollama. Others you'll meet: `AWQ`, `GPTQ`, `4bit`, all kinds of [quantization](04-fine-tuning.md) |

Something like `35B-A3B` is a [mixture of experts](../05-generative-ai-and-llms/02-transformers-and-attention.md): 35 billion parameters, about 3 billion active for each token.

## Staying safe

- **Prefer the `safetensors` format.** Older "pickle" files can run hidden code when opened.
- **Be careful with `trust_remote_code=True`.** It means what it says.
- **Check who published it.** Look for the original maker's account.
- **Read the license.** Downloadable doesn't mean free for business.
- **Never commit your access token.** Keep it in an environment variable.

## Key points

- The Hub is the shared shelf, and the libraries are the workshop.
- For fine-tuning, remember three names: Datasets, PEFT and TRL.
- Read the model card and the license before you download.

---

**Next:** [Choosing and testing a model](07-choosing-a-model.md) · [Section overview](README.md) · [Home](../README.md)
