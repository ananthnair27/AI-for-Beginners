# Quality, lineage and governance

> **In one line:** Quality asks "is it right?", lineage asks "where did it come from?", and governance asks "who may use it, and how?"

## Data quality

"Good data" is vague, so measure it in parts:

| Dimension | Question | Example of failure |
| --- | --- | --- |
| **Accuracy** | Does it match reality? | The customer moved two years ago |
| **Completeness** | Is anything missing? | 30% of phone numbers are blank |
| **Consistency** | Do systems agree? | Sales says 500 orders, finance says 480 |
| **Freshness** (timeliness) | Is it recent enough? | The "today" dashboard shows Monday |
| **Uniqueness** | Is each thing there once? | Ana appears three times |
| **Validity** | Does it follow the rules? | An age of 212, a date of 31 February |

### How to check

- **Tests** in the pipeline: this column is never empty, this ID is unique, this value is one of five.
- **Volume and freshness checks:** we usually get 10,000 rows by 6 a.m. Today we got 40.
- **Distribution checks:** the average order jumped from $30 to $3,000. Did somebody switch to cents?

Put checks at the door, before bad data spreads. This is called **shifting left**.

### Data observability

The same idea as [monitoring software](../10-production/03-monitoring-and-tracing.md), applied to data: watch freshness, volume, schema and distributions automatically, and get told before your boss notices. **Data downtime** is time when data is missing or wrong.

### Data contracts

The app team renames a column on Friday, and every report breaks on Saturday. A **data contract** is an agreement between the team that produces data and the teams that use it: these fields, these types, this meaning, this fresh. A breaking change gets caught before release.

## Data lineage

**Lineage** is the family tree of your data: where each table came from, what was done to it, and what depends on it.

```mermaid
graph LR
    A["Orders app"] --> B["raw_orders"] --> C["clean_orders"]
    D["Payments provider"] --> E["raw_payments"] --> C
    C --> F["daily_revenue"] --> G["CEO dashboard"]
    C --> H["Demand model"]
```

It answers two urgent questions:

- **Backward:** the dashboard is wrong, so where did it go wrong?
- **Forward:** I want to change `clean_orders`, so what will break?

For AI it answers a third: **which data trained this model?** If someone asks you to delete their data, or a source turns out to be wrong, you need to know. [OpenLineage](https://openlineage.io/) is an open standard for recording it.

**Provenance** is a close relative. It focuses on the origin and history of the data itself: who collected it, when, and under what terms.

## Governance

Governance is the set of rules, roles and tools that keep data useful and safe. It sounds bureaucratic. Done well, it means people find the right data quickly and nobody ends up in the news.

- **Ownership:** every important table has a named owner.
- **Data catalog:** a searchable list of what exists, what it means, and who owns it.
- **Classification:** labels such as public, internal, confidential.
- **Access control:** by role (**RBAC**) or by attributes such as department and region (**ABAC**). Rules can go down to single rows and columns.
- **Audit:** who looked at what, and when.
- **Retention:** how long to keep it, and when to delete it.
- **Master data management (MDM):** one trusted record for each customer or product, sometimes called the **golden record**.

## Where data lives, and whose laws apply

These three get mixed up often:

| Term | Question | Example |
| --- | --- | --- |
| **Data residency** | In which place is it stored? | "Our customer data is kept in Frankfurt" |
| **Data sovereignty** | Which country's laws apply to it? | Data in Frankfurt falls under German and EU law, and a foreign provider may also be subject to its home country's law |
| **Data localization** | Must it stay inside the country? | A law requiring certain records to be kept locally |

They matter for AI because a prompt is data too. If you send a customer's record to a model hosted elsewhere, it has crossed a border. Check where the model runs, where logs are kept, and whether anything is stored. ([More on residency and sovereignty, from IBM](https://www.ibm.com/think/topics/data-sovereignty-vs-data-residency).)

## Protecting personal data

**PII** (personally identifiable information) is anything that can identify a person, alone or combined.

| Method | What it does | Reversible? |
| --- | --- | --- |
| **Masking** | Shows `****1234` | Usually not, from the masked copy |
| **Tokenization** | Swaps the value for a stand-in kept in a secure vault | Yes, with access to the vault |
| **Encryption** | Scrambles it with a key | Yes, with the key |
| **Pseudonymization** | Replaces names with IDs | Yes, with the lookup, so privacy laws such as GDPR still treat it as personal data |
| **Anonymization** | Removes any way back | No, but it's hard to do properly |

(This *tokenization* has nothing to do with [LLM tokens](../05-generative-ai-and-llms/01-tokens-and-embeddings.md).)

The simplest protection is **data minimization**: don't collect what you don't need.

## Key points

- Measure quality in parts, and test it inside the pipeline.
- Lineage tells you what broke, and what you're about to break.
- Residency is where data sits. Sovereignty is whose laws reach it.

---

**Next:** [The tools](07-the-data-toolbox.md) · [Section overview](README.md) · [Home](../README.md)
