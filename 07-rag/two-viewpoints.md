# RAG in depth: two viewpoints

> **In one line:** The developer makes the answers good. The platform engineer keeps the index correct, private and fast.

New to the idea? [The two viewpoints](../TWO-VIEWPOINTS.md) explains who does what, and why.

## Who builds what

| Concept | Software developer | Platform engineer |
| --- | --- | --- |
| **Chunking** | Chooses size and structure, and tests it | Runs the job again for all documents, without downtime |
| **Hybrid search** | Tunes the mix and the reranker | Runs the search engine, its copies and its backups |
| **Permissions** | Passes the user's identity with every search | Fills in who may read what, and keeps it in sync |
| **Ragas and metrics** | Chooses metrics, writes test questions | Runs them on each change, and on a sample of live traffic |
| **Freshness** | Says how old is too old | Measures the time from a change to a new answer |
| **Empty results** | Says "I don't know" | Raises an alarm when empty results suddenly rise |
| **Knowledge graph** | Chooses types and relations, extracts, merges, checks a sample | Runs the graph store, updates it when documents change, and enforces rights per fact |
| **Agentic RAG** | Writes the tool's description, grades passages, sets the limit of searches | Watches searches per question, and keeps rights inside the search tool |
| **pgvector** | Writes tables and queries, and measures recall with the real filter | Keeps the index in memory, updates the extension, and moves heavy searches to a replica |
| **Embedding again** | Decides what counts as changed, and compares old and new model | Runs the queue, builds the second index, and watches its age |
| **Same embedding recipe** | One function for questions and one for passages, with the recipe in Git | Stores the recipe with the index, and stops a release whose recipe differs |
| **Understanding the question** | Writes the rewriting prompt and the list of allowed filters | Takes the user's rights from the login, and keeps them out of the model's hands |
| **Checks on the answer** | Checks sources and figures in code | Records each step, so that any answer can be explained later |

## How it fits together

```mermaid
graph TD
    subgraph Q["Developer: answering"]
        A["Question and user"] --> B["Search, filtered by user"]
        B --> C["Rerank"] --> D["Answer with sources"]
    end
    subgraph I["Platform: keeping the index"]
        E["Document changed"] --> F["Queue"] --> G["Extract, split, embed"]
        G --> H[("Index")]
    end
    H --> B
```

## The same thing, from both sides

**The developer's half: the filter is added in code, every time:**

```python
def search(question, user):
    if not user.groups:
        raise PermissionError("no groups, no search")
    return index.query(
        vector=embed(question),
        top_k=50,
        filter={"readers": {"$in": user.groups}},   # never left to the prompt
    )
```

**The platform engineer's half: nightly check that nothing is missing:**

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: index-full-compare
spec:
  schedule: "30 2 * * *"
  concurrencyPolicy: Forbid
  jobTemplate:
    spec:
      template:
        spec:
          restartPolicy: OnFailure
          containers:
            - name: compare
              image: registry.example/index-sync:3.2.0
              args: ["--mode=full", "--delete-missing", "--max-delete-percent=5"]
```

*These are sketches with invented names, to show the split. They haven't been run.*

## Agree on this first

The fields stored with each passage. Forgetting one means indexing everything again.

---

[Section overview](README.md) · [All viewpoints](../TWO-VIEWPOINTS.md) · [Home](../README.md)
