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

Keyword search and meaning search together, often merged with reciprocal rank fusion. Keywords catch exact codes and names. Meaning catches different wording. Each covers the other's blind spot.

*Read more:* [Finding the right passages](02-finding-the-right-passages.md)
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

<details><summary>What is Ragas, and what does it measure?</summary>

An open-source library for evaluating RAG and other LLM applications. Well-known metrics are faithfulness, answer relevance, context precision and context recall. Many of them use an LLM as the judge, so they cost money and need checking against human grades. Faithfulness and answer relevance need no reference answer. Context recall does.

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

---

[Section overview](README.md) · [All interview questions](../INTERVIEW-PREP.md) · [Home](../README.md)
