# Interview questions: RAG in depth

RAG is a favorite, because it tests search, LLMs, evaluation and engineering at once.

Say your answer out loud before you open each one. These are short model answers, so add an example of your own.

## Basics

<details><summary>Describe a RAG system from start to finish.</summary>

Ahead of time: parse the documents, split them into chunks, embed them, and index them with their source and access rights. For each question: search, rerank, put the best passages in the prompt, and answer with citations. Around it: evaluation, monitoring, and keeping the index fresh.

*Read more:* [Preparing documents](01-preparing-documents.md)
</details>

<details><summary>How do you choose a chunk size?</summary>

Too small loses the context, and too large buries the answer and adds cost. Start by splitting along the document's own structure, such as headings, then test a few sizes against real questions. There's no universal best number.

*Read more:* [Preparing documents](01-preparing-documents.md)
</details>

<details><summary>What is hybrid search, and why use it?</summary>

Keyword search and semantic search together, often merged with reciprocal rank fusion. Keywords catch exact codes and names. Semantic search catches different wording. Each covers the other's blind spot.

*Read more:* [Finding the right passages](02-finding-the-right-passages.md)
</details>

<details><summary>When is pgvector enough, and when do you need a dedicated vector database?</summary>

pgvector fits when you already run PostgreSQL, have up to some millions of passages, and want permissions and data in one query. Look further when the index no longer fits into memory at a fair price, when searches disturb the main database, or when you need very many searches per second.

*Read more:* [RAG with pgvector](10-rag-with-pgvector.md)
</details>

<details><summary>How often should documents be embedded again?</summary>

When their text changes, and not by the calendar, because the same text and model always give the same vector. Everything is embedded again only when the model, the splitting or the preparation changes. Permissions and deletions need no new vectors, but must work at once. A nightly comparison catches lost events.

*Read more:* [Keeping the index fresh](11-keeping-the-index-fresh.md)
</details>

<details><summary>Why must the question be embedded with the same model as the passages?</summary>

Each model learns its own map. The same place on two maps means something different, so distances between them say nothing. Nothing crashes, especially if both have the same number of dimensions. The rest of the recipe must fit too: version, dimensions, instructions for question and passage, and text cleaning. The exception is a model family that its maker built to share one space.

*Read more:* [Semantic search](12-semantic-search.md)
</details>

<details><summary>What is the difference between a semantic layer and semantic search?</summary>

A semantic layer defines what numbers in tables mean, and answers with exact calculations. Semantic search finds texts with a similar meaning, and answers with the nearest passages. "Revenue in May" needs the first, and "what is our refund policy" needs the second. A router can send each question to the right one.

*Read more:* [Semantic search](12-semantic-search.md)
</details>

<details><summary>How does an embedding model know which meaning of "bank" is meant?</summary>

Each token starts with the same vector everywhere. Then attention lets it take over something from the words around it, layer by layer, so the bank by the river moves away from the bank with the loan. At the end, all tokens are pooled into one vector. A single word without a sentence has no neighbors, and so stays vague.

*Read more:* [How embeddings capture meaning and context](14-how-embeddings-capture-meaning.md)
</details>

<details><summary>A user asks "And for interns?" Why does your RAG find nothing, and what do you do?</summary>

The search sees only these three words. Let a small model rewrite the message into a complete question, with the last few turns as context, and without changing codes or adding facts. Log the rewritten version, and search with the original too, in case the rewrite is wrong.

*Read more:* [Understanding the question](17-understanding-the-question.md)
</details>

## Going deeper

<details><summary>What does a reranker do that embedding search doesn't?</summary>

Embedding search encodes the question and each passage *separately*, which is fast. A reranker reads them *together*, which is slower and more accurate. So you search widely first, then rerank perhaps the top 50 to 150.

*Read more:* [Finding the right passages](02-finding-the-right-passages.md)
</details>

<details><summary>How do you evaluate a RAG system?</summary>

Measure finding and answering separately. For retrieval, use recall@k, precision@k and MRR. For the answer, use faithfulness, relevance and correctness. Add questions your documents can't answer, and check that it declines. The pattern of scores tells you which part to fix.

*Read more:* [RAG metrics](04-rag-metrics.md)
</details>

<details><summary>What is the difference between faithfulness and correctness?</summary>

Faithful means supported by the retrieved passages. Correct means true. If the passage is out of date, a faithful answer is wrong. If the model answers from memory, a correct answer can be unfaithful.

*Read more:* [RAG metrics](04-rag-metrics.md)
</details>

<details><summary>When would you use agentic RAG or GraphRAG?</summary>

Agentic RAG when a question needs several searches that depend on each other. GraphRAG when answers depend on connections between people, things and events, or on themes across a whole collection. Both cost more, so first show that plain RAG fails.

*Read more:* [Advanced patterns](03-advanced-patterns.md)
</details>

<details><summary>What is Ragas, and what does it need from you?</summary>

An open-source library that scores RAG systems and agents, mostly by asking an LLM to judge. You give it the question, the retrieved passages and the answer, plus a reference answer for some metrics. Faithfulness needs no reference. Context recall does.

*Read more:* [Ragas, hands on](05-ragas-hands-on.md)
</details>

<details><summary>Your Ragas faithfulness score is 0.80. What does that mean?</summary>

About four of every five claims in the answers are supported by the retrieved passages, according to the judge. It doesn't say that the passages were right or that the question was answered. Read the failing rows, and check the judge against people before you trust the number.

*Read more:* [Ragas, hands on](05-ragas-hands-on.md)
</details>

<details><summary>Knowledge graph or vector search?</summary>

Vector search finds passages that look like the question, and is cheaper and better for single facts. A graph finds answers that are a path through several facts. In practice, combine them: search finds the start, and the graph follows the connections.

*Read more:* [Knowledge graphs](07-knowledge-graphs.md)
</details>

<details><summary>What is the hardest part of building a knowledge graph?</summary>

Entity resolution: deciding which names mean the same thing. Too little, and paths break. Too much, and two people become one. Use known numbers first, then similar spelling and neighbors, and a person for unclear pairs. Keep a record, so that merges can be undone.

*Read more:* [Building a knowledge graph](08-building-a-knowledge-graph.md)
</details>

<details><summary>What does agentic RAG decide that basic RAG doesn't?</summary>

Whether to search at all, where, with which words, whether the results are useful, and whether they're enough. That helps when one search depends on the last. It costs more tokens and time, and a fixed pipeline with a good reranker is often better at picking passages.

*Read more:* [Agentic RAG in depth](09-agentic-rag-in-depth.md)
</details>

<details><summary>A vector search with a filter returns 2 results instead of 10. Why?</summary>

The index finds the nearest candidates first, and the filter removes most of them afterwards. For a small customer, use an ordinary index on the customer and compare all its rows. Otherwise use iterative scan, a partial index, or partitions. In pgvector before 1.0, iterative scan is off by default.

*Read more:* [RAG with pgvector](10-rag-with-pgvector.md)
</details>

<details><summary>How do you change the embedding model without downtime?</summary>

Create a second table or index, and write changes to both. Fill in old passages in small portions, build the index, and compare both with test questions. Then switch the table and the model for questions in one step, and keep the old one for a few days. Never mix vectors of two models.

*Read more:* [Keeping the index fresh](11-keeping-the-index-fresh.md)
</details>

<details><summary>A colleague copied "similarity above 0.8 is a match" from a blog. What do you say?</summary>

Every model has its own scale. With one model, 0.5 is a strong match, and with another, even unrelated texts score 0.8. So take questions with known answers, and some without any, score them with your own model, and choose the limit from that. Do it again when the model changes.

*Read more:* [Gotchas in embeddings and RAG](13-embedding-and-rag-gotchas.md)
</details>

<details><summary>Explain BM25 and why it is still used.</summary>

For each word of the question, it multiplies how rare the word is by how often it appears in the passage, with less and less gain for repeats, and a correction for long passages. It's quick, needs no model, and is strong on names and codes. It doesn't know other words for the same thing, so it's combined with semantic search.

*Read more:* [Ranking in depth: keyword, semantic, hybrid, reranking](16-ranking-in-depth.md)
</details>

<details><summary>When does a reranker not help?</summary>

When the right passage isn't among the candidates, because it only sorts what the search found. Also when the first place is already right, when there's no time for it, or when it was trained on very different text. So first measure whether the right passage is in the top 50.

*Read more:* [Ranking in depth: keyword, semantic, hybrid, reranking](16-ranking-in-depth.md)
</details>

<details><summary>How would you find the best way to split your documents?</summary>

Collect 50 questions, and mark the sentence that answers each. Try a few sizes, and splitting at headings with the title in front. Compare how often that sentence reaches the model, with the same number of words each time, since large chunks win unfairly otherwise. Then read the worst ten chunks.

*Read more:* [Chunking in depth](15-chunking-in-depth.md)
</details>

## Scenarios

<details><summary>Users say the assistant gives wrong answers. How do you debug it?</summary>

Take real failures and trace each one backward. Is the information in the documents? Was it parsed and chunked properly? Was it found? Did it survive reranking? Did the model ignore it? Fix the first broken step. **A strong answer** doesn't start by changing the model.

*Read more:* [Running and fixing RAG](06-running-and-fixing-rag.md)
</details>

<details><summary>Different employees may see different documents. How do you handle that?</summary>

Store access rights with every chunk and filter *during the search*, using the signed-in user's identity. Never rely on the prompt to keep secrets, because anything in the context can come out. Update the index when rights change, and test with users who should be refused.

*Read more:* [Running and fixing RAG](06-running-and-fixing-rag.md)
</details>

<details><summary>Answers take nine seconds. How do you speed it up?</summary>

Measure each step first. Then, depending on what's slow: stream the answer, pass fewer chunks, rerank fewer candidates, run searches in parallel, use a smaller model, or cache repeated questions. Check quality after each change.

*Read more:* [Running and fixing RAG](06-running-and-fixing-rag.md)
</details>

<details><summary>Your manager wants GraphRAG for the help center. What do you say?</summary>

Ask for 30 real questions, and test ordinary RAG on them. Help center questions are usually answered by one page, so a graph adds cost and may be worse. Offer better search, and filters by product. If many failures need facts joined from several places, try a small graph on those.

*Read more:* [Knowledge graphs](07-knowledge-graphs.md)
</details>

<details><summary>Your agentic RAG gives a well-sourced answer about a project that doesn't exist. What happened?</summary>

Search always returns the closest passage, here one about another project. Nobody checked that it was about the same thing, and every later step was built on it. Grade each passage, allow an empty result, and add questions without an answer to the test set.

*Read more:* [Agentic RAG in depth](09-agentic-rag-in-depth.md)
</details>

<details><summary>Since last week's release, RAG answers are poor, but there are no errors. Where do you look?</summary>

At what silently changed: the embedding model or its version in the question path, its instruction, the number of dimensions, text cleaning, or an index that is only half rebuilt. Count passages by model in the index. Embed one known passage again and compare it with the stored vector: it should be nearly identical. Then run the fixed test questions, and roll back to the release that passes.

*Read more:* [Gotchas in embeddings and RAG](13-embedding-and-rag-gotchas.md)
</details>

<details><summary>Two retrieved documents contradict each other. What should the system do?</summary>

Best of all, never let it happen: one valid version, filtered by date. If it does, each passage carries its source and date in the prompt, and the instructions say to name the contradiction and prefer the newer one. Test it with planted contradictions, and report them to the owners of the documents, because that's where the fault is.

*Read more:* [From passages to an answer](18-from-passages-to-an-answer.md)
</details>

<details><summary>How do you stop invented citations and figures?</summary>

With code first: the cited source must be among the passages, the quote must occur in it, and every number in the sentence must be there too. Then a small model can check whether each statement is supported. If a check fails, try once more, and then say honestly that it couldn't be confirmed.

*Read more:* [From passages to an answer](18-from-passages-to-an-answer.md)
</details>

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
