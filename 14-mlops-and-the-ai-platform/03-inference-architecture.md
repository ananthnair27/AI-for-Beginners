# The architecture of inference

> **In one line:** Inference means using a trained model, and its design follows from two questions: how soon must the answer come, and how many come at once?

## An analogy: ways to get bread

You can bake overnight and fill the shelves (**batch**). You can bake when a customer orders (**online**). You can have bread move along a belt all day (**streaming**). A good bakery does all three, for different products.

**Where the analogy breaks:** bread gets stale in a day. A prediction can be stale in a minute, or stay good for a month. You have to know which.

## Four patterns

| Pattern | How it works | Good for | Weak at |
| --- | --- | --- | --- |
| **Batch** | Calculate for everybody at night, store the results | Churn scores, weekly emails | New users, and anything that changed today |
| **Online** | Calculate when asked | Fraud, search, chat | Must be quick and always up |
| **Streaming** | Calculate as events arrive | Alerts, fresh features | Harder to build and repair |
| **On the device** | The model is in the phone | Privacy, no network, low cost | Small models, slow updates |

Many real systems mix them. A feed might calculate candidates in batch, and order them online.

**Ask first:** does anybody need it *now*? If not, batch is simpler, cheaper, and easy to repair.

## Online serving for classic models

```mermaid
graph TD
    U["Request: score this payment"] --> G["API: who is it, is it allowed?"]
    G --> F["Feature store: known facts about the customer"]
    F --> M["Model server: several copies"]
    M --> R["Rules: limits, business decisions"]
    R --> A["Answer within 100 ms"]
    M -.->|"inputs, score, version"| L["Log"]
    L -.-> N["Monitoring and the next training set"]
```

Spend your time like money. For a limit of 100 ms at P99:

| Step | Budget |
| --- | --- |
| Network and API | 20 ms |
| Fetching features | 30 ms |
| Model | 30 ms |
| Rules and logging | 10 ms |
| Spare | 10 ms |

Fetching features is often slower than the model. And decide what happens when the model is late: a simple rule, the last known score, or "allow, and check later".

## Ranking in stages

Feeds, search and recommendations can't run a large model on a billion items. They narrow down in steps, and this picture answers a good share of all big tech design questions:

```mermaid
graph TD
    A["1,000,000,000 items"] -->|"candidates: quick and rough, 10 ms"| B["1,000 items"]
    B -->|"first ranking: a small model, 20 ms"| C["200 items"]
    C -->|"final ranking: a large model, 50 ms"| D["50 items"]
    D -->|"rules: variety, safety, freshness"| E["10 on the screen"]
```

The first step must not *miss* good items (recall). The last must put them in the right *order* (precision, NDCG).

## LLM serving is different

A classic model does equal work for each request. An LLM doesn't:

- It writes one token at a time, so requests take between one second and several minutes.
- It has two phases. **Prefill** reads the prompt and is limited by *calculation*. **Decode** writes the answer and is limited by *memory speed*.
- Each conversation needs its own memory, the [KV cache](../05-generative-ai-and-llms/08-the-numbers-behind-an-llm.md). That usually runs out first.

So there are two speeds to promise:

| Measure | Means | Felt as |
| --- | --- | --- |
| **Time to first token** (TTFT) | Queue + prefill | "Is it working?" |
| **Time per output token** (TPOT), or inter-token latency | Decode | "Does it write quicker than I read?" |

### Continuous batching

A GPU handles many requests together. The simple way waits until the whole group is done. **Continuous batching** lets a new request in as soon as another leaves, after any token. [The example](../examples/24_batching.py) compares them for eight requests and four places:

```text
             all done  average wait  places in use
static            380           170            37%
continuous        200            88            70%
```

Nearly twice the work from the same GPU. All serious LLM servers do this.

### The parts of an LLM platform

```mermaid
graph TD
    U["Applications"] --> G["LLM gateway: keys, budgets, checks, fallback"]
    G -->|"your own models"| R["Smart router: which copy has this prompt in its cache?"]
    G -->|"bought models"| X["Providers' APIs"]
    R --> P["Prefill group: reads prompts"]
    P -->|"sends the KV cache"| D["Decode group: writes answers"]
    R --> N["Ordinary servers: do both"]
    S["Autoscaler: watches the queue"] -.-> P
    S -.-> D
    S -.-> N
```

| Part | What it does |
| --- | --- |
| **Serving engine** | Runs the model with continuous batching. [vLLM](https://github.com/vllm-project/vllm), SGLang and TensorRT-LLM are the common ones |
| **Cache-aware routing** | Sends a request to the copy that already holds the beginning of its prompt. Simple round-robin throws this advantage away |
| **Prefill and decode apart** (*disaggregation*) | Different machines for reading and writing, so a long prompt doesn't make others' answers stutter. Needs a fast network, and pays off at large scale only |
| **Autoscaler** | Adds copies, by queue and cache use |
| **Gateway** | One door for all models. [Lesson 10](10-llm-gateway.md) |

> **Changing quickly.** On Kubernetes, [KServe](https://kserve.github.io/website/) offers an `LLMInferenceService`, and [llm-d](https://www.thoughtworks.com/radar/platforms/llm-d) adds cache-aware routing and separate prefill and decode on top of vLLM or SGLang. Both are young. *Checked January 2027.*

A minimal one in KServe looks like this:

```yaml
apiVersion: serving.kserve.io/v1alpha1
kind: LLMInferenceService
metadata:
  name: qwen-7b
spec:
  model:
    uri: hf://Qwen/Qwen2.5-7B-Instruct
    name: Qwen/Qwen2.5-7B-Instruct
  replicas: 3
  router:
    scheduler: {}          # picks the best copy for each request
    route: {}
    gateway: {}
  template:
    containers:
      - name: main
        resources:
          limits:
            nvidia.com/gpu: "1"
```

*(Shortened from [KServe's own sample](https://github.com/kserve/kserve/tree/v0.18.0/docs/samples/llmisvc), and not run on a cluster.)*

### Which lever helps?

| Problem | Try |
| --- | --- |
| **First token is slow** | Shorter prompts, prompt caching, cache-aware routing, more copies |
| **Writing is slow** | Fewer requests per GPU, speculative decoding, a smaller model |
| **Too expensive** | Larger batches, quantization, a smaller model for easy questions |
| **Memory runs out** | Shorter context, quantization, more GPUs per copy |
| **Long prompts disturb others** | Read prompts in chunks, or separate prefill and decode |

**Speed for one and work for all pull against each other.** Larger batches mean cheaper tokens, and slower answers for each person. Say this in an interview, and choose by the product: chat needs speed, and nightly summaries need cheap tokens.

## Releasing a new model

| Step | What happens | Finds |
| --- | --- | --- |
| **Shadow** | The new model gets a copy of real traffic. Nobody sees its answers | Crashes, slowness, odd scores |
| **Canary** | 1%, then 10%, then 50% of users | Real harm, while it's small |
| **A/B test** | Two groups, compared properly | Whether users are better off |
| **Rollback** | Back to the old one in a minute | Your mistakes, before the newspaper does |

Keep the old version running until the new one has survived a full week.

## Buy or run it yourself?

```text
own GPU:  $2.50 per hour, 1,000 tokens per second when full
at 100% full:  $2.50 ÷ 3.6 million tokens = $0.69 per million
at 10% full:                                $6.90 per million
```

*(Example numbers.)* The result depends nearly entirely on **how full your GPUs are**. An API is cheaper for uneven or small traffic. Running your own wins with steady, high traffic, with strict data rules, or with a model that only you have.

On-premises, edge and hybrid are compared in [Where should the model run?](../06-using-llms/13-where-should-the-model-run.md)

## Key points

- Ask how soon the answer is needed. Batch is the simplest thing that can work.
- Large collections are ranked in stages: rough and quick, then careful.
- For LLMs, design around two speeds, the KV cache, and how full the GPUs are.

---

**Next:** [MLflow: the lab notebook](04-mlflow.md) · [Section overview](README.md) · [Home](../README.md)
