# Preparing documents

> **In one line:** Most RAG quality is decided before anyone asks a question, by how well you read, split and label your documents.

## An analogy: a cookbook cut into cards

You're cutting up a cookbook so that a friend can find recipes quickly. Cut every five lines, and one card says "add it and stir for 10 minutes" with no hint of what "it" is. Cut by recipe, write the title on each card, and every card makes sense by itself.

**A good chunk can be understood alone.** That's the whole lesson in one sentence.

```mermaid
graph LR
    A["Parse"] --> B["Clean"] --> C["Chunk"] --> D["Add context and labels"] --> E["Embed"] --> F["Index"]
```

## 1. Parse

Turn files into text without losing structure. This is where many systems quietly fail:

- PDFs with two columns get read straight across both.
- Tables collapse into a row of loose numbers.
- Scanned pages contain no text at all, and need **OCR** (optical character recognition).
- Headers and footers get mixed into sentences.

Options range from simple libraries to layout-aware parsers such as [Docling](https://github.com/docling-project/docling) and [Unstructured](https://github.com/Unstructured-IO/unstructured), and to vision models that look at the page as an image. Before going further, **open 20 parsed documents and read them.** No later step can repair text that was scrambled here.

## 2. Clean

Remove repeated menus and footers, duplicates, and old versions. If three versions of a policy are in the index, the model may pick any of them.

## 3. Chunk

| Method | How it splits | Good for |
| --- | --- | --- |
| **Fixed size** | Every N tokens, with some overlap | A quick baseline |
| **Recursive** | At paragraphs first, then sentences, until it fits | A solid default |
| **Structure-aware** | At headings, sections, functions | Manuals, code, Markdown |
| **Semantic** | Where the topic changes, judged by embeddings | Long text without headings. Costs more, and isn't always better |
| **Parent and child** | Search small pieces, hand over the larger section around them | When small chunks match well but lack context |

Typical starting point: 300 to 500 tokens, with 10 to 15% overlap. Then test, because the best size depends on your documents and questions. [Chunking in depth](15-chunking-in-depth.md) compares eight ways, with measurements.

Keep tables whole, and repeat the header row if you have to split one.

## 4. Add context and labels

A chunk that says "revenue grew 3% over the previous quarter" is useless without knowing which company and which quarter.

**Contextual retrieval** fixes this by having an LLM write a sentence or two that situates each chunk, and adding it before indexing. In [Anthropic's tests](https://www.anthropic.com/engineering/contextual-retrieval), doing this for both embeddings and keyword search cut failed retrievals by 49%, and by 67% with reranking added. Your results will differ, so measure.

Also store **metadata** with each chunk: source, title, section, date, version, language, and **who may see it**. You'll need it for filtering, citing and deleting.

## 5. Embed

An **embedding model** turns each chunk into [a point on the map of meaning](../05-generative-ai-and-llms/01-tokens-and-embeddings.md). When choosing one:

- Test on your own questions. Public rankings such as [MTEB](https://huggingface.co/spaces/mteb/leaderboard) help with a shortlist.
- Check languages, the maximum length, and whether you can run it yourself.
- More dimensions means more storage and slower search. Some models let you shorten the vectors and lose only a little.
- **Use the same model for documents and questions.** Mixing two gives no error, only wrong or quietly worse results. [Semantic search](12-semantic-search.md#the-golden-rule-one-model-for-both-sides) shows it, measured. If you change the model, you must embed everything again.

## 6. Index

Comparing a question with ten million vectors one by one is slow. An **approximate nearest neighbor (ANN)** index finds *almost* the best matches, far faster.

- **HNSW** links vectors like a road network: take the highway to the right region, then local streets. Fast and accurate, and hungry for memory.
- **IVF** groups vectors into neighborhoods and searches only the nearest ones. Lighter.
- **Quantization** compresses the vectors to save memory.

| Where to keep them | Examples | Choose when |
| --- | --- | --- |
| **In a database you already have** | PostgreSQL with [pgvector](https://github.com/pgvector/pgvector), Elasticsearch, OpenSearch | Up to millions of vectors. The usual place to start |
| **A dedicated vector database** | [Qdrant](https://github.com/qdrant/qdrant), [Milvus](https://github.com/milvus-io/milvus), [Weaviate](https://github.com/weaviate/weaviate), Pinecone | Very large scale, or special features |
| **Inside your data platform** | Snowflake, Databricks, BigQuery | Your data and permissions are there already |
| **In your program** | [FAISS](https://github.com/facebookresearch/faiss), [Chroma](https://github.com/chroma-core/chroma), [LanceDB](https://github.com/lancedb/lancedb) | Experiments and small apps |

## 7. Keep it current

An index is a copy, and copies go stale. Treat it as a [data pipeline](../03-data-engineering/03-etl-and-elt.md): detect changed files, update only those, **remove deleted ones**, and track how old the index is. [Keeping the index fresh](11-keeping-the-index-fresh.md) says how often to embed again. To build it all in PostgreSQL, see [RAG with pgvector](10-rag-with-pgvector.md).

## Key points

- Read your parsed documents with your own eyes.
- Each chunk should make sense alone and know where it came from.
- Plan for updates and deletions from the start.

---

**Next:** [Finding the right passages](02-finding-the-right-passages.md) · [Section overview](README.md) · [Home](../README.md)
