# Where should the model run?

> **In one line:** In your own building, on the device, at a vendor, or in a mix of these: you trade control against work, and the data usually decides.

## An analogy: getting around

- **On-premises** is owning a car. It's yours, it's always there, and you pay for it while it's parked. Repairs are your problem.
- **Edge** is a bicycle. Small, always with you, needs no fuel station, and won't move a piano.
- **Vendor hosted** is a taxi. It's there in a minute, you pay per trip, and somebody else drives.
- **Hybrid** is what most people do: bicycle to the baker, taxi to the airport.

**Where the analogy breaks:** a taxi driver forgets your conversation. With a vendor, you have to check what's kept, and for how long. [The next lesson](14-how-vendors-protect-your-data.md) does that.

## The four models

```mermaid
graph TD
    Q{"May the data leave your building?"}
    Q -->|"No, never"| A["On-premises, or on the device"]
    Q -->|"Yes, under conditions"| B{"Is there always a network, and time for it?"}
    B -->|"No"| C["Edge: on the device"]
    B -->|"Yes"| D{"Large and steady use, and people to run it?"}
    D -->|"No"| E["Vendor hosted"]
    D -->|"Yes"| F["Compare the costs. Often hybrid"]
```

| | On-premises | Edge | Vendor hosted | Hybrid |
| --- | --- | --- | --- | --- |
| **Runs on** | Your servers, in your data center | Phone, laptop, car, camera, machine | The vendor's servers | Several of these |
| **Data** | Stays with you | Stays on the device | Goes to the vendor, under a contract | Sorted by sensitivity |
| **Models** | Open weights, and a few closed ones | Small ones, up to some billion parameters | Nearly all, including the strongest | The right one for each job |
| **Costs** | High and fixed | Nearly nothing per request | Per token | Both |
| **Without internet** | Works | Works | Doesn't | Partly |
| **Updates** | You | Through app updates | The vendor, sometimes without asking | Everybody |
| **You need** | GPUs, power, cooling, people on call | Skill in making models small | A card and a lawyer | A clear rule for what goes where |
| **Typical user** | Defense, hospitals, banks, public offices | Apps, cars, factories | Most companies | Large companies |

**Your own account in a cloud** (*private cloud*, VPC) stands in between: you rent the GPUs and run an open model there. You have control over the software, without buying machines.

**"Vendor hosted" has several forms,** too: per token, reserved, batch, or an endpoint of your own. See [LLM deployment models](16-llm-deployment-models.md).

## On-premises: which models?

**Any model whose weights you can download, if it fits and its license allows your use.** Two numbers matter: *total* parameters decide the memory, and *active* ones the speed.

| Your hardware | Models to look at | Memory, roughly |
| --- | --- | --- |
| **One 16 GB GPU** | gpt-oss-20b | 13 GB |
| **One 24 GB GPU** | Qwen3.6-27B, Qwen4-35B-A3B | 17 to 21 GB at 4 bits |
| **One 96 GB GPU** | gpt-oss-120b, Mistral 5 Nano | 63 to 65 GB |
| **A server with 4 to 8 large GPUs** | Mistral 5 Flash, DeepSeek V4.1-Flash | 260 to 510 GB |
| **Several servers** | Kimi K3.1 Pro, with 2,800 billion parameters | About 1,400 GB at 4 bits |

The memory is for the *weights*. Add room for conversations: many users at once can need as much again.

> **Changing quickly.** Names and sizes from [this comparison](https://computingforgeeks.com/open-source-llm-comparison/), except the last row's memory, which we calculated. Licenses differ: gpt-oss and these Qwen models use Apache 2.0, DeepSeek's uses MIT, and Mistral 5 and Kimi have terms of their own. *Checked January 2027.*

**Closed models on your premises** exist as well. You get to *use* them in your building, and never get the weights as an open file:

- **Claude and OpenAI models** run in [AWS AI Factories](https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/) since December 2026: Amazon installs and runs the machines in *your* data center. Which models you get depends on the country. They [stay connected to an AWS region](https://xenospectrum.com/en/aws-ai-factories-claude-onprem-trust/), so this isn't air-gapped.
- **Gemini** runs on [Google Distributed Cloud](https://cloud.google.com/blog/topics/hybrid-cloud/gemini-is-now-available-anywhere), which also has a version without any connection.
- **Cohere** offers its models for [your own hardware or private cloud](https://docs.cohere.com/docs/private-deployment-overview).

These are projects for large organizations, with a contract and a sales team. For everybody else, on-premises means open weights. *Checked January 2027.*

### What people underestimate

- **Delivery** of GPUs can take months, and power and cooling in an old building aren't trivial.
- **Two of everything.** One server is no service.
- **People.** Someone updates drivers, models and [vLLM](../14-mlops-and-the-ai-platform/03-inference-architecture.md), and answers at night.
- **Safety.** The vendor's filters are gone. You need [your own guardrails](../11-guardrails-and-security/README.md).
- **On-premises isn't automatically secure.** An unpatched server with every document of the company is a gift.

**Air-gapped** means that there's no connection to the outside at all. Then models, packages and updates come in on a checked disk. Plan for it, since tools like to download things when they start.

## Edge: which models?

On a device, memory is scarce and shared with everything else, the battery empties, and the chip gets warm. So: small, 4-bit, and for one job.

| Device | Fits | Examples |
| --- | --- | --- |
| **Sensor, microcontroller** | Not an LLM. Tiny classic models | Detect a sound, a vibration |
| **Raspberry Pi and similar** | 1 to 3 billion | Gemma 4 E2B, Llama 3.2 1B, Qwen in small sizes |
| **Phone** | 1 to 4 billion | Gemma 4 E2B and E4B, Phi-4-mini, and the system's own: Apple's models, Gemini Nano |
| **Laptop, 16 GB** | 4 to 14 billion | Ministral, Gemma, Qwen |
| **Strong workstation, or a computer for robots** | 20 to 35 billion | gpt-oss-20b, Qwen4-35B-A3B |

How quick is it? Google [measured Gemma 4](https://developers.google.com/edge/litert-lm/models/gemma-4), in tokens per second:

| | E2B (2.6 GB) | E4B (3.7 GB) |
| --- | --- | --- |
| **iPhone 17 Pro**, GPU | 56 | 25 |
| **Samsung S26 Ultra**, GPU | 52 | 22 |
| **Raspberry Pi 5**, CPU | 8 | 3 |

People read about 5 tokens per second, so a phone is quick enough. On the Raspberry Pi, the larger one also took 20 seconds before the first word. *Checked January 2027.*

**Use the system's model if there is one.** Phones share one built-in model between apps, so your app doesn't have to bring 3 GB. [Apple's larger one](https://www.deeplearning.ai/the-batch/large-model-ai-for-apple-devices) has about 20 billion parameters, and uses only 1 to 4 billion at a time.

**Good at:** summarizing, rewriting, sorting, voice commands, filling in forms. **Bad at:** wide knowledge, long documents, hard reasoning. And remember that a file on a device can be copied. Don't ship secrets inside a model.

## Hybrid: five patterns

| Pattern | How it works | Example |
| --- | --- | --- |
| **By sensitivity** | A rule decides: private data stays inside, the rest goes to a vendor | A bank: customer files inside, marketing texts outside |
| **Small first** | The device tries, and asks the cloud if unsure | A voice assistant |
| **Masked** | Names are replaced inside, the cloud sees only placeholders, and the answer is filled in again inside | A law firm |
| **Peaks outside** | Your own GPUs for normal days, a vendor for rushes | A tax adviser in spring |
| **Learn there, run here** | Train or tune in the cloud, and run on site | A factory camera |

```mermaid
graph TD
    U["Request"] --> G["Gateway: how sensitive is it?"]
    G -->|"secret"| P["Own model, on-premises"]
    G -->|"internal"| M["Mask names"]
    M --> V["Vendor"]
    G -->|"public"| V
    P -.->|"is down"| X["Error, and NOT the vendor"]
    V -.->|"is down"| W["A second approved vendor"]
```

**The most common hybrid mistake is the fallback.** The own model is down, and the gateway helpfully sends secret data to a vendor. Amazon's [documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html) points out that once a request moves to an outside provider, that provider's terms apply. Each class of data needs its own list of *permitted* places, for bad days too.

## What does it cost?

[examples/26_where_to_run.py](../examples/26_where_to_run.py) does two sums, with invented prices. An own server for $250,000, used for three years, with power and a part of somebody's salary, against an API:

```text
    requests        API  own server   cheaper
     100,000       $350     $14,444   API
   1,000,000     $3,500     $14,444   API
   4,000,000    $14,000     $14,444   API
  10,000,000    $35,000     $14,444   own server
```

Below some million requests a month, owning hardware is rarely about money. It's about **control, rules or distance**. Those are good reasons. Just don't call it saving.

## Choosing, in five questions

1. **What does the law or the contract say** about where this data may be?
2. **How good must the model be?** Test the small open one first. Often it's enough.
3. **How quickly, and is there always a network?**
4. **How much use, and how even?**
5. **Who gets up at night?**

And keep the way out open: one [gateway](../14-mlops-and-the-ai-platform/10-llm-gateway.md), your prompts and tests in your own hands, and then moving is a project of weeks and not of years.

## Key points

- On-premises for control, edge for speed and no network, vendor for strength and little work, hybrid for most large companies.
- Any open-weight model can run on your premises if it fits. On devices, think of 1 to 4 billion parameters.
- In a hybrid, write down where each kind of data may go, also when something is down.

---

**Next:** [How vendors protect your data](14-how-vendors-protect-your-data.md) · [Section overview](README.md) · [Home](../README.md)
