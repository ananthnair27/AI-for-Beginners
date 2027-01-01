# Watching data that feeds AI

> **In one line:** When data goes wrong, AI doesn't crash. It carries on, and gives worse answers.

## An analogy: a smoke detector and a carbon monoxide alarm

A broken pipeline is like smoke: you see it, and everybody runs. Bad data is like carbon monoxide: no smell, no color, and by the time you feel it, the damage is done. You need a detector for what you can't notice yourself.

**Where the analogy breaks:** for gas there's a known dangerous level. For data, you must work out what's normal first.

## What to watch

| Kind | Question | Example alarm |
| --- | --- | --- |
| **Arrival** | Did it come, on time? | No orders since 6 a.m. |
| **Amount** | As much as usual? | 400 rows, and normally 10,000 |
| **Shape** | Same columns and types? | `price` became text |
| **Rules** | Are the values possible? | An age of 212 |
| **Distribution** | Does it look like before? | Half of all customers are suddenly from one city |
| **Meaning** | Do the texts still say the same kind of thing? | Support tickets about a product we've never seen |
| **AI-specific** | Are the index and the features healthy? | 8% of documents produced no text |

The first four are ordinary good practice, and tools such as [Great Expectations](https://github.com/great-expectations/great_expectations), [Soda](https://github.com/sodadata/soda-core) and dbt tests cover them. The last three are where AI needs more.

## Drift: has the world moved?

| Kind | What changed | Example |
| --- | --- | --- |
| **Data drift** | The inputs | More customers on phones |
| **Concept drift** | The link between input and answer | The same spending pattern now means fraud |
| **Label drift** | The mix of answers | Complaints double |
| **Upstream change** | Not the world, but your pipeline | Somebody switched dollars to cents |

Always suspect the last one first. It's the most common, and the easiest to fix.

### Measuring it: PSI

The **population stability index** compares two mixes, such as ages at training time and ages today. Sort the values into groups, then for each group:

```text
(share now - share before) × ln(share now ÷ share before)      then add them up
```

| Age group | At training | Today | Part |
| --- | --- | --- | --- |
| Under 30 | 20% | 35% | 0.084 |
| 30 to 50 | 50% | 45% | 0.005 |
| Over 50 | 30% | 20% | 0.041 |
| | | **PSI** | **0.130** |

A common rule of thumb: under 0.1 is calm, 0.1 to 0.25 deserves a look, and above 0.25 is a real shift. These are habits and not laws, so check what they mean for your model. [Evidently](https://github.com/evidentlyai/evidently) is an open-source tool that calculates this and more.

**Drift isn't always a problem.** The inputs can move while the model still does well. Watch the results too, and use drift as a hint about *why*.

### For text

You can't put sentences into age groups. Instead, watch:

- how far today's questions are from the usual ones, using embeddings
- the share of questions where the search found nothing good
- new topics, by grouping the questions each week
- average length, and the mix of languages

"Questions with no good result" is the most useful of these. It's a list of documents you need to write.

## Checks at the gate

Finding a problem is good. Stopping it is better:

```mermaid
graph LR
    A["New data"] --> B{"Checks pass?"}
    B -->|Yes| C["Publish to models and indexes"]
    B -->|No| D["Keep serving yesterday's version"]
    D --> E["Alert the owner"]
```

This is **write, audit, publish**: write to a side area, check it, then make it visible. For most AI systems, *slightly old and correct* beats *fresh and broken*. Say how old it is, if that matters.

Decide for each check whether it **stops** the pipeline or only **warns**. If everything stops it, people will switch the checks off.

## Promises about data

Turn "the data should be good" into numbers that somebody owns:

| Promise | Target |
| --- | --- |
| A changed policy reaches the assistant | Within 1 hour, 99% of the time |
| A deleted document disappears | Within 15 minutes, always |
| Files that couldn't be read | Under 1% |
| Required fields filled in | At least 99.5% |

These are **service level objectives**, the same idea that [SRE](../12-sre-for-ai/02-slos-and-error-budgets.md) uses for whole systems.

## When an answer is wrong, walk backward

1. What did the model see? Look at the [trace](../10-production/03-monitoring-and-tracing.md).
2. Was the passage or feature right at that moment?
3. Which pipeline run produced it, and from which source version?
4. What else came from that run? Use [lineage](06-quality-lineage-and-governance.md).
5. Fix it, run that part again, and check the answer.
6. Add the check that would have caught it.

You can only do this if each passage and feature carries its version. That's why the [last](11-preparing-training-data.md) [two lessons](10-pipelines-for-rag-and-agents.md) insisted on it.

## Key points

- Bad data is silent, so set alarms for arrival, amount, shape, rules and mix.
- Suspect your own pipeline before you blame the world.
- Check before publishing, and keep the last good version ready.

---

**Next:** [Data terms in one place](13-data-terms.md) · [Section overview](README.md) · [Home](../README.md)
