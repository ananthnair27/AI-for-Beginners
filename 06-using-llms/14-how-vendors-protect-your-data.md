# How vendors protect your data

> **In one line:** With a hosted model, many customers share the same machines, so protection comes from separation in software, from what isn't stored, and from a contract, and you should check all three.

*This page explains general ideas. It isn't legal advice.*

## An analogy: a bank with safe deposit boxes

Everybody uses the same building, the same guards and the same vault. But each box has its own key, the bank doesn't look inside, and a rule says what happens to forgotten boxes. You trust it because of locks, rules *and* inspectors, and not because the staff are nice.

**Where the analogy breaks:** a box stays closed. A model must *read* your text to answer it, so for a moment the data is open in the computer's memory. That moment is the hard part.

Serving many customers from one system is called **multi-tenancy**, and each customer is a *tenant*.

## The life of one request

```mermaid
graph TD
    A["Your app"] -->|"encrypted (TLS), perhaps over a private line"| B["Vendor's door: key, customer, limits"]
    B --> C["Safety check"]
    C --> D["GPU: shared model, your text in memory"]
    D --> E["Answer back to you"]
    D -.->|"then deleted from memory"| X["Gone"]
    C -.->|"perhaps, for a limited time"| F["Log for finding abuse"]
    B -.-> G["Bill: numbers only, no text"]
```

| Place | The risk | The protection |
| --- | --- | --- |
| **On the way** | Somebody listens | TLS, or a private connection that never touches the public internet |
| **At the door** | A stolen key | Short-lived keys, limits, company login, permitted addresses |
| **On the GPU** | Another customer's request runs beside yours | Separate memory for each request, and nothing kept in the model |
| **In caches** | A neighbor gets your cached part, or notices it | Caches separated by customer |
| **In logs** | Staff read it, or it's stolen | Short storage, encryption, few people, recorded access |
| **In training** | Your text shows up in a later model | A contract that excludes it |

## How are customers kept apart?

The question people ask most: *"We all use the same model. Can another customer get my data out of it?"*

**Not through the model itself.** Its weights are only *read* when answering. Nothing that you write changes them. Microsoft says it like this: ["The models are stateless: no prompts or completions are stored in the model."](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy)

What could leak is everything **around** the model. So that's where the walls are:

| Wall | What it separates |
| --- | --- |
| **Identity** | Each request belongs to one customer, by its key, and each step checks that |
| **Working memory** | Requests of several customers may be [calculated in one batch](../14-mlops-and-the-ai-platform/03-inference-architecture.md). Each has its own KV cache, and attention never reaches across |
| **Prompt cache** | Anthropic, for example, [states](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) that different organizations never share caches, even with identical prompts |
| **Tuned models** | Your version is a private add-on or copy. Only your account can call it |
| **Stored files and indexes** | Separate storage, encrypted, if you like with *your* key |
| **Model makers in a cloud** | On Amazon Bedrock, the models run in [accounts that belong to Amazon](https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html), and the makers have no access to prompts |

### Why caches matter

A cached prompt is answered faster. If all customers shared one cache, a stranger could send guesses and *measure the time*: a quick answer means somebody asked this before. [Researchers showed](https://arxiv.org/html/2409.20002v5) that this can reveal parts of other people's prompts. It's called a **timing side channel**, and it's the reason for separate caches.

### Four levels of separation

| Level | You share | Price | For |
| --- | --- | --- | --- |
| **Shared** | GPUs and model, separated by software | Per token | Most uses |
| **Reserved capacity** | Perhaps the machines, and not the capacity | Per hour | Steady speed. *Ask whether it also means separate machines* |
| **Your own instance**, in your network | The data center | Higher | Strict rules |
| **Your own hardware** | Nothing | Highest | See [on-premises](13-where-should-the-model-run.md) |

### Confidential computing

Normal encryption protects data on the way and on the disk, and not while it's being used. **Confidential computing** closes this gap: processor and GPU keep the memory encrypted or shut off, so that even the operator of the machine can't look in. The machine can also *prove* which software it's running (**attestation**), before you send anything.

Apple's [Private Cloud Compute](https://security.apple.com/blog/expanding-pcc) is the best-known example: nothing is stored, no staff access, and researchers can check the software. Clouds rent GPUs with this ability. It makes sense when the operator itself is part of the worry.

## Is my data kept, and is it used for training?

Keep these two apart. **"Not used for training" doesn't mean "not stored."**

| | Used for training? | Stored? |
| --- | --- | --- |
| **OpenAI, API** | [Not unless you agree](https://developers.openai.com/api/docs/guides/your-data) | Logs for finding abuse, up to 30 days. Approved customers can have none (*zero data retention*) |
| **Anthropic, API** | [Not without your permission](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention) | Depends on the feature and contract. The newest models require 30 days, unless you qualify for an exception |
| **Microsoft Foundry**, models sold by Azure | [Not without your permission](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy) | Suspicious content may be kept for review. Approved customers can turn that off |
| **Amazon Bedrock** | [Not for base models, and not shared with their makers](https://aws.amazon.com/bedrock/security-privacy-responsible-ai/) | [You set a mode](https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention). Some of the newest models can't be used with "none" |

> **Changing quickly.** In 2026, makers of the strongest models began to *require* storage for a time, to find dangerous misuse, and then built ways around it, such as keeping the data in the *customer's* storage. So the rules now differ **from model to model**, even at the same vendor. Read the page for the exact model, and have it in the contract. *Checked January 2027.*

**Exceptions nearly always exist:** the law, and content flagged as abuse, which can be kept much longer.

**Business and private accounts are different things.** Free and personal chat apps often have other rules, and may use chats for training unless you switch it off. An employee who pastes a contract into a private account has left all of this behind. Give people a good official tool. That works better than a ban.

## Where is it processed?

Three separate questions:

1. **Where is it stored?** (*residency*)
2. **Where is it calculated?** A "global" option can send requests to any country with free GPUs, while the stored data stays at home.
3. **Whose law applies?** A foreign company may have to answer to its own courts, wherever the machine is (*sovereignty*).

[Quality, lineage and governance](../03-data-engineering/06-quality-lineage-and-governance.md) has more.

## Your half of the work

The vendor protects the *service*. What you send, and who may ask, is up to you. This is called **shared responsibility**, and most real leaks happen on the customer's side: a key in a public repository, far too many rights, an open log.

- **Send less.** Mask what the model doesn't need.
- **Keep keys in a vault**, one per application, and replace them regularly.
- **Look at your own logs.** You may be storing prompts for years that the vendor deletes after 30 days.
- **Check features one by one.** File storage, batch jobs and agents often have other storage rules than a simple request.
- **Check the subcontractors.** Web search or a tool may send parts of the question elsewhere.

## And *your* customers?

If you build a product for many companies, you are the vendor. Then it's your task to keep clients apart, because to the model provider they all look like one: you.

| Design | How | Good | Bad |
| --- | --- | --- | --- |
| **Silo** | Each client has its own index, storage, key, perhaps its own account | Strongest. Easy to explain and to delete | Expensive with many clients |
| **Pool** | All together, each record marked with the client | Cheap | One forgotten filter is a leak |
| **Bridge** | Shared app and model, separate data and keys | A good middle way | Some more work |

Rules for a pool:

1. **The client comes from the login**, and never from the prompt or from the model.
2. **The filter sits in one place** that no query can go around, best in the database itself.
3. **Put the client into everything:** cache keys, memory, file paths, traces, queues, tuned models.
4. **Never tune one model on several clients' data**, if they all use it.
5. **Limits for each client**, so that one can't slow down the others.
6. **Test the border** with each release, by trying to cross it.

[examples/27_tenant_isolation.py](../examples/27_tenant_isolation.py) has a careless and a careful service, and a test that tries to get from a gym to a clinic:

```text
Careless
  the gym reads the clinic's documents                   YES, a leak
  the gym sees from the speed that the clinic asked this YES, a leak
Careful
  the gym reads the clinic's documents                   no
  the gym sees from the speed that the clinic asked this no
```

"The system prompt says to keep clients apart" isn't a wall. The model must never *receive* what this client mustn't see.

## Fifteen questions for a vendor

**Data**
1. Is our data used for training, by you or by anyone else?
2. What's stored, for how long, for *this* model and *this* feature?
3. Who can read it, when, and do we find out?
4. Can we get zero storage, and what stops working then?
5. What happens to our data, our tuned models and your backups when we leave?

**Separation**

6. How are we separated from other customers: in memory, caches, storage?
7. Does reserved capacity mean separate machines?
8. Can we use our own encryption keys?

**Place and people**

9. Where is it stored, and where calculated? Can that change?
10. Which subcontractors see it?

**Proof**

11. Which audits do you have (SOC 2 Type II, ISO 27001, ISO 42001), and may we read the reports?
12. Will you sign a data processing agreement, or a BAA for US health data?
13. How often do outsiders test your security?

**Bad days**

14. How quickly do you tell us about an incident?
15. How long before a model is switched off do we hear about it?

A certificate shows that processes were checked. It doesn't show that *your* setup is right.

## Key points

- The model keeps nothing. Walls are needed around it: identity, memory, caches, storage.
- "Not for training" and "not stored" are two questions, with answers that differ by model.
- If you serve several clients, you're the vendor. Take the client from the login, and try to cross your own border.

---

**Next:** [Thinking effort and batch jobs](15-thinking-effort-and-batch-jobs.md) · [Section overview](README.md) · [Home](../README.md)
