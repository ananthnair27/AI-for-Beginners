"""Retrieval-augmented generation, minus the model call.

It finds the passage that best matches a question and builds the prompt you
would send to an LLM. Real systems compare embeddings, which match meaning.
This one compares words (TF-IDF), which needs no model or API key. The last
question shows where word matching falls short.

Run: python examples/06_mini_rag.py
"""
import math
import re
from collections import Counter

PASSAGES = {
    "refunds.md": "Customers can request a refund within 30 days of purchase.",
    "shipping.md": "Standard shipping takes five business days within the country.",
    "warranty.md": "The warranty covers manufacturing defects for two years.",
}
STOPWORDS = {"a", "the", "of", "for", "is", "how", "do", "i", "can", "my", "what", "to", "does", "get"}


def words(text):
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOPWORDS]


def vectorize(text, idf):
    return {w: count * idf.get(w, 0) for w, count in Counter(words(text)).items()}


def cosine(a, b):
    dot = sum(a[w] * b.get(w, 0) for w in a)
    size = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return dot / size if size else 0.0


def retrieve(question):
    """Return (score, source) for the best passage, or None if nothing matches."""
    containing = Counter(w for text in PASSAGES.values() for w in set(words(text)))
    idf = {w: math.log(len(PASSAGES) / c) + 1 for w, c in containing.items()}
    query = vectorize(question, idf)
    score, source = max((cosine(query, vectorize(t, idf)), s) for s, t in PASSAGES.items())
    return (score, source) if score > 0 else None


def build_prompt(question, source):
    return (
        "Answer using only the source below. If it does not contain the answer, say so.\n"
        f"[{source}] {PASSAGES[source]}\n"
        f"Question: {question}"
    )


if __name__ == "__main__":
    for question in ("How do I get a refund?", "How long does shipping take?",
                     "Can I have my money back?"):
        hit = retrieve(question)
        print(f"Q: {question}")
        print(f"   best match: {hit[1]} (score {hit[0]:.2f})" if hit else "   no match found")
    print("\nPrompt sent to the model for the first question:\n")
    print(build_prompt("How do I get a refund?", "refunds.md"))
