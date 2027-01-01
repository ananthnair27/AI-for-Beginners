# Design: an assistant for company documents

> **In one line:** Finding the right passage, for the right person, in its current version, is harder than writing the answer.

**The task:** "Design an assistant that answers employees' questions from internal documents, and can later do small tasks."

It's the most common question for AI engineers, and it tests [RAG](../07-rag/README.md), [agents](../08-agentic-ai/README.md), [security](../11-guardrails-and-security/README.md) and [evaluation](../09-evaluation/README.md) at once.

## 1. Clarify

| Question | Assumed answer |
| --- | --- |
| Who asks, and how much? | 50,000 employees, 5 questions a day each |
| Which documents? | 2 million: wiki, files, tickets. Different rights |
| How fresh? | Changes visible within 15 minutes. Removed rights *at once* |
| What's worse: no answer, or a wrong one? | A wrong one, for HR and legal questions |
| Actions? | Later: create tickets, book rooms |
| Success? | Fewer tickets for the help desk, and people who return |

250,000 questions a day is about 3 per second, and 10 at peak. **This isn't a scale problem.** It's a quality and rights problem. Saying this early shows judgment.

## 2. Estimate

```text
pieces:   2 million documents × 10      = 20 million
vectors:  20 million × 1,024 × 4 bytes  = 82 GB, or 20 GB with 1 byte per number
tokens:   250,000 × (4,000 in + 300 out) a day
cost:     1 billion × $1 + 75 million × $5, per million = $1,375 a day ≈ half a cent per question
```

## 3. The whole picture

```mermaid
graph TD
    subgraph Index["Keeping the index fresh"]
        S["Wiki, files, tickets"] -->|"change events"| P["Parse, split, describe"]
        P --> E["Embed"]
        E --> I["Index: text, vector, rights, date"]
    end
    subgraph Ask["Answering"]
        Q["Question, with the user's identity"] --> G["Gateway: limits, checks"]
        G --> W["Rewrite the question, choose sources"]
        W --> F["Search: words and meaning, filtered by rights"]
        F --> R["Rerank: best 8"]
        R --> D{"Good enough?"}
        D -->|"no"| N["Say so, and name a contact"]
        D -->|"yes"| A["Answer, with sources"]
        A --> C["Check: is each claim in the sources?"]
    end
    I --> F
```

## 4. Go deep

### Rights

The most important part, and often forgotten. **Filter inside the search**, with the *user's* rights, before the model sees anything. Telling the model "don't reveal secret documents" isn't security.

- Store the allowed groups with each piece. Look up the person's groups when they ask.
- A removed right must work at once, so check again at the source for sensitive documents.
- Caches are per group of rights, or there are none.
- *Be careful with summaries:* one made from secret documents is secret too.

### Finding

- **Splitting** by headings, with the title and section added to each piece.
- **Hybrid search.** Product codes and names need exact words, and questions need meaning.
- **A reranker** over the best 50, which usually brings the largest gain for the least work.
- **Old versions:** prefer current documents. Two answers from 2021 and 2026 are the classic failure here.

### Answering

- Only from the sources, with a link behind each claim.
- "I didn't find this" is a good answer. Make it easy for the model.
- Show the document's date.

### Later: actions

Start with reading only. Then tools with the user's own rights, a confirmation before each change, and a limit for steps and money. A document can contain hidden instructions ([injection](../11-guardrails-and-security/02-attack-vectors.md)), so text from documents must never be enough to start an action.

## 5. Evaluate

| Part | Measure | Aim (example) |
| --- | --- | --- |
| Search | Recall@8: is the right piece among the first 8? | 90% |
| Answer | Faithfulness: are all claims in the sources? | 98% |
| Answer | Correct, by experts, on 300 questions | 85% |
| No answer | Says so when nothing is there | 90% |
| Rights | Documents shown without permission | **0** |
| Live | Solved without a ticket | Rising |

Separate search from answer. If the right piece wasn't found, no prompt will help.

## 6. Run it

- First token in 2 seconds: rewriting 300 ms, search 100, reranking 200, model 800, the rest spare.
- Trace each step with the document IDs, and not the contents.
- Watch: questions without an answer, by topic. **That's the list of documents somebody should write.** Managers love it.
- Release by department. Begin with one that has tidy documents.

## 7. Questions that will follow

<details><summary>Why not put all documents into a model with a huge context?</summary>

2 million documents don't fit. Even for a few hundred, each question would pay for all tokens, take longer, and models find details in the middle less reliably. And rights differ per person. For *one* long contract, though, I'd put it all in, and skip the search.
</details>

<details><summary>Why not fine-tune on the documents?</summary>

Facts change daily, and the model can't forget. It can't name sources, and can't respect rights: whatever it learned, it may tell anyone. Fine-tuning fits the *style* or a narrow format, and not facts.
</details>

<details><summary>It works in the test, and users complain. What do you do?</summary>

Read fifty real conversations. Usually real questions are shorter and vaguer than those in the test, or they ask about documents that don't exist. Then put these questions into the test set, sort failures into "not found", "found and ignored" and "not there", and work on the largest group.
</details>

<details><summary>How would you make it work for 200 companies, and not one?</summary>

Each customer's data apart: an index each, or one index with a mandatory filter that no query can leave out. Separate keys for encryption, limits per customer so nobody disturbs the others, costs per customer, and data kept in the right region. And a test that tries to read another customer's documents, at each release.
</details>

## Key points

- Say early what kind of problem it is. Here: rights and quality, and not scale.
- Filter by rights in the search. The prompt isn't a lock.
- Measure search and answer separately.

---

**Next:** [Six more designs, in brief](07-six-more-designs.md) · [Section overview](README.md) · [Home](../README.md)
