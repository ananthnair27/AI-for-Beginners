# 7. RAG in depth

You know [the basic idea](../06-using-llms/03-rag.md): find the right passages, then let the model answer from them. A demo takes an afternoon. This section is about the distance between that demo and something people can trust.

**You need:** [the RAG introduction](../06-using-llms/03-rag.md), and [tokens and embeddings](../05-generative-ai-and-llms/01-tokens-and-embeddings.md).

## Lessons

1. [Preparing documents](01-preparing-documents.md): parsing, chunking, embedding, indexing
2. [Finding the right passages](02-finding-the-right-passages.md): keyword, semantic, hybrid, reranking
3. [Advanced patterns](03-advanced-patterns.md): agentic RAG, graphs, images, long context
4. [RAG metrics](04-rag-metrics.md): measuring each half separately
5. [Ragas, hands on](05-ragas-hands-on.md): scoring your system with a popular library
6. [Running and fixing RAG](06-running-and-fixing-rag.md): what goes wrong, and what to do first
7. [Knowledge graphs](07-knowledge-graphs.md): facts as connections, when they help, and when they are overkill
8. [Building a knowledge graph](08-building-a-knowledge-graph.md): seven steps, and the usual tools
9. [Agentic RAG in depth](09-agentic-rag-in-depth.md): five decisions, how to build it, and when it is worth it
10. [RAG with PostgreSQL and pgvector](10-rag-with-pgvector.md): tables, indexes, filters and hybrid search in PostgreSQL
11. [Keeping the index fresh](11-keeping-the-index-fresh.md): what to embed again, how often, and how to change the model
12. [Semantic search](12-semantic-search.md): how it works, and why questions and passages need the same embedding model
13. [Gotchas in embeddings and RAG](13-embedding-and-rag-gotchas.md): mistakes that raise no error, with measurements and tests
14. [How embeddings capture meaning and context](14-how-embeddings-capture-meaning.md): how the same word gets another vector in another sentence
15. [Chunking in depth](15-chunking-in-depth.md): eight ways to split, measurements, and what suits which document
16. [Ranking in depth: keyword, semantic, hybrid, reranking](16-ranking-in-depth.md): BM25, fusion and rerankers, with numbers
17. [Understanding the question](17-understanding-the-question.md): follow-ups, filters, routing, and when rewriting hurts
18. [From passages to an answer](18-from-passages-to-an-answer.md): choosing, arranging, instructing and checking
19. [A RAG system from start to finish](19-rag-from-start-to-finish.md): one question through every step, with code that runs

### Which one do I need?

The lessons are numbered in the order they were written. You can also go by subject:

| Subject | Start | Go deeper |
| --- | --- | --- |
| **The whole system** | [Basics](../06-using-llms/03-rag.md) | [From start to finish](19-rag-from-start-to-finish.md) |
| **Documents** | [Preparing documents](01-preparing-documents.md) | [Chunking in depth](15-chunking-in-depth.md), [Keeping the index fresh](11-keeping-the-index-fresh.md) |
| **Embeddings** | [Semantic search](12-semantic-search.md) | [How they capture meaning](14-how-embeddings-capture-meaning.md), [Gotchas](13-embedding-and-rag-gotchas.md) |
| **Finding** | [Finding the right passages](02-finding-the-right-passages.md) | [Ranking in depth](16-ranking-in-depth.md), [pgvector](10-rag-with-pgvector.md) |
| **The question** | [Understanding the question](17-understanding-the-question.md) | [Agentic RAG](09-agentic-rag-in-depth.md) |
| **The answer** | [From passages to an answer](18-from-passages-to-an-answer.md) | [Running and fixing RAG](06-running-and-fixing-rag.md) |
| **Measuring** | [RAG metrics](04-rag-metrics.md) | [Ragas](05-ragas-hands-on.md) |
| **Connections** | [Advanced patterns](03-advanced-patterns.md) | [Knowledge graphs](07-knowledge-graphs.md), [Building one](08-building-a-knowledge-graph.md) |

## Is RAG still needed, now that models read so much?

Yes, though the bar has moved. Many models now accept around a million tokens, so small collections can go straight into the prompt. RAG still wins when you have more than fits, when the cost of sending everything each time adds up, when documents change often, when different users may see different things, or when you need to cite sources. See [advanced patterns](03-advanced-patterns.md).

## Check yourself

<details><summary>Retrieval found the right passage, and the answer is still wrong. Which metric shows that?</summary>

Faithfulness, or correctness of the answer. Retrieval metrics such as recall would look fine.
</details>

<details><summary>Why combine keyword and semantic search?</summary>

They fail on different questions. Keyword search finds exact codes and names. Semantic search finds the same idea in different words.
</details>

<details><summary>Can an answer be perfectly faithful and still wrong?</summary>

Yes. If the retrieved document is out of date, the model can repeat it faithfully. Faithfulness checks against the source, not against the world.
</details>

<details><summary>What does a reranker do?</summary>

It rereads the first results, each one together with the question, and puts the best on top. It's more accurate than the first search and too slow to run on everything.
</details>

<details><summary>You switch the embedding model in the app, but not in the index. What happens?</summary>

No error. Questions and passages now live on different maps, so search returns wrong passages, or quietly worse ones. Embed all passages again into a second index, and switch both together.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
