# Why data matters

> **In one line:** A model learns whatever its data says, so wrong, missing or stale data gives you a confident, wrong model.

## An analogy: a city's water supply

When you turn on a tap, you don't think about reservoirs, treatment plants or pipes. You notice them only when the water comes out brown.

| Water | Data |
| --- | --- |
| Rivers and wells | **Sources:** apps, sensors, files, other companies |
| Pipes | **Pipelines** that move data |
| Reservoirs | **Storage:** lakes and warehouses |
| Treatment plant | **Cleaning and transformation** |
| Testing the water | **Data quality checks** |
| Your tap | Dashboards, models, AI assistants |

A better tap doesn't fix dirty water. In the same way, a better model doesn't fix bad data.

**Where the analogy breaks:** water is used once. Data can be copied and reused endlessly, so one mistake at the source can spread to hundreds of places.

## "Garbage in, garbage out", with an example

Suppose a shop trains a model to predict demand:

- Some stores record prices in dollars, others in cents. The model sees wild price jumps.
- Returns are recorded as sales. Faulty products look popular.
- The newest store has no data for March, because a job failed. The model learns that demand there vanishes in spring.

No error message appears. The model trains, produces numbers, and is wrong. Data problems are dangerous because they're **silent**.

Follow one small mistake downstream:

```mermaid
graph LR
    A["One wrong unit at the source"] --> B["Wrong table"]
    B --> C["Wrong dashboard"]
    B --> D["Wrong model"]
    B --> E["Wrong answer from an agent"]
    E --> F["Wrong action"]
```

## Why it matters even more now

- **Models are easier to get.** Anyone can use a strong LLM through an API. Your own data is the part nobody else has.
- **RAG and agents read your data live.** An outdated policy document becomes an outdated answer to a customer within seconds.
- **Agents act on it.** A person might notice that a number looks strange. An agent may just place the order.

## Three shapes of data

| Shape | What it means | Examples |
| --- | --- | --- |
| **Structured** | Fixed rows and columns | Orders, bank transactions |
| **Semi-structured** | Labels, but a flexible shape | JSON, logs, emails with headers |
| **Unstructured** | No fixed layout | Documents, images, audio, video |

Most of what organizations hold is unstructured. Until recently it was hard to use. LLMs and embeddings changed that, which is a big reason why data platforms are being rebuilt around AI.

## Who does what

| Role | Main question |
| --- | --- |
| **Data engineer** | Does the right data arrive, on time and correct? |
| **Analytics engineer** | Is it shaped so that people can use it easily? |
| **Data analyst** | What happened, and why? |
| **Data scientist** | What will happen, and what should we do? |
| **ML or AI engineer** | How do we run models reliably on this data? |
| **Data steward** | Who owns it, and who may use it? |

In a small company one person does several of these.

## Key points

- Models copy the flaws in their data.
- Data problems usually make no noise, so you have to look for them.
- With strong models available to everyone, good data is the advantage.

---

**Next:** [Databases, warehouses, lakes and lakehouses](02-warehouses-lakes-and-lakehouses.md) · [Section overview](README.md) · [Home](../README.md)
