"""A tiny language model that predicts the next word.

It counts which word follows which. A real LLM does the same job (predict the
next token) with a transformer instead of a table, and looks at the whole
context instead of one word. The temperature setting works the same way.

Run: python examples/04_next_word_model.py
"""
import random
from collections import Counter, defaultdict

TEXT = """the cat sat on the mat . the cat chased the mouse .
the dog sat on the rug . the dog chased the cat . the cat sat on the rug ."""


def train(text):
    follows = defaultdict(Counter)
    words = text.split()
    for current, following in zip(words, words[1:]):
        follows[current][following] += 1
    return follows


def probabilities(follows, word, temperature=1.0):
    """Low temperature sharpens the odds. High temperature flattens them."""
    weights = {w: c ** (1 / temperature) for w, c in follows[word].items()}
    total = sum(weights.values())
    return {w: v / total for w, v in sorted(weights.items(), key=lambda p: -p[1])}


def generate(follows, word, temperature, length=12):
    out = [word]
    for _ in range(length):
        probs = probabilities(follows, out[-1], temperature)
        out.append(random.choices(list(probs), list(probs.values()))[0])
    return " ".join(out)


if __name__ == "__main__":
    random.seed(7)
    model = train(TEXT)
    for t in (0.3, 1.0, 2.0):
        odds = ", ".join(f"{w} {p:.0%}" for w, p in probabilities(model, "the", t).items())
        print(f"after 'the' at temperature {t}: {odds}")
    print()
    print("generated:", generate(model, "the", 1.0))
