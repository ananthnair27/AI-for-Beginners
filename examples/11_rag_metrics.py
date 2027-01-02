"""Scoring retrieval: keyword search, semantic search, and the two combined.

Each search returns passages in order for four questions. We know which
passages really answer each question, so we can score the results. The
rankings are made up, and the scoring is exactly what real systems use.

Run: python examples/11_rag_metrics.py
"""
import math

# question: (passages that answer it, keyword ranking, semantic ranking)
QUESTIONS = {
    "error code XJ-4410":        ({"a"},      ["a", "b", "c", "d", "e"], ["c", "d", "a", "e", "b"]),
    "can I get my money back":   ({"f"},      ["g", "h", "i", "f", "j"], ["f", "g", "i", "h", "j"]),
    "holiday rules for interns": ({"k", "l"}, ["k", "m", "n", "l", "o"], ["l", "k", "n", "m", "o"]),
    "laptop will not charge":    ({"p"},      ["q", "p", "r", "s", "t"], ["q", "r", "p", "t", "s"]),
}


def recall_at(k, relevant, ranking):
    return len(relevant & set(ranking[:k])) / len(relevant)


def precision_at(k, relevant, ranking):
    return len(relevant & set(ranking[:k])) / k


def reciprocal_rank(relevant, ranking):
    return next((1 / i for i, p in enumerate(ranking, 1) if p in relevant), 0.0)


def ndcg_at(k, relevant, ranking):
    """Credit for each good passage, less the further down it appears."""
    gain = sum(1 / math.log2(i + 1) for i, p in enumerate(ranking[:k], 1) if p in relevant)
    best = sum(1 / math.log2(i + 1) for i in range(1, min(k, len(relevant)) + 1))
    return gain / best


def fuse(*rankings, k=60):
    """Reciprocal rank fusion: reward passages that rank well in either list."""
    scores = {}
    for ranking in rankings:
        for i, passage in enumerate(ranking, 1):
            scores[passage] = scores.get(passage, 0) + 1 / (k + i)
    return sorted(scores, key=lambda p: (-scores[p], p))


def average(metric, rankings):
    return sum(metric(rel, r) for (rel, _, _), r in zip(QUESTIONS.values(), rankings)) / len(QUESTIONS)


if __name__ == "__main__":
    systems = {
        "keyword": [kw for _, kw, _ in QUESTIONS.values()],
        "semantic": [me for _, _, me in QUESTIONS.values()],
        "hybrid":  [fuse(kw, me) for _, kw, me in QUESTIONS.values()],
    }
    print(f"{'':<9}{'recall@2':>9}{'precision@2':>13}{'MRR':>7}{'nDCG@2':>8}")
    for name, rankings in systems.items():
        print(f"{name:<9}"
              f"{average(lambda rel, r: recall_at(2, rel, r), rankings):>9.2f}"
              f"{average(lambda rel, r: precision_at(2, rel, r), rankings):>13.2f}"
              f"{average(reciprocal_rank, rankings):>7.2f}"
              f"{average(lambda rel, r: ndcg_at(2, rel, r), rankings):>8.2f}")
