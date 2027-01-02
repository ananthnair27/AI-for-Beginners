# Keeping the index fresh

> **In one line:** Embed a passage again when its text changes, and everything again only when the model or the splitting changes, but never just because a month has passed.

## An analogy: photos for ID cards

A photo is taken once. If the person gets new glasses, you take a new one of *that* person. If the camera system is replaced, everybody comes in again. Nobody photographs the whole company every Monday because photos "get old".

**Where the analogy breaks:** people notice when a photo is wrong. An outdated vector looks exactly like a good one.

## "How often should we re-embed?"

A vector doesn't spoil. The same text and the same model give the same vector next year, too. So **re-embedding**, which means calculating vectors again, needs a reason. The question splits into four, each with its own rhythm:

| Question | Answer |
| --- | --- |
| How often do we **look for changes**? | As often as the data needs it: seconds to a day |
| What do we **embed again**? | Only passages whose text changed |
| When do we embed **everything**? | When the model, the splitting or the preparation changes. Perhaps once a year |
| When do we **rebuild the index**? | When measurements get worse, and not by the calendar |

## What a change really needs

| What happened | Embed again | What to do |
| --- | --- | --- |
| A sentence changed | That passage | Compare fingerprints |
| The document moved to another folder | Nothing | Change the metadata |
| Other people may read it | Nothing | Change the permission, **at once** |
| The document was deleted | Nothing | Delete passages and vectors, at once |
| The title changed, and is embedded with each passage | All its passages | That's the price of titles in the text |
| Another way of splitting | Everything | New index beside the old one |
| Another embedding model | **Everything, and the questions** | New index beside the old one |
| Another LLM for the answers | Nothing | It only reads text |
| Better parsing of PDFs | The documents that came out differently | Fingerprints find them |

## The splitting decides what a change costs

From [refresh.py](../labs/pgvector/refresh.py), with one document of five paragraphs:

| Change | Split by paragraph | Split every 12 words |
| --- | --- | --- |
| First time | 5 embedded | 7 |
| Again, nothing changed | 0 | 0 |
| **One sentence added at the top** | **1** | **7** |
| "14 days" becomes "30 days" | 1 | 1 |

With fixed lengths, one new sentence pushes all the others along, and every passage is "new". Splitting at headings and paragraphs saves that, and [is better for searching](01-preparing-documents.md) anyway.

**Skip small changes?** Some teams don't embed again if 95% of the text stayed the same. That's fine for typos. But "14 days" and "30 days" are nearly the same text, too. So if you skip the vector, **always store the new text**. Otherwise the model quotes the old rule. With today's prices, the trick is rarely worth it.

## How often to look

| Kind of data | Look for changes | How |
| --- | --- | --- |
| Prices, stock, order status | **Don't embed them** | The agent [asks the live system](../03-data-engineering/10-pipelines-for-rag-and-agents.md) |
| News, incidents, chat | Within a minute | Events |
| Help center, product pages | Within minutes | Events or a trigger |
| Internal wiki, files | 15 minutes to an hour | Events, or ask for changes |
| Policies, contracts | Daily, and at once if it's urgent | Nightly run |
| Archives, closed cases | Weekly or never | Full comparison |
| **Permissions and deletions, for all of them** | **At once** | Events, plus a check when reading |

Ask the business: *how long may a wrong answer be given after the document was corrected?* That's your target for freshness. Measure it: change a test document, and stop the time until the answer changes.

And for every kind: **a full comparison each night or week**, which finds events that were lost.

## Build it: the app saves, a worker embeds

```mermaid
graph TD
    A["App saves an article"] --> T["Trigger: one line in embed_jobs"]
    T --> Q[("Queue")]
    Q --> W["Worker takes the oldest line"]
    W --> F{"Fingerprint known?"}
    F -->|"yes"| K["Keep the vector"]
    F -->|"no"| E["Embed, and store"]
    N["Every night: compare everything"] --> Q
```

```sql
CREATE TABLE embed_jobs (article_id text PRIMARY KEY, since timestamptz DEFAULT now());

CREATE FUNCTION queue_embedding() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    INSERT INTO embed_jobs (article_id) VALUES (coalesce(NEW.id, OLD.id)) ON CONFLICT DO NOTHING;
    RETURN NULL;
END $$;

CREATE TRIGGER article_changed AFTER INSERT OR DELETE OR UPDATE OF title, body ON articles
    FOR EACH ROW EXECUTE FUNCTION queue_embedding();
```

The worker takes a line with `FOR UPDATE SKIP LOCKED`, so that ten workers never take the same one. From the lab:

```text
  saved 2 articles, then changed one 3 times. Jobs waiting: 2
  the worker runs                               2 embedded
  an article is deleted, the worker runs        0 embedded
  in the index now: ['We deliver in five days.']
```

- **Why not embed right in the trigger?** Then saving an article waits for a model far away, and fails whenever the model fails.
- **One line per article** means that ten quick changes cost one embedding.
- **If the worker crashes,** its transaction ends, and the line is free again.
- **With a real, slower model:** note who is working on what and until when, call the model *outside* the transaction, and then store the result. Otherwise a slow model holds locks in your database.
- **After several failures,** put the line aside and report it. One broken document mustn't stop the line.

[Supabase describes](https://supabase.com/docs/guides/ai/automatic-embeddings) the same pattern with ready-made parts: triggers, a queue, and a job every ten seconds. If the source is another system, use its events or [CDC](../03-data-engineering/03-etl-and-elt.md).

## Changing the embedding model

The numbers of two models can't be compared. In the lab, we asked with the old model in the new table:

```text
  4. test questions, old: 4 of 4, new: 4 of 4
     questions from the OLD model in the NEW table: 0 of 4
```

There's no error message. Search simply returns nonsense, or, with two related models, [quietly worse results](12-semantic-search.md#measured-with-real-models). So:

```mermaid
graph TD
    A["1. New table. Changes now go into both"] --> B["2. Fill in old passages, in small portions"]
    B --> C["3. Build the index"]
    C --> D["4. Compare both with your test questions"]
    D -->|"better"| E["5. Switch table AND question model, in one step"]
    D -->|"not better"| X["Drop the new one. Nothing happened"]
    E --> F["6. A few quiet days, then drop the old table"]
    E -->|"trouble"| G["Switch back in seconds"]
```

**When is it necessary?**

- The vendor **switches the model off**. Google's `text-embedding-004` had its [earliest shutdown in January 2026](https://ai.google.dev/gemini-api/docs/deprecations?hl=en-GB), and Cohere [retired its v2 models](https://docs.cohere.com/changelog/2026-04-04-embed-v2-aya-8b-retirement) in April 2026. So keep the texts, know the end date, and practice the change *before* you have to.
- A new model is **clearly better with your questions**. A better place in a public ranking isn't enough.
- You need another language, pictures, or fewer dimensions.

**Embedding models that you run yourself** can't be switched off by anyone. For archives, that's a real advantage.

## What does it cost?

One million passages with 400 tokens each, at [$0.02 per million tokens](https://developers.openai.com/api/docs/models/text-embedding-3-small.md):

| | Tokens | Cost |
| --- | --- | --- |
| Everything once | 400 million | **$8** |
| 2% changed passages, each day | 8 million | $0.16 a day |
| Everything each night, "to be safe" | 12 billion a month | $240 a month, for nothing |
| An LLM writes a [sentence of context](01-preparing-documents.md) for each passage first | 500 in, 60 out, each | **$800** (at $1 and $5 per million) |

So embedding is cheap. What's expensive is everything around it:

- **Time.** With a limit of one million tokens a minute, the $8 take nearly seven hours.
- **LLM steps in the preparation.** Keep their results, so that a new embedding model doesn't pay for them again.
- **Testing** whether the new index is better.
- **Double storage** during the change.

## When to rebuild the index

The vectors are fine, but the *index* over them can age.

| Sign | Reason | Do |
| --- | --- | --- |
| Recall against exact search falls | IVFFlat: new topics don't fit the old groups | `REINDEX INDEX CONCURRENTLY` |
| The index grows, the table doesn't | HNSW: many changed and deleted rows | The same |
| Many dead rows in `pg_stat_user_tables` | Cleaning can't keep up | Let autovacuum run more often for this table |
| Searches get slower | The index no longer fits into memory | `halfvec`, partitions, or more memory |

How much IVFFlat can age, from [measure.py](../labs/pgvector/measure.py):

```text
IVFFlat, when new topics arrive
  just built                 : recall 0.89
  30,000 more, on new topics : recall 0.29
  after REINDEX              : recall 0.79
```

The numbers vary a little from run to run. Our new data was *completely* different from the old, so this is a hard case. HNSW has no fixed groups, and doesn't age this way. That's one more reason to start with it.

**A good rhythm:** measure recall every week with 50 fixed questions, and rebuild if it falls by more than you accept. If a large part of your rows changes each month, plan a rebuild in a quiet hour.

## Is it still right? Watch these

| Number | Alarm if |
| --- | --- |
| Age of the oldest line in the queue | Longer than your target for freshness |
| Documents in the source, compared with the index | They differ after the nightly run |
| Passages without a vector | More than 0 for longer than an hour |
| Deleted documents still found | More than **0** |
| Passages by embedding model | Two models in one table |
| Recall, and your [RAG metrics](04-rag-metrics.md) | Worse than last week |

## A plan to copy

| When | What |
| --- | --- |
| **At once** | Permissions and deletions |
| **Within minutes** | Changed documents, through the queue |
| **Every night** | Full comparison of source and index. Stop if it wants to delete more than 5% |
| **Every week** | Recall against exact search, and test questions |
| **Every three months** | Look at end dates of models. Try one new model with your questions |
| **When something forces you** | Embed everything again, beside the old index |

## Key points

- Changes decide, and not the calendar. Fingerprints find what changed.
- Permissions and deletions need no new vectors, and they can't wait.
- A new embedding model means a new index beside the old one, and one switch for questions and passages together.

---

**Next:** [Semantic search](12-semantic-search.md) · [Section overview](README.md) · [Home](../README.md)
