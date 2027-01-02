"""Why the question needs the same embedding recipe as the passages.

Two toy "models" turn text into five numbers, one per topic. They know the
same topics, but each puts them in another order, as two real models would.
Nothing crashes when you mix them. You just get the wrong page.

Run: python examples/49_same_embedding_model.py
"""
import math
import re

TOPICS = {
    "refund": "refund refunds money back return", "delivery": "delivery parcel package arrives shipping days",
    "login": "login password account sign", "repair": "broken repair warranty fault", "payment": "pay card invoice bill",
}
ORDER = {"model-a": ["refund", "delivery", "login", "repair", "payment"],
         "model-b": ["login", "refund", "payment", "delivery", "repair"]}
PASSAGES = ["Refunds are possible within 30 days.", "Your parcel arrives after three to five days.",
            "Reset your password on the login page.", "The warranty covers every fault for two years.",
            "We send the invoice by email, and you pay by card."]
QUESTIONS = [("I want my money back", 0), ("Where is my package?", 1), ("I can't sign in to my account", 2),
             ("My lamp is broken", 3), ("I lost my bill", 4)]


def embed(text, recipe):
    found = re.findall(r"[a-z]+", text.lower())
    vector = [sum(w in TOPICS[topic].split() for w in found) + 0.01 for topic in ORDER[recipe["model"]]]
    length = math.sqrt(sum(x * x for x in vector))
    return [x / length for x in vector]


class Index:
    """Keeps the recipe next to the vectors, and compares it on every search."""

    def __init__(self, recipe, passages):
        self.recipe, self.passages = dict(recipe), passages
        self.vectors = [embed(p, recipe) for p in passages]

    def nearest(self, vector):
        scores = [sum(a * b for a, b in zip(vector, v)) for v in self.vectors]
        best = max(range(len(scores)), key=scores.__getitem__)
        return best, scores[best]

    def search(self, question, recipe):
        different = [key for key in self.recipe if recipe.get(key) != self.recipe[key]]
        if different:
            raise ValueError("question and index differ in: " + ", ".join(
                f"{key} ({recipe.get(key)} / {self.recipe[key]})" for key in different))
        return self.nearest(embed(question, recipe))


if __name__ == "__main__":
    a = {"model": "model-a", "dimensions": 5, "cleaning": "v1"}
    b = {**a, "model": "model-b"}
    index = Index(a, PASSAGES)
    for recipe in (a, b):
        results = [index.nearest(embed(q, recipe)) for q, _ in QUESTIONS]
        right = sum(best == wanted for (best, _), (_, wanted) in zip(results, QUESTIONS))
        print(f"Passages: model-a. Questions: {recipe['model']}. Right: {right} of {len(QUESTIONS)}")
        for (question, _), (best, score) in zip(QUESTIONS, results):
            print(f"  {score:.2f}  {question:<30} -> {PASSAGES[best]}")
    print("\nNo error, and the scores look just as good. An index that knows its recipe refuses:")
    try:
        index.search("I want my money back", b)
    except ValueError as error:
        print(" ", error)
