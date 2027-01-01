"""Rules vs. learning: two spam filters.

The first filter follows a rule a person wrote. The second one counts words
in labeled examples and works out its own rule (a Naive Bayes classifier).

Run: python examples/01_rules_vs_learning.py
"""
import math
from collections import Counter

TRAINING = [
    ("win a free prize now", "spam"),
    ("claim your free money", "spam"),
    ("urgent prize waiting claim now", "spam"),
    ("cheap loans act now", "spam"),
    ("lunch tomorrow at noon", "ok"),
    ("please review the project report", "ok"),
    ("are you free for a meeting tomorrow", "ok"),
    ("notes from the project meeting", "ok"),
]

UNSEEN = [
    ("are you free for lunch", "ok"),          # "free" is innocent here
    ("urgent claim your loans now", "spam"),   # no "free" or "money" at all
]


def rule_filter(text):
    """A hand-written rule. Somebody had to think of these words."""
    return "spam" if {"free", "money"} & set(text.split()) else "ok"


def train(examples):
    """Learning, here, is just counting words per label."""
    words = {"spam": Counter(), "ok": Counter()}
    for text, label in examples:
        words[label].update(text.split())
    return words


def learned_filter(words, text):
    vocabulary = set(words["spam"]) | set(words["ok"])
    scores = {}
    for label, counts in words.items():
        total = sum(counts.values())
        # Add 1 to every count so an unseen word never makes a label impossible.
        # Both labels have equally many examples, so we can skip the prior.
        scores[label] = sum(
            math.log((counts[w] + 1) / (total + len(vocabulary)))
            for w in text.split()
        )
    return max(scores, key=scores.get)


if __name__ == "__main__":
    model = train(TRAINING)
    print(f"{'message':<30}{'truth':<8}{'rule':<8}{'learned'}")
    for text, truth in UNSEEN:
        print(f"{text:<30}{truth:<8}{rule_filter(text):<8}{learned_filter(model, text)}")
