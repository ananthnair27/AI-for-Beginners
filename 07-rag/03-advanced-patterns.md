# Advanced patterns

> **In one line:** When basic RAG fails for a reason you can name, there's usually a pattern for it, and each one costs something.

## The patterns

| Pattern | Solves | Costs |
| --- | --- | --- |
| **Agentic RAG** | Questions where the next search depends on the last result | More time, more tokens, less predictable |
| **Corrective RAG** | Searches that return rubbish | An extra check |
| **GraphRAG** | Questions about connections, or about the whole collection | Building and updating a graph |
| **Multimodal RAG** | Answers in charts, diagrams and photos | Bigger indexes, slower |
| **Structured RAG** | Answers in tables and databases | Generated queries need checking |
| **Long context** | Small collections | Paying to read everything |

## Agentic RAG

In basic RAG, the system searches once and hopes. In agentic RAG, search is a **tool**, and the model decides when to use it, what to ask, and whether the results are good enough. It's [the agent loop](../08-agentic-ai/01-the-agent-loop.md) with a search tool.

> "Is the laptop our sales team uses still under warranty?"
>
> 1. Search: which laptop does sales use? *Model Z14.*
> 2. Search: Z14 warranty. *Three years from purchase.*
> 3. Search: purchase date. *March 2025.*
> 4. Answer: yes, until March 2028.

No single search could have found that, because step 2 needed the answer from step 1. This is called a **multi-hop** question.

Research assistants that read dozens of sources and write a report, often called **deep research**, are this idea taken further.

Set a limit on the number of searches. And fix your basic search first, because an agent using a poor search tool just fails more slowly.

How to build it, what it costs, and when it makes things worse: [Agentic RAG in depth](09-agentic-rag-in-depth.md).

## Corrective RAG

Add a check after retrieval: *do these passages actually help?* If not, rewrite the question, try another source, or admit that you don't know. It's a small addition with a big effect on trust.

```mermaid
graph LR
    A["Question"] --> B["Search"]
    B --> C{"Are the results good enough?"}
    C -->|Yes| D["Answer"]
    C -->|"Unclear"| E["Rewrite the question"]
    E --> B
    C -->|"No, after a few tries"| F["Another source, or say I don't know"]
```

## GraphRAG

Search finds passages that look like the question. Some questions don't look like any passage:

- "Which suppliers are linked to both delayed projects?"
- "What are the main themes in these 5,000 customer letters?"

GraphRAG uses an LLM to pull out people, companies and events, and the links between them, and stores them as a **knowledge graph**. Then it can follow connections, or summarize clusters.

It takes effort to build and to keep up to date, and extraction makes mistakes. Worth it when relationships *are* the question. [Microsoft's GraphRAG](https://github.com/microsoft/graphrag) is the best-known open source version, though it no longer gets new features. [Knowledge graphs](07-knowledge-graphs.md) has the numbers, and when it's overkill.

## Multimodal RAG

A lot of knowledge sits in charts, drawings and slides. Two approaches:

- **Describe, then search:** a vision model writes a description of each image, and you index the text. Simple.
- **Search the page image directly:** embed a picture of the whole page, so the layout is kept. [ColPali](https://arxiv.org/abs/2407.01449) made this approach popular. It avoids parsing, and needs more storage.

## Structured RAG

"What was our revenue in May?" shouldn't be answered from a paragraph. Let the model write SQL against a clean table, run it, and explain the result. This is **text-to-SQL**.

- Give it read-only access, a time limit and a row limit.
- Describe tables and columns well, ideally through a [semantic layer](../03-data-engineering/14-semantic-layer.md).
- Show the query, so that someone can check it.

A **router** can send each question to the right place: documents, database, or the web.

## Long context instead of RAG

If everything fits in the prompt, you may not need RAG at all. Anthropic's rule of thumb is to [consider skipping it below about 200,000 tokens](https://www.anthropic.com/engineering/contextual-retrieval), roughly 500 pages. Prompt caching makes repeated use cheaper. This is sometimes called **cache-augmented generation (CAG)**.

| | Long context | RAG |
| --- | --- | --- |
| **Setup** | None | A pipeline |
| **Can it miss something?** | Less likely, though models overlook details in long text | Yes, if retrieval fails |
| **Cost per question** | High, lower with caching | Low |
| **Per-user permissions** | Hard | Natural |
| **Limit** | The context window | Practically none |

They combine well: use RAG to choose whole documents, and long context to read them fully.

## RAG and memory

An agent's [long-term memory](../08-agentic-ai/03-memory-and-context.md) uses the same machinery, searching past notes instead of documents. The difference is that the agent also *writes* to it, so you need rules about what to save, update and forget.

## Key points

- Name the failure first, then choose the pattern.
- Agentic RAG is for questions that need several dependent steps.
- For small collections, try no RAG at all.

---

**Next:** [RAG metrics](04-rag-metrics.md) · [Section overview](README.md) · [Home](../README.md)
