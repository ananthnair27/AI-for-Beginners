"""Build a tiny tokenizer by merging the most common neighbors (byte-pair encoding).

Real tokenizers do the same thing with far more text and tens of thousands of merges.

Run: python examples/18_bpe_tokenizer.py
"""
from collections import Counter

TEXT = "low low low low low lower lower newest newest newest newest newest newest widest widest widest"
MERGES = 8


def join_pair(pieces, pair):
    """Replace each neighboring `pair` in the list with one longer piece."""
    out, i = [], 0
    while i < len(pieces):
        if i + 1 < len(pieces) and (pieces[i], pieces[i + 1]) == pair:
            out.append(pieces[i] + pieces[i + 1])
            i += 2
        else:
            out.append(pieces[i])
            i += 1
    return out


def learn(text, merges):
    """Start from letters, and repeatedly merge the most common pair."""
    words = {word: list(word) + ["_"] for word in text.split()}  # _ marks the end of a word
    counts = Counter(text.split())
    rules = []
    for _ in range(merges):
        pairs = Counter()
        for word, pieces in words.items():
            for pair in zip(pieces, pieces[1:]):
                pairs[pair] += counts[word]
        best = max(pairs, key=lambda p: (pairs[p], p))  # the second part breaks ties
        rules.append(best)
        print(f"merge {len(rules)}: {best[0]!r} + {best[1]!r}  (seen {pairs[best]} times)")
        words = {word: join_pair(pieces, best) for word, pieces in words.items()}
    return rules


def tokenize(word, rules):
    """Apply the merges in the order they were learned."""
    pieces = list(word) + ["_"]
    for rule in rules:
        pieces = join_pair(pieces, rule)
    return pieces


if __name__ == "__main__":
    rules = learn(TEXT, MERGES)
    print()
    for word in ("newest", "lowest", "widow"):
        print(f"{word:<7} -> {tokenize(word, rules)}")
