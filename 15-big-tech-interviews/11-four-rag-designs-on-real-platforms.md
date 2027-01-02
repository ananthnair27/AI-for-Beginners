# Four RAG designs on real platforms

> **In one line:** The same question, "answer from our documents", gives four different systems with PostgreSQL, a knowledge graph, Microsoft Foundry and AWS, because the hard part is somewhere else each time.

[An assistant for company documents](06-design-a-company-assistant.md) goes through one RAG design completely. Here are four shorter ones, and [four more](12-four-rag-designs-with-a-catch.md) follow. Take 40 minutes for each, with [the method](02-a-method-for-ml-system-design.md), before you read the answer. All numbers are assumptions, as in an interview.

| # | Task | The hard part |
| --- | --- | --- |
| 1 | Help center for 2,000 shops, **pgvector** | Keeping customers apart, cheaply |
| 2 | Supply chain questions, **knowledge graph** | Answers that are in no document |
| 3 | Employee assistant, **Microsoft Foundry** | Permissions, and what the platform does |
| 4 | Insurance claims, **AWS** | 200 million passages, rarely read |

## 1. A help center for 2,000 shops, with pgvector

**The task:** "Our software serves 2,000 online shops. Each wants an assistant that answers from its own help pages. We run PostgreSQL."

**Ask:** how large is the largest shop? How fresh? May a shop ever see another's data? *Assume:* 4 million passages. 95% of shops have under 5,000, and the largest has 200,000. Changes visible in 5 minutes. Never.

**Estimate**

```text
questions:  100,000 a day ≈ 1.2 per second, 6 at peak. Small!
index:      4 million × 2.7 KB (halfvec, 1,024 dimensions) ≈ 11 GB. Full precision: 33 GB
answers:    100,000 × (3,000 in × $1 + 250 out × $5) per million = $425 a day
embedding:  4 million × 400 tokens × $0.02 per million = $32, once
```

*What it says:* the database is bored, and the answers cost the money.

```mermaid
graph TD
    A["Shop saves a help page"] --> J["Same transaction: line in the job table"]
    J --> W["Worker: split, compare fingerprints, embed"]
    W --> DB[("PostgreSQL: partitions, row-level security")]
    Q["Customer's question, shop ID from the login"] --> R{"How large is the shop?"}
    R -->|"small"| E["Compare with all its passages: exact"]
    R -->|"large"| H["HNSW on its own partition"]
    DB --> E
    DB --> H
    E --> F["Merge with keyword search, rerank"]
    H --> F
    F --> L["Small model answers, with links"]
```

**Decisions**

- **No vector index for small shops.** An ordinary index on the shop ID leaves at most 5,000 rows, and comparing them all takes milliseconds and is always right. One large HNSW over everyone finds [hardly any rows](../07-rag/10-rag-with-pgvector.md) of a small shop.
- **Large shops get their own partition** with HNSW.
- **Row-level security**, with the shop ID from the login. A test in each release tries to read another shop's pages.
- **A read replica** for searches, so that orders aren't slowed down.
- **Cost:** cache frequent answers for each shop, and clear them when a page changes.

**What breaks:** one shop imports 300,000 pages, and the others wait. So take turns in the queue, shop by shop.

<details><summary>When would you leave pgvector?</summary>

When the index no longer fits into memory at a reasonable price, when vector searches disturb the main database even on replicas, or when we need something it lacks, such as strong keyword ranking. I'd first try half precision, partitions and a database of its own. At 4 million passages we're far from it.
</details>

<details><summary>A shop cancels. How do you delete its data?</summary>

Large shops: drop the partition, which takes a moment. Small ones: delete by shop ID, and passages and vectors follow by cascade. Then caches, traces and files. Backups expire after 30 days, and after any restore the list of deletions is applied again.
</details>

## 2. Supply chain questions, with a knowledge graph

**The task:** "A factory in Taiwan is flooded. Which of our products are affected, and which customers?" Design a system that answers such questions.

**Ask:** where do the facts live? How many steps? What does a wrong answer cost? *Assume:* 30,000 suppliers and 200,000 parts in the ERP system. 500,000 contracts, reports and emails. Two to five steps. A forgotten product is worse than one too many.

**Say first:** no document contains this answer. It's a *path* through many facts: plant, part, assembly, product, customer. Vector search finds texts that *sound* like floods.

```mermaid
graph TD
    ERP["ERP tables: parts, orders"] -->|"rules, no model"| G[("Knowledge graph")]
    D["Contracts, reports"] -->|"model extracts facts, with quotes"| C["Check: schema, quote exists, merge names"]
    C --> G
    D --> V[("Passages and vectors")]
    Q["Question"] --> R{"Which kind?"}
    R -->|"path, list, count"| T["Prepared graph queries as tools"]
    R -->|"what does it say"| S["Search passages"]
    T --> G
    S --> V
    G --> A["Answer: the path, each step with its source"]
    V --> A
```

**Decisions**

- **Tables first.** 90% of the facts are already in the ERP system, and right. A model reads only what exists as text.
- **A small schema:** `Plant`, `Supplier`, `Part`, `Product`, `Customer`, and `makes`, `delivers`, `contains`, `buys`. Each fact has a source, a date and a certainty.
- **Merging names** is the real work. "TSM Ltd." and "T.S.M. Taiwan" have to be one. Tax numbers first, then similarity, then a person.
- **Prepared queries as tools**, such as `affected_products(plant)`. A model that writes free queries is for analysts, read only, with a time limit.
- **Where?** With these sizes, a few million facts, PostgreSQL with recursive queries can be enough. A graph database pays off when paths get long and questions change a lot. See [Knowledge graphs](../07-rag/07-knowledge-graphs.md).

**Estimate the quality:** if each fact is right 95% of the time, a path of four is right 81% of the time. So show the *path*, and mark steps that came from texts.

**Evaluate:** 50 real past incidents. *Recall* of affected products is the main number.

**What breaks:** the graph says "delivers", and the contract ended in May. Facts need a beginning and an end date.

<details><summary>Why not GraphRAG over all documents?</summary>

Letting a model extract everything from 500,000 documents is expensive, and gives a graph full of doubles. We know our questions, so a small schema is enough. Summaries over whole collections answer something else: "what are the main risks in these reports?"
</details>

<details><summary>When would you leave the graph out?</summary>

If all questions take one or two steps and the facts are in tables. Then it's two joins, and a model that chooses between prepared queries. I'd start with exactly that, and add the graph when contracts and longer paths come in.
</details>

## 3. An employee assistant on Microsoft Foundry

**The task:** "20,000 employees, everything in Microsoft 365 and Azure. Build an assistant for policies, projects and IT help."

**Ask:** where are the documents, and are their permissions tidy? Which licenses do people have? May data leave the EU? *Assume:* 3 million files in SharePoint, 50,000 tickets, EU only. Permissions: "mostly tidy", so they aren't.

**Estimate:** 20,000 × 4 questions = 80,000 a day, about 1 per second and 5 at peak. No scale problem. It's a problem of permissions and operation.

```mermaid
graph TD
    U["Employee in Teams or web, login with Entra ID"] --> APP["Your app: checks the user, owns the conversation"]
    APP --> AG["Agent in Foundry Agent Service"]
    AG --> IQ["Foundry IQ: knowledge base"]
    IQ --> SP["SharePoint: asked live, or indexed"]
    IQ --> AIS[("Azure AI Search: tickets, policies")]
    AG --> GW["API Management: limits, second region"]
    GW --> M["Models in Foundry"]
    AG --> DB[("Cosmos DB: conversations")]
    AG --> T["Tools: open a ticket, after a yes"]
    AG -.-> MON["Tracing and evaluation"]
```

**Decisions**

- **What the platform does:** Foundry IQ bundles several sources into one *knowledge base*, plans searches and returns passages. Agent Service runs the loop. You don't build that again.
- **SharePoint: ask live, or index?**

| | Ask live (*remote*) | Index |
| --- | --- | --- |
| **Permissions** | Checked by SharePoint itself, with sensitivity labels | Copied, and only if you [set it up](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/foundry-iq-faq) |
| **Fresh** | At once | After the next run |
| **Needs** | A Microsoft 365 Copilot license for each user | Storage in Azure AI Search |
| **Control over splitting and ranking** | Little | Much |

  Begin with *live* for personal and project files, and an *index* for the 5,000 official policies, where quality matters most.
- **The user's identity has to reach the search.** In Microsoft's [reference design](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/architecture/baseline-openai-e2e-chat), the app calls the agent with its *own* identity. So your app has to check who owns which conversation.
- **Private network,** and managed identities instead of keys.
- **Failures:** at least three copies in AI Search, zones for Cosmos DB, model capacity in two regions, and agent definitions in Git. There's [no automatic failover](../12-sre-for-ai/09-agents-that-survive-failures.md) between regions.

**What breaks:** an assistant finds what was always open and never found: a salary list, shared with "everyone". Look for widely shared files *before* the start.

<details><summary>Why not simply buy Microsoft 365 Copilot?</summary>

A good question to ask the customer first. If it's about questions on their own files, buying is often cheaper than building. Building pays off for own processes, other sources, special rules, or people without a license. Both can live side by side.
</details>

<details><summary>How do you avoid being tied to the platform?</summary>

Keep prompts, test questions, tools (as MCP servers) and the texts of passages outside. Then changing means work on the connections, and not starting over. I wouldn't build my own layer for everything, because that costs more than it saves.
</details>

## 4. Insurance claims on AWS

**The task:** "We have 20 years of claims. Clerks should ask about the current case, and find similar old ones."

**Ask:** how old are the cases they ask about? How fast? Personal data? *Assume:* 5 million passages from active cases, 200 million from closed ones. 3,000 clerks with 30 questions a day. Two seconds for active cases, ten for old ones. Health data, and one region group.

**Estimate**

```text
questions: 90,000 a day, nearly all in 8 hours ≈ 3 per second, 10 at peak
active:    5 million × 1,024 × 4 bytes   = 20 GB of vectors
archive:   200 million × 1,024 × 4 bytes = 819 GB, asked for by 1 question in 20
```

*What it says:* keeping 819 GB in memory for 5% of the questions is a waste. So two storage levels.

```mermaid
graph TD
    S3["S3: letters, reports, photos"] --> EV["EventBridge and SQS"]
    EV --> TX["Read scans: Textract, or Bedrock Data Automation"]
    TX --> PII["Mark personal data, add case ID and rights"]
    PII --> KB1["Bedrock Knowledge Base: active"]
    PII --> KB2["Bedrock Knowledge Base: archive"]
    KB1 --> OS[("OpenSearch: words and meaning")]
    KB2 --> SV[("S3 Vectors: cheap, meaning only")]
    C["Clerk, login"] --> API["API Gateway, service on ECS or Lambda"]
    API -->|"always"| KB1
    API -->|"similar old cases"| KB2
    API --> GR["Bedrock model with Guardrails"]
    GR --> C
```

**Decisions**

- **Three ways to store vectors** with Bedrock's knowledge bases, with [AWS's own measurements](https://aws.amazon.com/blogs/machine-learning/selecting-a-vector-store-for-amazon-bedrock-knowledge-bases/), each on another data set:

| | OpenSearch | Aurora with pgvector | S3 Vectors |
| --- | --- | --- | --- |
| **Typical time** | 31 ms | 32 ms | 82 to 294 ms |
| **Keyword search too** | Yes | Yes | [No](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-bedrock-kb.html) |
| **Good for** | Active cases | If the data is in PostgreSQL anyway | Archives |

- **Case numbers need exact words,** so active cases go to OpenSearch. In the archive, people look for *similar* cases, and meaning is enough.
- **The current case needs hardly any search.** Filter by the case ID. If it has 40 pages, give the model all of them.
- **Rights:** who may see a case is decided by *your* service, which sets the filter. Amazon says that its [filter by rights](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-managed-acl.html) doesn't check who the user is, and mustn't be the only protection.
- **A closed case moves** from active to archive each night. Delete it in one place only after it was found in the other.
- **Privacy:** own keys, private endpoints, no texts in logs, and inference across regions only within the allowed area.

**What breaks:** the scan is bad, and the amount is wrong by a factor of ten. So amounts come from the claims system, and never from a text.

<details><summary>Managed knowledge base, or build it yourself?</summary>

Managed first: reading, splitting, embedding and syncing are done. I'd look at it again if our test questions show that splitting is the problem, and the settings aren't enough. Then I'd replace only that step, and keep the rest.
</details>

<details><summary>How do you make sure the assistant doesn't decide claims?</summary>

It has no tool for that. It shows sources, similar cases and open questions. Decisions about people's money need a person, and [the law](../13-responsible-ai/02-rules-and-oversight.md) may demand it. We also watch whether clerks accept everything without reading, for example with planted mistakes.
</details>

## The same question, four answers

| | Where is the knowledge? | Main risk | First number to measure |
| --- | --- | --- | --- |
| **1. Shops** | Clean pages | Another shop's data | Strangers' passages shown: 0 |
| **2. Supply chain** | Between the documents | Forgotten products | Recall of affected products |
| **3. Employees** | In Microsoft 365 | Files that are open by mistake | Answers from files the user may not see: 0 |
| **4. Claims** | In scans | Wrong amounts | Right case, right page |

> **Changing quickly.** Services on Azure and AWS get new names and abilities every few months. Learn the *reasons*, and look up the names. *Checked January 2027. These designs are exercises, and we haven't built them in a cloud.*

## Key points

- Say early where the hard part is. It's seldom the vector database.
- Small customers need no vector index, archives need no memory, and paths need a graph.
- A platform saves you the pipeline, and never the questions of permissions, tests and failures.

---

**Next:** [Four RAG designs with a catch](12-four-rag-designs-with-a-catch.md) · [Section overview](README.md) · [Home](../README.md)
