# LLM deployment models

> **In one line:** To deploy an LLM, you answer three questions: where does it run, how is its capacity paid for, and in which region may your text be processed?

"Deployment model" can mean two things, and people mix them up:

| Meaning | Choices | Lesson |
| --- | --- | --- |
| **Where** does it run? | On-premises, edge, vendor hosted, hybrid | [Where should the model run?](13-where-should-the-model-run.md) |
| **How** do you get capacity? | Pay per token, priority, flex, batch, reserved, your own endpoint | **This one** |

## An analogy: getting a table

- **Pay per token** is walking in. Usually there's a table. On Saturday evening, you wait.
- **Priority** is paying extra to skip the line.
- **Flex** is the cheap menu: you eat when the kitchen has time.
- **Batch** is ordering food for tomorrow.
- **Reserved** is renting a table for the whole month. It's yours, even when it's empty, and ten guests still don't fit at a table for four.
- **Your own endpoint** is renting the kitchen. You also cook.

**Where the analogy breaks:** in a restaurant, you see the line. With an API, you find out through an error with the number 429.

## The six ways

| Way | You pay | You get | Good for |
| --- | --- | --- | --- |
| **Pay per token** (*standard, on demand, serverless*) | Tokens | Shared machines, no promise of speed | Starting, and uneven traffic |
| **Priority** | Tokens, with a surcharge | Ahead in the line | Live users, where seconds count |
| **Flex** | Tokens, with a discount | An answer at once or a bit later, and sometimes none | Agents in the background, tests |
| **Batch** | Tokens, about half | Results within about 24 hours | [Archives, evaluations](15-thinking-effort-and-batch-jobs.md) |
| **Reserved** (*provisioned throughput*) | Time, used or not | A fixed amount of tokens per minute | Steady, large traffic |
| **Dedicated endpoint** | GPUs by time | Your own copy of an open or tuned model | Your own weights, full control |

```mermaid
graph TD
    A{"Is somebody waiting?"} -->|"no, tomorrow is fine"| B["Batch"]
    A -->|"no, but today"| F["Flex"]
    A -->|"yes"| C{"Your own weights, or an open model with your own settings?"}
    C -->|"yes"| D["Dedicated endpoint, or your own servers"]
    C -->|"no"| E{"Large and steady traffic?"}
    E -->|"no, or not known yet"| G["Pay per token"]
    E -->|"yes"| H["Reserve the base, and pay per token for peaks"]
    G -->|"too slow at busy times"| P["Priority, for live users only"]
```

**One product can use all of them.** The chat is paid per token, its base is reserved, the nightly evaluation is a batch, and sorting the messages runs on a small model of your own.

## What the vendors call it

| | Microsoft Foundry | Amazon Bedrock | Google Cloud | OpenAI directly |
| --- | --- | --- | --- | --- |
| **Per token** | Standard | Standard | Standard PayGo | Standard |
| **Ahead in the line** | Priority processing | Priority (75% more) | Priority PayGo | Fast mode, formerly called priority |
| **Cheaper, may wait** | | Flex (50% less) | Flex PayGo | Flex |
| **Batch** | Global or Data Zone Batch (50% less) | Batch (50% less, for some models) | Batch | Batch (50% less) |
| **Reserved** | Provisioned, in *PTUs* | Reserved, for 1 or 3 months | Provisioned Throughput | Scale Tier |
| **Your own weights** | Managed compute | Custom Model Import, or SageMaker AI | Endpoints in the platform | |

> **Changing quickly.** From the pages of [Microsoft](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types), [Amazon](https://aws.amazon.com/bedrock/service-tiers/) with its [prices](https://aws.amazon.com/bedrock/pricing/?nc2=h_pr_br), [Google](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy) and [OpenAI](https://developers.openai.com/api/docs/guides/fast-mode.md). Not every model is available in every way. *Checked January 2027.*

## Which region?

A second choice, independent of the first. Microsoft's names show it best:

| | Where your text may be processed | Typical |
| --- | --- | --- |
| **Global** | In any of the vendor's regions in the world | Most capacity, often the newest models first |
| **Data zone** or geographic | Within an area, such as the EU or the US | A good middle for many companies |
| **Regional** | In one region or country | Strict rules. Least capacity |

Every kind of capacity comes in these sizes: *global batch*, *data zone provisioned*, and so on. Amazon has the same idea with [inference profiles](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html), either for an area or worldwide, and Google with global, `us`, `eu` and single regions.

**Ask legal before you choose "global".** Stored data may stay in your region while the *processing* happens elsewhere. For some contracts, that's already too much. See [How vendors protect your data](14-how-vendors-protect-your-data.md).

## Reserved capacity, in detail

You buy units. On Azure, they're called **PTUs** (provisioned throughput units), and each model has its own number of tokens per minute for each unit.

- **It's rent.** On Azure, [the clock starts](https://learn.microsoft.com/en-my/Azure/foundry/openai/concepts/provisioned-throughput) when you create the deployment, and ends when you delete it, whether anyone asks or not.
- **When it's full, it's full.** The next request gets a 429, unless you let it overflow to pay per token (**spillover**).
- **Output weighs more than input**, often several times. So measure both.
- **A quota isn't capacity.** A quota is a *permission*. The machines can be taken. On Azure: create the deployment first, and buy the discount for one month or one year *afterwards*.
- **It binds you to a model.** In a year, there will be a better one. Ask whether you can switch.
- **It doesn't replace a second region.** Your reserved capacity fails together with its region.

### Does it pay?

[examples/47_llm_capacity.py](../examples/47_llm_capacity.py) calculates a day, hour by hour. The prices are invented. Here, a unit pays off from **56% use**:

| One day | Office assistant | Online shop, worldwide |
| --- | --- | --- |
| Average load, compared with the peak | 34% | 85% |
| Pay per token | $1,108 | $1,868 |
| Reserve for the peak | **$1,944** | $1,296 |
| Reserve the base, rest per token | $1,104 | **$1,210** |
| Rented GPUs, always for the peak | $1,560 | $1,080 |
| Rented GPUs, following the load | $655 | $905 |

*What it says:*

- **The office sleeps at night**, and the reserved units don't. Reserving for the peak costs nearly twice as much.
- **The shop never sleeps.** Reserving its base saves a third.
- **Rented GPUs look cheapest here**, but with a *different, open* model, and without the salary of the person who runs them.

Sometimes reserving never saves money. The FinOps Foundation [calculated](https://www.finops.org/wg/genai-capacity-options/) that OpenAI's Scale Tier for GPT-5 cost about 67% *more* per token than the normal price, even when full. Then you're buying a promise of speed, and not a discount. That can be right, if you know it.

## Your own endpoint, in detail

You choose a model and a GPU, and a host runs it. For example, [Hugging Face](https://huggingface.co/docs/inference-endpoints/pricing) charges from $0.50 an hour for a small GPU to $5 for an H200, by the minute.

| Good | Less good |
| --- | --- |
| Your own tuned weights | You choose GPU, size and settings |
| No other customer slows you down | At 3 in the morning you pay for an idle GPU |
| The model changes only when you want | Updates and tests are yours |

**Scale to zero** switches it off when nobody asks. The price is the **cold start**: the first user waits while a machine is found and the weights are loaded, often for minutes. Good for tests and internal tools, and bad for a shop window.

The steps from "somebody else does everything" to "I do everything":

```mermaid
graph LR
    A["API per token"] --> B["Reserved capacity"] --> C["Dedicated endpoint"] --> D["Your own GPUs in a cloud, with vLLM"] --> E["Your own building"]
```

To the right, control and work grow. Go one step only if you can name the reason. How serving itself works: [Inference architecture](../14-mlops-and-the-ai-platform/03-inference-architecture.md).

## Putting it together

```mermaid
graph TD
    U["Live users"] --> G["Gateway"]
    J["Background agents"] --> G
    N["Nightly jobs"] --> BA["Batch"]
    G -->|"first"| R["Reserved base, region A"]
    R -.->|"429: full"| S["Per token, same model"]
    S -.->|"region A is down"| S2["Per token, region B"]
    S2 -.->|"model is down"| O["Another model, tested"]
    G -->|"background"| F["Flex, with a limit"]
```

- **The [gateway](../14-mlops-and-the-ai-platform/10-llm-gateway.md) decides,** and not the app. Then you can change capacity without changing code.
- **Background work never uses the reserved base in the daytime.** At night, it may: the units are paid for anyway.
- **Each step must be allowed for the data.** A fallback from *EU only* to *global* is a breach, and not a rescue.
- **Retry a 429 once, after the time it names.** Then go to the next step.
- **Test the last steps.** An account in region B with a quota of zero is no help.

## For high availability

| Way | What a busy day does | What a failed region does |
| --- | --- | --- |
| **Per token, one region** | Slower, 429 | Down |
| **Per token, data zone or global** | Mostly fine | The vendor may route around it. Don't rely on it alone |
| **Reserved, one region** | Fine up to your limit | Down, **and you go on paying** |
| **Reserved in A, per token in B** | Fine | Works, if the quota in B is large enough |
| **Reserved in A and B** | Fine | Works. Twice the price, so use both every day |
| **Own endpoint, two copies** | Fine up to your limit | Works only with copies in two regions |

More in [High availability and disaster recovery](../12-sre-for-ai/08-high-availability-and-disaster-recovery.md).

## For the eight RAG designs

What we'd choose for [the](../15-big-tech-interviews/11-four-rag-designs-on-real-platforms.md) [designs](../15-big-tech-interviews/12-four-rag-designs-with-a-catch.md), and why:

| Design | Answers | Everything else |
| --- | --- | --- |
| **1. Shops, pgvector** | Per token. 6 questions a second, and uneven | Embedding of new shops as a batch |
| **2. Supply chain graph** | Per token. Few questions | Reading 500,000 documents: **batch**, half the price |
| **3. Employees, Foundry** | *Data zone* standard for the EU. Reserve later, if mornings get slow | Second region behind API Management |
| **4. Claims, AWS** | Standard, in an EU profile | Summaries of old cases: batch |
| **5. News** | **Reserved base**, and per token when something happens | Priority for breaking news |
| **6. Hospital** | Own servers, two of them | Nothing leaves the building |
| **7. Turbines** | Small model on the tablet | Drawings described once, as a batch |
| **8. A billion passages** | Reserved, or own GPUs: large and steady | Own GPUs for embedding, against the limits |

## How to begin

1. **Pay per token.** You don't know your traffic yet.
2. **Measure for a month:** tokens in and out per minute, for each hour, and the number of 429s.
3. **Move to batch** whatever can wait. It's the easiest money.
4. **Calculate** the break-even with your own hours.
5. **Reserve the base for one month,** and let peaks overflow. Commit for a year only when it has proved itself.
6. **Look again every three months.** Prices fall, and models change.

## Common mistakes

- **Reserving on the first day,** for the traffic in the business plan.
- **Forgetting a deployment.** A test with reserved units runs all weekend. Set an alarm for cost, and an end date.
- **Comparing only prices per token.** Count retries, idle hours and people, too.
- **"Global" by default,** because it was the first entry in the list.
- **One deployment for everything.** A nightly job eats the capacity, and the chat is slow in the morning.

## Key points

- Two separate questions: how capacity is paid for, and where text may be processed.
- Start per token, move what can wait to batch, and reserve only the base that's used day and night.
- Reserved capacity is a limit as well as a promise. Plan for the overflow, and for the second region.

---

**Next:** [section 7. RAG in depth](../07-rag/README.md) · [Section overview](README.md) · [Home](../README.md)
