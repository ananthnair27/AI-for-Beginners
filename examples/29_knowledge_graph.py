"""A small knowledge graph: build it, clean it, ask it, and compare it with search.

The facts are written by hand here. In a real project a model would read them
out of the sentences, and a person would check a sample.

Run: python examples/29_knowledge_graph.py
"""
import re
from collections import defaultdict, deque

SENTENCES = {
    1: "Northwind Foods buys its jars from Glasco.",
    2: "Glasco Ltd. makes all its glass in the Brno plant.",
    3: "The Brno plant gets its sand from Dune Mining.",
    4: "Dune Mining stopped all deliveries on Monday.",
    5: "Southwind Bakery buys its bags from Papero.",
}
EXTRACTED = [  # subject, relation, object, sentence it came from
    ("Northwind Foods", "buys_from", "Glasco", 1),
    ("Glasco Ltd.", "produces_in", "Brno plant", 2),
    ("The Brno plant", "buys_from", "Dune Mining", 3),
    ("Dune Mining", "has_status", "stopped", 4),
    ("Southwind Bakery", "buys_from", "Papero", 5),
    ("Papero", "is_friends_with", "Glasco", 5),       # the model made this up
]
ALLOWED = {"buys_from", "produces_in", "has_status"}     # the schema


def same_name(name):
    """Entity resolution, the simplest kind: 'Glasco Ltd.' and 'Glasco' are one company."""
    return re.sub(r"^the |,? (ltd|inc|gmbh)\.?$", "", name.lower()).strip()


def build(facts, resolve=same_name):
    graph = defaultdict(list)
    for subject, relation, obj, source in facts:
        if relation in ALLOWED:
            graph[resolve(subject)].append((relation, resolve(obj), source))
    return graph


def path(graph, start, goal):
    """The shortest chain of facts from start to goal, with the sentence behind each."""
    queue, seen = deque([(start, [])]), {start}
    while queue:
        node, steps = queue.popleft()
        if node == goal:
            return steps
        for relation, neighbor, source in graph.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, steps + [(node, relation, neighbor, source)]))
    return None


def word_search(question, top=2):
    words = set(re.findall(r"\w+", question.lower()))
    score = lambda item: len(words & set(re.findall(r"\w+", item[1].lower())))
    return sorted(SENTENCES.items(), key=score, reverse=True)[:top]


def main():
    print("Question: is Northwind Foods affected by a supplier that stopped?\n")
    print("Search finds the two most similar sentences:")
    for number, text in word_search("Is Northwind Foods affected by a supplier that stopped?"):
        print(f"  [{number}] {text}")

    print("\nThe graph, without merging names:")
    print(f"  {path(build(EXTRACTED, resolve=str), 'Northwind Foods', 'stopped')}")

    graph = build(EXTRACTED)
    print("\nThe graph, with names merged:")
    for subject, relation, obj, source in path(graph, "northwind foods", "stopped"):
        print(f"  {subject} --{relation}--> {obj}   [{source}]")
    print(f"\nSouthwind Bakery: {path(graph, 'southwind bakery', 'stopped') or 'no connection found'}")


if __name__ == "__main__":
    main()
