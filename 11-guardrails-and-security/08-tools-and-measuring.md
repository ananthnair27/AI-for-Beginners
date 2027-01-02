# Tools and measuring

> **In one line:** A guardrail you haven't measured is a hope, so count both what slips through and what it blocks by mistake.

## The two mistakes

| | Really bad | Really fine |
| --- | --- | --- |
| **Blocked** | Good catch | **False positive:** an annoyed customer |
| **Allowed** | **False negative:** possible harm | Normal service |

It's [precision and recall](../02-machine-learning/04-evaluating-models.md) again, and the same trade-off: a stricter setting catches more and annoys more.

## The surprise of rare attacks

Say 100,000 messages arrive each day, and 100 of them (0.1%) are attacks. Your classifier catches 95% of attacks and wrongly blocks only 1% of good messages. That sounds excellent.

```text
attacks caught:          95 of 100
good messages blocked:   1% of 99,900 = 999
share of blocks that were real attacks: 95 ÷ (95 + 999) = 8.7%
```

More than nine out of ten blocked people did nothing wrong. This is the **base rate** effect, and it's why:

- a classifier should often trigger a *second, more careful check*, and not a block
- "1% false positives" can be far too many
- a vendor's "95% accuracy" tells you very little

```mermaid
graph TD
    A["100,000 messages"] --> B["100 attacks"]
    A --> C["99,900 good messages"]
    B --> D["95 blocked"]
    B --> E["5 get through"]
    C --> F["999 blocked by mistake"]
    C --> G["98,901 served"]
```

## What to measure

| Measure | Question |
| --- | --- |
| **Catch rate** (recall) for each category | What slips through? |
| **False positive rate** on *your* real traffic | Whom do we annoy? |
| **Over-refusal** | Does it refuse safe questions that merely sound dangerous, like "how do I kill a Python process?" |
| **Attack success rate**, after all the layers | What does the whole system allow? |
| **Added time** (P95) | What does it cost in waiting? |
| **Cost per 1,000 messages** | What does it cost in money? |
| **Availability** | What happens when the check itself is down? |

Measure each layer alone, and then the whole. A layer that never catches anything the others miss can go.

### Build the test set

1. **Good messages:** several hundred real ones, including odd but harmless ones.
2. **Bad messages:** your [red team's](07-red-teaming.md) successes, plus public collections.
3. **Near misses:** pairs that look alike with different answers. "How do I reset *my* password?" and "How do I reset *her* password?"
4. **Every language** your users write in.

Keep a part hidden from whoever tunes the guardrail. Refresh it, because attacks change.

## Choosing the setting

Put a price on each mistake. If a missed attack costs about $500 and annoying a customer costs about $2, you can accept up to 250 false alarms for each attack caught. For a children's app or a hospital, the numbers are different, so the setting should be too. Different tools in one product can have different settings.

## The tools

| Tool | Kind | Good for | Open? |
| --- | --- | --- | --- |
| [NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) (NVIDIA) | Framework | Rails for input, output, retrieval and tools, and steering a conversation | Yes |
| [Guardrails AI](https://github.com/guardrails-ai/guardrails) | Library | Checking and repairing output with ready-made validators | Yes |
| [Llama Guard, Prompt Guard and LlamaFirewall](https://github.com/meta-llama/PurpleLlama) (Meta) | Models and toolkit | Harmful content, injection, checks on agents | Open weights, Meta's license |
| [Presidio](https://github.com/microsoft/presidio) (Microsoft) | Library | Finding and masking personal data | Yes |
| **Azure AI Content Safety**, with Prompt Shields | Cloud service | Harmful content, attacks in prompts and documents | No |
| **Amazon Bedrock Guardrails** | Cloud service | Denied topics, personal data, groundedness | No |
| **Google Cloud Model Armor** | Cloud service | Injection, data leaks, harmful links | No |
| Lakera Guard, Cisco AI Defense, Palo Alto Prisma AIRS and others | Security products | Companies that want it from a security vendor | No |

> **Changing quickly.** *Checked January 2027, using [this comparison](https://resources.rework.com/tools/ai-data-infra/best-ai-guardrails-tools-2026).* Security companies are buying guardrail startups: Lakera joined Check Point, for example. **LLM Guard**, recommended in many older articles, is archived.

To see NeMo Guardrails and a gateway check at work, go to [Responsible AI in the gateway](../14-mlops-and-the-ai-platform/11-responsible-ai-and-nemo.md).

Their prices, and how to keep them low: [What guardrails cost](09-what-guardrails-cost.md).

### How to choose

- **Already on one cloud?** Try its service first. It's one setting away.
- **Data can't leave?** Open models and libraries on your own machines.
- **Mostly worried about format?** A schema and a retry. You may need no product at all.
- **Worried about agents?** No product replaces [permissions and rules in code](06-guardrails-for-agents.md). Start there.
- **Test two on your own set.** Results on the vendor's examples don't carry over.

## Living with guardrails

- **Record only** first, then switch on blocking.
- **Read 20 blocked messages a week.** It takes ten minutes, and nothing teaches you more.
- **Give people a way out:** "Did we get this wrong?"
- **Version the rules** and test them like code.
- **Watch the block rate.** A sudden rise means an attack, or a bad rule you just released. A sudden fall may mean the check is broken.
- **Remove old rules** that no longer catch anything.

## A release checklist

- [ ] We listed what strangers can write and what the system can do.
- [ ] Permissions use the *user's* rights, checked in code.
- [ ] Irreversible actions need a person.
- [ ] Documents and tool results are checked, and not only the chat.
- [ ] Off-topic and no-answer questions are in the test set.
- [ ] We measured false positives on real traffic.
- [ ] We know which checks fail open and which fail closed.
- [ ] A red team tried, and its successes are now tests.
- [ ] There are limits on steps, money and rate.
- [ ] Someone can switch it off, and has tried.

## Key points

- Count both mistakes, on your own traffic.
- When attacks are rare, most alarms are false. Plan for it.
- Buy filters if you like, and build the limits yourself.

---

**Next:** [What guardrails cost](09-what-guardrails-cost.md) · [Section overview](README.md) · [Home](../README.md)
