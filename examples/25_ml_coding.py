"""Ten classic ML coding questions, answered in plain Python and tested.

Cover a solution, write your own, and run the file. In an interview you would
often use NumPy, but writing the loops shows that you know what happens inside.

Run: python examples/25_ml_coding.py
"""
import math
import random
from collections import OrderedDict


# 1. Softmax that doesn't overflow
def softmax(scores):
    top = max(scores)                                # e^1000 would overflow
    powers = [math.exp(s - top) for s in scores]
    return [p / sum(powers) for p in powers]


# 2. Masked self-attention. Time: O(n² × d)
def attention(queries, keys, values, causal=True):
    d, output = len(keys[0]), []
    for i, q in enumerate(queries):
        seen = i + 1 if causal else len(keys)        # a word can't look ahead
        weights = softmax([sum(a * b for a, b in zip(q, k)) / math.sqrt(d) for k in keys[:seen]])
        output.append([sum(w * v[j] for w, v in zip(weights, values)) for j in range(len(values[0]))])
    return output


# 3. Logistic regression with gradient descent
def logistic_regression(rows, labels, rate=0.5, steps=2000):
    weights, bias, n = [0.0] * len(rows[0]), 0.0, len(rows)
    for _ in range(steps):
        errors = [1 / (1 + math.exp(-(sum(w * x for w, x in zip(weights, r)) + bias))) - y
                  for r, y in zip(rows, labels)]     # prediction minus truth
        weights = [w - rate * sum(e * r[j] for e, r in zip(errors, rows)) / n
                   for j, w in enumerate(weights)]
        bias -= rate * sum(errors) / n
    return weights, bias


# 4. K-means. Time: O(steps × n × k × d)
def k_means(points, k, seed=0):
    centers = random.Random(seed).sample(points, k)
    while True:
        groups = [[] for _ in centers]
        for p in points:
            groups[min(range(k), key=lambda c: math.dist(p, centers[c]))].append(p)
        new = [tuple(sum(x) / len(g) for x in zip(*g)) if g else centers[i]   # empty group!
               for i, g in enumerate(groups)]
        if new == centers:
            return centers, groups
        centers = new


# 5. Top-p sampling: the tokens that a model may choose from
def top_p(probabilities, p):
    kept, total = {}, 0.0
    for token, prob in sorted(probabilities.items(), key=lambda item: -item[1]):
        kept[token] = prob
        total += prob
        if total >= p:
            break
    return {token: prob / total for token, prob in kept.items()}


# 6. Beam search: keep the best few sentences, not just one
def beam_search(next_words, start, end, width, limit=10):
    beams = [(0.0, [start])]
    for _ in range(limit):
        options = []
        for score, words in beams:
            if words[-1] == end:
                options.append((score, words))
                continue
            for word, prob in next_words(words[-1]).items():
                options.append((score + math.log(prob), words + [word]))  # add logs: no underflow
        beams = sorted(options, reverse=True)[:width]
        if all(words[-1] == end for _, words in beams):
            break
    return beams[0][1]


# 7. AUC from ranks. Time: O(n log n)
def auc(scores, labels):
    order = sorted(range(len(scores)), key=lambda i: scores[i])
    rank_sum, i = 0.0, 0
    while i < len(order):
        j = i
        while j < len(order) and scores[order[j]] == scores[order[i]]:
            j += 1                                   # equal scores share a rank
        rank_sum += sum(labels[order[k]] for k in range(i, j)) * (i + 1 + j) / 2
        i = j
    good = sum(labels)
    return (rank_sum - good * (good + 1) / 2) / (good * (len(labels) - good))


# 8. NDCG: is the best result near the top?
def ndcg(relevance, k):
    def gain(items):
        return sum((2 ** r - 1) / math.log2(i + 2) for i, r in enumerate(items[:k]))
    ideal = gain(sorted(relevance, reverse=True))
    return gain(relevance) / ideal if ideal else 0.0


# 9. Non-maximum suppression: remove boxes around the same object
def nms(boxes, limit=0.5):
    def overlap(a, b):
        width = max(0, min(a[2], b[2]) - max(a[0], b[0]))
        height = max(0, min(a[3], b[3]) - max(a[1], b[1]))
        both = width * height
        return both / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - both)
    kept = []
    for box in sorted(boxes, key=lambda b: -b[4]):   # the surest first
        if all(overlap(box, other) <= limit for other in kept):
            kept.append(box)
    return kept


# 10. LRU cache: forget what hasn't been used for longest. O(1) for both
class LRUCache:
    def __init__(self, size):
        self.size, self.items = size, OrderedDict()

    def get(self, key):
        if key not in self.items:
            return None
        self.items.move_to_end(key)
        return self.items[key]

    def put(self, key, value):
        self.items[key] = value
        self.items.move_to_end(key)
        if len(self.items) > self.size:
            self.items.popitem(last=False)


def close(a, b):
    return abs(a - b) < 1e-9


def main():
    assert close(sum(softmax([1000, 1001])), 1)
    print("1  softmax                 works with huge scores")
    out = attention([[1, 0], [0, 1]], [[1, 0], [0, 1]], [[1, 0], [0, 1]])
    assert out[0] == [1.0, 0.0] and out[1][1] > out[1][0]
    print("2  attention               the first word sees only itself")
    w, b = logistic_regression([[0], [1], [2], [3]], [0, 0, 1, 1])
    assert w[0] * 1 + b < 0 < w[0] * 2 + b
    print("3  logistic regression     the border is between 1 and 2")
    _, groups = k_means([(0, 0), (0, 1), (9, 9), (9, 8)], 2)
    assert sorted(map(len, groups)) == [2, 2]
    print("4  k-means                 two groups of two")
    assert set(top_p({"a": 0.5, "b": 0.3, "c": 0.2}, 0.7)) == {"a", "b"}
    print("5  top-p                   keeps a and b")
    table = {"<s>": {"the": 0.6, "a": 0.4}, "the": {"cat": 0.3, "dog": 0.3, "end": 0.4},
             "a": {"cat": 0.9, "end": 0.1}, "cat": {"end": 1.0}, "dog": {"end": 1.0}}
    assert beam_search(table.get, "<s>", "end", 1) == ["<s>", "the", "end"]
    assert beam_search(table.get, "<s>", "end", 3) == ["<s>", "a", "cat", "end"]
    print("6  beam search             width 3 finds a likelier sentence than width 1")
    assert close(auc([0.1, 0.4, 0.35, 0.8], [0, 0, 1, 1]), 0.75) and close(auc([1, 1], [0, 1]), 0.5)
    print("7  AUC                     0.75, and 0.5 for a tie")
    assert ndcg([3, 2, 1], 3) == 1.0 > ndcg([1, 2, 3], 3)
    print("8  NDCG                    1.0 for the perfect order")
    assert len(nms([(0, 0, 10, 10, 0.9), (1, 1, 10, 10, 0.8), (20, 20, 30, 30, 0.7)])) == 2
    print("9  non-maximum suppression three boxes become two")
    cache = LRUCache(2)
    cache.put("a", 1); cache.put("b", 2); cache.get("a"); cache.put("c", 3)
    assert cache.get("b") is None and cache.get("a") == 1
    print("10 LRU cache               forgets b, keeps a")


if __name__ == "__main__":
    main()
