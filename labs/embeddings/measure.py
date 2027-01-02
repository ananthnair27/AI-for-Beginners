"""What goes wrong with embeddings, measured with real models on this repository's interview questions.

For every question, the right passage is its own answer. Run: python measure.py
See labs/README.md for the files it needs. Nothing is sent anywhere.
"""
import math
import re
from collections import Counter
from pathlib import Path

import numpy as np
import onnxruntime
from tokenizers import Tokenizer

HERE = Path(__file__).parent
# folder: (model file, longest text in tokens, how the token vectors become one)
MODELS = {"minilm": ("onnx/model.onnx", 256, "mean"), "bge": ("onnx/model.onnx", 512, "first"),
          "e5": ("onnx/model_quantized.onnx", 512, "mean")}
BGE_QUESTION = "Represent this sentence for searching relevant passages: "
loaded = {}


def embed(model, texts):
    """One vector of length 1 for each text."""
    file, longest, pooling = MODELS[model]
    if model not in loaded:
        tokenizer = Tokenizer.from_file(str(HERE / "models" / model / "tokenizer.json"))
        tokenizer.no_padding()
        tokenizer.enable_truncation(longest)          # what is longer is cut off, without a word
        loaded[model] = tokenizer, onnxruntime.InferenceSession(str(HERE / "models" / model / file))
    tokenizer, session = loaded[model]
    wanted = {i.name for i in session.get_inputs()}
    vectors = []
    for text in texts:
        ids = np.array([tokenizer.encode(text).ids])
        inputs = {"input_ids": ids, "attention_mask": np.ones_like(ids), "token_type_ids": np.zeros_like(ids)}
        tokens = session.run(None, {k: v for k, v in inputs.items() if k in wanted})[0][0]
        vector = tokens[0] if pooling == "first" else tokens.mean(0)
        vectors.append(vector / np.linalg.norm(vector))
    return np.array(vectors)


def load():
    pairs = []
    for file in sorted(HERE.parents[1].glob("[0-9]*/interview-questions.md")):
        for q, a in re.findall(r"<details><summary>(.+?)</summary>\s+(.+?)\n\n\*Read more", file.read_text(), re.S):
            pairs.append((q, re.sub(r"\*|\[([^]]*)\]\([^)]*\)", lambda m: m[1] or "", a)))
    return [q for q, _ in pairs], [a for _, a in pairs]


def by_words(questions, passages):
    """Scores of ordinary keyword search (BM25)."""
    texts = [Counter(re.findall(r"[a-z0-9]+", p.lower())) for p in passages]
    has, usual = Counter(w for t in texts for w in t), sum(sum(t.values()) for t in texts) / len(texts)

    def score(question, text):
        size = 1.2 * (0.25 + 0.75 * sum(text.values()) / usual)
        return sum(math.log(1 + (len(texts) - has[w] + 0.5) / (has[w] + 0.5)) * text[w] * 2.2 / (text[w] + size)
                   for w in re.findall(r"[a-z0-9]+", question.lower()) if w in text)
    return np.array([[score(q, t) for t in texts] for q in questions])


def places(scores):
    return (-scores).argsort(1).argsort(1) + 1


def found(questions, passages, only=slice(None)):
    return rate(questions @ passages.T, only)


def rate(scores, only=slice(None)):
    """How often the right passage is first, and among the first five, in percent."""
    place = (scores > np.diag(scores)[:, None]).sum(1)[only]
    return f"first {100 * (place < 1).mean():3.0f}%   in the first five {100 * (place < 5).mean():3.0f}%"


if __name__ == "__main__":
    questions, answers = load()
    n = len(questions)
    print(f"{n} questions, {n} passages\n\n1. Questions and passages from different models (all have 384 dimensions)")
    Q = {m: embed(m, questions) for m in MODELS}
    A = {m: embed(m, answers) for m in MODELS}
    for a in MODELS:
        for b in MODELS:
            print(f"  questions {a:<7} passages {b:<7} {found(Q[a], A[b])}")

    print("\n2. An index that is only half moved from minilm to e5. Questions: minilm")
    half = A["minilm"].copy()
    half[::2] = A["e5"][::2]
    print(f"  passages not yet moved   {found(Q['minilm'], half, slice(1, None, 2))}")
    print(f"  passages already moved   {found(Q['minilm'], half, slice(0, None, 2))}")

    print("\n3. Instructions in front of the text")
    query, passage = (embed("e5", [f"{kind}: {t}" for t in texts])
                      for kind, texts in (("query", questions), ("passage", answers)))
    print(f"  e5 as its makers say     {found(query, passage)}")
    print(f"  e5 without               {found(Q['e5'], A['e5'])}")
    print("  e5 the wrong way around  " + found(embed("e5", ["passage: " + q for q in questions]),
                                                embed("e5", ["query: " + a for a in answers])))
    print(f"  bge with for questions   {found(embed('bge', [BGE_QUESTION + q for q in questions]), A['bge'])}")
    print(f"  bge without              {found(Q['bge'], A['bge'])}")

    print("\n4. The same number means something else in each model")
    for m in MODELS:
        scores = Q[m] @ A[m].T
        right, wrong = np.diag(scores), scores[~np.eye(n, dtype=bool)]
        print(f"  {m:<7} right pairs on average {right.mean():.2f}, wrong pairs {wrong.mean():.2f}. "
              f"Above 0.5: {100 * (right > .5).mean():.0f}% of right, {100 * (wrong > .5).mean():.0f}% of wrong")

    print("\n5. One fact at the end of a longer and longer passage (minilm reads 256 tokens)")
    filler = ("Our company was founded in 1987 by two sisters in a small workshop near the harbor. Since then the "
              "team has grown, and today people in eleven countries work on new furniture. We care about wood from "
              "managed forests, about fair pay, and about design that lasts. ")
    fact = "Returns are possible within 30 days."
    question = embed("minilm", ["How many days do I have to return something?"])[0]
    for times in (0, 1, 2, 4, 5, 7):
        first, last = embed("minilm", [fact + " " + filler * times, filler * times + fact]) @ question
        print(f"  {len((filler * times + fact).split()):>3} words: fact first {first:.2f}, fact last {last:.2f}")

    print("\n6. A passage that doesn't say what it's about")
    question = embed("minilm", ["How long is the battery life of the Aero 5 headphones?"])[0]
    for text in ("It lasts for up to 30 hours, and charges in 90 minutes.",
                 "Aero 5 headphones, battery: It lasts for up to 30 hours, and charges in 90 minutes.",
                 "Aero 3 headphones, battery: It lasts for up to 22 hours, and charges in 90 minutes."):
        print(f"  {embed('minilm', [text])[0] @ question:.2f}  {text}")

    print("\n7. Markup left in the passages")
    messy = [f'<p class="text-body mb-4"><span>{a}</span></p>' for a in answers]
    print(f"  clean  {found(Q['minilm'], A['minilm'])}\n  markup {found(Q['minilm'], embed('minilm', messy))}")

    print("\n8. Keyword, semantic, and both (reciprocal rank fusion)")
    words, meaning = by_words(questions, answers), Q["minilm"] @ A["minilm"].T
    print(f"  keyword           {rate(words)}\n  semantic          {rate(meaning)}")
    for weight in (1, 0.2):
        both = weight / (60 + places(words)) + 1 / (60 + places(meaning))
        print(f"  both, keyword x {weight:<3} {rate(both)}")
