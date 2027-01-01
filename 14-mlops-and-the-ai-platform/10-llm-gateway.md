# The LLM gateway

> **In one line:** A gateway is one door between all your applications and all models, so that keys, costs, limits and safety are solved once.

## An analogy: a hotel reception

Guests don't walk into the kitchen or phone the laundry. They ask at reception. Reception knows who they are, what's included, and whom to call when the usual taxi company doesn't answer. And it writes the bill.

**Where the analogy breaks:** if reception is closed for ten minutes, guests wait. If your gateway is down, *every* AI feature in the company is down. Nothing else is so convenient and so dangerous.

## Life without one

Twelve teams call three providers. So there are 30 keys in 12 places, nobody knows the total cost, each team writes its own retries, and a provider's bad day is twelve incidents. When the safety team wants a new rule, it opens twelve tickets.

## What happens to a request

```mermaid
graph TD
    A["Application, with its own key"] --> B["1. Who are you? May you use this model?"]
    B --> C["2. Rate limit and budget left?"]
    C --> D["3. Checks on the question: attacks, private data"]
    D --> E["4. Seen before? Answer from the cache"]
    E --> F["5. Router: which model, which provider?"]
    F --> G["Provider A"]
    F -->|"A is down"| H["Provider B"]
    F --> I["Your own vLLM"]
    G --> J["6. Checks on the answer"]
    H --> J
    I --> J
    J --> K["7. Count tokens and money, send a trace"]
    K --> L["Answer"]
```

| Job | Why here |
| --- | --- |
| **One interface** | Most gateways speak the OpenAI format. Changing the model is a setting, and not a project |
| **Virtual keys** | Each team gets its own key. The real provider keys stay inside |
| **Budgets and limits** | Checked *before* the call |
| **Fallback and retries** | One provider's bad day is invisible |
| **Cache** | Equal questions cost nothing |
| **Guardrails** | No team can forget them |
| **Traces and metrics** | Cost by team, without work for the team |

## A gateway in 120 lines

[examples/23_llm_gateway.py](../examples/23_llm_gateway.py) needs no packages. Two teams send requests, and the main provider breaks down in the middle:

```text
who        result           cost   detail
key-shop   provider-a     0.0006   answer to: Where is my order?
key-shop   cache          0.0000   answer to: Where is my order?
key-lab    provider-a     0.0006   answer to: Where is my order?
key-shop   provider-a     0.0006   answer to: I'm <EMAIL>, can I return this?
key-shop   400                     looks like an attack
key-guess  401                     unknown key
--- provider-a breaks down ---
key-shop   provider-b     0.0009   answer to: Is the laptop in stock?
key-shop   provider-b     0.0009   answer to: Do you ship abroad?
key-shop   provider-b     0.0009   answer to: Do you have gift cards?
key-lab    429                     lab has used up its budget
```

Three things to notice:

- **The lab didn't get the shop's cached answer**, although the question was the same. A cache shared between customers can hand one person's data to another.
- **After two failures, provider A isn't even asked** (a *circuit breaker*). Otherwise each user would wait for a timeout first. A real one tries again after a pause.
- **The budget is checked with the worst case**, before the call.

## The same with LiteLLM

[LiteLLM](https://github.com/BerriAI/litellm) is a widely used open source gateway. [Our settings](../labs/gateway/litellm.yaml):

```yaml
model_list:
  - model_name: assistant                 # the name that applications use
    litellm_params:
      model: openai/main-model
      api_key: os.environ/MAIN_PROVIDER_KEY
  - model_name: assistant-backup          # another provider, for bad days
    litellm_params:
      model: openai/backup-model
      api_key: os.environ/BACKUP_PROVIDER_KEY

router_settings:
  num_retries: 1
  timeout: 30
  fallbacks:
    - assistant: [assistant-backup]

litellm_settings:
  callbacks: ["prometheus"]               # numbers at /metrics

guardrails:
  - guardrail_name: company-rules
    litellm_params:
      guardrail: company_rules.CompanyRules
      mode: [pre_call, post_call]         # check the question, then the answer
      default_on: true                    # no application can forget it
```

Applications ask for `assistant`, and never for a provider's model. That's what lets you change it on a Tuesday without telling anyone.

We ran it against a pretend provider that always answered "503, unavailable", with a backup that repeats what it received. The application got:

```text
backup-model saw: Can I return my laptop? <EMAIL>
```

So the fallback worked, *and* the email address had been removed before it left the building. An attack got the status 400 and never reached a model. The metric `litellm_deployment_successful_fallbacks_total` counted it. *(LiteLLM 1.116, January 2027.)*

### Numbers worth a dashboard

| [Metric](https://docs.litellm.ai/docs/proxy/prometheus) | Question |
| --- | --- |
| `litellm_spend_metric_total` | Which team spends what? |
| `litellm_remaining_team_budget_metric` | Who will hit the limit today? |
| `litellm_llm_api_time_to_first_token_metric` | Is the provider slow? |
| `litellm_overhead_latency_metric` | Is the *gateway* slow? |
| `litellm_deployment_successful_fallbacks_total` | How often does the backup save us? |

## Which gateway?

| Kind | Examples | Fits |
| --- | --- | --- |
| **Open source, for LLMs** | LiteLLM, Langfuse's AI Gateway, Envoy AI Gateway | You want control, and run it yourself |
| **Your API gateway, with AI added** | Kong, Azure API Management, Cloudflare | You already have it, and people who know it |
| **Service** | OpenRouter, Portkey | Quick start. Your prompts pass through one more company |
| **The cloud's own** | Bedrock, Vertex AI, Microsoft Foundry | Everything in one cloud |

Don't write your own for production. The first 120 lines are easy. Streaming, token counting for eight providers, and 3 a.m. aren't.

## Running one well

- **At least two copies**, in different zones, without state. Keep counters in Redis.
- **Measure its own delay.** A few milliseconds are fine, next to a second for the model.
- **Decide what happens when a part fails.** Redis is down: let requests through (*fail open*) for limits, perhaps. Never for the check on private data.
- **Streaming makes output checks hard.** You've already sent half the answer when you notice. Check in small chunks and hold back a few words, or don't stream where it matters.
- **Test the fallback** each month, on purpose. A prompt tuned for model A may be poor on model B, so evaluate both.
- **Be careful with "semantic" caches**, which also answer *similar* questions. "Can I cancel?" and "Can't I cancel?" are [very similar](../05-generative-ai-and-llms/07-semantic-similarity.md).

### It holds all the keys

On 24 March 2026, two poisoned versions of LiteLLM [were on the Python package index](https://snyk.io/articles/poisoned-security-scanner-backdooring-litellm) for about three hours. They stole credentials from whoever installed them. This can happen to any package, and a gateway is a very attractive target.

- **Pin exact versions**, with checksums, and wait a few days before updating.
- **Limit what the gateway can reach:** the providers, and nothing else.
- **Use short-lived credentials** where a provider offers them, and practice changing keys quickly.

## Key points

- One door: identity, limits, checks, routing, and the bill.
- Applications ask for a *role*, such as `assistant`, and never for a model.
- It's a single point of failure and a store of keys. Run it like one.

---

**Next:** [Responsible AI in the gateway, and NVIDIA NeMo](11-responsible-ai-and-nemo.md) · [Section overview](README.md) · [Home](../README.md)
