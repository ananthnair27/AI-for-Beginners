# High availability and disaster recovery

> **In one line:** High availability keeps you running when a part breaks, and disaster recovery brings you back when everything is gone, and you need both, because neither replaces the other.

## An analogy: a hospital's power

If a cable breaks, a second one takes over, and nobody notices. That's **high availability** (HA). If the whole building burns down, a second cable doesn't help. Then you need another hospital, copies of the patient files, and staff who have practiced moving. That's **disaster recovery** (DR).

**Where the analogy breaks:** a fire is seen at once. Deleted or wrong data can go unnoticed for weeks, and it's copied to all your spare systems within a second.

## Two numbers to agree on

```mermaid
graph LR
    A["Last good copy"] -->|"RPO: what we lose"| B["Disaster"]
    B -->|"RTO: how long we're down"| C["Working again"]
```

| Word | Question | Example |
| --- | --- | --- |
| **RPO** (recovery point objective) | How much data may we lose? | The last 5 minutes |
| **RTO** (recovery time objective) | How long may it take? | 1 hour |
| **Failover** | Switching to the spare | |
| **Failback** | Going back later. Often harder | |

Ask the business, and not the engineers. "No loss and no downtime" is possible, and costs several times as much. Most companies need it for payments, and not for a help-desk bot.

## How much can fail together?

| Size | Example | Protection |
| --- | --- | --- |
| **A process or machine** | Crash, restart | Two or three copies |
| **A zone** (one data center) | Power, network | Copies in three zones |
| **A region** | Flood, large cloud outage | A second region |
| **A supplier** | The model provider is down | A second provider or model |
| **People and software** | Wrong deletion, attack, bad release | **Backups.** Copies don't help here |

The last row is the most common disaster, and the one that is forgotten. **A replica isn't a backup:** it copies the deletion, too.

## Add up the parts

If an assistant needs five parts at the same time, their failures add up. From [examples/46_agent_failover.py](../examples/46_agent_failover.py), with a model at 99.5% and the others between 99.8% and 99.95%:

```text
  all five are needed  99.10%, or 6.5 hours down in 30 days
  with a second model  99.60%, or 2.9 hours down in 30 days
```

Improve the weakest part first. And make parts *optional* where you can: without the reranker, answers are a bit worse, but they come.

## Four ways to be ready for losing a region

| Way | In the second region | RTO, roughly | Cost |
| --- | --- | --- | --- |
| **Backup and restore** | Only copies of the data | Hours to a day | Low |
| **Pilot light** | Data is kept up to date, and everything else is switched off | An hour or less | Low to medium |
| **Warm standby** | Everything runs, but small | Minutes | Medium |
| **Active-active** | Both serve users all the time | Seconds | High. And two places can change the same data |

Most AI assistants do well with three zones in one region, plus a pilot light. AI adds two special questions: **is there a model in the other region**, and **is your quota there large enough?** A region without permission to use GPUs or models is only a folder with files. How you [buy model capacity](../06-using-llms/16-llm-deployment-models.md) decides what happens on that day.

## What is an AI system made of?

Divide everything into *what can be made again* and *what can't*:

| Data | Can it be made again? | Protection |
| --- | --- | --- |
| **Original documents** | No | Backup with versions, in a second region, protected against deletion |
| **Conversations, agent states, approvals** | No | Database with replicas, and restore to any point in time |
| **Long-term memory** | Hardly | Like conversations |
| **Traces and audit logs** | No | Copy to cheap storage that can't be changed |
| **Test questions, ratings** | No, and made with much work | Git, or backup |
| **Prompts, agent definitions, settings** | From Git, if they're *in* Git | Git. No changes by hand in a portal |
| **Your own tuned weights** | Yes, for money and days | Copy in a second region |
| **Vector index** | **Yes, from documents** | See below |
| **Caches** | Yes | None. But be ready for the rush when they're empty |

## The vector index: copy, or build again?

It's *derived* data. So its loss isn't a loss of knowledge, but it can be a long outage. Calculate it:

```text
embed 10 million passages with 400 tokens, at 1 million tokens a minute: 4,000 minutes = 2.8 days
the price for it, at $0.02 per million tokens:                          $80
```

So building again is *cheap and slow*. If your RTO is an hour, keep a copy:

| Way | Good for | Watch out |
| --- | --- | --- |
| **Replica of the whole database** (physical) | PostgreSQL with pgvector | The index comes along |
| **Copy of tables** (logical: `pg_dump`, logical replication) | Moving to another version | Vectors come along, and the **index doesn't**. It's built again on the other side |
| **Snapshot** of the vector database | Dedicated databases | How old is it? |
| **Two indexes, fed by the same events** | Two regions | They drift apart. Compare them daily |
| **Store the vectors as files**, too | All | Saves the embedding step, and only the index has to be built |

At least keep texts, fingerprints and *vectors* in a backup. Then a new index takes hours and not days.

**Managed isn't the same as safe.** Azure AI Search, for example, [promises its availability](https://learn.microsoft.com/azure/reliability/reliability-ai-search) from two copies for reading and three for writing. It works in one region, and has no backup that you can restore yourself. Read that page for *each* service you use.

## PostgreSQL, as an example

```mermaid
graph TD
    P[("Region A, zone 1: primary")] -->|"waits for it"| S[("Region A, zone 2: standby, loses nothing")]
    P -->|"delay"| RR[("Region A, zone 3: read replica for searches")]
    P -->|"delay"| X[("Region B: replica, may lose seconds")]
    P -->|"all day"| B["Another account: backup and change log"]
    B -->|"restore to 10:42"| N[("New database, as before the mistake")]
```

| Against | Helps |
| --- | --- |
| Machine or zone fails | The standby, automatically, often within a minute or two |
| Region fails | The replica in region B, and a *person* decides |
| "DELETE without WHERE" | Only the backup, to a minute before |
| Attacker with admin rights | A backup in **another account**, which can't be deleted for 30 days |

**Synchronous** copies lose nothing, and each write waits for them. That's fine between zones. Between far regions it's slow, so copies there are usually **asynchronous**, and your RPO is the delay.

**Split brain** is the worst case: both sides believe they're in charge, and both accept changes. So let a majority of three decide, or a person. And make sure that the old primary is really off.

## The switch to region B

1. **Decide.** Who may, and after how many minutes? Write it down beforehand.
2. **Stop** the old side from writing.
3. **Promote** the database in region B, and note how much is missing.
4. **Check** the model, the quota, and the search index there.
5. **Start workers,** then send traffic. Slowly, because all caches are empty.
6. **Tell users** what may be missing.
7. **Look for doubles:** [unfinished agent tasks](09-agents-that-survive-failures.md) need special care.

Put these steps in a [runbook](06-incidents.md) that also opens when your own systems are down.

## Practice

| How often | What |
| --- | --- |
| Automatically, each day | Was there a backup, and is its size normal? |
| Every month | Restore a backup in a test system, and ask the assistant ten questions |
| Every three months | Switch off one zone, or the model provider |
| Every year | The whole move to region B, with a stopwatch |

Write down the *measured* RTO. The first time, it's usually several times the promised one.

## Common mistakes

- **A backup nobody has ever restored.** It's a hope, and not a backup.
- **Backups in the same account.** In 2026, a founder reported that a coding agent [deleted the database and its backups](../11-guardrails-and-security/01-why-ai-needs-guardrails.md).
- **Region B without quota, secrets or a model.**
- **Data that mustn't leave the country,** in a region abroad. Check [the rules](../13-responsible-ai/05-governance-frameworks.md) first, for model calls as well.
- **The index was restored, and permissions weren't.** People whose access was removed can read again. Load permissions fresh before you open.
- **Deleted personal data comes back** with the backup. Keep a list of deletions, and apply it after each restore.

> **Changing quickly.** Guarantees and names of cloud services change. *Checked January 2027.*

## Key points

- HA against broken parts, and DR against lost places and lost data. Replicas don't protect against mistakes.
- Agree on RPO and RTO for each kind of data. Protect what can't be made again.
- A vector index can be built again, but calculate how long that takes.

---

**Next:** [Agents that survive failures](09-agents-that-survive-failures.md) · [Section overview](README.md) · [Home](../README.md)
