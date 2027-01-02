# Running and fixing RAG

> **In one line:** Add complexity only when a measurement shows you need it, and check the boring causes first.

## Build it up in this order

Each step earns its place by improving a [metric](04-rag-metrics.md). If it doesn't, take it out.

1. **Do you need retrieval?** A small, stable collection can go in the prompt.
2. **Get the documents right.** Parsing, cleaning, chunks that respect structure, metadata, permissions.
3. **Keyword search** as a baseline. It's cheap and surprisingly strong.
4. **Add semantic search,** and combine the two.
5. **Add a reranker** when the right passage is found but ranked too low.
6. **Add context to chunks,** or hand over the parent section.
7. **Rewrite questions** when phrasing is the problem.
8. **Go agentic** when one search depends on another.

(This order follows the argument in [Why RAG complexity should be earned](https://towardsdatascience.com/why-rag-complexity-should-be-earned/).)

## When an answer is wrong

Work backward, and stop at the first "no":

```mermaid
graph TD
    A["Wrong answer"] --> B{"Is the right information in your documents?"}
    B -->|No| B1["Add or correct the document"]
    B -->|Yes| C{"Was it parsed and chunked properly?"}
    C -->|No| C1["Fix parsing or chunking"]
    C -->|Yes| D{"Was it in the first 100 results?"}
    D -->|No| D1["Improve search: hybrid, context, question rewriting"]
    D -->|Yes| E{"Was it in the passages given to the model?"}
    E -->|No| E1["Add or improve reranking, or pass more passages"]
    E -->|Yes| F["Fix the prompt, remove clutter, or try another model"]
```

Do this by hand for 20 wrong answers and count the causes. You'll know what to work on next, and it's often not what you expected.

## Common symptoms

| Symptom | Usual cause |
| --- | --- |
| Can't find product codes or names | No keyword search |
| Gives last year's policy | Old versions in the index, or no date filter |
| Good on short questions, poor on follow-ups | The question isn't rewritten using the conversation |
| Mixes up two products | Chunks don't say which product they're about |
| Wrong numbers from tables | Tables broken during parsing |
| Makes things up when it finds nothing | No instruction, or no minimum score, for saying "I don't know" |
| Answers differ between runs | Results with nearly equal scores, and randomness in the model |

Mistakes with embeddings seldom show an error. [Gotchas in embeddings and RAG](13-embedding-and-rag-gotchas.md) lists them, with six tests.

## The prompt

A reliable starting point:

```text
Answer the question using only the sources below.
After each claim, cite the source number, like [2].
If the sources disagree, say so and prefer the most recent.
If the sources don't contain the answer, say "I couldn't find this" and suggest
where to look.

<sources>
[1] (HR handbook, updated 2026-11-02) ...
[2] (Travel policy, updated 2026-06-15) ...
</sources>

Question: ...
```

Including dates lets the model prefer the newer source. [From passages to an answer](18-from-passages-to-an-answer.md) goes through each line, and the checks afterwards.

## Security

- **Permissions at search time.** Filter by what *this user* may see, on every query. Leaving it to the model ("don't reveal confidential documents") isn't security.
- **Keep permissions in sync.** When someone loses access to a file, the index must know.
- **Documents can attack.** A file may contain hidden instructions. See [prompt injection](../11-guardrails-and-security/01-why-ai-needs-guardrails.md).
- **Keep it to its sources and its job.** See [staying on topic](../11-guardrails-and-security/05-staying-on-topic.md).
- **Embeddings aren't anonymous.** Some of the original text can be recovered from them, so protect the vector store like the documents.

## Keeping it fast and affordable

- Cache answers to common questions, and clear them when the source changes. Be careful never to share a cached answer between users with different permissions.
- Use a small model for rewriting and routing, and a stronger one for the final answer.
- Put fixed instructions first in the prompt, so that [prompt caching](../10-production/01-speed-and-cost.md) works.
- Show the sources while the answer is still being written.

## Tools

| Job | Options |
| --- | --- |
| **Build pipelines** | [LlamaIndex](https://github.com/run-llama/llama_index), [LangChain](https://github.com/langchain-ai/langchain), [Haystack](https://github.com/deepset-ai/haystack) |
| **Measure** | [Ragas](https://github.com/vibrantlabsai/ragas), [DeepEval](https://github.com/confident-ai/deepeval), [TruLens](https://github.com/truera/trulens) |
| **Managed** | Amazon Bedrock Knowledge Bases, Azure AI Search, Google Cloud's RAG services, and search inside [Snowflake and Databricks](../03-data-engineering/08-snowflake-and-databricks.md) |

Managed services get you started quickly. Make sure you can still see which passages were retrieved, or you won't be able to fix anything.

## Key points

- Start simple, measure, and earn each new part.
- Trace wrong answers backward to the first broken step.
- Enforce permissions in the search, never in the prompt.

---

**Next:** [Knowledge graphs](07-knowledge-graphs.md) · [Section overview](README.md) · [Home](../README.md)
