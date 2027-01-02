"""Which way of splitting and ranking finds the right lesson? Measured on this repository.

The passages are the lessons of this repository. The questions are its interview questions, and the
right answer is the lesson that each one links to under "Read more". Takes some minutes on a laptop.

Run: python splitting_and_ranking.py
"""
import os
import re
import time

import numpy as np
import onnxruntime
from tokenizers import Tokenizer

from measure import HERE, by_words, embed, places

ROOT = HERE.parents[1]
LESSONS = {str(p.relative_to(ROOT)): p.read_text() for p in sorted(ROOT.glob("[0-9]*/[0-9]*.md"))}
SMALL_WORDS = set("a an the of for is are how do does i can my what to in and or you your it its with when why "
                  "which would that this be on at as from have has was not".split())


def clean(text):
    text = re.sub(r"```mermaid.*?```", "", text.split("\n---\n")[0], flags=re.S)
    return re.sub(r"[*`>|]|-{3,}", "", re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", text))


def every(size, overlap=0):
    def split(text):
        words = clean(text).split()
        return [" ".join(words[i:i + size]) for i in range(0, max(1, len(words) - overlap), size - overlap)]
    return split


def at_headings(longest=150, title=False):
    def split(text):
        text, passages = clean(text), []
        name = text.split("\n")[0].lstrip("# ")
        for part in re.split(r"\n(?=## )", text):
            heading = part.split("\n")[0].lstrip("# ") if part.startswith("## ") else ""
            words = part.split()
            for i in range(0, len(words), longest):
                front = f"{name}. {heading}. " if title else ""
                passages.append(front + " ".join(words[i:i + longest]))
        return [p for p in passages if len(p.split()) > 5]
    return split


def load_questions():
    questions = []
    for file in sorted(ROOT.glob("[0-9]*/interview-questions.md")):
        for q, links in re.findall(r"<summary>(.+?)</summary>.*?\*Read more:\*(.*?)\n", file.read_text(), re.S):
            lessons = {os.path.relpath(os.path.normpath(file.parent / link.split("#")[0]), ROOT)
                       for link in re.findall(r"\]\(([^)]+)\)", links)} & set(LESSONS)
            if lessons:
                questions.append((q, lessons))
    return questions


def report(label, order, source, passages):
    first = five = enough = 0
    for row, (_, lessons) in zip(order, QUESTIONS):
        right = [source[j] in lessons for j in row]
        first, five = first + right[0], five + any(right[:5])
        words = 0                                     # what fits into a prompt of 1,000 words
        for j, good in zip(row, right):
            words += len(passages[j].split())
            if good or words >= 1000:
                enough += good
                break
    n = len(QUESTIONS)
    print(f"  {label:<36} {len(passages):>5} passages   first {100 * first / n:3.0f}%   "
          f"in the first five {100 * five / n:3.0f}%   within 1,000 words {100 * enough / n:3.0f}%", flush=True)


def best(scores, k=60):
    return (-scores).argsort(1)[:, :k]


if __name__ == "__main__":
    QUESTIONS = load_questions()
    asked = [q for q, _ in QUESTIONS]
    print(f"{len(LESSONS)} lessons, {len(asked)} questions\n\n1. Splitting. Semantic search with minilm")
    question_vectors = embed("minilm", asked)
    ways = [("whole lesson, cut off at 256 tokens", every(10 ** 9)), ("every 400 words", every(400)),
            ("every 200 words", every(200)), ("every 100 words", every(100)),
            ("every 100 words, 20 repeated", every(100, 20)), ("every 50 words", every(50)),
            ("at headings, at most 150 words", at_headings()),
            ("the same, with title and heading", at_headings(title=True))]
    for label, split in ways:
        source, passages = zip(*[(name, p) for name, text in LESSONS.items() for p in split(text)])
        vectors = embed("minilm", passages)
        report(label, best(question_vectors @ vectors.T), source, passages)

    print("\n2. Ranking. Always with the last way of splitting")
    bare = [" ".join(w for w in re.findall(r"[a-z0-9]+", q.lower()) if w not in SMALL_WORDS) for q in asked]
    meaning, words = question_vectors @ vectors.T, by_words(bare, passages)
    both = 1 / (60 + places(meaning)) + 1 / (60 + places(words))
    report("keyword search (BM25)", best(words), source, passages)
    report("semantic search, minilm", best(meaning), source, passages)
    report("semantic search, bge", best(embed("bge", asked) @ embed("bge", passages).T), source, passages)
    report("hybrid: BM25 and minilm", best(both), source, passages)

    folder = HERE / "models" / "reranker"
    tokenizer = Tokenizer.from_file(str(folder / "tokenizer.json"))
    tokenizer.no_padding()
    tokenizer.enable_truncation(512)
    session = onnxruntime.InferenceSession(str(folder / "onnx/model.onnx"))

    def fit(question, passage):
        """The reranker reads question and passage together."""
        e = tokenizer.encode(question, passage)
        return session.run(None, {"input_ids": np.array([e.ids]), "token_type_ids": np.array([e.type_ids]),
                                  "attention_mask": np.array([e.attention_mask])})[0].item()

    for k in (10, 20):
        order, start = best(both), time.time()
        for i, question in enumerate(asked):
            order[i, :k] = sorted(order[i, :k], key=lambda j: -fit(question, passages[j]))
        report(f"hybrid, then rerank the best {k}", order, source, passages)
        print(f"  {'':<36} reranking took {1000 * (time.time() - start) / len(asked):.0f} ms per question")
