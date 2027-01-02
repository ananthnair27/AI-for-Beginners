# Understanding the question

> **In one line:** People ask short, vague questions that lean on what was said before, so turn them into a complete question with filters before you search, and only as much as needed.

## An analogy: the good shop assistant

"Do you have it in blue?" The assistant knows *it* is the jacket you just tried on, that you wear medium, and that you're in the Berlin shop. They look for "jacket Nordkap, blue, M, Berlin", and not for "it in blue".

Search is an assistant who starts fresh with each question, and has amnesia. Somebody has to say what "it" is.

**Where the analogy breaks:** the shop assistant asks when unsure. Your system has to be told to.

## What can be wrong with a question

| The person types | Problem | Needed |
| --- | --- | --- |
| "And for interns?" | Leans on the last question | Make it complete |
| "my thing is broken again" | Nothing to search for | Ask back |
| "hotel limit 2025" | A date hides in the text | A filter |
| "Compare leave in Spain and France" | Two questions | Split |
| "pw reset not wrking" | Typing errors, short forms | Semantic search copes with most of it |
| "How many open tickets do we have?" | It's a calculation | A database, and not search |
| "Thanks!" | Not a question | Don't search |
| "Who won the match?" | [Off topic](../11-guardrails-and-security/05-staying-on-topic.md) | A friendly no |

## The steps

```mermaid
graph TD
    A["Message and the last few turns"] --> B{"Does it need a search?"}
    B -->|"no"| Z["Answer directly"]
    B -->|"yes"| C["Make it complete"]
    C --> D["Find filters: date, product, place, kind"]
    D --> E{"Where is the answer?"}
    E -->|"documents"| F["Hybrid search"]
    E -->|"numbers"| G["Semantic layer or SQL"]
    E -->|"live facts"| H["A tool"]
    F --> I{"Good enough?"}
    I -->|"no"| J["One more try: other words, or split it"]
    J --> F
```

One call to a small model can do the first three at once.

## 1. Make it complete

The most useful of all, as soon as people chat and don't just search.

```text
Rewrite the last message as one question that can be understood without the conversation.
Keep names, numbers and codes exactly as written. Add nothing that wasn't said.
If it's already complete, repeat it unchanged.

Conversation:
User: How many days of holiday do I have?
Assistant: 28 days per year.
User: And for interns?
```

```text
How many days of holiday do interns have?
```

**Traps:**

- **The wrong "it".** Then everything after that is wrong, and looks right. Log the rewritten question, and show it in a small line: "Searching for: ...".
- **Too much history.** An old subject slips in. The last three to five turns are usually enough.
- **Corrected codes.** The model "improves" `E-4410`. Check in code that every code and number from the message is still there.

## 2. Find the filters

"What was the hotel limit in 2025?" Embeddings [don't understand dates](13-embedding-and-rag-gotchas.md). A database does. So let the model fill in a form:

```json
{"question": "What is the hotel limit?", "valid_in": 2025, "country": null, "kind": "policy"}
```

- **Only allowed values.** Give it the real list of products and countries, and [have the format enforced](../06-using-llms/09-structured-output.md).
- **Rights are never in this form.** Who's asking comes from the login, and a model mustn't change it.
- **If a filter leaves nothing over,** try without it, and say so: "I found nothing for 2025. The current limit is..."
- **Without a year, take the valid version.** That's a rule in code.

[`51_rag_end_to_end.py`](../examples/51_rag_end_to_end.py) does this with simple rules:

```text
  ok  ok  What may a hotel cost?               Hotels cost at most 140 euros per night. [1]
  ok  ok  What was the hotel limit in 2025?    Hotels cost at most 120 euros per night. [1]
```

The two texts are nearly equal. No embedding could have told them apart. The filter did.

## 3. Send it to the right place

| Question | Place |
| --- | --- |
| "What is...", "How do I..." | Documents |
| "How many...", "What's the total..." | [Semantic layer](../03-data-engineering/14-semantic-layer.md) |
| "Where's my parcel?" | A tool that asks the live system |
| "Who works with whom on what?" | Perhaps a [knowledge graph](07-knowledge-graphs.md) |

A small model with a list of places and two examples for each is a good start. Include "I don't know", and then ask back or try documents. If you have several collections, searching *all* of them and reranking is often simpler than choosing.

## 4. Only if it's needed

| Technique | How | Helps when | Costs |
| --- | --- | --- | --- |
| **Several versions** (*multi-query*) | 3 phrasings, search each, and fuse the lists | People use other words than your documents | 1 call, 3 searches |
| **Splitting** | One search for each part | Comparisons, two questions in one | 1 call, several searches |
| **A pretend answer** (*HyDE*) | An LLM writes an answer, and you search with it | Questions look very different from the texts | 1 call. Invented details can lead astray |
| **A step back** | First search for the general rule | Very special cases | 1 call, 1 more search |
| **Step by step** | The next search depends on the last result | "The department of the person who..." | [Agentic RAG](09-agentic-rag-in-depth.md) |

**Rewriting can hurt.** A [study from 2026](https://arxiv.org/html/2603.13301v1) let a small LLM rewrite questions in three fields. With medical questions on COVID, results improved by about 5% (with only 50 questions, so partly perhaps luck), because the model brought many spellings to the usual one. With questions on finance, they got about 9% *worse*. It had replaced the words that were in the documents by nicer ones. In the third field, nothing changed.

So: **always search with the original question, too,** and fuse both lists. Then a bad rewrite can't do much damage.

## 5. Company words

A short list often beats a clever model:

| People say | Documents say |
| --- | --- |
| PTO, days off | vacation |
| the blue box | Router R-200 |
| Berlin | DE-01 |

Add the second to the question, and don't replace the first. Where do you get the list? From [searches that found nothing](#watch).

## When to ask back

Ask **one** question if the answers would differ and you can't know: "For which country?" Otherwise answer with your assumption: "For Germany: 28 days. Tell me if you mean another country." People like that better than an interview.

## What it costs

| | Extra time | When |
| --- | --- | --- |
| Nothing, for first messages that are complete | 0 | Most searches |
| One small call for completion and filters | 200 to 500 ms | In chats, from the second message on |
| Several versions | About the same, plus searches at the same time | If the first try found little |

These times are rough. The trick is the order: **search first, and rewrite only if the result is weak.** Then most people wait for nothing.

## Watch

- **Searches without a result,** each week. The best source for missing documents *and* for your list of company words.
- **The same person asks again in other words.** The first answer was no good.
- **The rewritten question next to the original,** for 50 cases. Read them.
- **Filters that were found,** compared with what a person would have set.

## Key points

- In a chat, make the question complete before you search. It's the step with the best return.
- Dates, products and countries belong in filters, and rights come from the login.
- Keep the original question in the search, because rewriting can make it worse.

---

**Next:** [From passages to an answer](18-from-passages-to-an-answer.md) · [Section overview](README.md) · [Home](../README.md)
