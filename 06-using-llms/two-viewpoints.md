# Using LLMs: two viewpoints

> **In one line:** The developer improves one application. The platform engineer makes the good way the easy way for twenty applications.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **Prompts** | Writes and tests them, and keeps them in Git | Offers a prompt store with versions and quick rollback |
| **Choosing a model** | Compares on the app's own examples | Offers several models behind one address, so switching is a setting |
| **Structured output** | Defines the schema, checks it, retries | Blocks or logs broken formats centrally, if needed |
| **Fine-tuning** | Prepares data, trains, compares | Provides GPUs, storage and serving for many small add-ons (LoRA) |
| **Hugging Face** | Picks models, reads licenses | Mirrors approved models inside the company, and scans them |
| **Cloud platforms** | Uses the SDK | Sets up networks, identity, regions and budgets, as code |
| **Where models run** | Calls one address, and labels each request with how sensitive its data is | Runs own models and vendors behind it, and decides which data may go where |
| **Keeping clients apart** | Takes the client from the login, and puts it into every query and cache key | Separate keys, storage and limits for each client, and a test that tries to cross over |
| **Effort and batch** | Measures which effort is enough | Runs batches with IDs, retries, and a check of each result |
| **Deployment of an LLM** | Says what can wait, and measures tokens per minute | Chooses per token, reserved or batch, and the region, and plans the overflow |

## How it fits together

```mermaid
graph LR
    A["App 1"] --> G["Platform: AI gateway"]
    B["App 2"] --> G
    C["App 3"] --> G
    G --> M1["Provider A"]
    G --> M2["Provider B"]
    G --> M3["Own model"]
    G --> L["Keys, limits, cost, logs"]
```

## The same thing, from both sides

**The developer's half: ask for a role, and not for a brand:**

```python
client = OpenAI(base_url=os.environ["MODEL_BASE_URL"])
reply = client.chat.completions.create(
    model="support-default",            # the gateway decides what this means
    messages=messages,
    max_tokens=400,
)
```

**The platform engineer's half: that name, in a LiteLLM gateway:**

```yaml
model_list:
  - model_name: support-default
    litellm_params:
      model: azure/your-deployment-name
      api_base: os.environ/AZURE_API_BASE
      api_key: os.environ/AZURE_API_KEY
  - model_name: support-backup
    litellm_params:
      model: bedrock/your-model-id
litellm_settings:
  num_retries: 1
  fallbacks:
    - support-default: ["support-backup"]
```

*These are sketches with invented names, to show the split. They haven't been run.*

## Agree on this first

The list of approved models, and how a new one gets on it in days, and not months.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
