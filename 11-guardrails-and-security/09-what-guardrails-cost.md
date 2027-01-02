# What guardrails cost

> **In one line:** Every check that uses a model is another model call, and with careless settings the checks cost more than the answer they protect.

## An analogy: airport security

Everybody walks through the metal detector, which is quick and cheap. Only if it beeps does a person search you. If a person searched *everybody*, and asked each to tell their life story first, the airport would cost three times as much and move at a crawl.

**Where the analogy breaks:** at the airport you're checked once. An agent passes the gate at every step.

## Where the money goes

```mermaid
graph TD
    U["Message"] --> I1["Attack? One call"]
    I1 --> I2["On topic? One call"]
    I2 --> M["The answer itself"]
    M --> O1["Harmful? One call"]
    O1 --> O2["Backed by the documents? One long call"]
    O2 --> R["Reply"]
    O2 -.->|"failed: try again"| M
```

One message, five model calls. And there are costs that nobody puts on the list:

| Hidden cost | Why |
| --- | --- |
| **The instructions of the check** | 600 tokens of rules are sent with each message of 20 tokens |
| **The history** | Many setups send the whole conversation to every check |
| **The documents** | "Is this backed by the sources?" has to read all sources again |
| **Explanations** | Output is the expensive part, and "safe, because..." is long |
| **Second tries** | A blocked answer is written, and paid for, twice |
| **Agent steps** | 12 steps with 2 checks are 24 more calls |
| **False alarms** | Lost customers, and people who look at the cases |
| **Testing the guardrails** | Thousands of calls at each change |

## The numbers

[examples/37_guardrail_cost.py](../examples/37_guardrail_cost.py) calculates four checks around one answer, with invented prices:

```text
The answer itself: $21.60 per 1,000 messages

guardrails                                     per 1,000   on top
large model, reads everything, explains itself    $46.20     214%
small model instead                                $3.85      18%
  + reads only what it needs, says one word        $1.62       8%
  + a guard model for the three simple checks      $1.25       6%
  + documents checked for 20% of the answers       $0.44       2%
```

The same four checks, and a hundred times less money. Only the last line gives something up: then 80% of the answers go out *without* the check against the documents. That may be fine for restaurant tips, and isn't for medicine.

## Kinds of check, by price

| Kind | Cost per check | Time | Good for |
| --- | --- | --- | --- |
| **Rule in code** | Practically nothing | Under 1 ms | Length, patterns such as card numbers, limits, allowed tools |
| **Small classifier** on your own machine | The machine | 10 to 50 ms | Known attacks, rude language |
| **Guard model** (Llama Guard and others) | Small | 50 to 300 ms | Categories of harm |
| **Cloud service** | See below | 50 to 300 ms | The same, without running anything |
| **General LLM as a judge** | The highest | 0.3 to several seconds | Your own rules, fine differences |

The times are rough. Measure your own.

### What cloud services charge

| Service | Price | Unit |
| --- | --- | --- |
| **Amazon Bedrock Guardrails** | $0.15 for content filters, $0.15 for denied topics, $0.10 for personal data, $0.10 for grounding | Per 1,000 units of up to 1,000 characters, **for each filter**. Word lists and regex are free |
| **Azure AI Content Safety** | $0.375 | Per 1,000 text records |
| **Google Model Armor** | $0.10 | Per million tokens, after 2 million free ones a month |
| **NeMo Guardrails, Llama Guard** | Free | You pay for the model calls or the GPU |

Bedrock's prices are from [Amazon's price list](https://aws.amazon.com/bedrock/pricing/), and the others from [this comparison](https://resources.rework.com/tools/ai-data-infra/best-ai-guardrails-tools-2026). *Checked January 2027.*

**An example with Bedrock:** a question of 400 characters is 1 unit, and an answer of 1,600 is 2. Content filters and denied topics on both: 3 units × 2 filters × $0.15 per 1,000 = **$0.90 per 1,000 messages**. Now the grounding check. It also reads 12,000 characters of sources, and so comes to 15 units × $0.10 per 1,000 = **$1.50**. The check against the sources costs more than all others together.

**"Free" can be the most expensive.** An open-source framework that asks your large model four times for each message costs nothing to download.

## And time

Waiting is a cost too. NVIDIA [measured](https://developer.nvidia.com/blog/measuring-the-effectiveness-and-performance-of-ai-guardrails-in-generative-ai-applications/) one setup: 0.91 seconds without checks, and 1.44 seconds with three. Violations that were caught rose from 75% to 99%. Half a second for that is a good deal.

- **Run input checks at the same time,** and not one after the other.
- **Start the answer while the check is running.** If the check fails, throw the answer away. You pay for some wasted answers, and save time on all others.
- **Check a streamed answer in pieces,** sentence by sentence.

## Seven ways to pay less, without less safety

1. **Cheap checks first.** What a rule blocks never reaches a model.
2. **In two stages.** A cheap check looks at everything, and passes on the suspicious 2%. Anthropic [reports](https://www.anthropic.com/research/next-generation-constitutional-classifiers) that this lowered the extra computing for its classifiers from about 24% to about 1%, with fewer false alarms.
3. **The smallest model that passes your test.** "Yes or no" needs no genius.
4. **Only what's needed.** The topic check doesn't need the documents. Careful: attacks can be spread over several messages, so let the attack check see the last few.
5. **One word as an answer.** Ask for reasons only if something was blocked.
6. **Put the fixed rules first,** so that [prompt caching](../10-production/01-speed-and-cost.md) works. Small models often have a minimum length for it.
7. **Combine.** One call can answer three questions. Test it, because too many at once make it worse.

And **match the check to the risk.** An internal tool for five colleagues needs less than a bank's chatbot. Reading needs less than paying.

**What you shouldn't save on:** checks before actions that can't be undone, and rights. Those are rules in code anyway, and cost nothing.

## Is it worth it?

```text
worth it, if:   damage avoided  >  cost of the check + cost of false alarms
```

At 1 million messages a month, a check costs $500. It stops 40 bad answers that would each cost you about $100 in complaints: $4,000. But it also blocks 0.1% of harmless messages, which is 1,000 people, at perhaps $2 each: $2,000. Worth it, by $1,500. At 0.3% false alarms, it isn't anymore. **The false alarms often cost more than the calls.**

## Put it in the budget

- Mark guardrail calls in your [traces](../10-production/03-monitoring-and-tracing.md), or they'll hide in the total.
- Watch **guardrail cost as a share of the answer's cost**. Above 20%, take a look.
- Count them in the [cost per successful task](../10-production/02-cost-control-and-budgets.md), and in the limit per task.
- Decide what happens if the budget is empty. The *answer* stops, and never the *check*.

## Key points

- Each model-based check is a call with its own input, rules and output. For agents, multiply by the steps.
- Cheap checks for everything, and expensive ones for what's suspicious.
- Count false alarms and waiting as costs as well.

---

**Next:** [section 12. SRE for AI](../12-sre-for-ai/README.md) · [Section overview](README.md) · [Home](../README.md)
