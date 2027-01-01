"""Self-attention on one sentence, with numbers small enough to follow.

Sentence: "the river bank flooded". The word "bank" is ambiguous. Attention
lets it look at its neighbors and pull in meaning from "river".

Each vector has two made-up dimensions: [water, money]. To keep it readable,
each word uses the same vector as its query, key and value. A real
transformer learns three separate projections for those.

Run: python examples/05_self_attention.py
"""
import math

VECTORS = {
    "the":     [0.0, 0.0],
    "river":   [3.0, 0.0],
    "bank":    [1.0, 1.0],   # half water, half money: ambiguous
    "flooded": [2.0, 0.0],
}


def softmax(scores):
    exps = [math.exp(s) for s in scores]
    return [e / sum(exps) for e in exps]


def attend(word, vectors):
    query = vectors[word]
    scale = math.sqrt(len(query))
    scores = [sum(q * k for q, k in zip(query, key)) / scale for key in vectors.values()]
    weights = softmax(scores)
    mixed = [sum(w * v[d] for w, v in zip(weights, vectors.values()))
             for d in range(len(query))]
    return dict(zip(vectors, weights)), mixed


if __name__ == "__main__":
    weights, mixed = attend("bank", VECTORS)
    print("how much 'bank' attends to each word:")
    for word, weight in weights.items():
        print(f"  {word:<8} {weight:.2f}  {'#' * round(weight * 40)}")
    print(f"'bank' before: water {VECTORS['bank'][0]:.2f}, money {VECTORS['bank'][1]:.2f}")
    print(f"'bank' after:  water {mixed[0]:.2f}, money {mixed[1]:.2f}")
